#!/usr/bin/env python3
"""pick-next.py — mechanical, auditable rank walk for the OSS contribution drive.

Reads a ranked repo list (default: a JSON file {"ranked": [{"rank",
"repo"}, ...]}, as produced by the sibling scripts/impact-picks.py or any
ranker you wire in) and walks rank 1 downward, applying gates IN THIS ORDER
and stopping at the first that fires:

  1. MANUAL   — repo is in the gates file's "blocked" map (unless its
                "until" date has passed, in which case the block expired
                and later gates still run).
  2. ARCHIVED — `archived` is true from `gh api repos/<R>`.
  3. NO_QUEUE — zero OPEN issues that are NOT pull requests. We never use
                `open_issues_count` for this: it counts PRs too.
  4. DORMANT  — `pushed_at` older than "dormant_days" (default 180).
  5. CAP      — your OPEN PRs (default author `@me`, i.e. whoever `gh` is
                authenticated as) >= 3, or >= 1 when the repo is UNPROVEN
                (0 of your PRs ever merged — "unproven, 1-PR probe limit").
                Proven-vs-unproven is a MERGED-PR question, never an
                open-PR one. A repo listed in the gates file's "proven_by"
                map counts as proven regardless of the merged count: a
                maintainer who lands your work by local squash-merge and
                closes the fork PR leaves GitHub recording CLOSED forever,
                and that undercount would otherwise pin the repo at the
                1-PR probe cap permanently.
  Otherwise CANDIDATE.

Every skip must print a REASON backed by a number or by an explicit entry
in the gates file. A skip without evidence is a bug.

Before walking, the ranked list is REGENERATED so the pick is never made
from a stale cache: by default this runs the sibling impact-picks.py (if
present); point --rerank-cmd (or PICK_NEXT_RERANK_CMD) at your own ranker
if you use a different one. `--no-rerank` walks whatever --picks already
holds — it is for iterating on the walker, not for picking from a stale
cache.

READ-ONLY apart from the rerank: the walk itself uses `gh` GET calls only
and never creates or mutates anything on GitHub. Requires the `gh` CLI
authenticated as your contribution account.

Configuration (all optional):
  --picks PATH / PICKS_FILE        ranked list to walk
                                   (default: /tmp/impact-picks.json)
  --skip N                         walk past the first N candidates
  --gates PATH / PICK_GATES_FILE   gates file (default:
                                   $BURN_USAGE_STATE_DIR/pick-gates.json,
                                   i.e. ~/.burn-usage/pick-gates.json)
  --author LOGIN / PICK_AUTHOR     whose PRs the CAP gate counts
                                   (default: @me)
  --rerank-cmd CMD /               command that rewrites the picks file;
  PICK_NEXT_RERANK_CMD             `{picks}` inside it is replaced by the
                                   picks path (appended as --out PATH when
                                   no placeholder is present)

Usage:
  pick-next.py [--json] [--all] [--skip N] [--limit N] [--no-rerank]

--skip N walks past the first N candidates and stops at the next one, so a
candidate you are ALREADY working does not hide the rest of the list. It is
not a bypass: every gate still runs and still prints its evidence.
"""
import argparse
import json
import os
import shlex
import subprocess
import sys
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from pathlib import Path

AUTHOR = os.environ.get("PICK_AUTHOR") or "@me"
STATE_DIR = Path(os.environ.get("BURN_USAGE_STATE_DIR",
                                os.path.expanduser("~/.burn-usage")))
DEFAULT_PICKS = os.environ.get("PICKS_FILE") or "/tmp/impact-picks.json"
DEFAULT_GATES = os.environ.get("PICK_GATES_FILE") or str(
    STATE_DIR / "pick-gates.json")
PROVEN_CAP = 3
UNPROVEN_CAP = 1
POOL_SIZE = 8
GH_TIMEOUT = 60
RERANK_TIMEOUT = 300


class GatesError(Exception):
    """The gates file is malformed — reported as a clean error, exit 2."""


