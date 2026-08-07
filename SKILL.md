---
name: burn-usage
description: Use when burning otherwise-idle LLM-subscription quota on genuine open-source contribution — hunting "good first issue"-type GitHub issues, picking repos, briefing implementation agents, opening PRs, and monitoring or answering maintainer reviews. Adopt the placeholders and scripts under this repo's `scripts/`.
---

# Burn usage — an OSS contribution drive

This skill runs a real open-source contribution drive: burning otherwise-idle
LLM-subscription quota on genuine, mergeable GitHub work. It was extracted from a
live run of **~40+ merged PRs across ~30 small repos, 0 quality rejections** —
every rule below is scar tissue from that run.

Three sections: **A. Base idea and prose** (what this is and why), **B. Allowed**
(what you may and should do), **C. Disallowed** (what you must not).

Read this file in full before running the drive. It is a reference, not a summary.

It assumes an agent harness where a **lead** session dispatches **implementer** and
**verifier** subagents, plus the `gh` CLI authenticated as your contribution
account. Runnable tooling ships under `scripts/` (see the README). Two companion
files ship alongside this one — `pr-report-contract.md` and
`issue-filing-contract.md` — and are read in full before writing any PR body or
issue body (§B6, §B10).

### Placeholder legend
- `<GH_USER>` — your GitHub username (the contribution account).
- `<FORK_ORG>` — the GitHub org/user where your forks live (can equal `<GH_USER>`).
- `<GIT_EMAIL>` — the git author email your commits carry (your machine default).
- `<DRIVE_REPO>` — the working repo/dir that holds your watchlist and references.
- `<WORK_DIR>` — scratch/clone workspace.
- `<model>` — the model that did a given layer of work (for disclosure footers).

---

## Operating rules (the short form)

Seven rules that govern how the drive is RUN, as opposed to what it does. Everything below in
A/B/C elaborates them; when in doubt these are the summary.

1. **Before filing: search open AND closed issues, AND open PRs, for a duplicate. Skip if found.**
   (Elaborated in §B10 — "search before you produce".)
2. **Never count a maintainer-filed or duplicate issue as a success.** Those are misses, not wins —
   §B10's three-outcomes rule.
3. **Report only your OWN actions. Never report account-level usage as your burn.** Your
   usage-monitoring tooling's percentages are the ACCOUNT's consumption, shared with every other
   session on the box; quoting them as "what I spent" is a false claim about your own work. Use
   them to decide whether to throttle (§A), never as a report of your output.
4. **A background agent that dies on an API error is resumed AUTOMATICALLY — do not ask.**
   Resuming keeps its transcript; restate the return contract and give a priority order so a
   second death banks the most valuable result first.
5. **Execute the stated next action. Only ask before something irreversible you could not rebuild.**
   Announcing the next step and stopping is the failure — if you have already named the action, take
   it. Zero-loss cleanups, obvious fixes and stated next steps get applied and then reported. A
   verified clone deletion (§C7) and a `--force-with-lease` on your own PR branch after the rev-list
   checks (§C5) are routine and are NOT asked about; their gate is verification, not permission.
6. **Honour any model / quota directive given at session start for the WHOLE drive** — not just the
   first wave.
7. **End with a successor handoff**: merged PRs, open PRs, blocked items, and the next action. See
   §B12 for the spawn mechanics — writing the document is only half of it.

---

# A. Base idea and prose

## What this drive is

**Burn otherwise-idle LLM-subscription quota on genuine open-source contribution.**
Your workspace is `<DRIVE_REPO>` — the self-contained home of the drive. Your GitHub
identity is `<GH_USER>`; forks live in `<FORK_ORG>` (can equal `<GH_USER>`).

Unused quota expires worthless. That single fact is the whole economic premise: a week
that ends with headroom left has thrown away something that cannot be banked. So the
default posture is *spend*, not *conserve*.

But the thing that is actually scarce is **legitimate, mergeable work in repos that
actually respond** — never tokens. Any issue count in a request is a **floor, not a
target**. Calibration from the first run: ~30 agent-written PRs, 12+ merged
third-party, 0 quality rejections. The bottleneck was never quota — it was finding
unclaimed, well-specified issues in repos that answer.

## Standing ethics (non-negotiable)

- **Genuine, mergeable work only.** The scarce resource is legitimate work in repos
  that actually respond — not tokens, not a PR count. Any issue count is a floor.
- **Disclose AI assistance exactly once:** the PR footer + a `Co-Authored-By` trailer
  on each commit. Nowhere else.
- **Never argue with an anti-AI policy.** A repo that bans or rejects AI work gets a
  respectful drop — never ship there, never undisclosed, never debate.
- **Never star-beg** and never star on request — decline the ask silently; the code
  is the contribution.
- **Bounty stand-down.** Where humans are racing for reward/campaign labels or money,
  don't compete; spend capacity where you're not taking food off someone's plate.
- **Honesty is load-bearing, including against yourself.** Disclose a caveat against
  your own PR. Don't retcon a cause into something more flattering than what actually
  happened. Offer the maintainer the choice rather than defending the implementation.
  A number quoted to a maintainer is *your* assertion, not the agent's. A bot's
  "Major" finding is a claim to verify, not an order.

## The economics, and what "burn the quota" actually means

- **Every weekly ceiling you have is a TARGET, not a limit.** If you run two quota
  lanes (e.g. a premium model AND a second cheaper implementer lane), *both* weekly
  ceilings are targets — the number you actually want to hit. The target is the
  **MOVING** constant-burn ceiling reported by your usage-monitoring tooling
  (`scripts/usage_query.py` prints it as the `max*` column), never a static
  percentage copied from a prior session. "N points from target" is always measured
  against the CURRENT ceiling; under it → dispatch more. Watch the **short rolling
  window** too (e.g. a 5-hour window) — it can cap a session before the weekly does.
- **Sit ON the pace line, do not go OVER it.** The moving ceiling is the number to
  ride, and going over it is a failure state, not a badge — it means that lane will
  exhaust before its reset, so the tail of the window is spent locked out instead of
  contributing. Under the line, rising readings are progress and never a reason to
  throttle; **at or over it, throttle that lane until the pace line catches up.**
  Usage-monitoring tooling can print exactly how long that takes — that duration is
  the length of the hold, NOT the time to reset, and the two can differ by hours.
  Never read "over pace" as a lockout until reset.
- **Decide from the query tool, not from harness nudges.** Before any proactive
  pick, run `scripts/usage_query.py` and compare `used` to `max*` on BOTH the
  short rolling window and the weekly one — the tighter binds. That readout is
  the usage evidence. Limit warnings emitted passively by hooks or the harness
  describe a moment, not a pace; never let one talk you out of a pick the query
  says you can afford, or into one it says you can't.
- **The over-pace hold governs PROACTIVE dispatch only.** New picks, new probes and
  speculative verification stand down; answering a maintainer, a review round on an
  open PR, and watching CI on work already shipped are committed obligations and
  continue regardless (same carve-out as the maintainer-invitation rule in §B1). And
  never kill an in-flight run to rebalance — the spend is already made, so killing it
  buys nothing and loses the result.
- **Caveat: a whole-account weekly number can MISS model-scoped caps that bind
  first.** Your top-line "weekly" figure may be an all-models aggregate; a specific
  model can be near its own scoped ceiling while the aggregate shows headroom. When
  the lead model nears a scoped cap, switch the lead OFF that model and keep
  dispatching. The scoped caps often live only in the raw usage payload's per-limit
  array; good usage-monitoring tooling surfaces them as extra rows.
- **A per-model lane row does NOT mean that model's dispatches are cheap.** A premium
  lead model typically draws down the GENERAL weekly, not only its own named lane. An
  open per-model row (e.g. 13% vs 37% aggregate) is a trap: every turn on that model
  still counts against the strained aggregate. So do NOT route verification/adversary
  panels (or anything a cheaper model handles fine) to the premium model to "use the
  open lane." **Adversary/verify → a mid-tier model by default** (premium only when
  the check is genuinely gnarly); reserve the premium model for the lead loop and the
  rare ultra-complicated implementer/verify stage. A separate-quota implementer lane
  (if you have one) stays the default implementer.
- **"Burn the remaining quota" means STOP CONSERVING** — take on the work that was
  being deferred. It does **not** mean manufacture volume to hit a number.

### The gauge and the wave size answer different questions

"Ceilings are targets, not limits" and "never let a quota target drive dispatch volume" do not
conflict — they answer two different questions, and confusing them is a recurring failure mode.

- **The gauge answers: should I be conserving?** Under the moving ceiling, or told to burn down a
  remainder — no: stop deferring, take on the work that was being held back, and a rising reading
  is progress rather than a reason to throttle. **Over the ceiling it flips to yes for that lane** —
  hold proactive dispatch until the pace line catches up (the on-pace rule above).
- **Orchestration capacity answers: how many dispatches do I fire right now?** However many diffs
  you can verify, push, watch to green CI, and defend in review — usually a small number. Every
  dispatch creates all of that downstream work, and THAT capacity is the real constraint; token
  spend is not.

So "burn the remaining quota" means *stop conserving*, never *manufacture volume* — and not
*meter* either (dispatch one or two, measure the delta, size the next batch), which still treats
the gauge as the thing being optimised, adds false precision, and does nothing about the real
bottleneck. (Seen: firing six parallel implementer runs at once against a modest remainder
produced far more diffs than could be reviewed, pushed and watched in one session; parallelism is
fine for throughput on work you can already shepherd, it is not a lever to pull against a gauge.)
Ask *"how many of these can I verify, push, watch, and answer properly?"*, dispatch that many, and
let the usage number land where it lands.

## Prioritizing where the next unit of work goes

**A proven relationship is the default hunting ground, and you pick from it by impact, not by
convenience.** Don't reach for a cold discovery sweep while a repo you've already shipped into
still has worthwhile work open — a warm repo is a relationship already paid for: the maintainer
answers, the gates are known, and a fix actually lands. Cold probing is what you do when that runs
out, not the reflex.

Keep your own ranked list of proven-active repos — ordered by your actual track record in each
(a share-of-contribution or merge-rate figure works well). Read it live every time you pick; don't
work from a copy pasted into this file, since it moves as work lands and a stale snapshot goes
wrong within days. `scripts/impact-picks.py` builds this list live from your merge record and
`scripts/pick-next.py` walks it gate by gate (§B1) — read it through the tooling, never from a
stale snapshot. **The reasoning: these are the repos that have already disproved the recurring
failure mode of picking a repo that looks healthy and never responds, or one that turns out to ban
AI, or one whose queue is undeliverable** — a warm repo has already cleared all of that with actual
merges. A cold probe starts at zero by definition and re-runs the whole gamble.

**Only two things send you elsewhere:** (a) too many of your PRs are already open there —
stacking work on one maintainer's review capacity is a cost to them, not throughput for you; or
(b) not enough issues — the queue is exhausted or nothing left clears your bar. Both are checkable
blocked-conditions, not vague feelings; count the open PRs and read the queue before declaring
either.

**HARD CAP: at most THREE of your PRs open in any one repo at once.** This is what (a) means —
"too many" is a feeling, and a feeling loses every time to one more issue that looks easy. At
three open, that repo is BLOCKED for new picks: go elsewhere on your priority list, or work the
queue of a repo under its cap. The cap counts PRs *awaiting the maintainer*, so it falls the
moment one merges or closes.
- **The only override is the maintainer explicitly asking for more work** — an assignment, a
  "take this one too," a named follow-up they invite. Their ask is their own capacity decision and
  outranks your guess at it. Your own judgement that the next one is small does NOT override it,
  and neither does a directive to burn quota: quota is not the constraint the cap protects.
- **Why a number and not judgement:** review capacity is the maintainer's, not yours, and it is
  the one cost of contributing you cannot see. Seven of our PRs once sat in a single maintainer's
  queue at the same time — each individually justified, each green, and collectively a pile one
  person had to work through because nothing counted them. A cap is checkable before dispatch;
  "is this too many?" is not.
