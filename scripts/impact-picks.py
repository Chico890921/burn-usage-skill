#!/usr/bin/env python3
"""impact-picks.py — rank warm repos for the next pick, from your track record.

The drive's picking rule (see SKILL.md §A/§B1) is: a proven relationship is
the default hunting ground, and you pick from it by IMPACT — your actual
track record in each repo — not by convenience. This script builds that
ranked list; pick-next.py then walks it gate by gate.

Warm-repo set: every repo where you have at least one MERGED PR (one
`gh search prs` call), plus any extras from --repos-file, minus repos you
own yourself (working your own repo is not the drive).

Two share-of-contribution tables are computed per repo, each from a single
`gh ... list` GraphQL call (the search API's 30-req/min limit cannot absorb
a multi-repo sweep, the core API's 5000-req/h can):

  pull_requests — your merged PRs vs the repo's total merged PRs
  issues        — your filed-and-closed issues vs the repo's total closed
                  issues (a filed issue that got closed is accepted work)

Raw score per table: share_pct * log1p(ours). The share measures how deep
the relationship runs; the log of your own volume breaks ties toward repos
where more of your work has landed, without letting sheer size dominate.

Why rescale per table before merging: the tables are not commensurable, so
each is rescaled so its top repo sits at 10 — "top of this table" then means
the same thing in all of them, which is what merging requires. The merge
keeps each repo's single BEST score: a repo strong in two tables is strong
for two reasons, and the best one already says how strong; summing would let
two mediocre standings outrank one dominant position.

Each table is read with a single list call capped at 1000 entries, so a repo
with more merged PRs or closed issues than that has its total truncated; such
repos are listed under "truncated_totals" in the output file, and their share
should be treated as approximate (the drive targets small repos, where this
never binds).

Exit codes: 0 ranked · 1 discovery failed · 2 no scoreable rows.

Usage:
  impact-picks.py [--out PATH] [--author LOGIN] [--repos-file PATH]
                  [--top N]
"""
from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_OUT = os.environ.get("PICKS_FILE") or "/tmp/impact-picks.json"
SCALE_TOP = 10.0
LIST_LIMIT = 1000
POOL_SIZE = 4
GH_TIMEOUT = 60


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


def my_login():
    return gh_json(["gh", "api", "user"])["login"]


def discover_repos(author):
    """Every repo with at least one merged PR of yours (one search call)."""
    prs = gh_json([
        "gh", "search", "prs", "--author", author, "--merged",
        "--limit", "1000", "--json", "repository",
    ])
    return sorted({p["repository"]["nameWithOwner"] for p in prs})


def load_repos_file(path):
    repos = set()
    try:
        with open(path) as fh:
            for line in fh:
                line = line.split("#", 1)[0].strip()
                if line:
                    repos.add(line)
    except FileNotFoundError:
        pass
    return repos


def repo_stats(repo, login):
    """(ours, total) for the merged-PR and closed-issue tables of one repo.

    Returns {"repo", "error"} on any gh failure so one bad repo cannot
    crash the sweep."""
    try:
        prs = gh_json([
            "gh", "pr", "list", "--repo", repo, "--state", "merged",
            "--limit", str(LIST_LIMIT), "--json", "author",
        ])
        issues = gh_json([
            "gh", "issue", "list", "--repo", repo, "--state", "closed",
            "--limit", str(LIST_LIMIT), "--json", "author",
        ])
        ours_prs = sum(1 for p in prs if (p.get("author") or {}).get("login") == login)
        ours_issues = sum(1 for i in issues if (i.get("author") or {}).get("login") == login)
        return {
            "repo": repo,
            "prs": (ours_prs, len(prs)),
            "issues": (ours_issues, len(issues)),
            "truncated": len(prs) >= LIST_LIMIT or len(issues) >= LIST_LIMIT,
        }
    except Exception as exc:  # noqa: BLE001 — one failing repo must not crash the sweep
        return {"repo": repo, "error": str(exc)}


def score_table(stats, key):
    """(repo, raw, share_pct, ours, total) rows for one table, best-first."""
    rows = []
    for s in stats:
        if "error" in s:
            continue
        ours, total = s[key]
        if not ours or not total:
            continue
        share = ours / total * 100.0
        rows.append((s["repo"], share * math.log1p(ours), share, ours, total))
    rows.sort(key=lambda r: r[1], reverse=True)
    return rows