def gh_json(cmd):
    """Run a read-only gh command and return parsed JSON stdout."""
    proc = subprocess.run(
        cmd, capture_output=True, text=True, timeout=GH_TIMEOUT
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"`{' '.join(cmd)}` failed: {proc.stderr.strip()[:200]}"
        )
    return json.loads(proc.stdout)


def fetch_repo_data(repo, author):
    """Fetch all GitHub evidence for one repo. Returns a dict; on any gh
    failure returns {"error": msg} instead of raising.

    Uses `gh issue list` / `gh pr list` (GraphQL) rather than the search
    API, whose 30-req/min rate limit cannot absorb a concurrent multi-repo
    walk. `gh issue list` never includes pull requests, which is exactly
    what the NO_QUEUE gate needs."""
    try:
        info = gh_json(["gh", "api", f"repos/{repo}"])
        try:
            issues = gh_json([
                "gh", "issue", "list", "--repo", repo, "--state", "open",
                "--limit", "1000", "--json", "number",
            ])
        except RuntimeError as exc:
            if "has disabled issues" not in str(exc):
                raise
            issues = []  # issues disabled -> definitively zero open issues
        open_prs = gh_json([
            "gh", "pr", "list", "--repo", repo, "--state", "open",
            "--author", author, "--limit", "100", "--json", "number",
        ])
        merged = gh_json([
            "gh", "pr", "list", "--repo", repo, "--state", "merged",
            "--author", author, "--limit", "1000", "--json", "number",
        ])
        return {
            "archived": bool(info.get("archived")),
            "pushed_at": info.get("pushed_at"),
            "open_issues": len(issues),
            "open_prs": len(open_prs),
            "open_pr_numbers": [p["number"] for p in open_prs],
            "merged_prs": len(merged),
        }
    except Exception as exc:  # noqa: BLE001 — a failing gh call must not crash the walk
        return {"error": str(exc)}


def evaluate(item, blocked, dormant_days, fetched, proven_by=None):
    """Apply gates in order. Returns a row dict: rank, repo, verdict, evidence."""
    rank, repo = item["rank"], item["repo"]
    today = date.today()
    prefix = ""

    # Gate 1: MANUAL
    entry = blocked.get(repo)
    if entry is not None:
        until = entry.get("until")
        reason = entry.get("reason", "(no reason recorded)")
        if until and today >= date.fromisoformat(until):
            prefix = f"block expired {until}; later gates evaluated. "
        else:
            ev = reason + (f" (until {until})" if until else "")
            return row(rank, repo, "MANUAL", ev)

    # Fetch failures -> ERROR verdict, walk continues
    if "error" in fetched:
        return row(rank, repo, "ERROR", prefix + fetched["error"])

    # Gate 2: ARCHIVED
    if fetched["archived"]:
        return row(rank, repo, "ARCHIVED", prefix + "archived")

    # Gate 3: NO_QUEUE (real issues only, PRs excluded)
    if fetched["open_issues"] == 0:
        return row(rank, repo, "NO_QUEUE", prefix + "0 open issues")

    # Gate 4: DORMANT
    pushed_at = fetched["pushed_at"]
    if pushed_at:
        pushed = datetime.fromisoformat(pushed_at.replace("Z", "+00:00"))
        age_days = (datetime.now(timezone.utc) - pushed).days
        if age_days > dormant_days:
            return row(
                rank, repo, "DORMANT",
                prefix + f"pushed_at {pushed.date()} ({age_days}d > {dormant_days}d)",
            )

    # Gate 5: CAP (merged count is always reported from here on)
    merged = fetched["merged_prs"]
    open_prs = fetched["open_prs"]
    numbers = ", ".join(f"#{n}" for n in fetched["open_pr_numbers"]) or "none"
    merged_note = f"; merged ours: {merged}"
    # A recorded proven_by note overrides a merged count of 0. It is printed
    # as evidence like every other gate input: a cap decision nobody can see
    # the reason for is the thing this walker exists to prevent.
    override = (proven_by or {}).get(repo)
    if override and merged == 0:
        merged_note += (f"; proven_by: {override.get('reason', '(no reason recorded)')}"
                        f" [{override.get('evidence', 'no evidence recorded')}]")
        merged = None  # sentinel: proven, but not by a merged count
    if merged == 0:
        if open_prs >= UNPROVEN_CAP:
            return row(
                rank, repo, "CAP",
                prefix + f"{open_prs} open ({numbers}) — unproven, 1-PR probe limit"
                + merged_note,
            )
    elif open_prs >= PROVEN_CAP:  # merged > 0, or proven_by override
        return row(
            rank, repo, "CAP",
            prefix + f"{open_prs} open ({numbers}) — 3-PR cap" + merged_note,
        )

    return row(
        rank, repo, "CANDIDATE",
        prefix + f"open ours: {open_prs} ({numbers})" + merged_note,
    )