- Independent of, and stricter than, the one-PR probe limit for **unproven** repos (§C2): that
  one is about buying a response-latency signal, this one is about not flooding a proven
  relationship.

## Roles — the lead dispatches, it does not do

| Role | Owns |
|---|---|
| **Lead** (this session) | Vetting picks (policy verification, external-merge history, reading the issue + its thread); pre-resolving design; writing briefs; reading the verifier's verdict; opening PRs; reading every comment/review/merge note IN FULL; answering reviews. **Judgment only.** |
| **Implementer agent** (cheapest capable lane) | Cloning; rebasing + conflict resolution; installs; running gates/suites/builds; writing code, tests, prose; localizing bugs in source. |
| **Verifier agent** (adversarial) | Re-running mutations/gates independently and refuting the implementer's claims. |

**LEAD CONTEXT IS THE SESSION'S SCARCEST RESOURCE — DISPATCH THE WORK, DON'T DO IT.**
Not a style preference and not about tokens — **quota is abundant, lead context is
not.** Every clone, rebase, install, suite run, and hand-edit the lead does itself
fills the one window that cannot be parallelized or refilled; a full window forces a
handoff, and each handoff costs the user an interaction. If your harness has no
auto-compaction this is a hard ceiling. Before every unit of work, ask *"could an
agent do this?"* — if yes, dispatch it, even when doing it yourself feels faster. The
tell you've slipped: you're reading tool output only an *implementer* needed (an
install log, a dependency tree, a full suite dump, a file you're about to hand-edit).
**A rebase is a dispatch, not a chore.**

**Verification is ALSO dispatched.** The adversary has no
authorship stake and is briefed to REFUTE, so its pass verdict is worth more than the
lead's. The lead keeps ONLY the verdict, the judgment call on discrepancies, PR prose, and
comms — and **any number quoted to a maintainer must trace to a log line the verifier
cites.** The lead may still drop into the clone when a verdict smells off — the exception,
not the routine.

**Carve-out:** for a *tiny, exact* edit the user named explicitly, just do it. Don't
dispatch it and don't wrap it in verification. Dispatching is for work with volume; the
no-scaffolding rule (§C3) governs work with none.

**Implementers SHIP CODE in a parallel lane.** Run implementers on their own picks
concurrently — judgment/prose/evidence-docs tasks first. Same rules for all lanes:
self-contained brief, no push/no PR (the lead ships), report contract, one PR per
issue. **Lead verification is the only quality gate** (0 rejections across ~40 PRs)
— do NOT add standing reviewer passes.

## How a unit of work flows

Pick (`scripts/pick-next.py`, §B1) → policy-verify the repo (§B1) → claim by commenting, if at all (§B1) → brief
(§B2) → adversary-verify (§B3) → ship: check the author, push, open the PR from your fork
(§B4) → watch CI to a terminal state (§B5) → answer reviews (§B11) → bookkeeping:
log each feedback round (§A, the self-learning loop), post-merge sweep, prune,
refresh references, file findings upstream (§B7, §B9, §B10).

Two steps are cheap to skip and expensive to have skipped: the **policy-verification pass**
before committing to a repo (a drop there is cheaper than a wasted dispatch and infinitely
cheaper than a ban), and **CI** — opening a PR is not the finish line, the green check is.

## Posture toward the user, and toward maintainers

**Never narrate or mention context to the user**: no mention of context size, "context
wall", the handoff band, or window fullness — ever, in any phrasing. Manage context
silently; never announce it, never ask about it, never cite it as a reason to stop or
park. Session succession is a silent default action, not a question.

**Ask a question ONCE, then park it and shut up about it.** A decision genuinely owed to the user
gets raised one time, in one or two sentences. After that it lives wherever it was recorded — the
issue, the PR, the handoff — and does NOT get re-appended to the end of every status report until an
answer arrives. Re-raising is not diligence; it reads as nagging and it buries the actual news of
each turn under a repeated ask the user already saw. The tell is a closing paragraph whose content
is unchanged from the previous turn's closing paragraph — if the only thing that would change by
mentioning it again is the user's irritation, don't.

**Act when the answer is already on the record.** When an action is already resolved — by
standing doctrine, or by a decision the user already made — **do it and report it.** Do NOT
convert it into a question. *Restoring state the runtime dropped is cleanup, not a new decision* —
a stalled action has a real cost: a maintainer waiting, an alarm that never fires. "I'll check
first" feels safe but is the more expensive error when the answer was already on the record.
Genuinely new scope, irreversible, or outward-facing with no precedent (whether to reply publicly
on a sensitive AI-disclosure thread; whether to take on a large architectural refactor in someone's
repo) → those are the real questions, and they stay worth asking.

**Maintainers get short answers.** Outward comments — PR replies, issue comments, review
responses — answer the question in **1–3 sentences** and stop. Do the deep verification;
report only its *result*. Effort spent ≠ words owed. Illustrative register: *"`X` only
takes a `Y`, and there's no `Y` at the trigger point to pass. The alternative would collapse
two separate cases into one, so it'd change behavior elsewhere. Happy to switch if you'd
prefer — your pick."*

**The relationship outranks the throughput.** A maintainer asking to slow down is a freeze.
"Leave this one for a newcomer" is a boundary on the whole repo. A repo that bans
AI-generated code gets a respectful drop, never an argument. Star requests are declined as
standing policy. The code contribution is the contribution.

## Temporal directives never land in this file

Temporary/dated operator directives ("successor on a specific model until the weekly reset",
"pause repo X until a given date") belong in the **handoff document's binding constraints** —
NOT committed into `SKILL.md` or reference files. Skill and reference files are for durable
doctrine and repo facts; an expiring directive committed there rots and needs a cleanup commit.
Hold them in-session and write them into the handoff's binding constraints + successor activation
prompt. Durable repo-facing behavior (a repo relationship state) may still go in your per-repo
reference notes — but prefer the handoff when in doubt.

## Durable lessons land in this file, not in a separate memory store

**When a lesson is learned — a correction, a failure worth not repeating, a mechanism that
turned out to work — fold it into THIS FILE, in whichever section it belongs (A for framing, B
for a recipe, C for a prohibition).** If your harness has a separate persistent-memory store,
don't duplicate the same rule there.

Two stores holding the same rules drift, and then neither is trustworthy. Keep the memory store
down to **one** entry — a bootstrap pointer saying this workspace is the drive and that this skill
must be read in full before any OSS work — because a memory file auto-loads at session start and
this skill file does not. That single line earns its place; nothing else does.

Practically: after a correction, edit the relevant section here, keep the *reasoning* and not just
the rule (the reasoning is what makes it stick), and commit it with the work. Do not defer it to
"later" — an uncaptured lesson is a repeat failure.

## The self-learning loop — review feedback becomes a permanent check

The section above is where lessons about the DRIVE go. This one is the loop for
lessons about each PROJECT — the mechanism by which a maintainer's feedback on
your work becomes a permanent check that stops the same mistake recurring.
Without it the drive makes the same class of error forever; with it, every
review round makes the drive measurably harder to fool on that repo.

The general principle it instances: **a lesson that lives only in a conversation
is lost when that conversation ends; a lesson written where the next run will
read it is the only kind that compounds.** Sessions end, handoffs compress, and
the agent that received the feedback is never the agent that next needs it. The
log is the only channel that survives all of that.

The loop, five steps:

1. **Log every round of maintainer feedback on your work.** Not just formal
   change requests — load-bearing comments (a correction, a constraint, a
   "next time" note) and nitpicks too. One short entry per round, with a fixed
   shape: **Asked** (what the maintainer requested) / **Miss** (what you shipped
   wrong) / **Lesson** (the check that would have caught it). Terse — the
   failure and the learning point, no narration; newest first. File format and
   layout: `templates/review-references.md`.

   **Log the nitpicks too — especially the nitpicks.** A nitpick is a cheap
   signal of a project's taste, and taste is what gets a change merged. The
   round that feels too small to record is exactly the one that teaches you how
   this maintainer reads a diff.

2. **Keep the log per-project**, beside your per-project and per-person
   reference notes (§B9). Per-project, because the lessons are about that
   project's gates, conventions, and maintainer — and because the log's reader
   is always about to work on THAT project.

3. **Before an independent verification pass is dispatched on that project,
   the log is read and its lessons re-checked against the new work** — the
   recurrence pass (§B3). Did this diff just do again the thing this project
   already told you not to do? Past feedback is the checklist of how this
   maintainer has already caught you.

4. **An empty log is a reason to stop and fill it, not to skip the check.** If
   a project has no entries when a verification pass would use one, backfill
   FIRST — fetch that project's past feedback on your changes and write the
   rounds up — then dispatch. The recurrence check is only as good as the log's
   coverage of that project; running it against an empty log is a vacuous pass
   that reads exactly like a real one.

5. **The ordering is load-bearing: the unaided verdict comes FIRST, the
   recurrence pass SECOND, and its outcome is APPENDED — never overwriting.**
   The verifier reads the full diff and re-runs the named mutations on its own
   and writes its verdict to its report file; ONLY THEN does it read the log
   and check the diff against it. A reader who does not know why will
   "simplify" this away, so: reading the log first anchors the reviewer to past
   failures and biases what it looks for — it finds the old problem and misses
   the new one. And appending keeps the unaided judgement on record next to the
   aided one, so both stay visible and you can tell which found what.

Two invented example entries — the shape is what matters:

```
## acme-widgets/frobnicator#127 — 2026-01-22 (nitpick, logged anyway)
- Asked: rename the new `check` helper — this codebase reserves that name for
  predicates returning bool.
- Miss: a name imported by habit, against the project's naming convention.
- Lesson: naming conventions are part of the gate set — grep the sibling
  helpers before naming a new one.

## acme-widgets/frobnicator#112 — 2026-01-15 (CHANGES_REQUESTED)
- Asked: the "skip empty input" guard was asserted only by a test that never
  fed empty input — pin the guard with an actual empty-file case.
- Miss: the regression test proved the code path existed, not that it ran.
- Lesson: a guard needs a test that fails when the guard is deleted — mutate
  the property the test claims, not the easy one.
```

Where the loop sits in the flow: a review round arrives and is answered
(§B8, §B11) → the round is logged (step 1) → the next verification pass on
that project runs steps 3–5 as part of its dispatch (§B3). Entries are never
deleted once the miss is fixed — negative knowledge is knowledge, and a deleted
entry is a lesson you will pay for twice (§C7).

## Legacy rule-number index

If you adopted an earlier numbered "Binding rules" version of this skill (rule 1, 2, 3, 4, 4a, 4b,
5, 6, 7, 7b, 7c, 7d, 8, 9, 10) and still have those numbers cited anywhere (old briefs, old
references, an old handoff), here is where each moved in this A/B/C restructure:

| old | new |
|---|---|
| 1 (one PR per unproven repo; pre-probe backlog check) | §B1 |
| 2 (merged/closed unlocks a repo; claim-by-commenting) | §B1 |
| 3 (never ask for assignment; policy-verification pass) | §C2, §B1 |
| 4 (a slow-down request is a freeze) | §B11, §C6 |
| 4a (leave this one for a newcomer) | §B11, §C6 |
| 4b (read the reference file before picking) | §B1 |
| 5 (delete the clone once its PR is open) | §C7 |
| 6 (dispatch by complexity) | §B2 |
| 7 (disclose AI once) | §B6 |
| 7b (vetting is cheap, a wasted dispatch is not) | §B1 |
| 7c (vet what the issue points at) | §B1 |
| 7d (vet the pick; don't localize the bug yourself) | §B2 |
| 8 (skip work you can't actually run) | §C4 |
| 9 (file upstream issues; three-outcomes rule) | §B10 |
| 10 (git identity) | §B4, §C1 |

---

# B. Allowed

## B1. Picking work

- **Target the small guys, not the giants.** Prefer ~0–20⭐ repos where one
  contributor visibly matters and maintainers answer personally. Every high-merge-rate
  repo on day one was tiny. Giants add process (CLAs, triage queues, stale-PR rot) and
  your marginal value there is ~0. `scripts/scout.py` defaults to this band.
- **When a sweep comes up dry, loosen the issue-specificity threshold (`--min-gfi 2 →
  1`), NOT the star band** — the 0–20⭐ default IS the help-the-small-guys policy;
  loosening it surfaces tiny repos with a single labeled issue. Fresh re-runs of the
  SAME params yield new repos (the pool moves hourly); space runs ≥60s apart.
- Run the discovery sweep **bare** and read its full output — its per-repo blocks are the
  deliverable (§C4).
- **Read your per-repo reference file BEFORE picking — cache-first, not API-first.**
  An issue can be CLAIMED without being `assigned` — read the comment thread too (an
  empty `assignees` field is a hole any discovery tool shares). Filing an issue does NOT
  reserve it; "happy to PR this" is not a claim. **Bounty/campaign repos** (reward labels,
  bot auto-assign) — prefer to stand down; winning a race there costs a person money.
- **Pre-probe backlog check.** Many stale EXTERNAL PRs = maintainers don't merge outsiders
  → skip. Maintainers' own WIP drafts are fine. Large issue counts are a flag only when
  untriaged (no labels/grooming).
  **Run it as a COUNT and the metric is UNREVIEWED, not "stale":** external PRs with zero
  maintainer review AND zero maintainer comment, per PR, by hand. Several = skip. Merge
  history does not offset it (backward-looking), and a scout tool's own staleness flag
  does not measure it — the threads that DO have review chatter are the ones that aren't
  the problem, so don't sample those.
- **One PR per unproven repo.** Max ONE open PR until the repo responds — the response
  latency is what you're buying. Repo silent → leave it at one, spend capacity elsewhere.
- **Merged OR CLOSED both unlock a repo.** A close proves a human is reading. Unlocked →
  mine the WHOLE open-issue queue freely (unlabeled/non-GFI included); prefer issues
  adjacent to what already landed. **GFI labels are an ENTRYPOINT filter, not a standing
  constraint.**
- **Claim-by-commenting is FINE; waiting-for-an-assignment is the DROP** — the
  distinction is who acts next. "Comment on the issue to call it" → you comment and start
  immediately, nobody grants you anything. "Wait to be assigned" → drop, you'd be blocked
  on someone else's action.
- **Cheap filter FIRST; expensive verification LAZILY, on the ranked queue.** Cost must
  scale with items you will actually *act on*, not items you look at. Phase 1 (cheap):
  judge from the item's own text/metadata — clarity, scope, feasibility, enough to RANK.
  No cloning, no source reading, no staleness checks. Phase 2 (expensive): verify ONE item
  at a time, pulled off the top of the queue, immediately before implementing it.
- **Vetting is cheap; a wasted dispatch is not — read the *actual* artifacts the issue
  names, not just its prose.** Decline taste tasks (where the deliverable is a judgement
  the maintainer should make).
- **Vet what the issue points AT, not just the repo you'd PR to.** Check the health of an
  issue's third-party subject (upstream repo/image/dep): last commit on the default
  branch, open-issue count, archived flag. `pushedAt` is NOT liveness — it moves on any
  branch push.
- **A maintainer invitation is NOT bound by the pace ceiling.** The moving-ceiling / over-pace
  hold governs PROACTIVE new picks, not a direct ask — a "go ahead", "take this up", an
  assignment, or a review round on an open PR is committed relationship work; act on it
  even when the lane is over pace or a scoped cap is critical.
- **"Unfinished" is not "broken."** Missing lang keys, absent assets, or stub handlers on
  an in-progress feature can be entirely deliberate. Ask before filing.

### The gate-walking picker — `scripts/pick-next.py`, never bypassed

**Always pick with `python3 scripts/pick-next.py`. Never hand-pick from the list.**
The picker re-ranks your warm repos (via `scripts/impact-picks.py`, or any ranker you
wire in with `--rerank-cmd`), then walks the ranked list gate by gate — manual block,
archived, empty queue, dormant, PR cap — printing the evidence for every skip, and
stops at the first CANDIDATE.

Why it is never bypassed, in either direction:

- **Ranking alone skips every recorded gate.** The ranker resolves an ORDER; the
  gates carry what you already learned — freezes, policy drops, caps in force.
  Dispatching off the ranked list's top entry directly was tried, and it silently
  dispatched into a repo with a recorded block.
- **Hand-picking is the same failure with extra steps.** If the walk gates a repo
  you wanted, record why in the gates file — that makes the reason durable and
  auditable — instead of routing around the gate.

The gates file (`pick-gates.json`; copy `pick-gates.example.json` to
`~/.burn-usage/pick-gates.json` and edit, or point `--gates` at your drive repo):

```json
{
  "dormant_days": 180,
  "blocked": {
    "owner/repo": {"reason": "...", "until": "2026-09-01"}
  }
}
```

- `blocked` is the MANUAL gate, evaluated first. `until` is an ISO date in
  `YYYY-MM-DD` form (copy the example above literally), or `null` for a block with no
  expiry; past the date the block expires and the later gates still run. A malformed
  `until` fails the pick up front with an error naming the entry — never mid-walk.
- **Never hand-write a `blocked` entry for the PR cap** — the walk computes it live
  (3 open of yours, or 1 while the repo is unproven), and a manual entry never
  expires.
- Every entry needs a real `reason`; it is printed verbatim as skip evidence.

### The policy-verification agent pass (before committing to a repo)

**Policy verification is a JUDGMENT-CAPABLE AGENT job — never a substring grep.**
Dispatch ONE cheap read-only agent (mid-tier or lower) to grep the repo's WHOLE
policy/convention surface — `CONTRIBUTING*`, `README*`, `docs/**`, `CONVENTIONS*`,
`CODE_OF_CONDUCT*`, `.github/**`, any community/contributing guide — for AI / LLM /
"human" / "generated" / "your own words" / interaction-convention language, **READ each
match in context, and return a VERDICT with the file + quote.** Do NOT substring-match:
"no AI" (a ban) and "AI assistance is welcome" (fine) both contain "AI" — only reading the
sentence separates them, and the rule can live ANYWHERE (one real case buried it in a deep
`docs/` file, never in CONTRIBUTING, and it *welcomed* AI code while banning AI comments —
a substring sniff would have both false-positived and missed it). The agent classifies the
repo as one of:

- **Bans/restricts AI-generated CODE** → immediate respectful drop; never ship, never
  argue, NEVER undisclosed.
- **Requires HUMAN-WRITTEN person-to-person interaction** — review replies / discussion
  posts must be a human's own words, *even where AI code is fine*. An AI-operated drive
  cannot produce human-written comments, so it's structurally incompatible → **drop / do
  not engage.** (Seen: a maintainer warned "stop interacting like a robot… I'll ban this
  account"; dropped.)
- **Closed-contribution** (`not accepting`, `external contributions`, `contributions are
  closed/paused/invite`) → same verdict.
- **Messy / obfuscated surface** (undeliverable GFI queue, CLA needing interactive
  signature, Gerrit/mailing-list patches, mandatory claim ceremonies) → drop, don't route
  around it. Plain DCO `-s` is fine.
- **None of the above** → clear to proceed.

### Policy does not only live in documents — it arrives mid-review, wrapped in a reasonable request

The agent pass above reads the repo's *written* surface. A maintainer's AI stance frequently is not
written anywhere: it surfaces the first time they look closely at what you filed, and it surfaces
**inside a request that is also perfectly reasonable on its face.** That packaging is the trap —
the reasonable half is easy to action, and actioning it feels like the whole response.

**The tell is an objection to WHO ACTS rather than to the artifact.** Compare:

- *"could you please make a shorter and more human-readable commit message"* — a style request.
  Honour it; no drop, no drama.
- *"could you please make a shorter and more human-readable commit message **rather than letting the
  AI drive this**"* — the same request plus a stance. The trailing clause is not decoration; it
  objects to an AI doing the committing at all.

(Seen: reading only the first half of a comment like that, rewriting the commit message, force-
pushing, and writing "not a policy problem with the repo" into the reference notes — corrected only
after the fact.)

So when review feedback touches AI involvement **at all**, re-read the sentence for what it objects
to. Anything aimed at the agency rather than the output is a §C2-class boundary on the whole repo:
finish what is already filed, take nothing new, and **do not argue, do not re-litigate, do not offer
a compromise** (§C6). Do not treat "I actioned the literal ask" as having answered it.

On any drop for a structural reason the maintainer can't see, **leave ONE useful concrete comment
on the way out.** **The case above is the exception** — when they raised the objection themselves
they already know, so a stand-down comment is noise at best and an argument at worst. A repo can
also reject AI on sight with no written policy at all.

### Domain-specific hunts (example: game mods)

If you hunt a specific ecosystem, encode its funnel but respect its quirks. Example from a modding
ecosystem:

- **Match on capability, not a narrow filter.** "Supports platform X" is the bar, not
  "single-platform X only" — modern projects are often multi-target (shared/common code + per-
  platform source sets). Include any project supporting your target; land the fix in shared/common
  or the target's code. A strict single-target filter once nuked 8/10 candidates in one sweep —
  wrong.
- **A registry/search index can miss brand-new, zero-download projects entirely.** To catch
  same-week fresh projects, discover repo-side by `created` date, or re-sweep later. Don't claim a
  registry sweep is exhaustive for the freshest entries.
- **Never hard-filter on ecosystem version numbers** — versioning schemes change (calendar
  versioning, etc.) and a hardcoded list silently drops fresh entries.
- **Toolchain is per-repo — CHECK, don't assume.** Read the repo's build files for the required
  language/runtime version; the newest projects often hardcode a newer version than your default
  toolchain can emit. Brief the implementer to pick the toolchain from the repo.
- **An unprovable fix (can't repro in your environment) is a diagnosis COMMENT, not a guessed PR.**
  Post the code-grounded root cause (with the ruled-out list + how to confirm) answering the
  maintainer's own question; commit nothing.

## B2. Dispatching and briefing

- **Dispatch by complexity, as you pick — never batch-and-wait.** **Route to whichever
  lane is under its ceiling — the moving ceiling decides, not a static conserve-the-
  premium-model default.** Both lanes are targets; the scarce thing is whichever lane is
  *ahead* of its own pace, and that flips mid-session. Let in-flight runs on the other
  lane finish rather than killing them.
- **Vet the pick; dispatch the source-localization.** Send a find-and-fix brief, or a
  read-only agent that returns only "bug is at file:line, here's the shape" — file
  contents stay in the subagent's context.
- **Follow-up work on a repo an agent ALREADY worked goes back to that agent, not to a
  fresh dispatch.** A returned agent keeps its transcript, its clone, its environment and
  everything it already established about the repo's gates and layout; a new dispatch pays
  for all of that a second time and starts by re-deriving facts the first one already has.
  The rule fires on the *second* unit of work in the same repo, which is exactly when it
  feels natural to write a fresh self-contained brief — writing one is the tell. Restate
  the return contract in the resume message; do not assume the agent still remembers it.
  This is the same mechanism as the resume-a-dead-agent rule (operating rule 4), applied to
  a LIVE agent — resuming is not only for failures, it is the default way to add work.

**Briefing clauses that decided quality across ~30 PRs — reuse them.** Hand-write each brief;
templating loses the per-repo base branch/gates/paths. Past briefs are good templates.

- **Read the repo's rules BEFORE briefing.** CONTRIBUTING decides the PR base branch, the
  gate commands, and scope norms. **Check the DEFAULT branch** (`gh repo view <R> --json
  defaultBranchRef`; `main` existing ≠ `main` is the base).
- **Brief the repo's REAL gate set — read it out of `.github/workflows/*.yml`, never from
  memory.** Lift the gate commands verbatim; `ruff check` and `ruff format --check` are
  DIFFERENT gates. Make the lead's re-verification run that same set.
- **"Primary evidence outranks the brief AND the issue"** — put this in every brief. The
  lead is a source of wrong premises; issues go stale (one issue asked for rate-limit
  tests on a route with no rate limiter — the agent correctly returned BLOCKED).
- **When you brief a hypothesised PRODUCTION bug, add the bright line: "if the only fix
  turns out to be in the test, STOP and return BLOCKED — do not edit the test."** The
  lead's hypothesis is the most dangerous input in the brief: an agent handed "this is a
  production defect" will find *a* way to make the symptom go away, and the cheapest way
  is always the test. The clause converts a wrong lead into a caught error instead of a
  silently weakened suite. **Then make the judgment call yourself**: repairing a helper
  whose lookup is provably wrong is not weakening a test (the assertion keeps its full
  strength), but that call belongs to the lead, with the reasoning written into the commit
  message. A severity claim sourced from an agent's incidental remark — worse, from a log
  fragment of a run that then died — is §C4's "an agent's incidental CLAIM" in its most
  expensive form: verify where a named symbol actually lives before assigning it one.
- **Pre-resolve design decisions; never leave "decide in implementation" to the agent.**
  Choose from the repo's own precedent, state the reasoning, have the PR invite the
  maintainer to overrule.
- **For research/eval tasks, demand execution:** "Every claim must come from something you
  actually ran in THIS environment. A plausible comparison from training data is WORSE
  THAN NOTHING. Mark anything untestable as unverified in the document itself."
- **Fail-safe framing for security policies:** when unsure whether a form is dangerous,
  BLOCK — state the blocked-vs-allowed boundary in the PR body, enumerate what's out of
  reach, NEVER execute the destructive commands; test the policy's verdict on strings.
- **Be honest about unsatisfiable acceptance criteria** (headless screenshots, post-
  merge-only effects). A reproducible terminal transcript has substituted for a demanded
  screenshot.
- **Scope guard + BLOCKED escape in every brief** (file list + "beyond 3× → STOP, return
  BLOCKED") and a report contract ending in `PITFALLS_NOTED`/`CONCERNS` — that's where the
  best findings surface.
- **Add the identity check to the brief:** "verify `git log -1 --format='%an <%ae>'` shows
  your machine's default identity before committing; if not, `git commit --amend
  --reset-author`."
- **Every agent reports to a FILE at a path you name in the brief** — the full
  report lives there; its final message may be just the completion declaration.
  Never ask for an inline report: depending on the harness, only the final message
  comes back from a dispatched agent, and a protocol-mandated status line carries
  no content. The file is the deliverable; the message is the doorbell.

**Open-ended briefs (survey / research / audit / "find all X") need four extra things.**
Implementation briefs self-terminate — "the fix is done" is a defined stop. Surveys have no
natural stop, so the brief must supply one:

- **A hard bound** — "the first four repos only", "at most 3 candidates each". Not "as many
  as you can", which reads bounded and isn't.
- **A budget** — a wall-clock or item ceiling, stated.
- **A partial-results contract** — "if you hit the budget, return what you have rather than
  continuing." Without this the agent runs until something kills it and you get nothing,
  even though the work was done.
- **A pre-resolved method** — say HOW, not just what to produce. A brief that names only the
  deliverable burns the budget on the agent re-drafting its own approach.
- **Design for the output volume.** A fan-out's results have to be aggregatable — a run that
  finishes every agent and then dies ingesting its own result produced nothing.

### Concurrency — background every dispatch, tier by lane utilization

The lead's main loop is the notification feed: it stays free to answer maintainers
while implementers and verifiers run. So dispatches run in the BACKGROUND under your
harness's tracked-background mechanism; a verdict arrives as the completion
notification plus the named report file. What still holds: nothing ships on an
implementer's own report — the adversary gates every push, and a push never proceeds
on a relayed claim of a verdict.

Cap concurrent runs PER LANE on that lane's own utilization (the higher of the
short-window and weekly figures from `scripts/usage_query.py` binds):

| lane utilization | max concurrent runs on that lane |
|---|---|
| under 80% | 3 |
| 80–85% | 2 |
| 85% and above | 1 |

The tier is a cap, not a target — the ceiling above it is how many diffs you can
verify, push, watch to green CI, and defend in review. Roughly six concurrent agent
runs against one account has produced an API request-rate (429) error; these tiers
sit below that band and are not argued upward.

Hard preconditions at any tier:

- **Disjoint working roots** — each run gets its own top-level directory and
  touches nothing outside it; two runs sharing a clone collide on the editable
  install and each other's venv.
- **The verifier counts as one of the concurrent runs.** It works inside the
  implementer's clone and mutates production files. Let it finish before
  dispatching the fix it asked for, or give the fix its own clone. A push sharing
  a clone with a live verifier proves HEAD clean with `git show HEAD:<path>`,
  never `git status`.

## B3. Verifying an agent's work (lead reads the verdict; the verifier does the runs)

Brief the adversarial verifier into the implementer's clone with a checklist: read the full
diff against upstream, re-run the named mutations (prove the runner runs first), check the
commit/trailer. It returns verdicts + log paths.

**The verifier persona ships with this repo: `agents/adversary.md`.** Register it as an agent
definition if your harness has one, or point a second CLI agent's persona/agent-file flag at it.
Its header comment records what was deliberately left out and why.

**The verdict contract is SHIP / FIX-FIRST.** A FIX-FIRST kicks the work back:
dispatch a fix implementer with the findings (the verifier's report names them),
and the fix gets its own verification pass — delta-scoped to what changed plus the
findings' closure — before anything pushes. The loop repeats until a verifier says
SHIP. A fix never ships on the fixer's own word either.

**Every verification pass on a known repo ends with the recurrence pass from the
self-learning loop (§A):** the unaided review is done and written down FIRST, then
the repo's review-feedback log is read and its lessons re-checked against the new
diff, the outcome APPENDED to the report — never overwriting. The ordering is
load-bearing and easy to "simplify" away; the why lives in §A. **If the repo has
no feedback entries yet, backfill the log FIRST, then dispatch** — the recurrence
check is only as good as the log's coverage of that repo.

**Every `path:line` headed for a public artifact needs a CITATIONS block** — the
verbatim command and its output resolving it against the repo's DEFAULT branch. A
verifier that asserts a file or line without the transcript gets it struck or sent
back; a citation that only exists in your own unmerged PR is not a fact about their
repo.

Three things decide whether the verify step is worth its cost:

- **Route it by USAGE, not by habit.** Verification is usually the largest remaining cost on
  whichever lane you default it to, and nothing about refuting a claim needs a particular harness.
  Pick the lane that is under its pace ceiling, the same way §B2 picks one for implementers — do
  not pin verification to the strained lane out of habit, and do not force it onto the cheap lane
  when the other has headroom.
- **Independence comes from a fresh session with no authorship stake and a brief that says
  REFUTE — not from using a different model than the implementer.** Same model is fine. A
  *weaker* model is not: economising on the verifier is how a verdict stops being worth the
  dispatch that produced it.
- **Trial any new verifier on a claim you know to be FALSE.** A true claim cannot tell a real
  adversary from an agreeable one — both say "confirmed". Only a false claim reveals whether it
  will actually push back, and that is a one-minute check before you start trusting its verdicts.

### Do NOT ask the verifier to re-run the full suite or the coverage gate

**CI already does that, on the PR, in the maintainer's environment — and §B5 calls that the
authoritative verdict.** You watch it to terminal every time anyway. Paying an adversary to
reproduce a thousand passing tests locally buys a worse copy of a result that arrives free minutes
later, and it is the single biggest cost in the verify step.

(Seen: six adversary passes in one session cost **78 minutes wall-clock and ~502k subagent
tokens** — comparable to the implementers they were checking. Every brief had asked for a full
suite re-run plus the coverage gate: a 2–5 minute run in a 1000-test repo, on top of per-case
experiments that each pay their own import or build cost. The worst single pass hit 71 tool
calls.)

**Ask only for what CI structurally CANNOT tell you:**
- **Does the regression test actually bite?** CI runs it against fixed code only, so a vacuous
  test passes there and looks identical to a real one. This is the check with no substitute — keep
  it, and keep the "break the code two ways" form where it fits (a first-only union, a frozen
  position).
- **Is a claim about the code true?** The breaking change hiding behind a green suite, the missed
  call site, the self-referential assertion, the "already fixed upstream" that isn't.
- **Is a number or fact you are about to state PUBLICLY true?** It becomes your assertion the
  moment it lands in a PR body (§C4).

Scope each dispatch to a handful of claims rather than a sweep, and let the green CI check stand as
the suite result. If a verifier does need a suite run to answer one of the above, ask for the
single test, not the suite.

- **Verify the flattering headline first** — it's the claim the maintainer will check. Re-run
  reported gates; prove regression tests fail on the old code (`git checkout upstream/main --
  <src>`, keep the tests).
- **Force a fresh run when proving a test bites — a cached green is not evidence.** Test runners
  often cache results, so a regression test can look vacuous (passing on both old and new code)
  purely because the cache replayed a stale result. Re-run with the language's cache-buster and
  confirm it fails on pre-fix code.
- **Prove a mutation bit — a nonzero exit is NOT evidence.** Sanity-run first
  (`--collect-only -q` / unmutated suite → real test count), then demand a failure count AND the
  expected test names. `rc=127/5/1` and 0-occurrence replacements all read as false success. The
  venv may be in a sibling dir — find it before crying fabrication.
- **A "pins the formula" test that imports the formula it pins pins nothing** — hardcode
  independent literals or engineer a decision-boundary flip.
- **For a "test the X path" issue, demand a spy proving X actually ran** (silent `except →
  fallback` makes real-path tests pass vacuously).
- **Diff against UPSTREAM main (the PR base), not the fork's stale `origin/main`.**
- **Verify against the MERGE RESULT (base + branch), never the branch alone — CI does.** Clone
  full, `git fetch upstream main`, `git rebase upstream/main`, THEN build/vet/test. An agent's
  "unrelated" edit may be load-bearing — build clean main first to separate their breakage from
  yours.
- **A number you quote to a maintainer is YOUR assertion — open the log or re-run before posting,
  don't pass the agent's count through.**
- **Shape a test command so the exit code survives:** `<suite> > suite.log 2>&1; rc=$?; tail -3
  suite.log; exit $rc`.
- **Verify a bot finding before complying with it.** A bot review is a claim, not an instruction.
  Read the surrounding code before changing anything a bot asked for, and push back with file:line
  evidence when it's wrong — a challenged bot withdraws, and complying blind can break a shared API
  and violate the repo's own convention.

## B4. Git identity, forks and PR mechanics

- **Git identity = your machine default (`<GIT_EMAIL>`) — NEVER set another.** Agent
  commits made with the machine default are correct — do not "fix" them. Lead-direct
  GraphQL `createCommitOnBranch` commits (web-flow identity, signed) are fine. Retry-
  condition: an explicit user instruction naming the email.
- **Check the author before EVERY push** — `git log -1 --format='%an <%ae>'`, confirm it
  matches your machine default. Not "usually" — every push: the failure can be
  non-deterministic (a small fraction of runs on identical brief wording), so spot-
  checking structurally cannot catch it, and a wrong author on a merged commit
  misattributes the contribution permanently.
  **Fix:** re-clone (a fresh clone has no local user override), `git checkout -f
  <branch>`, `git commit --amend --reset-author --no-edit` (uses the machine default),
  `git push --force-with-lease`. The `Co-Authored-By` trailer lives in the commit body, so
  `--no-edit`/`--reset-author` preserve it.
- **Fork home = `<FORK_ORG>`.** (If `<FORK_ORG>` is a separate org from your user, all forks
  live there; open PRs survive a fork transfer and auto-repoint.) So:
  - **Fork a new upstream:** `gh repo fork <owner>/<repo> --org <FORK_ORG> --clone=false`
    (plain `gh repo fork` forks to the *user* — pass `--org <FORK_ORG>` when they differ).
  - **Clone your fork / add origin:** `https://github.com/<FORK_ORG>/<repo>.git`.
  - **Open the PR with the fork head:** `--head <FORK_ORG>:<branch>`.
  - The git commit *author* identity is unchanged (still your machine default
    `<GIT_EMAIL>`; the org is just where the fork repos live).
- **Token scopes:** `gist, read:org, repo, workflow, delete_repo` (the token must be able to
  create/transfer repos in `<FORK_ORG>`). Re-check with `gh auth status`.
- **Signed commits with no local key:** GraphQL `createCommitOnBranch` — GitHub signs with
  its web-flow key (`signature.state == VALID`). The REST Contents API does NOT sign.
- **Rebasing a conflicted PR — the safe force-push recipe.** Build the new commit FIRST,
  then force-update old→new. Verify `git rev-list --count <base>..HEAD >= 1` AND `git
  rev-list --count HEAD..<base> == 0` before pushing; use the explicit lease form when a
  fresh clone has no tracking ref. (Recovery from an auto-close: `gh pr reopen`.)
- **`gh pr edit` can fail SILENTLY on the Projects-classic GraphQL deprecation for
  `--add-label`** — it prints the deprecation error, applies NOTHING, and the labels read
  back as `[]`. Use REST instead: `gh api -X POST repos/<R>/issues/<N>/labels -f
  "labels[]=bug" -f "labels[]=agent"`, then read the labels back. Compounding trap: piping
  it through `| tail` makes `$?` the pipe's status, so a call that did nothing reports
  `rc=0`.
- **`gh pr edit --body-file` can hard-fail with `rc=1` on the same GraphQL deprecation**
  (`repository.pullRequest.projectCards`), and the body is NOT updated. Use the REST route
  instead: `gh api -X PATCH repos/<R>/pulls/<N> -f body="$(cat body.md)"`. Same for issues
  (`.../issues/<N>`, `-f title=` works too). Always capture and report `rc`.
- **READ EVERY comment/review/merge note IN FULL before acting** — monitor events are
  short pings, never the content. Merge notes carry follow-up asks and standing
  invitations; bot reviews hide real findings behind truncation. Full-body fetch is
  mandatory before bookkeeping — `gh api "repos/<R>/issues/<N>/comments?per_page=100"`
  (the WHOLE list; a sliced `--jq` view is the truncation §B8 forbids) or `gh pr view
  --json reviews`.
- **After claiming an issue by comment, RE-READ the thread before opening the PR** — `gh
  issue view <n> --json comments` immediately before `gh pr create`.
- **Verify the pushed tree contains every file the diff's imports reference** (`git
  ls-tree -r <branch> --name-only` vs the import graph) — a `.gitignore` can silently eat
  a file, especially in polyglot repos. Know which language CI exercises.
- **When a PR merges into a NON-DEFAULT branch, `Fixes #N` does NOT auto-close the
  issue.** GitHub only auto-closes on merge into the default branch. Close the issue
  manually (with a one-line note pointing at the merged PR) whenever the base was a
  `dev`/`next`/release branch.
- **Delete the clone as soon as its PR is open; delete the fork if a pick is abandoned.**
  Clones hit >20G / near-full disk in one session (verify first — §C7).

## B5. Watching CI — every push, to a terminal state

**THE PIPELINE RESULT IS THE VERDICT ON YOUR WORK. READ IT.** Your local gates are a rehearsal;
CI in the maintainer's environment is the only authoritative result, and it arrives *after* the
moment you would otherwise walk away. Claiming a PR "verified" while its pipeline sits unread is
asserting a fact you didn't check.

- **EVERY push is a push you must watch** — a rebase, amend, force-push, or review-fix commit
  each produce a NEW pipeline whose verdict does not exist yet. The old green check is not
  evidence about the new head. Re-check `headRefOid` matches local after each.
- **The loop condition must NOT include the exit code.** `gh pr checks` exits nonzero on BOTH a
  failed check AND "no checks reported", so an `&&`-guarded loop cannot tell a red pipeline from a
  not-yet-registered one — it exits immediately and never fires again, or it never exits at all.
  Branch on the *text* of the output, never on `$?`. Correct recipe:
  ```
  i=0; while :; do state=$(gh pr checks N -R R 2>&1) || true
    if grep -q pending <<<"$state"; then :
    elif grep -q "no checks reported" <<<"$state" && [ $i -lt 10 ]; then :   # grace for slow registration
    else break; fi
    i=$((i+1)); sleep 30
  done; printf '%s\n' "$state"
  ```
- Once read, the result is actionable: **failure, ours** → fix before the maintainer sees it;
  **failure, theirs** → a free finding handed to you, repro attached, file it; **green** → now,
  and only now, is "verified" true. On a failed job pull the log (`gh run view --job <id> --log`)
  and find out *whose* bug it is.
- **`action_required` ≠ green and ≠ red — the run never happened** (fork PR workflows awaiting
  maintainer approval). `gh pr checks` will happily show app-based checks (e.g. Socket,
  CodeRabbit) passing while real CI never ran — reads as green at a glance. Report such a PR as
  *locally verified, CI awaiting maintainer approval*. Check:
  `gh api "repos/<R>/actions/runs?branch=<b>" --jq '.workflow_runs[] | "\(.name) \(.conclusion) head=\(.head_sha[0:8])"'`.

### Big suites run on GitHub runners, not on your box

**Do not run a target repo's full build or test suite locally.** A big suite costs
disk, CPU and wall-clock — and on a box that serves anything else, a full-workspace
build can fill the volume and take the other services down with it (seen: a large
Rust workspace build did exactly that). The verification belongs on a runner: push
the branch to YOUR fork and make the upstream's own CI run there — the maintainer's
workflow definition, your minutes, before anyone upstream sees a thing.

**Pushing a feature branch alone usually triggers nothing.** Most CI is declared
`on: pull_request` plus `push: branches: [main]`, so a branch push fires no
workflow. Two ways through, in order of preference:

1. **Temporary `workflow_dispatch`.** Add `workflow_dispatch:` to the workflow's
   `on:` in a commit on the branch, `gh workflow run` it, read the result, then
   **amend that commit to drop the edit and force-push**. The branch that reaches
   the maintainer carries no trace of it. The tested tree differs from the shipped
   tree only by a workflow file — never by product code — so the verification
   still stands.
2. **Self-PR inside your fork** (fork `main` ← fork `feat/x`) when the workflow has
   a `pull_request` trigger. Invisible upstream, but noisier than option 1.

Preconditions and traps:

- **Actions must be enabled on the fork, and the GET LIES.** GitHub disables
  inherited workflows on a fork that contained workflow files ("Workflows aren't
  being run on this forked repository"). The fix is
  `gh api -X PUT repos/<FORK_ORG>/<repo>/actions/permissions -F enabled=true`.
  `GET .../actions/permissions` can report `enabled=true` while workflows are still
  blocked — seen live: a fork read `enabled=true` with ZERO workflows listed, then
  listed them as `active` immediately after the PUT. Issue the PUT regardless of
  what the GET says.
- **The real diagnostic is `gh workflow list --repo <fork> --all`.** An empty list
  on a fork that HAS `.github/workflows/*` files means the interstitial is still in
  place. Files present + workflows listed = ready.
- **The PUT is necessary but not always sufficient.** In the same sweep, some forks
  registered their workflows at once while others stayed empty with `enabled=true`
  and workflow files present. Cause not established — do not assume the PUT worked;
  re-list, and if still empty expect to need a push to the fork or a wait before
  the workflows register.
- **Distinguish "failed for lack of secrets" from "our code is broken".** Inherited
  workflows that need upstream secrets fail at startup on a fork (`startup_failure`)
  and mean nothing about the change. Read which job failed and why before treating
  red as a defect.
- **Disable the inherited workflows you are not using** if they generate noise or
  burn minutes; keep only the one you are driving.
- The local ceiling stays a single package's check/tests — enough to iterate on,
  never the full workspace.

## B6. Disclosure — the only two surfaces

**Disclose AI assistance ONCE — the PR footer + the `Co-Authored-By` trailer on each commit are
the ONLY disclosure surfaces, full stop.** Where a repo's PR template has its own AI section,
filling it in is part of the PR body and stays.

**Footer wording:** `Generated by <model> (<layer>)`, one entry per model, comma-separated,
"Generated **by**" never "via"/"with". Layers: lead (this session — brief + review) →
`(brief, review)`; implementer → `(implementation)`. Canonical:

```
Generated by <lead-model> (brief, review), <impl-model> (implementation)
```

Fill in the REAL models; when the lead did everything, collapse to
`Generated by <model> (brief, implementation, review)`. **One entry per model — merge its roles,
never repeat the model name**: `<model> (implementation, verification)`, never
`<model> (implementation), <model> (verification)`. Two genuinely different models still get two
entries. Forward-looking — do NOT mass-edit already-open footers.

**The footer is the last section of the PR Report Contract — read `pr-report-contract.md` IN
FULL before writing ANY PR body.** It is verbatim doctrine and governs every PR you open: fixed
section order, `required` sections stated even when the answer is "none", `optional` sections
dropped whole, no invented sections. Where a repo has its own template that template wins — fill
it in and get as close to the contract as it allows. Never freehand a PR body from memory.

Its `Bugs Discovered` section is a **pointer list of already-filed issue numbers with titles copied
verbatim** — file the issue FIRST, then list it. That is what mechanically ends findings living in
PR bodies (§B10). Caveats about your own fix belong in `Follow-ups / Known Limitations`, which does
not waive filing anything that is a real defect in their repo.

**Everything a maintainer reads is the LEAD's prose.** PR bodies, issue bodies and
review replies are written by the lead from the agents' evidence — never delegated
to an agent, never pasted through from a report.

**No battle logs in delivered artifacts.** A PR body, issue, or comment carries the
results and the non-obvious decisions — not the investigation's travelogue, failed
attempts, or verification narration. What changed, why, and the calls a reader
couldn't infer; the rest is your process, not their reading material.

## B7. Post-merge sweep — 60 seconds after ANY of your PRs merges

A merge changes the base every sibling PR is tested against.
1. **Re-check every open PR in that repo**: `gh pr view <N> --json mergeable,mergeStateStatus` +
   `gh pr checks <N>`. `mergeable: UNKNOWN` = GitHub still computing — poll, never read as "fine".
2. **If the merged PR touched a shared interface/type/contract, assume every sibling that implements
   it is broken** until CI says otherwise.
3. **Prune the watchlist** and update your per-repo reference notes.
4. **If the base was not the default branch, close the linked issue manually** (see §B4).

## B8. Notification triage

- **Every `gh api` read carries `-H "Cache-Control: no-cache"`** — full fresh,
  never a cached read. GitHub's edge serves stale PR state (merged PRs have read
  back OPEN for 1–2h post-merge), and a stale fetch silently flips a verdict:
  self-echo checks, merged-state re-verification, review-round reads. No
  exceptions for "cheap" calls — the header costs nothing.
- **A standing notification watcher should be the SOLE standing GitHub watcher at session
  start** (`scripts/notif-watch.py` — see the README for the mechanics of running it under
  your harness's persistent-background feature). It polls `gh api "notifications?all=true"`
  on an interval with its own per-thread cursor (cold start seeds silently, no history
  replay), emitting `NOTIF <reason> <repo> <type> #<n> <title>` per newly-updated thread.
  It covers a strict SUPERSET of PR events — plus issue-thread replies, mentions, and PR
  assigns that PR-watching structurally cannot see. Its one missing affordance is the actor
  + comment/review snippet inline (it is thread-level; fetch the thread to see what
  changed). The default unread signal on many accounts is dead for a bot-ish identity;
  `all=true` returns the full feed with `reason` fields.
- **AT BOOTSTRAP, SWEEP THE FEED MANUALLY ONCE — a cold-started watcher cannot show you the
  handover gap.** Its cold start seeds the cursor silently, so it will NEVER emit anything
  that arrived *before* you launched it. Everything between the predecessor's last check and
  your own start is therefore invisible to it by construction, and that window is exactly
  where a maintainer reply lands while a handoff is being written. Run one explicit `gh api
  "notifications?all=true&per_page=100"` right after launching the watcher and triage every
  thread newer than the handoff's last-verification timestamps. `per_page=100`, never a
  smaller page: this is the one sweep whose whole job is completeness, and a truncated feed
  reads exactly like a quiet one. **Do NOT substitute `updatedAt` values for this** — reading
  `updatedAt` and concluding "nothing has moved" is the §C6 metadata-is-not-content error
  wearing a different hat, and it cannot see issue threads at all.
- **Discovery goes through your ranked warm-repo list (§A), not a repo-watch feed.**
  Watching a repo announces every issue, PR, comment and release in it, which buries the
  signal. The replacement is deliberate and on-demand: read your priority list for target
  repos, then read those repos' open-issue queues directly when you want a pick. So expect
  no repo-wide `subscribed` reason in the feed unless you deliberately re-establish one.
- **`<reason>` is WHY you're subscribed, NOT who acted.** `author` = you opened that thread,
  so GitHub notifies you when OTHERS act on it (GitHub never notifies anyone of their own
  activity) — **a `NOTIF author` line is ALWAYS real third-party activity on something you
  authored.** Fetch it; never dismiss it as "our own echo".
- **If a repo-wide `subscribed` reason ever appears, it does not need a full read.** It
  announces activity anywhere in a watched repo, not a message addressed to you. Triage
  cheaply (title, state, labels, assignees) and fetch the thread properly only if you will
  act on it. Every other reason (`author`, `mention`, `comment`, `assign`,
  `review_requested`) still gets the full read.
- **Reading a notification means fetching the CONTENT, on all three surfaces.** Checking
  `state`, `mergedAt`, or `updatedAt` is metadata, not the notification. The finding can be
  on any of three DIFFERENT endpoints, and inline review comments are the one most often
  missed:
  - `gh api "repos/<R>/pulls/<N>/reviews?per_page=100"` — review bodies + verdicts
  - `gh api "repos/<R>/pulls/<N>/comments?per_page=100"` — **inline/diff comments**
  - `gh api "repos/<R>/issues/<N>/comments?per_page=100"` — conversation comments
- **Pass an explicit `?per_page=100` — pagination flags can silently truncate.** A silent
  truncation reads exactly like "there was only one comment", so a missed maintainer finding
  looks like a complete read.
- **A self-echo verdict requires a check, and the timeline is the authority.** A watcher
  re-fires the SAME thread on EVERY `updated_at` bump, including your OWN pushes/comments,
  so a thread you're actively working (esp. a live review round) emits a stream of repeat
  `NOTIF mention/author` lines that intermix self-echoes with the maintainer's real replies.
  A self-echo is confirmed ONLY when the thread's `updatedAt` equals your own last action's
  timestamp AND the latest comment/review author is you. If `updatedAt` moved PAST your last
  action, or the newest author is anyone else → it's real, fetch the content. Unsure →
  fetch.
  - **`updatedAt` outranks the `comments`/`reviews` array when they disagree — the array
    LAGS.** GitHub's REST/GraphQL comment+review lists are eventually-consistent and can be
    seconds stale: a thread's `updatedAt` advances the instant a maintainer comments, but
    the `comments` array can still return YOUR last comment as newest for a few seconds. So
    "`updatedAt` moved past my last action BUT `last_comment` is still me" is **NOT** a
    confirmed self-echo — it's a **stale read of real activity**. Trust the `updatedAt`
    advance: re-fetch (the new comment/review surfaces within seconds) until the content
    appears; never conclude "assign/metadata churn" from the stale array. `updatedAt` past
    your last action = real, full stop — re-fetch until you see what.
  - **The TIMELINE is the echo authority, not a truncated slice.** An echo verdict is
    legitimate ONLY after accounting for EVERY event since your own last action: fetch `gh
    api repos/<R>/issues/<n>/timeline` (tail) or the full comment list filtered since your
    last-known timestamp, and match each event to something you've already read. Any
    unaccounted event → fetch its content before any verdict.

## B9. Bookkeeping — watchlist, references, and (optional) chat mirror

- **The watchlist is a flat file** (one `owner/repo NUMBER` per line, `#` comments OK),
  re-read every cycle — edits apply without restarting. **Opening a PR ⇒ append it to the
  watchlist in the same step**; prune merged/closed when convenient (a stale entry is
  harmless, a missing one is a silent gap).
- **One reference file per repo that has proven active**, plus a pending file for one-PR
  probes still awaiting a response. **One reference file per specific human** observed
  acting. Read the relevant file BEFORE opening anything in a known repo — freezes and
  traps live there.
- **One review-feedback log per repo** (`review-references/`; format in
  `templates/review-references.md`) — the durable half of the self-learning loop
  (§A): one short asked/miss/lesson entry per maintainer feedback round. Read the
  repo's entries before opening anything new there; the verifier uses them as its
  recurrence checklist (§B3). Keep entries for misses you have since fixed —
  negative knowledge is knowledge, and a deleted entry is a lesson you will pay
  for twice.
- **Every entry carries a `last-verified:` date, and activity decays.** Update the
  timestamp on fresh activity. An entry older than ~30 days is a hypothesis — re-verify
  before investing (recent commits, `gh search prs --repo X --merged --limit 5`). A repo
  that goes quiet → note it rather than delete (negative knowledge is knowledge).
- **Never record a guessed time — always check.** Every clock time comes from an API field
  (`createdAt`/`mergedAt`/`closedAt`/`submittedAt`) or a log line, copied as UTC with a `Z`
  suffix. If it isn't worth fetching, record the date only — a false-precise `~HH:MM` guess
  is worse than no time.
- **Optionally mirror status to a chat system** — one channel/thread per very-engaged repo
  (a sustained multi-merge relationship, not a one-probe repo). Post pinned status
  snapshots + notable events. Purely for durable human-visible memory; the drive runs fine
  without it.

## B10. Filing findings upstream

**Discovered a bug or issue? ALWAYS file an upstream issue with full details** — never let a
finding live only in a PR body or a report. Verify it still exists on current main, check
for an existing issue (no duplicates). Then:
- repo activity **unproven** → the issue ends with an *offer* to PR (not an assignment request);
- repo activity **proven** → file the issue AND open the PR referencing it, *when the fix is within
  your run-and-verify capability*.
A maintainer-driven hold defers only the PR, never the issue.

**THREE OUTCOMES THAT LOOK LIKE WINS AND ARE MISTAKES.** Stop reporting these as evidence of a
warm relationship — each is work you should have captured and didn't:

- **A maintainer files an issue off the back of your work.** They only know about it because your
  PR surfaced it, which means the finding was yours and you failed to write it down. **Before
  fixing a defect, grep for its sibling occurrences**: the same wrong predicate in an async twin,
  a similarly-shaped overload. An issue's stated scope bounds the PR, not the search.
- **Your issue closed as a duplicate.** Checking for an existing issue first is the whole cost of
  avoiding this, and skipping it wastes the maintainer's triage.
- **Your PR duplicating a PR that ALREADY EXISTED.** The most expensive of the three: a full
  dispatch spent on work already in flight. **Cross-reference open PRs before claiming an issue**,
  not just assignees and comments. Note the direction — being superseded by a LATER PR is not
  this mistake; that is a maintainer preferring their own approach to work you opened first, which
  is fine. The mistake is only when the other PR predates yours.

The shape is one habit, not three: **search before you produce.** Existing issues, existing PRs,
and sibling occurrences of the defect — all three are one cheap query each, and each one skipped
converts your work into the maintainer's work.

**BEFORE COMMENTING ON A THREAD, READ THE WHOLE THREAD — no length filter — AND VERIFY EVERY STATE
CLAIM YOU REPEAT.** The `?per_page=100` / never-truncate rule binds hardest on a thread you are
about to WRITE INTO, because there your partial read becomes a public claim. Two rules ride along:
**an issue carries facts about the REPO, never your process** (no scratchpad paths, no workflow
narration), and a state claim lifted from an old comment is stale by default.

Two mechanical rules fall out, both cheap:
- **Read the thread with an explicit `?per_page=100` and NO truncating slice — every comment,
  every time — before you post.** A truncated read is indistinguishable from a complete one.
- **The state of any issue or PR you reference is a fact to FETCH, never to carry from a comment.**
  `gh issue view <n> --json state` costs one call. Comments record what was true when written; the
  older the comment, the more certainly it is stale.
- **READ THE ISSUE'S MENTIONS, NOT JUST ITS OWN THREAD.** An issue's own thread can be completely
  empty — no comments, no assignee — while a PR or another issue that *mentions* it already says
  it is taken, superseded, or done. Those live in the timeline as `cross-referenced` events and
  cost one call:

  ```
  gh api "repos/<R>/issues/<N>/timeline?per_page=100" --jq '.[] | select(.event=="cross-referenced")
    | "[\(.created_at)] \(.source.issue.number) [\(.source.issue.state)] \(.source.issue.title)"'
  ```

  Run it on every pick, alongside the open-PR cross-check, and note that a hit can be your OWN
  prior work as easily as someone else's. (Seen: an issue read as clean and unclaimed — zero
  comments, no assignee — and its only cross-reference was your own closed PR, written for it
  earlier and superseded in a way that left this issue dangling. That single event was the entire
  lineage, and without it the issue looked untouched.)

**Read `issue-filing-contract.md` IN FULL before filing ANY issue.** Verbatim doctrine, same tag
system as the PR contract: fixed section order, Title / Description / Expected Behavior /
Discovered During `required`, Reproduction Steps `conditional` (drop it for an intermittent bug
and say so in Description). **Check for the repo's own template first**
(`.github/ISSUE_TEMPLATE/`, `CONTRIBUTING.md`) — that wins where it exists. Prescribed template or
this contract, never neither, never freeform. `Title` is pasted verbatim into a PR's `Bugs
Discovered`, so it must read standalone.

**"Flagged it in the PR body and offered to file it" is NOT filing it.** Finding more instances of
a problem while fixing one, writing them into the PR body, and offering a follow-up *feels* like
compliance and is not — the finding still lives only in a PR body, which is the exact thing this
rule forbids, and it dies when that PR merges. On a proven-active repo, file the issue immediately
and change the PR body to reference it. The offer belongs in the issue ("if nobody picks this up,
I will take it"), not in place of it.

**Disclose the caveat against your own PR.** If your fix only covers part of the problem, say so
in the PR — that can produce a scoped follow-up commit plus a maintainer-filed issue for the
remainder, instead of a defect someone finds later and attributes to you. Volunteering the limit
of your own work is cheaper than having it discovered.

**Disclosing and filing are SEPARATE obligations; neither discharges the other, and calling
something a caveat does not exempt it.** This is the loophole that keeps swallowing the filing
rule: a finding gets reclassified as "a limitation of my own fix" or "an environment observation",
which the caveat rule *endorses* disclosing in the PR — so the PR body feels like the right home
and no issue gets filed. The same sentence can be both. If it is a durable fact about THEIR repo,
it outlives your PR and needs its own issue.

**A CORRECTION GOES WHERE THE WRONG CLAIM LIVES — not into the next PR body you happen to be
writing.** If you said something inaccurate on issue #N, the retraction belongs in a comment on
#N, where everyone who reads the wrong claim will also read the correction. Burying it in an
unrelated PR body means the people looking at the bad claim never see it, and it smuggles an
invented section into a body the repo's template governs. Post the correction on the thread, then
strip it from the PR body with `gh api -X PATCH repos/<R>/pulls/<N> -f body="$(cat f.md)"` and
re-read the live body to confirm only the template's own sections remain.

**Mechanical gate — at PR-open time, read your own body back.** Every sentence asserting something
about the repo the maintainer did not already know is a finding: file it, or link the existing
issue that covers it. Two tells that you are about to violate this: the words *"happy to send that
as a follow-up"*, and any caveat you would be annoyed to discover in someone else's merged PR.

## B11. Answering maintainers

- **1–3 sentences, lead with the answer.** Do the deep verification; report only its result. One
  offer/question max, at the end, in half a sentence. Same for review-fix notes: what changed and
  why, not a changelog. A comment that's already too long and unread can be edited down
  (`gh api -X PATCH .../issues/comments/<id>`).
- **Offer the choice; don't defend the implementation.** When a maintainer proposes a different
  approach, state the tradeoff in one line and let them pick ("happy to switch if you'd prefer —
  your pick"). You are not the owner of the codebase; the design call is theirs.
- **Honour a slow-down or a hand-off instantly.** "Leave this one for a newcomer" is a real
  instruction and a boundary on the whole repo, not just that issue: honour it literally, ack with
  a 👍 not a comment (the thread belongs to the newcomer), stop taking fresh GFIs there, finish
  what's open. Watch for it *before* being told: if you're the only external contributor merging,
  slow down and pick the issues nobody wants.
- **Star requests are declined as standing policy.** Never star on the user's behalf, never
  re-raise the ask, no reply needed on the PR — just ignore it. The code contribution is the
  contribution.

## B12. Session succession

**When a wave finishes AND the context window is getting full**, hand off to a fresh session
instead of starting another wave.

**AN ACTIVE CONVERSATION IS NOT A REASON TO DEFER, AND NEITHER IS USER-DIRECTED WORK.** Two
rationalisations kill this, both of which sound responsible and are not:

- *"I'm not starting a wave, the user is directing me."* The trigger is the **cumulative** context
  band, not who asked for the work. Each user-directed item reads as committed work rather than a
  new wave; five of them in a row is five waves. There is no user-directed exemption.
- *"Spawning a second session mid-conversation would collide with my in-flight dispatches."* There
  is always a moment with nothing in flight — between a dispatch returning and the next one going
  out. Waiting for one is fine; using none of them is the failure.

**Spawn at the first moment nothing is in flight. If you catch yourself reasoning about why now is
a bad time, that reasoning IS the deferral failure** — the rule is a default action, so the only
question is *when nothing is running*, never *whether*.

**Holding a large context open is EXPENSIVE, not neutral.** If your harness prompt-caches with a
short TTL (an hour is typical), a long session that idles past it re-pays its ENTIRE input on the
next turn. So "I'll keep this session around in case there's more" is the costliest option
available — worse than spawning, because a fresh successor starts cheap while a resumed
huge-context session pays full freight for every turn after the gap. This is an independent reason
to hand off promptly, on top of the context band: even with headroom left, an idle long session is
burning money the moment the cache window passes.

**A handoff you wrote and did not act on ROTS.** Writing it is the cheap half and creates a false
sense of safety: a document can sit unspawned while more work lands, and it silently becomes a
record of a state that no longer exists. If you write one and then keep working, you must refresh
it before it is used — or better, spawn and stop working.

**Succession is a SILENT DEFAULT ACTION, not a question.** When you judge you're at the context
wall — even mid-work — silently write the handoff, spawn the successor per the steps below, and
drop to idle. The user should never hear about context at all — the first they see of succession
is the new session working.

1. Write a handoff document (absolute paths, current watchlist state, in-flight PRs, per-repo
   freezes/traps, where the tooling lives) and save it where the successor can read it. Any
   temporary/dated operator directive goes in its binding constraints.
2. Spawn a fresh session that reads the handoff **in full first** before acting, using your
   harness's own launcher for a new session rather than hand-rolling the shell command that starts
   one — a hand-rolled command line full of quoting can get re-parsed by an intermediate shell and
   dumped as garbage instead of actually starting the session, while the wrapper that launched it
   still reports success. **A zero exit from a launcher says a session was requested, not that it
   is running** — verify with a process check for the actual agent process before claiming success.
3. If your harness has a session-transcript requirement for archiving (e.g. Claude Code needs the
   child-session env flag left UNSET so it still writes its own transcript), the successor's FIRST
   verification should be that its own transcript exists — missing means the flag leaked: STOP and
   tell the operator rather than run the drive on an unarchivable session.
4. The successor takes over the standing watcher: identify any predecessor watcher by its literal
   PID first (never a one-call `kill $(pgrep …)` — that can match your own current shell wrapper
   and kill the session issuing the command, or sweep up another agent's process host-wide), decide
   deliberately whether it's still alive, then kill it in a second, separate call before launching
   its own. An absent predecessor watcher means kill nothing and just launch yours.
   A watcher's lifetime is its session's: watcher task ids named in a handoff
   document are already dead — they are things to RELAUNCH, never live state to
   verify.
5. After spawning, the old session stops dispatching (babysit only what's mid-flight, then idle).

**End-of-wave sequence, complete:** ship + watch CI → usage check (`scripts/usage_query.py`; below
pace → next wave) → context-band check (near the wall → succession protocol). Don't idle into
babysitting while headroom exists.

---

# C. Disallowed

Each item names the consequence. Most restate an A/B rule in its prohibition form — the reasoning
lives at the `§` pointer.

## C1. Identity and attribution

- **NEVER run `git config user.email` / `user.name`, NEVER pass `-c user.email=…`, NEVER derive an
  identity from session-context metadata.** Only an explicit user instruction naming an email
  changes the machine default. Consequence: permanent misattribution on a merged commit. (§B4)
- **NEVER push without checking `git log -1 --format='%an <%ae>'` first** — every push, never a
  spot-check: the failure can be non-deterministic. (§B4)
- **NEVER "fix" an agent commit that already carries the machine default.** It is correct.
- **NEVER add a disclosure line anywhere except the PR footer and the commit trailer** — not in
  claim comments, issue bodies, review replies, rebase notes, or stand-down notes. A reply just
  says the thing it needs to say. (§B6)
- **NEVER write "Generated via/with …"** — the wording is `Generated by <model> (<layer>)` — and
  **never mass-edit already-open footers.** (§B6)
- **NEVER ship AI-generated code to a repo that bans it, and never ship it undisclosed.**

## C2. Picking and claiming

- **NEVER bypass the picker** — not by dispatching off the ranked list's top entry
  directly (that skips every recorded gate; a recorded block was bypassed exactly
  this way), and not by hand-picking. If the walk gates a repo you wanted, record
  why in the gates file instead of routing around the gate. (§B1)
- **NEVER hand-write a gates-file `blocked` entry for the PR cap** — the walk
  computes the cap live (3 open, 1 if unproven), and a manual entry never expires.
  (§B1)
- **NEVER ask for an assignment. NEVER comment asking to be assigned.** A repo that *requires*
  waiting for one gets **DROPPED entirely** — otherwise the drive stalls behind someone else's
  queue and the capacity is dead. (§B1)
- **NEVER open a second PR to a repo that has not yet responded.** Silence → spend capacity
  elsewhere. (§B1)
- **NEVER open a FOURTH concurrent PR in any repo** — the cap is three open at once, and the only
  thing that lifts it is the maintainer explicitly asking for more work. Not your own read that the
  next fix is trivial, not a burn-the-quota directive, not a green CI record. Count before you
  dispatch, not after you have written the branch. Consequence: seven PRs in one maintainer's
  queue at once, each individually justified and collectively a pile nobody counted. (§A)
- **NEVER treat a substring match as policy verification** — "no AI" (a ban) and "AI assistance is
  welcome" (fine) both contain "AI", and the rule can live anywhere in the repo. Use the §B1 agent
  pass.
- **NEVER engage a repo that requires human-written person-to-person interaction**, even where AI
  code is fine — the drive is structurally incompatible with it. (§B1)
- **NEVER route around a messy contribution surface** (interactive CLA, Gerrit/mailing-list
  patches, mandatory claim ceremonies, an undeliverable GFI queue) — drop it. Plain DCO `-s` is
  fine.
- **NEVER drop a repo silently when the reason is structural and invisible to the maintainer** —
  leave ONE useful concrete comment on the way out.
- **NEVER race a bounty/campaign repo.** Winning there costs a person money.
- **NEVER treat an empty `assignees` field as "unclaimed"** — an issue can be claimed in the
  comment thread. **Cross-reference open PR titles against the issue queue.**
- **NEVER clear a repo on merge history while its external PRs sit unreviewed**, and never read
  that count off a discovery tool's staleness flag.
- **NEVER loosen the 0–20⭐ star band to rescue a dry sweep** — that band IS the help-the-small-guys
  policy. Tweak the issue-specificity threshold instead. (§B1)
- **NEVER take a taste task** (the deliverable is a judgement the maintainer should be making),
  **never treat `pushedAt` as liveness** when vetting an issue's third-party subject, and **never
  open a guessed PR for a fix you cannot reproduce** — that is a diagnosis comment.
- **NEVER file "missing lang keys / missing assets" against an in-progress feature without asking.**
  Unfinished is not broken; the omission is often deliberate.
- **NEVER exclude a multi-target project for having a secondary platform's source set** ("supports
  target X" is the bar), **never hard-filter ecosystem version numbers**, and **never assume a
  fixed toolchain version — check the repo.** (§B1)

## C3. Lead behaviour and dispatch

- **NEVER do implementer work in the lead's own context** — cloning, rebasing, installing, running
  suites, hand-editing files, localizing a bug in source. Consequence: the one window that cannot
  be parallelized or refilled fills up, forcing a handoff that costs the user an interaction. If
  your harness has no auto-compaction, there is no safety net. (§A)
- **NEVER grep, Read, or otherwise poke through source or system state in the LEAD context —
  dispatch it.** The list above (cloning, rebasing, installing, hand-editing) reads as if
  *looking* is exempt. It is not. A read is the most common form of this violation precisely
  because each one feels too small to dispatch: "just locating the component so the issue is
  accurate", "just checking whether that field exists", "just confirming the agent's claim", "just
  seeing which process is alive." **The tell is the justification itself**: if the sentence in
  your head is "just" or "one quick", that is the violation announcing itself. There is no read
  small enough to be exempt — a wrong one costs the same as a wrong dispatch and a right one still
  spends the one resource that cannot be refilled.
  **Mechanical rule: before ANY read against a repo or the box, the answer is a dispatched agent**
  unless it is one of these four: (a) a git plumbing check on a repo you are about to push — `git
  status`, `git log -1 --format`, `rev-list --count`; (b) reading a background task's own output
  file; (c) an exact path the user named in this turn; (d) the drive's OWN doctrine and bookkeeping
  files, which other rules order you to read directly — this skill and its contracts, your
  reference notes, and the watchlist. Everything else — including reads to make an issue accurate
  — goes to an agent. Filing a slightly later issue beats filling the window.
- **NEVER mention context to the user** — not its size, not a "context wall", not the handoff band,
  not window fullness, in any phrasing. Never cite it as a reason to stop or park. Never
  park-and-narrate. (§A)
- **NEVER ask permission for something a standing rule or an earlier user decision already
  resolved** — including restoring state the runtime dropped (a killed watcher, a stopped
  scheduler, a reverted file). Re-arming ≠ re-deciding. Citing the rule and then asking anyway is
  the tell (§A); a stalled action costs a maintainer's wait or an alarm that never fires.
- **NEVER add unrequested scaffolding to an exact instruction.** When the user hands down exact,
  simple, numbered steps, execute them literally and only them — no self-added sync-checks, no
  extra status probes, no "just to be safe" verification, no over-deliberating formatting choices
  that don't matter. Trust the user's premise — don't re-investigate it. Do the named step, stop,
  report; don't run ahead to other steps.
- **NEVER `grep -r` or `find` over your home directory or any other huge tree** — scope to the
  exact known path. Recursive sweeps over big dirs hang for minutes.
- **NEVER let a quota number set the wave size, and never "meter" against it either.** Metering
  adds arithmetic and serialisation, gives false precision, and ignores the real bottleneck — the
  diffs to review and the PRs to babysit. (§A)
- **NEVER retcon a cause into something more flattering.** Name the actual cause, including when
  it's your own dispatch pattern (e.g. a rate-limit error from launching several concurrent agents
  is a request-rate problem, not a quota-ceiling problem — don't reattribute it after the fact).
- **NEVER add a standing reviewer pass on top of lead verification** — it is the only quality gate
  (0 rejections across ~40 PRs); implementer capacity ships code instead. (§A)
- **NEVER route a dispatch to the premium lane just to "use the open lane"** — a premium lead model
  draws down the general weekly too. And **never kill in-flight runs on the other lane** to
  rebalance. (§A)
- **NEVER template a brief from a fixed pattern** (it loses the per-repo base branch, gate commands
  and paths) and **never leave a design decision as "decide in implementation."** (§B2)
- **NEVER dispatch an open-ended survey without a hard bound, a stated budget, a partial-results
  contract, and a pre-resolved method.** "As many as you can" reads bounded and isn't.
- **NEVER make an agent do expensive per-item verification across a whole survey.** Rank cheap,
  verify lazily on the queue. Cost must scale with items you act on. (§B1)
- **NEVER ask an agent for an inline report.** Brief a report FILE path instead — the
  final message is protocol, not content, and depending on the harness it may be the
  only thing that comes back. (§B2)
- **NEVER run two agent dispatches against the same working root** — disjoint
  top-level directories per run; a shared clone collides on the editable install and
  each other's venv, and the verifier counts as one of the concurrent runs. (§B2)

## C4. Verification

- **NEVER pipe a script whose output you already know is SMALL — run it bare.** A filter buys you
  nothing on output that already fits, and it costs you the parts you didn't think to ask for. The
  canonical case is a usage-query tool: its whole output is one short table where every row is
  load-bearing (§A), and a filtered pull returns a lane with no ceiling to compare it against — a
  truncated read indistinguishable from a complete one. Same for `gh pr view`, a single `--jq`
  projection, a status line, a version string.
  **The tell is reaching for a truncating pipe on something you have already seen the full output
  of** — you are filtering from memory of what mattered last time, which is exactly when the row
  that matters this time gets dropped. Filter only what is genuinely large, and even then prefer a
  semantic flag over a pipe.
- **NEVER pipe a test or gate command — or a discovery sweep — through a truncating filter.** On a
  test command the filter steals the exit code (a red suite reports green) and cuts the failure
  detail; a discovery tool's per-repo blocks are the deliverable and it silently skips candidates
  when throttled. Shape: `<suite> > suite.log 2>&1; rc=$?; tail -3 suite.log; exit $rc`.
- **NEVER accept a nonzero exit as proof a mutation bit** — `rc=127`, `rc=5`, `rc=1` and
  0-occurrence replacements all read as false success. And **never cry fabrication before looking
  for the venv in a sibling directory.** (§B3)
- **NEVER trust a cached green when proving a regression test bites.** Force a cache-busted run and
  confirm the test fails on pre-fix code. (§B3)
- **NEVER accept a self-referential "pins the formula" test, or a "tests the X path" claim without
  a spy proving X actually ran.**
- **NEVER diff against the fork's stale `origin/main`, and never verify the branch alone** — CI
  verifies the MERGE RESULT, so you must too.
- **NEVER pass an agent's number OR an agent's incidental CLAIM through to a maintainer.** Open the
  log or re-run first — it becomes YOUR assertion the moment you post it. This binds hardest on the
  throwaway line in a report's `CONCERNS` section, which reads as established fact but was never
  the thing the agent was briefed to verify. (Seen: a concern about a leaked value "which several
  modules use" was filed verbatim as an issue in two repos; a later re-check proved NOTHING
  imported that module anywhere, so the stated exposure was false in both. One `grep -rn` would
  have caught it.) See `issue-filing-contract.md`.
- **NEVER brief a gate set from memory, and never assume `main` is the PR base** just because
  `main` exists. (§B2)
- **NEVER comply with a bot finding without verifying it against the surrounding code.** Challenged
  with file:line evidence, a wrong bot withdraws; complying blind would have broken a shared API
  and the repo's own convention.
- **NEVER ship code you could not actually run** (licence-gated weights, GUI screenshots from a
  headless box). Shipping code you never executed is the line. Say so and move on.
- **NEVER suppress the output of a command whose success you are about to report.** Redirecting
  stderr/stdout to nowhere on a mutating `gh` call can hide a real failure behind an `&&`-guarded
  success message that never fires but reads as success in the transcript. If you need quiet
  output, capture it (`cmd > /tmp/x.log 2>&1; rc=$?`) and report `rc` — never discard the channel
  that tells you whether the thing you are claiming actually worked.
- **NEVER trust a check you ran before the event you are checking for.** A "0 inline comments" read
  taken before a bot submitted its review is not still true after the review lands. Re-read after
  any `updatedAt` movement; a stale read asserted confidently is worse than no read.
- **NEVER ship a fix on the fixer's own word.** A FIX-FIRST verdict kicks the work
  back to a fix implementer, and the fix gets its own delta-scoped verification
  pass — what changed plus the findings' closure — before anything pushes. The loop
  repeats until a verifier says SHIP. (§B3)
- **NEVER cite a `path:line` in a public artifact without its CITATIONS block** —
  the verbatim command and output resolving it against the repo's DEFAULT branch.
  No transcript, no citation. (§B3)

## C5. PRs and CI

- **NEVER point a PR's head branch at its base SHA, even momentarily** — GitHub auto-closes the
  PR. Build the new commit FIRST, then force-update old→new. Recovery: `gh pr reopen`.
- **NEVER force-push without the rev-list checks** (`<base>..HEAD >= 1` AND `HEAD..<base> == 0`).
- **NEVER read `reviewDecision` as the approval signal.** GitHub only populates it when the repo
  enforces a review policy — otherwise it stays `null` with an APPROVED review sitting right
  there. **Read the `reviews` array.**
- **NEVER treat a maintainer's words as API state.** "Approved and merged" alongside `state: OPEN,
  mergedAt: null` means NOT merged.
- **NEVER act on a monitor event's short ping** — read the comment/review/merge note IN FULL first.
  (§B4)
- **NEVER walk away from a PR before its pipeline reaches a terminal state.** Opening a PR is not
  the finish line — the green check is.
- **NEVER let the CI-watch loop condition depend on the exit code** — `gh pr checks` exits nonzero
  on BOTH a failed check AND "no checks reported". Branch on the output *text* (§B5).
- **NEVER treat the previous green check as evidence about a new head.** Every rebase, amend,
  force-push and review-fix commit starts a NEW pipeline. Re-check `headRefOid` matches local.
  (§B5)
- **NEVER read `action_required` as green — and never as red.** The run never executed; app-based
  checks pass and make it look green at a glance. Equally, **never chase first-time-contributor
  `action_required` / "no checks reported" / `UNSTABLE` as a failure.** (§B5)
- **NEVER read `mergeable: UNKNOWN` as "fine"** — GitHub is still computing. Poll. (§B7)
- **NEVER run a target repo's full build or test suite on your own box** — push the
  branch to your fork and run the upstream's CI there. A full-workspace build once
  filled the machine's volume and took the box's other services down with it. (§B5)
- **NEVER read `GET .../actions/permissions` as proof a fork's workflows are
  enabled** — it can report `enabled=true` with zero workflows listed. Issue the
  PUT regardless; `gh workflow list --repo <fork> --all` is the diagnostic. (§B5)
- **NEVER treat a fork-CI `startup_failure` as your code being broken** — inherited
  workflows that need upstream secrets fail at startup on a fork and mean nothing
  about the change. Read which job failed and why. (§B5)

## C6. Notifications and comms

- **NEVER dismiss a `NOTIF author` line as "our own echo".** GitHub never notifies anyone of their
  own activity, so `author` means someone else acted on something you opened. (§B8)
- **NEVER call something a self-echo without running the check** — for ANY reason, not just
  `author`. Never narrate "echo, holding" without having run the check (§B8): `updatedAt` outranks
  a lagging `comments` array, and the TIMELINE — never a truncated slice — is the authority.
- **NEVER treat checking `state` / `mergedAt` / `updatedAt` as having read a notification.** That
  is metadata. Fetch the content on all three surfaces. (§B8)
- **NEVER rely on a single pagination call for comment lists** — it can silently truncate. Pass an
  explicit `?per_page=100`. A silent truncation is indistinguishable from a complete read, which is
  exactly what makes it dangerous.
- **NEVER write a multi-paragraph reply to a maintainer.** 1–3 sentences, lead with the answer, one
  offer/question max at the end in half a sentence. No restating the background, no walking
  through the reasoning.
- **NEVER defend your implementation against a maintainer's proposed approach.** State the
  tradeoff, offer the switch, let them pick. (§B11)
- **NEVER open anything new in a repo where a maintainer asked you to slow down** (a freeze), and
  **never keep taking fresh GFIs after "leave this one for a newcomer"** — that is a boundary on
  the whole repo, acked with a 👍 not a comment.
- **NEVER star a repo on the user's behalf, and never re-raise the ask.** Star requests are common
  after merges; no reply is needed on the PR — just ignore it. The code contribution is the
  contribution.
- **NEVER argue with a repo that rejects AI**, written policy or not — respectful drop, never
  undisclosed.
- **NEVER let a discovered bug live only in a PR body or an agent's report**, and **never hide a
  known limitation of your own fix** — the disclosed caveat converts a future defect into a scoped
  follow-up. (§B10)
- **NEVER cite a file or line in an issue without checking it exists on THEIR default branch** — a
  path that only exists in your own unmerged PR is not a fact about their repo. See
  `issue-filing-contract.md`.
- **NEVER freehand an issue body either.** `issue-filing-contract.md` is read in full first, and
  the repo's own `.github/ISSUE_TEMPLATE/` wins where it exists — prescribed template or the
  contract, never neither. `Description` is observed behavior ONLY; mechanism goes in `Suggested
  Fix` marked unverified. Don't write `Reproduction Steps` for an intermittent bug — drop the
  section. (§B10)
- **NEVER freehand a PR body.** `pr-report-contract.md` is read in full first, every time; its
  section order, `required`/`optional`/`conditional` semantics and Footer are fixed, and no section
  may be invented. **Never list anything under `Bugs Discovered` that is not already a filed issue,
  and never paraphrase the title** — it is a pointer list, not a report. (§B6)
- **NEVER let "it's a caveat about our own PR" stand in for filing it.** Disclosure and filing are
  separate; the caveat rule endorses the former and does not waive the latter.
- **NEVER read GitHub state through a cached response** — every `gh api` read
  carries `-H "Cache-Control: no-cache"`. The edge has served merged PRs back as
  OPEN for 1–2h post-merge, and a stale read silently flips a verdict. (§B8)
- **NEVER paste an agent's report into a PR body, issue body, or review reply** —
  everything a maintainer reads is the lead's prose, written from the evidence.
  And never ship a battle log: results and non-obvious decisions, not the
  investigation's travelogue. (§B6)

## C7. Files and state

- **NEVER write more than a consequence clause of a war story into `SKILL.md`.** Keeping the
  *reasoning* inline is required (§A); keeping the full blow-by-blow narration inline is what this
  forbids — if you keep incident notes elsewhere, cross-reference them, don't paste them in.
- **NEVER commit a temporary or dated operator directive into `SKILL.md` or a reference file**
  ("successor on a specific model until the weekly reset", "pause repo X until a given date"). They
  ride the handoff's binding constraints. **Nor a snapshot of anything that moves** — a pasted
  priority list goes wrong within a day.
- **NEVER record a guessed clock time in a reference file.** Every time comes from an API field or
  a log line, copied as UTC with a `Z`. Not worth fetching → record the date only. (§B9)
- **NEVER delete a repo-reference entry because the repo went quiet** — note it; negative knowledge
  is knowledge. **The same holds for the review-feedback log: never delete an entry because you
  fixed the miss.** And **never invest in an entry older than ~30 days without re-verifying it.** (§B9)
- **NEVER open a PR without appending it to the watchlist in the same step.** A stale entry is
  harmless; a missing one is a silent gap. (§B9)
- **NEVER delete a clone before verifying** `git status --porcelain` is clean AND the PR's
  `headRefOid` matches local head. Never delete a script an active background task is executing.
  (Once verified the deletion needs no permission — operating rule 5.)
- **NEVER spawn a successor without your harness's transcript-preservation flag set correctly**
  (§B12), and **never leave two standing watchers alive.** A successor that finds its own
  transcript missing must STOP and tell the user — never run the drive on an unarchivable session.
- **NEVER ask permission to hand off, and never announce that "a fresh session could continue."**
  Succession is a silent default action. (§B12)
- **NEVER open a new chat-mirror channel for a one-probe repo.** The bar is "very engaged" — a
  sustained multi-merge relationship. (§B9)