def rescale(rows, top=SCALE_TOP):
    """Rescale a table's rows so its highest score becomes `top`."""
    if not rows:
        return []
    best = rows[0][1]
    if best <= 0:
        return []
    return [
        {
            "repo": repo,
            "scaled": raw / best * top,
            "raw": raw,
            "share_pct": share,
            "ours": ours,
            "total": total,
        }
        for repo, raw, share, ours, total in rows
    ]


def merge(tables: dict[str, list[dict]]) -> list[dict]:
    """Merge the rescaled tables, keeping each repo's single best score.

    The losing entries are retained under `also` so the reason is visible
    when picking."""
    best: dict[str, dict] = {}
    for table_name, rows in tables.items():
        for row in rows:
            repo = row["repo"]
            entry = dict(row, table=table_name)
            current = best.get(repo)
            if current is None or entry["scaled"] > current["scaled"]:
                if current is not None:
                    entry["also"] = current.get("also", []) + [
                        _brief(current)]
                best[repo] = entry
            else:
                current.setdefault("also", []).append(_brief(entry))
    merged = sorted(best.values(), key=lambda r: r["scaled"], reverse=True)
    for rank, row in enumerate(merged, 1):
        row["rank"] = rank
    return merged


def _brief(row: dict) -> dict:
    return {k: row[k] for k in ("table", "scaled", "share_pct", "ours", "total")}


def main() -> int:
    p = argparse.ArgumentParser(
        description="Rank warm repos for the next pick, from your track "
                    "record.")
    p.add_argument("--out", default=DEFAULT_OUT,
                   help=f"where to write the full ranked list "
                        f"(default: {DEFAULT_OUT})")
    p.add_argument("--author", default=os.environ.get("PICK_AUTHOR") or "@me",
                   help="whose contributions to rank (default: @me)")
    p.add_argument("--repos-file", default=None,
                   help="extra repos to rank, one owner/repo per line "
                        "(# comments OK)")
    p.add_argument("--top", type=int, default=15,
                   help="how many rows to print (the file always holds all)")
    args = p.parse_args()

    try:
        login = my_login() if args.author == "@me" else args.author
        repos = discover_repos(args.author)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.repos_file:
        repos = sorted(set(repos) | load_repos_file(args.repos_file))
    repos = [r for r in repos if r.split("/", 1)[0] != login]
    if not repos:
        print(
            "error: no warm repos found — the ranked list is built from your\n"
            "track record, and you have zero merged PRs yet. This is every\n"
            "new adopter's starting point, not a malfunction. Until your\n"
            "first PRs merge, pick manually instead: run scout.py to find a\n"
            "freshly-active repo with a specific good-first-issue and work\n"
            "that. To rank specific repos by hand in the meantime, pass\n"
            "--repos-file (one owner/repo per line).",
            file=sys.stderr)
        return 2

    with ThreadPoolExecutor(max_workers=POOL_SIZE) as pool:
        stats = list(pool.map(lambda r: repo_stats(r, login), repos))
    for s in stats:
        if "error" in s:
            print(f"WARN {s['repo']}: {s['error'][:150]}", file=sys.stderr)

    tables = {
        "pull_requests": rescale(score_table(stats, "prs")),
        "issues": rescale(score_table(stats, "issues")),
    }
    merged = merge(tables)
    if not merged:
        print("error: no scoreable rows", file=sys.stderr)
        return 2

    payload = {
        "generated_from": "gh api (live)",
        "cache_fetched_at": datetime.now(timezone.utc).isoformat().replace(
            "+00:00", "Z"),
        "scale_top": SCALE_TOP,
        "table_leaders": {
            name: (rows[0]["repo"] if rows else None)
            for name, rows in tables.items()
        },
        "truncated_totals": sorted(s["repo"] for s in stats
                                   if s.get("truncated")),
        "ranked": merged,
    }
    Path(args.out).write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(f"ranked {len(merged)} repos (of {len(repos)} warm)   "
          f"full list: {args.out}\n")
    print(f"{'#':>3}  {'score':>6}  {'table':<14} {'share':>7}  "
          f"{'mine':>7} {'total':>8}  repo")
    for row in merged[:args.top]:
        also = ""
        if row.get("also"):
            also = "  also:" + ",".join(
                f"{a['table'][:2]}={a['scaled']:.1f}" for a in row["also"])
        print(f"{row['rank']:>3}  {row['scaled']:>6.2f}  {row['table']:<14} "
              f"{row['share_pct']:>6.1f}%  {row['ours']:>7} "
              f"{row['total']:>8}  {row['repo']}{also}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