def row(rank, repo, verdict, evidence):
    return {"rank": rank, "repo": repo, "verdict": verdict, "evidence": evidence}


def load_gates(path):
    try:
        with open(path) as fh:
            data = json.load(fh)
    except FileNotFoundError:
        return 180, {}, {}
    blocked = data.get("blocked", {})
    proven = data.get("proven_by", {})
    # An override with no URL is exactly the thing it must not be: a way to
    # talk yourself past a cap. Fail here, naming the entry.
    for repo, entry in proven.items():
        if not isinstance(entry, dict) or not entry.get("evidence"):
            raise GatesError(
                f"\"proven_by\" entry for \"{repo}\" in {path} has no "
                f"\"evidence\" — record the comment or commit URL that shows "
                f"the work actually landed, or drop the entry")
    # A malformed "until" must fail HERE, naming the entry — not later as a
    # raw ValueError traceback from deep inside the gate walk.
    for repo, entry in blocked.items():
        until = entry.get("until")
        if until is None:
            continue
        try:
            date.fromisoformat(until)
        except (TypeError, ValueError):
            raise GatesError(
                f"invalid \"until\" date for \"{repo}\" in {path}: "
                f"{until!r} — expected ISO format \"YYYY-MM-DD\" "
                f"(e.g. \"2026-09-01\") or null")
    return int(data.get("dormant_days", 180)), blocked, proven


def rerank(picks_path, rerank_cmd):
    """Rebuild the ranked list at picks_path.

    Default: the sibling impact-picks.py. `--rerank-cmd` /
    PICK_NEXT_RERANK_CMD substitutes any other ranker: `{picks}` in the
    command is replaced by the picks path, or `--out <path>` is appended
    when the command carries no placeholder.

    Kept as a subprocess rather than an import: the rank script and the
    gate walk are deliberately separate tools (one resolves a RANK, the
    other reads the GATES), and a crash in ranking must surface as its own
    error, not as a half-initialised walk.
    """
    if rerank_cmd:
        argv = [a.replace("{picks}", picks_path)
                for a in shlex.split(rerank_cmd)]
        if not any("{picks}" in a for a in shlex.split(rerank_cmd)):
            argv += ["--out", picks_path]
    else:
        sibling = Path(__file__).resolve().parent / "impact-picks.py"
        if not sibling.exists():
            print("note: no ranker configured and no sibling impact-picks.py "
                  "— walking the existing picks file (same as --no-rerank).",
                  file=sys.stderr)
            return
        argv = [sys.executable, str(sibling), "--out", picks_path]
    proc = subprocess.run(
        argv, capture_output=True, text=True, timeout=RERANK_TIMEOUT,
    )
    if proc.returncode != 0:
        # Keep the slice generous: the ranker's cold-start guidance (no warm
        # repos yet -> what to do instead) must survive the relay intact.
        raise RuntimeError(
            f"rerank failed:\n{proc.stderr.strip()[:1000]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--all", action="store_true",
                    help="keep walking past the first candidate")
    ap.add_argument("--skip", type=int, default=0, metavar="N",
                    help="skip the first N candidates and stop at the next "
                         "one, so a candidate you are already working does "
                         "not hide the rest")
    ap.add_argument("--limit", type=int, default=None,
                    help="stop after N ranks")
    ap.add_argument("--picks", default=DEFAULT_PICKS)
    ap.add_argument("--gates", default=DEFAULT_GATES)
    ap.add_argument("--author", default=AUTHOR,
                    help="whose PRs the CAP gate counts (default: @me)")
    ap.add_argument("--rerank-cmd", default=os.environ.get(
        "PICK_NEXT_RERANK_CMD"),
        help="command that rewrites the picks file; `{picks}` is replaced "
             "by the picks path")
    ap.add_argument("--no-rerank", action="store_true",
                    help="skip the re-rank; walk whatever --picks already "
                         "holds (for iterating on the walker, not for "
                         "picking from a stale cache)")
    args = ap.parse_args()

    if not args.no_rerank:
        print("re-ranking from fresh data...", file=sys.stderr, flush=True)
        try:
            rerank(args.picks, args.rerank_cmd)
        except RuntimeError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1

    with open(args.picks) as fh:
        picks = json.load(fh)
    ranked = sorted(picks["ranked"], key=lambda r: r["rank"])
    if args.limit is not None:
        ranked = ranked[: args.limit]

    try:
        dormant_days, blocked, proven_by = load_gates(args.gates)
    except GatesError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.skip < 0:
        print("error: --skip takes a non-negative count", file=sys.stderr)
        return 1

    rows = []
    candidates = []
    # --all overrides --skip: it walks every rank rather than stopping at the
    # (skip+1)-th candidate.
    stop_after_candidate = not args.all
    wanted_candidates = args.skip + 1

    def worker(item):
        repo = item["repo"]
        entry = blocked.get(repo)
        if entry is not None:
            until = entry.get("until")
            if not (until and date.today() >= date.fromisoformat(until)):
                return item, {}  # MANUAL verdict needs no GitHub calls
        return item, fetch_repo_data(repo, args.author)

    with ThreadPoolExecutor(max_workers=POOL_SIZE) as pool:
        it = iter(ranked)
        window = deque()
        for _ in range(POOL_SIZE):
            item = next(it, None)
            if item is None:
                break
            window.append(pool.submit(worker, item))
        stop = False
        while window and not stop:
            fut = window.popleft()
            item, fetched = fut.result()
            r = evaluate(item, blocked, dormant_days, fetched, proven_by)
            rows.append(r)
            if r["verdict"] == "CANDIDATE":
                candidates.append(r)
                if stop_after_candidate and len(candidates) >= wanted_candidates:
                    stop = True
            nxt = next(it, None)
            if nxt is not None and not stop:
                window.append(pool.submit(worker, nxt))

    walked = len(rows)
    summary = {
        "ranks_walked": walked,
        "first_candidate": candidates[0] if candidates else None,
        "selected_candidate": (candidates[args.skip]
                               if len(candidates) > args.skip else None),
        "skipped": args.skip,
        "candidates": candidates if args.all else candidates[:wanted_candidates],
        "cache_fetched_at": picks.get("cache_fetched_at"),
    }

    if args.json:
        print(json.dumps({"rows": rows, "summary": summary}, indent=2))
        return 0

    w_repo = max((len(r["repo"]) for r in rows), default=4)
    print(f"{'RANK':>4}  {'REPO':<{w_repo}}  {'VERDICT':<9}  EVIDENCE")
    for r in rows:
        print(f"{r['rank']:>4}  {r['repo']:<{w_repo}}  {r['verdict']:<9}  {r['evidence']}")

    print()
    print("=== RESULT ===")
    if candidates:
        first = candidates[0]
        print(f"First candidate: {first['repo']} (rank {first['rank']}), "
              f"reached after walking {first['rank']} rank(s) "
              f"({walked} row(s) evaluated).")
        if args.skip:
            if len(candidates) > args.skip:
                sel = candidates[args.skip]
                print(f"Selected after skipping {args.skip}: {sel['repo']} "
                      f"(rank {sel['rank']}).")
            else:
                print(f"Only {len(candidates)} candidate(s) found; "
                      f"--skip {args.skip} skipped past all of them.")
        if args.skip or args.all:
            print(f"All candidates ({len(candidates)}):")
            for c in candidates:
                print(f"  rank {c['rank']:>3}: {c['repo']}")
    else:
        print(f"No candidate found in {walked} rank(s) walked.")
    if picks.get("cache_fetched_at"):
        print(f"Impact cache fetched at: {picks['cache_fetched_at']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
