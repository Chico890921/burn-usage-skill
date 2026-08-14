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
   them to decide whether you are under the utilization TARGET and should fan out wider (§A),
   never as a report of your output.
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
- **The pace line is a TARGET TO REACH OR EXCEED, not a ceiling to stay under.** Below
  it you are UNDER-spending, and quota unused at reset is wasted rather than saved. The
  correct response to a reading under the line is to **dispatch more work in parallel and
  fan out across repos** instead of serializing one unit at a time. At or above the line
  you are on target — keep going. An "over pace" marker is **not** a stop signal, and the
  coast-back-to-pace duration some tooling prints is information, not an instruction.

  **Superseded (a live-run correction, not a preference).** This section used to say "sit
  ON the pace line, do not go OVER it" and to stand proactive work down whenever a lane
  read over pace. That protected quota at the cost of leaving it unspent, which is the
  exact opposite of the premise at the top of §A. Where an old brief, handoff, or
  reference note still says "throttle that lane until the pace line catches up", it is
  stale — the stand-down is gone.

- **What running hot does NOT relax.** The inversion replaces exactly one thing — the
  stand-down — and nothing else moves with it. Still binding, at every reading: the
  **global cap on concurrent runs across all lanes together** (§B2), **disjoint working
  roots** per run (§B2), **an adversary gating every push** (§B3), and the real ceiling —
  how many diffs you can verify, push, watch to green CI and defend in review. Run hot,
  not sloppy; a lane at target with four unreviewed diffs behind it is not a win.
- **Decide from the query tool, not from harness nudges.** Before any proactive
  pick, run `scripts/usage_query.py` and compare `used` to `max*` on BOTH the
  short rolling window and the weekly one — the tighter binds. That readout is
  the usage evidence. Limit warnings emitted passively by hooks or the harness
  describe a moment, not a pace; never let one talk you out of a pick the query
  says you can afford, or into one it says you can't. Read whole-account rows only —
  a per-model sub-row is a breakdown, never the gate.
- **"Query before dispatch" means EVERY dispatch, not once per wave.** The per-lane
  concurrency tier (§B2) is read off `used`, and `used` moves while the wave is running.
  Seen: one reading taken at the start of a wave, then five further dispatches made
  against it — an implementer, two adversaries, a diagnostic and a fix round — by which
  time the lane had moved six points past where the tier had been read. Nothing warns you
  in between, and a hook's cached usage line is not the query.
- **Reactive obligations never depended on the gauge at all.** Answering a maintainer, a
  review round on an open PR, watching CI on work already shipped, and any pick the user
  directed proceed at any reading — they are committed obligations, not dispatch decisions
  (same carve-out as the maintainer-invitation rule in §B1). And never kill an in-flight
  run to rebalance — the spend is already made, so killing it buys nothing and loses the
  result.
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

- **The gauge answers: should I be conserving?** The answer is never yes. Under the moving
  target it says *fan out wider* — stop deferring, take on the work that was being held back,
  and dispatch in parallel rather than one unit at a time. At or over the target it says
  *keep going*. There is no reading at which the gauge tells you to stop taking new work;
  what stops you is the orchestration capacity below, which is a different question.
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

**THE CAPS BOUND PICKING, NOT WORK.** They exist to stop you flooding a repo with volume
nobody asked for, so they apply to exactly one thing: the walker choosing what to work on
next. Work a maintainer explicitly asked for is not a pick — it never enters the walk, so
there is nothing for the cap to gate and nothing to override. An ask lifts the cap *by
definition*, not by mechanism, and the unproven one-PR probe yields hardest of all: the
probe exists to buy evidence that a human is reading, and an explicit ask **is** that
evidence, already delivered.

Do not encode this. There is no "allow" field in the gates file and there should not be
one — no script can detect having been asked, so a gate-file entry would record a decision
the walker cannot act on and would then sit there unexpiring. "Never bypass the picker"
(§C2) governs *picking*; it was never a claim that every PR you open must have been picked.

The one obligation is that the ask has to be **real and citable**: name the comment URL in
the PR body's motivation. "They seemed keen" is not an ask, and neither is a maintainer
being pleasant about the last one.

**Proven = at least one of your PRs merged there, OR a recorded proven-by note.** The
merged count is what a walker can see by itself, and it undercounts: a maintainer who lands
your work by local squash-merge and then closes the fork PR leaves GitHub recording CLOSED
forever, so a repo with six landed contributions still reads as unproven and stays pinned
at the one-PR probe cap. Record the override in the gates file with the URL that shows the
work landed:

```json
"proven_by": {
  "acme-widgets/frobnicator": {
    "reason": "6 landed via local squash-merge; the fork PRs read CLOSED",
    "evidence": "<comment or commit URL>",
    "recorded": "2026-08-07"
  }
}
```

Unlike a `blocked` entry, it is *correct* that this one never expires — proven-ness does
not decay. Write one only with a URL that shows the work landed: a closed PR on its own is
not proof of anything, and the field exists to correct GitHub's accounting, not to talk
yourself past a cap.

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

Pick (`scripts/pick-next.py`, §B1) → policy-verify the repo (§B1) → search for duplicates and
work already in flight (§B10) → brief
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
- **Waiting-for-an-assignment is the DROP** — the distinction is who acts next. "Wait to
  be assigned" → drop, you'd be blocked on someone else's action. **Claim-by-commenting is
  no longer a step either, and this supersedes the earlier "claim by commenting is FINE"
  rule**: a claim comment carries no disclosure (§B6), so on a repo where you have nothing
  filed yet it would be the first thing that maintainer ever reads from you, undisclosed.
  Collision risk is covered by searching before you produce (§B10), not by planting a flag.
  Once a disclosed artifact of yours exists on that repo, an ordinary comment is ordinary
  conversation.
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
- **A maintainer invitation is NOT bound by any pace or cap reading.** A "go ahead", "take
  this up", an assignment, or a review round on an open PR is committed relationship work —
  act on it whatever the usage query says and whatever the PR cap says (§A: the caps bound
  picking, not asks). The one obligation is that the ask is real and citable: name the
  comment URL in the PR body's motivation.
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

**A taken candidate hides the rest — use `--skip N`, not judgement.** The bare walk stops
at the FIRST candidate, so once you are already working that repo it keeps answering a
question you have stopped asking, and a second lane looks starved when it is not. Seen: the
bare walk returned a repo whose queue was nearly dry and stopped there, which read as "no
work exists"; `--skip 1` surfaced a repo several ranks down with zero of your PRs open and a
maintainer-pre-approved change waiting.

```
python3 scripts/pick-next.py --skip 1     # second concurrent unit of work
python3 scripts/pick-next.py --all        # every candidate, expensive
```

This is NOT the hand-picking forbidden above, and the distinction is the whole point: every
gate still runs and still prints its evidence, and the result is whatever the walk yields.
Hand-picking means routing AROUND a gate; `--skip` means asking the same gated walk for its
next answer. Reaching for a repo the walk never offered is the forbidden move — asking the
walk to keep going is not.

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
  `until` fails the pick with an error naming the entry — never mid-walk.
- **Never hand-write a `blocked` entry for the PR cap** — the walk computes it live
  (3 open of yours, or 1 while the repo is unproven), and a manual entry never
  expires.
- Every entry needs a real `reason`; it is printed verbatim as skip evidence.
- `recorded` is an ISO date on every entry — write it. Nothing reads it; it is how a later
  reader dates the decision.
- **Do not add a field believing it arms something.** A gates file collects invented keys
  fast (a "reopen trigger", an "allow" flag), and the walker reads only what it reads. If a
  re-entry condition matters, it goes in `reason`, where it is at least printed.
- `proven_by` (§A) is the manual correction for a repo whose landed work GitHub records as
  CLOSED. The shipped `pick-next.py` reads it and prints it as CAP evidence.

### The policy-verification agent pass (before committing to a repo)

**Policy verification is a JUDGMENT-CAPABLE AGENT job — never a substring grep.**
Dispatch ONE cheap read-only agent (mid-tier or lower) to grep the repo's policy/convention
surface **case-insensitively** — `contributing*` is as common as `CONTRIBUTING*` and GitHub
treats every casing alike — across `contributing*`, `readme*`, `docs/**`, `.github/**`,
`conventions*`, `security*`, `governance*`, `code_of_conduct*`, `ai*policy*`, **plus the
repo description and any pinned issues**, for two things at once: AI / LLM / "human" /
"generated" / "your own words" / interaction-convention language, **and**
closed-contribution language ("not accepting external contributions", "contributions
closed/paused/invite-only"). Then **READ each match in context, and return a VERDICT with
the file + quote.**

**That path list is a floor, not the whole surface, and must not be presented as one** — a
stance can live anywhere prose lives. Have the agent report *what it searched*, so a clear
verdict is auditable as "clear over **these** paths" rather than "clear", and widen the list
whenever a repo's layout suggests somewhere else to look. Two failure shapes this is built
from: a policy found only *after* an implementation run means discarding finished work, and
an AI grep that never looked for contribution-closed language is a **false clear** — the
repo was not accepting outside work at all. Do NOT substring-match:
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

### The bug-fix gate — a FAILING TEST before the fix, every time

**Before any edit to a non-test file that fixes a defect, cite the test file and line of a
FAILING test that demonstrates it.** Cannot cite one → write it first. This holds however
the defect arrived, and it is the single rule most often skipped under time pressure.

**Diagnosis is not a test. A traceback is not a test. A reviewer's finding is not a test.
Certainty is not a test.** A verifier's FIX-FIRST carrying `file:line` and measured evidence
is a diagnosis someone else performed; nothing in the tree notices when the fix regresses.

- **A false claim about behaviour IS a defect and the gate applies.** Where a docstring, a
  README line or a comment describes what the code does, the fix carries a test that fails
  when the claim goes false again. A reviewer's throwaway probe is not that test; a
  committed one is.
- Where a claim genuinely cannot be tested — a browser behaviour no test client can observe
  — say so in the artifact and cite what the test *does* pin instead.
- **The failure must be VALID: an assertion demonstrating the defect, never an
  ImportError, NameError or AttributeError.** A kill by crash proves a symbol moved; only a
  kill by assertion proves the behaviour.
- **Scope the test to the BROADEST INVARIANT, never the reported instance.** One stale
  docstring → sweep every sibling making that claim. One orphaned citation → sweep
  everything citing that rationale. Fixing the named instance and leaving its family
  manufactures the next review round.

**If skipping feels justified, that is the signal to follow the sequence.**

### Concurrency — background every dispatch, tier by lane utilization

The lead's main loop is the notification feed: it stays free to answer maintainers
while implementers and verifiers run. So dispatches run in the BACKGROUND under your
harness's tracked-background mechanism; a verdict arrives as the completion
notification plus the named report file. What still holds: nothing ships on an
implementer's own report — the adversary gates every push, and a push never proceeds
on a relayed claim of a verdict.

Cap concurrent runs PER LANE on that lane's own utilization (the higher of the
short-window and weekly figures from `scripts/usage_query.py` binds — read it off the
`used` column of that account's whole-account rows, never off the pace column and never off
a per-model sub-row):

| lane utilization | max concurrent runs on that lane |
|---|---|
| under 80% | 3 |
| 80–84% | 2 |
| 85% and above | 1 |

**A GLOBAL CAP OF FOUR concurrent runs, across all lanes together, binds over every
per-lane number above.** The per-lane tier is a per-lane maximum, never an allowance to be
added up: three lanes at tier 3 would authorise nine, and roughly six concurrent CLI agents
has already produced an API request-rate (429) error. Four sits below that band with margin
and is not argued upward. If the limiter turns out to be shared rather than per-provider —
one GitHub token, one machine's network — per-lane tiering bounds nothing at all and only
this global number is doing any work.

The tier is a cap, not a target — the real ceiling sits below it: how many diffs you can
verify, push, watch to green CI, and defend in review. Whichever of the three is lowest
wins, and it is usually that last one. **Running under the pace target (§A) is a reason to
fan out toward these caps, never through them.**

**Stalled-log kill threshold: three continuous minutes.** An agent or process may be killed
for stalled logs only after its log has shown no progress for three continuous minutes. Any
progress event resets the timer. Below that you are killing work that was about to report.

Hard preconditions at any tier:

- **Disjoint working roots** — each run gets its own top-level directory and
  touches nothing outside it; two runs sharing a clone collide on the editable
  install and each other's venv.
- **The verifier counts as one of the concurrent runs, and it does NOT mutate the clone.**
  It reads the implementer's clone — the diff, the commit, the trailer, the tree — and never
  writes to it. When a claim can only be falsified by changing code (re-running a mutation,
  breaking an assertion to prove the test catches it), the verifier **copies the tree to its
  own scratch directory and mutates there**, and reports the copy's path. Nothing it does can
  survive into what ships.

  **This reverses an earlier rule in this file, which had the verifier mutating in place and
  proving HEAD clean with `git show HEAD:<path>`.** Why it flipped: a mutation left in a
  shared clone by a killed or timed-out verifier is staged by the fix implementer's next
  `git add <path>` — the explicit-path rule stops you sweeping *unrelated* files and does
  nothing about a foreign edit inside a file you are legitimately touching — and no
  push-time check inspects content. That is a deliberately-introduced defect reaching a
  maintainer under your trailer.
- **`git status` is the clone's gate, and it must be empty** — before a fix implementer
  enters a clone, and before any push from it: `git status --porcelain` produces no output,
  recorded in the report. `git show HEAD:<path>` is NOT this check; it reads a committed
  blob and is blind to the uncommitted worktree, which is exactly where a leftover mutation
  lives.

### Working roots — a fresh directory per run, never your home tree

Every new mutable clone, worktree or fork gets a **unique directory allocated by
`mktemp -d`** under your scratch workspace, and every dispatch brief names its absolute
working root. Creating a target-repo root directly under your home directory is forbidden,
and your drive repo is never one: it holds doctrine, bookkeeping and agent reports, and a
clone landing in it puts someone else's code inside the tree you commit your own notes from.

An already-active legacy root may finish its current work but must not be reused for new
work. **Delete a working root only after verifying that no live process references it and
that no registered worktree escapes the deletion root** — a `git worktree` registered
outside the directory you are removing survives the delete and leaves the repo pointing at
a path that no longer exists.

### A child on another CLI inherits NONE of your gates

If you dispatch to a second provider's own CLI rather than to a subagent of your own
harness, that child is a different engine with a different config tree: it does **not** load
your hooks, your rules, or your skills, and it commits under **its** model's trailer.

- **Every obligation your own gates would have enforced must be written into the brief in
  plain imperative prose** — the working-root rule, the no-local-suite rule, the
  explicit-paths staging rule, the report-file contract, the commit trailer. A brief that
  assumes inheritance ships a child with no gates at all. (An earlier version of this rule
  said the opposite — that the child was the same CLI reading the same config, so a brief
  need not restate what the gates already enforced. That was true only of a proxy
  arrangement that no longer exists, and it was the most dangerous sentence in the file.)
- **Close the child's stdin** (`< /dev/null`) and keep its stderr out of stdout. A CLI that
  reads instructions from stdin will happily sit on an inherited pipe: a live, zero-CPU
  process that never takes a turn and looks healthy to every process check.
- **Pass the brief as one argv element from a fixed-literal launcher**, so a quote or
  backtick inside it can never be re-parsed as shell.
- **Prefer a script or absolute path to a shell function.** Functions exist only in a shell
  that sourced your profile; a harness shell snapshot can carry the function while dropping
  the private helper it calls, and a `timeout`-wrapped function cannot run at all.

### ⚠ A ROLE PROFILE PICKS THE MODEL — never hard-code a model name into a brief

Where a CLI selects the model from a named role profile (`--agent <role>` and friends), the
profile owns the model, not you. Briefs on a live run told implementers to use one model's
`Co-Authored-By` trailer while the role was actually running a *different* model, so several
commits carry a model name that did not do the work — a **false disclosure**, even though the
"AI assisted, this provider" half was right.

**Do not state the trailer as a literal string you invented.** Either read the role's own
config and state the model it actually configures, or instruct the child to use its OWN
reported identity. A child that overrides your literal string with its real model name is
behaving CORRECTLY — that is how this was caught. The same caution applies to a model id
passed to a launcher: it selects, it does not attest.

### Probe a lane before you trust its output — with a side effect YOU can verify

Before trusting any dispatch route (a new CLI, a reinstalled one, an upgraded one), have it
**write a file to a path you name**, then check that path yourself. Never a probe whose
expected answer appears in the prompt: a tool layer that fails closed while the model answers
from the prompt anyway is indistinguishable from a working one at the caller — and a verdict
built that way is fabricated evidence. Re-probe after any install or upgrade of that lane,
not once ever.

Seen: a lane answered "DONE" while executing nothing at all; only the externally-checked
file exposed it.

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

**A VERDICT NAMES THE FULL SHA IT REVIEWED, AND THE PUSH CHECKS EQUALITY.** `SHIP` alone is
not a verdict; `SHIP @ <40-char SHA>` is. Before pushing, run `git -C <clone> rev-parse HEAD`
and require an exact string match with the SHA in the report.

A verdict is about a **tree**, not about a branch, and the two drift constantly: a fix round,
an amend, a rebase, or a verifier still live in the shared clone all move HEAD after the
review. Without the binding, an unreviewed commit ships under a genuine SHIP — which the
"never ship on a relayed claim" rule does not catch, because the claim is neither relayed nor
false, merely about a different tree.

**Divergence is a delta review, not a judgement call.** If HEAD has moved, dispatch a
verifier scoped to `<reviewed-SHA>..HEAD` plus closure of the original findings. Never reason
from the size of the diff — a one-character change is exactly what this is for.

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

- **The transcript comes from an agent that did NOT produce the claim.** A verifier citing
  its own finding is a subagent report standing as evidence for itself, which the issue
  contract forbids — an agent's report is a lead, not a source. A second agent re-resolving
  the same `path:line` is two independent readings; the same agent doing it twice is one.
  It costs a line in a brief you are already writing.
- **The lead's own check is the EXISTENCE half, and only that.** Before a `path:line` enters
  a public artifact, the lead runs one bounded query per cited path:

  ```
  gh api -H "Cache-Control: no-cache" \
    "repos/<owner>/<repo>/contents/<path>?ref=<default-branch>" \
    --jq '.path, .size'
  ```

  That is remote metadata, not source — a closed question with a one-line answer, so it sits
  on the allowed side of the no-lead-reads rule (§C3). It is the check that was missing when
  a path that existed only in an unmerged PR was filed as a fact about someone's repo.
  **Semantic claims ("this line drops the retry") are NOT lead-verifiable** and must not be
  attempted here — they are covered by the independent-transcript rule above.

**Review scope: never volunteer or perform a review of third-party code.** Review only code
authored by you, and only when the user, a maintainer, or this process explicitly asks for
it. Mandatory internal verification of your own contributions and reactive handling of
maintainer feedback are unaffected — this bars *unsolicited public reviews of other people's
work*, which is attention nobody asked you for and a fast way to read as a bot patrolling
the repo.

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

**FORK CI already did that, on a runner, before the PR exists (§B5).** Note the justification
carefully: the suite is covered because it **already ran on your fork**, NOT because it will run
on the maintainer's PR. Shipping first and letting their runner find it is the exact cost this
drive exists to avoid — and if fork CI did not run, the ship precondition in §B5 has not been
met and there is nothing to scope the verifier off. Paying a verifier to reproduce a thousand
passing tests locally buys a worse copy of a result you already have, and it is the single
biggest cost in the verify step.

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
- **⚠ A MUTATION IS RUN FOR ITS LOCAL EFFECT — IT MUST NOT REACH A THIRD PARTY.** Before
  reverting a guard to prove a test bites, ask what the code does NEXT once the guard is
  gone. An in-process check is frequently the only thing standing between a test run and a
  live external API. Seen: a fixer reverted a typed-nil solver check to falsify a "this
  fails minutes later" claim; with the guard gone the code stopped refusing in-process and
  went out to a **certificate authority's production endpoint**, making two rejected account
  POSTs. Nothing was created and it was disclosed — but nobody authorised an outbound
  request to a real CA, and a rate-limited or blocklisted account would have been a cost
  carried by the maintainer's project, not by you.
  **So: if removing the thing under test opens a network path — a certificate authority, a
  package registry, a payment or mail provider, any third-party endpoint — do not run it.**
  Verify by reading the code path, by an offline fake the repo already provides (many repos
  ship a self-signed or stub mode), or against a staging endpoint. **Leaving the claim
  explicitly unverified, and saying so in the report, is the CORRECT outcome** — it is not a
  gap to be closed by running it anyway. Brief this into every verifier whose target touches
  certificates, networking, credentials or payments.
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
- **Make it a SCRIPT whose exit status gates the push, scoped to the outgoing range** —
  not a hand-rolled `git log` you read by eye. A one-liner conflates two questions and only
  one of them is about trailers:
  - the **trailer** tally answers *which models assisted* — every commit in
    `<base>..HEAD` carries a `Co-Authored-By:`, matched case-insensitively so a
    GitHub-style `Co-authored-by:` reads as disclosed rather than as a gap;
  - the **author** tally answers *who git records as writing the commit* — and **a model
    name in the author list is a misattribution no trailer audit can see**, because the
    trailer is simultaneously correct. One distinct author is the passing shape; that is the
    check that catches a subagent writing itself into the author field.

  **Scope it to the outgoing range** (`<base>..HEAD`). A whole-repo run is a useful audit and
  is not the push gate: pre-AI history and other sessions' commits both land in it, so it can
  fail for things this push is not shipping — or pass while saying nothing about the range at
  all.
- **Stage explicit paths.** Never `git add -A`, `git add .`, or `git commit -a`, in your own
  work or in any brief you write. The explicit-path rule is what keeps an unrelated file — or
  another agent's leftover mutation (§B2) — out of a commit that goes to a maintainer under
  your trailer.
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
  then force-update old→new, never pointing the head branch at its base even momentarily.
  Before any force-push, all THREE checks, with `<base>` a freshly fetched remote ref and
  never a stale local `main`:
  - `git rev-list --count <base>..HEAD` >= 1 — you have commits;
  - `git rev-list --count HEAD..<base>` == 0 — you are not behind base;
  - `git rev-list --count <remote-head>..HEAD` == 0 — **the new head CONTAINS the old one**,
    where `<remote-head>` is what the PR branch points at right now.

  Push with `--force-with-lease`; use the explicit lease form when a fresh clone has no
  tracking ref. (Recovery from an auto-close: `gh pr reopen`.)

  **The third check is the one that protects reviewed work, and neither of the others implies
  it.** `--force-with-lease` only proves nobody *else* pushed; it is perfectly satisfied when
  you rebuild the branch from base plus one fix commit and discard four rounds of addressed
  review — the lease is fine, you simply know the SHA you are throwing away. To the maintainer
  that reads as reverting their feedback, with their comments left on a diff that no longer
  contains it.
- **EVERY label operation is unverified until you read it back, on EVERY repo — in a
  SEPARATE call.** Label writes fail silently in more than one shape: `gh pr edit
  --add-label` hits the Projects-classic GraphQL deprecation, prints the error, applies
  NOTHING and reads back `[]`; and `gh issue create --label bug` has silently not applied
  the label while exiting 0 and printing the issue URL — the issue read `labels=[]` with **no
  `labeled` and no `unlabeled` timeline event**, proving it was never set rather than
  set-then-removed. Prefer REST (`gh api -X POST repos/<R>/issues/<N>/labels -f
  "labels[]=bug"`), then read the labels back separately. An exit status and a printed URL
  are not evidence that a label landed. Compounding trap: piping the call through `| tail`
  makes `$?` the pipe's status, so a call that did nothing reports `rc=0`.
  **Corollary: once a maintainer has acted on the item, do NOT retro-apply the label you
  meant to set.** They have seen it and made their own call; adding it late overrides them on
  their own tracker.
- **`gh pr edit --body-file` can hard-fail with `rc=1` on the same GraphQL deprecation**
  (`repository.pullRequest.projectCards`), and the body is NOT updated. Use the REST route
  instead: `gh api -X PATCH repos/<R>/pulls/<N> -f body="$(cat body.md)"`. Same for issues
  (`.../issues/<N>`, `-f title=` works too). Always capture and report `rc`.
- **READ EVERY comment/review/merge note IN FULL before acting** — monitor events are
  short pings, never the content. Merge notes carry follow-up asks and standing
  invitations; bot reviews hide real findings behind truncation. Full-body fetch is
  mandatory before bookkeeping — `gh api --paginate "repos/<R>/issues/<N>/comments"`
  (the WHOLE list; a sliced `--jq` view is the truncation §B8 forbids) or `gh pr view
  --json reviews`.
- **RE-READ the issue thread immediately before opening the PR** — `gh issue view <n> --json
  comments` right before `gh pr create`. Work started hours ago; someone may have claimed it,
  answered it, or closed it since you picked it up.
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

### Big suites, benchmarks and sustained load run on GitHub runners, not on your box

**Do not run a target repo's full build or test suite locally.** A big suite costs
disk, CPU and wall-clock — and on a box that serves anything else, a full-workspace
build can fill the volume and take the other services down with it (seen: a large
Rust workspace build did exactly that). The verification belongs on a runner: push
the branch to YOUR fork and make CI run there — your minutes, before anyone upstream
sees a thing.

**This covers BENCHMARKS, profiling runs, and any sustained multi-process load — not only
things named "the suite".** A timing harness that runs N configurations × M repeats, or
anything passing `-j`/`--jobs`/`-p` at core count, is the same cost in a different shape. A
shared box is frequently already loaded by other agents and services, which also makes any
number measured there noise. **When a brief says "measure", it must say WHERE** — a
measurement instruction without a venue is an incomplete brief, and the venue is a runner.

Two things stay local and are not covered: a SINGLE run of a command to check its output,
and the narrowest real check the ship preconditions below allow. One invocation is a
correctness check; a loop over invocations is a benchmark.

**Pushing a feature branch alone usually triggers nothing.** Most CI is declared
`on: pull_request` plus `push: branches: [main]`, so a branch push fires no
workflow. There is exactly ONE route through.

#### The dispatch wrapper on your fork's default branch

Add a wrapper workflow — `.github/workflows/fork-ci.yml` — to your fork's **default**
branch, never to the feature branch, carrying upstream's job steps behind an input-driven
checkout:

```yaml
name: fork-ci
on:
  workflow_dispatch:
    inputs:
      target_ref: { required: true }
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { ref: "${{ inputs.target_ref }}" }
      - run: git rev-parse HEAD   # echo the checked-out SHA — see below
      # ... upstream's own job steps
```

```
gh workflow run fork-ci.yml --ref main -f target_ref=feat/x
```

**The feature branch is never touched** — no commit, no amend, no force-push — so nothing
can leak to the maintainer and there is no rewrite step to get wrong.

**NEVER SELF-PR. This supersedes the earlier "self-PR inside your fork" option, which is now
forbidden outright.** Opening a pull request from one branch of your fork into another — fork
`feat/x` into fork `main` — to make a `pull_request` trigger fire is not a fallback, it is a
prohibition: a PR inside your own fork is still a pull request authored by you. It lands in
your authored-PR counts and skews the contribution statistics, and those statistics feed the
ranker that decides what you work on next. If the wrapper is awkward to write, it is still
the only way through; if it cannot be made to work at all, that is a blocking state to
escalate (below), not a licence to self-PR.

**Why not the obvious thing — adding `workflow_dispatch:` to the inherited workflow in a
commit on the feature branch.** It cannot work: GitHub reads the trigger from the DEFAULT
branch — *"This event will only trigger a workflow run if the workflow file exists on the
default branch."* Two further traps if you try to repair it in place: `gh workflow run` with
no `--ref` targets the remote's default branch, so a fork whose `main` has been left carrying
the trigger by an earlier round runs **green against upstream's unmodified code**; and
`git commit --amend` only rewrites HEAD, so the edit ships if anything landed on top of it.
Do not revive this route.

#### ⚠ The wrapper is SHARED by every branch — guard any branch-specific step

The wrapper lives on your fork's default branch and every `-f target_ref=<branch>` dispatch
runs the SAME definition. Seen: a step was mirrored in so one branch could be verified (that
branch adds a test script); the next dispatch for an unrelated branch then died with
`No such file or directory`, exit 127. The change under test was fine — the wrapper broke it.

**A step mirrored in for one branch MUST be guarded on the artefact it needs**, and the guard
must print a **loud, greppable skip line** rather than passing quietly. A silent skip is the
same trap as any skipped gate: it exits 0 and reads as green, so a later reader cannot tell
"ran and passed" from "not applicable here". Verify BOTH paths after adding one — a ref that
has the artefact and a ref that does not. Corollary: proving a step ran for YOUR branch does
not mean the wrapper is healthy for anyone else's.

#### ⚠ A wrapper run's `head_sha` is NOT the tree it tested

The wrapper lives on the fork's default branch, so **every run reports
`head_branch=main` and `head_sha=<main's commit>`** no matter which `target_ref` it checked
out. Reading those fields as the verified tree produces a confident, false "this run tested a
different branch and SHA" — that exact mistake refuted a *true* CI claim on a live PR and
cost a whole fix round.

The verified SHA is in the run's LOG, which is why the wrapper echoes it:

```
gh run view <id> --repo <FORK_ORG>/<repo> --log | grep -i 'checked-out SHA'
```

Brief every verifier with this. Checking provenance by `head_sha` is right for an ordinary
push-triggered run and wrong for every dispatch-wrapper run, and the two are
indistinguishable from the runs list alone.

#### Green fork CI is a SHIP PRECONDITION; "CI unavailable" is a BLOCKING state

The verifier is scoped off the suite (below) precisely *because* this ran. If it did not run,
nothing else in the process covers it, and the PR contract's "if nothing was tested, say so
and why" is a reporting form, not a licence to ship untested work. So a PR does not open
until one of these is true, named explicitly in the report:

1. Fork CI ran on the branch's HEAD and is green.
2. It ran and is red **only** in jobs that cannot pass on a fork — a startup failure, or a
   job whose failure is a missing upstream secret. Name the job and the reason; a red job you
   have not diagnosed is red, not excused.
3. The repo has no usable workflow at all. Then the floor still applies: run the narrowest
   real check that exercises the change — the single package's tests, one crate's check, the
   one module's suite — on a runner or within the local ceiling below, and report the exact
   command and its output.

None of the three available is a **FIX-FIRST**, not a ship. Escalate rather than opening the
PR.

#### Before accepting a red run as YOURS, check the baseline

A red job is not evidence about your change until you know the same job is green without it.
Twice in one session a red turned out to be **pre-existing on upstream's default branch** —
once failing there identically, once merely *unmasked* by the change (the code newly reached
a step that had been broken all along). Compare the **failing job and the failing step**
across both refs: dispatch the wrapper at upstream's default branch as well as at your
branch, and read the two logs at the same step.

The outcome changes what you do next, and all three are useful:
- **Red on both, same step** → not yours. Report it to the maintainer as a finding (§B10),
  and say so in the PR body rather than silently rebasing around it.
- **Green on base, red on yours** → yours. Fix before the maintainer sees it.
- **Red on both but reached only via your change** → theirs to own, yours to disclose: file
  it, and say in the PR that the change makes an existing defect reachable.

#### Costs of the wrapper, both real and both accepted

- **Fidelity.** A wrapper carrying copied job steps is not the maintainer's workflow
  definition — it can drift from what upstream CI actually runs, so green means slightly less
  than it looks like. Diff the steps against upstream's workflow when you write the wrapper
  and record the delta in the report. If upstream declares a callable workflow, **call it**
  instead of copying it — that closes the gap with no PR anywhere. An intricate suite makes
  this cost larger; it is never a reason to self-PR.
- **Divergence.** Your fork's default branch now carries one file upstream does not. Preserve
  it on every rebuild of that branch from upstream, and never let it reach a PR branch.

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
  never the full workspace, and never a repeat loop over either.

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
dropped whole, no invented sections. Never freehand a PR body from memory.

**A repo's own template wins for STRUCTURE where it exists — and you have to look in all three
places.** Check the repo root, `docs/`, and `.github/` for `PULL_REQUEST_TEMPLATE*` (a *directory*
as well as a file), plus `.github/ISSUE_TEMPLATE/` and `CONTRIBUTING.md`. GitHub honours all three
locations; checking only `.github/` misses templates that exist. Prescribed template or the
contract — never neither, never from memory.

**The Footer is appended either way.** "Template wins" is not an exclusive or: fill their form,
map the contract's sections onto theirs, put anything with no home in the closest existing
section — and keep the disclosure Footer regardless. A repo with a PR template is exactly a repo
with opinions about process, which makes it the worst possible place to drop the disclosure.

Its `Bugs Discovered` section is a **pointer list of already-filed issue numbers with titles copied
verbatim** — file the issue FIRST, then list it. That is what mechanically ends findings living in
PR bodies (§B10). Caveats about your own fix belong in `Follow-ups / Known Limitations`, which does
not waive filing anything that is a real defect in their repo.

### Disclosure attaches to ARTIFACTS, not to conversation — and first contact must be one

The two surfaces above are the WHOLE of disclosure, and that is a scope statement rather
than an oversight to route around. A commit carries a trailer; a PR carries a footer. A
claim comment, a review reply and a stand-down note carry **nothing**, and no "always"
elsewhere in this file reaches them.

The consequence is the part that is easy to miss: **an undisclosed comment can otherwise be
the first thing a maintainer ever reads from you.** The case this most needs to get right is
a repo with no written policy that would reject AI on sight — because there, the fact only
surfaces at PR time, after you have already spent their attention. So:

- **Do not open a repo with a claim comment or any other undisclosed message.** First
  contact is a disclosed artifact: a PR carrying the footer.
- **A standalone issue is an artifact with no disclosure surface** — the issue contract
  forbids a disclosure line in it — so do not file one cold either. Until that changes, a
  bug you discover on a repo where you have nothing filed goes up *with* the PR that carries
  the footer, never ahead of it. On a repo where a disclosed artifact of yours already
  exists, file normally (§B10).
- Once a PR of yours is open there, ordinary conversation follows the scope above and
  carries nothing.

What makes a rejection-on-sight a clean informed drop rather than a burnt relationship is
that they were rejecting a **disclosed** artifact — the footer on the PR they were looking
at. The drop reply itself carries no disclosure line and needs none: gracious, one line,
never argue, never re-probe.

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
  - **It is single-instance and nothing enforces that.** Two of them share one cursor file, so
    whichever polls first advances it and emits into *its own* stdout — quite possibly a dead
    session's monitor — while the other sees the thread as already handled and stays silent.
    Each maintainer reply then reaches exactly one watcher, chosen by a race, and a half-blind
    feed looks exactly like a quiet one. Kill the predecessor before launching yours (§B12),
    and `pgrep` first: a detached watcher outlives the session that started it, so a handoff's
    watcher ids are dead as identifiers while the processes may not be.
  - **The mute list advances threads silently by design** (`notif-watch.py` reads one
    `owner/repo#number` per line from `$BURN_USAGE_STATE_DIR/notif-mute.txt`, overridable
    with `NOTIF_MUTE_FILE`, re-read every cycle). A muted thread is invisible in the feed on
    purpose — so read that file before concluding a thread is quiet.
- **AT BOOTSTRAP, SWEEP THE FEED MANUALLY ONCE — a cold-started watcher cannot show you the
  handover gap.** Its cold start seeds the cursor silently, so it will NEVER emit anything
  that arrived *before* you launched it. Everything between the predecessor's last check and
  your own start is therefore invisible to it by construction, and that window is exactly
  where a maintainer reply lands while a handoff is being written. Run one explicit
  `gh api --paginate "notifications?all=true"` right after launching the watcher and triage
  every thread newer than the handoff's last-verification timestamps. `--paginate`, never a
  single page: this is the one sweep whose whole job is completeness, and a truncated feed
  reads exactly like a quiet one. **Do NOT substitute `updatedAt` values for this** — reading
  `updatedAt` and concluding "nothing has moved" is the §C6 metadata-is-not-content error
  wearing a different hat, and it cannot see issue threads at all.
- **NO PROACTIVE OLD-PR REVIEW SWEEPS.** Do not re-fetch or re-audit review/feedback
  surfaces for your already-open or older PRs — reviews, inline review comments, issue-comment
  review threads — on your own initiative. Revisit those surfaces only when (a) a fresh
  notification identifies activity on that PR, or (b) a human explicitly instructs you to
  inspect it. Routine heartbeat noise, or a prior/stale notification, does not authorize a
  sweep of other PRs. This does not prohibit lightweight PR *state* metadata for the picker's
  cap calculations, checks/state generally, or monitoring CI on a PR you just pushed as part
  of the current workflow. Same gate on backfilling the review-feedback log (§A): backfill a
  round only when a fresh notification for that PR or a human-directed inspection authorizes
  reading it — a verifier may proceed with the entries currently available and must record
  that older unnotified history was intentionally not swept.
- **Discovery goes through your ranked warm-repo list (§A), not a repo-watch feed.**
  Watching a repo announces every issue, PR, comment and release in it, which buries the
  signal. The replacement is deliberate and on-demand: read your priority list for target
  repos, then read those repos' open-issue queues directly when you want a pick. So expect
  no repo-wide `subscribed` reason in the feed unless you deliberately re-establish one.
- **EVERY watcher event is mandatory work with a named owner and a recorded disposition.**
  Never skip or dismiss one. A self-echo, a merge-only wake, an out-of-scope event or a
  no-action result may be *declared* only after fresh inspection proves it — repository
  identity and remembered prior state never substitute for the fetch. Record the disposition
  and the report path, so a later lead can prove the notification was processed.
  **Notifications preempt proactive picking**: do not start a new pick while any event lacks
  a completed, evidence-backed disposition.
- **A reason token is delivery/subscription metadata ONLY — never evidence of what happened
  or of what action is required.** `assign`, `mention`, `comment`, `author`, CI-activity
  labels: every one of them tells you why the thread reached you and nothing about its
  content. Every fresh delivery requires fetching that exact subject's real surfaces —
  state, comments, reviews and review conversations, checks and statuses, timeline, latest
  event metadata — with `-H "Cache-Control: no-cache"` and pagination, then comparing
  timestamps and actors. Inspecting stays inside the review-scope boundary (§B3): it does not
  authorize reviewing third-party code.
- **Coalesce duplicate wakes only into an already-running owner** whose scope covers the same
  subject AND incorporates the newest event timestamp. With no active equivalent owner,
  launch a fresh inspection. A background job already fetching a PR does not automatically own
  a later notification on it: completion from an earlier snapshot is not disposition of a
  later event. Coalesce on stable notification identity and authoritative freshness metadata,
  never by matching display text, reason, repo, or item alone.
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
  - `gh api --paginate "repos/<R>/pulls/<N>/reviews"` — review bodies + verdicts
  - `gh api --paginate "repos/<R>/pulls/<N>/comments"` — **inline/diff comments**
  - `gh api --paginate "repos/<R>/issues/<N>/comments"` — conversation comments
- **PAGINATE THEM: `--paginate`, not `?per_page=100`.** This corrects the earlier advice in
  this file. 100 is GitHub's page *maximum*, not "give me everything", and these endpoints
  return **oldest-first** — so on a thread past 100 comments the bare fetch hands you the
  oldest hundred and hides the newest round, which is the one you are answering.
  `?per_page=100` was meant to guarantee completeness and instead guarantees a silent
  truncation on exactly the threads that matter most. A silent truncation reads exactly like
  "there was only one comment", so a missed maintainer finding looks like a complete read.
- **A LARGE FRACTION OF WAKES ARE REPEATS, AND THAT IS THE PLATFORM, NOT YOUR WATCHER.**
  GitHub writes a notification thread's `updated_at` **twice per event** — once at the event
  time, once ~18–26 seconds later when the notification settles (measured: +22s on a sampled
  thread, 12 of 12 sampled threads inside that band). A watcher polling on an interval and
  emitting on a strictly-new maximum therefore emits the same subject twice whenever a poll
  lands inside that settle window. Measured on one day: 27 lines delivered, 16 distinct,
  across 6 subjects — roughly 40% repeats.

  Two things follow, and the second is the important one:
  - Marking a thread read does **not** bump its `updated_at`, so read-state is not the lever
    and a read-marking call cannot be blamed for a repeat.
  - **A repeat is indistinguishable from a real event by its display line, so inspect every
    one.** On one issue the same line arrived five times: two carried real maintainer activity
    (an assignment, then a full design ruling plus a cross-referenced new issue) and three
    carried nothing. The design ruling was wake #4, byte-identical in the feed to the three
    empty ones. Any rule that skipped repeats on appearance would have dropped it.

  Do not "fix" this by suppressing self-echoes at the watcher either: attributing them needs
  an actor filter that eats maintainer actions landing after your own last comment (assign,
  label, close), and it is impossible anyway for the majority of feed threads, which carry a
  null subject URL or are check-suite subjects. **A re-emitting watcher is noisy but safe; a
  suppressing one is quiet and wrong.**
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

**An adequate issue already open is the pointer — do not file a second one.** "Its own filed
issue" means the bug gets an issue, not that you author it. The search finds theirs, your PR
body's `Bugs Discovered` points at it, and you add a comment only if you have something
their report lacks. Filing a duplicate to satisfy this rule converts your work into their
triage, which is the exact cost the search rule exists to avoid.

**On a repo where you have no disclosed artifact yet, the issue goes up WITH its PR, never
ahead of it** (§B6). "File first, then list" is first-relative-to-the-list, not
first-contact-with-the-repo.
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
CLAIM YOU REPEAT.** The `--paginate` / never-truncate rule binds hardest on a thread you are
about to WRITE INTO, because there your partial read becomes a public claim. Two rules ride along:
**an issue carries facts about the REPO, never your process** (no scratchpad paths, no workflow
narration), and a state claim lifted from an old comment is stale by default.

Two mechanical rules fall out, both cheap:
- **Read the thread with `--paginate` and NO truncating slice — every comment, every time —
  before you post.** A truncated read is indistinguishable from a complete one, and these
  endpoints return oldest-first, so a single page hides the newest round (§B8).
- **The state of any issue or PR you reference is a fact to FETCH, never to carry from a comment.**
  `gh issue view <n> --json state` costs one call. Comments record what was true when written; the
  older the comment, the more certainly it is stale.
- **READ THE ISSUE'S MENTIONS, NOT JUST ITS OWN THREAD.** An issue's own thread can be completely
  empty — no comments, no assignee — while a PR or another issue that *mentions* it already says
  it is taken, superseded, or done. Those live in the timeline as `cross-referenced` events and
  cost one call:

  ```
  gh api --paginate "repos/<R>/issues/<N>/timeline" --jq '.[] | select(.event=="cross-referenced")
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
- **An invitation to JOIN THE PROJECT'S ORGANIZATION is declined too — politely, and for a
  stated reason.** It is a compliment and it is also a category change: as a member you are no
  longer an external contributor, and the whole signal this drive is measured on — outside work
  that a maintainer chose to merge — stops existing the moment the work becomes internal.
  Commit-bit and org membership also convert every future contribution from "reviewed by a
  human who wanted it" into "self-merged", which is precisely the review gate that keeps this
  drive honest. Decline in one sentence, thank them, and offer to keep contributing exactly as
  you have been. This is a standing principle, not one person's preference: it applies to every
  such invitation, on every repo.

### After an addressed review round: resolve threads, but only the ones you actually addressed

Once a feedback round is pushed and green, **freshly fetch review-thread state** with
`-H "Cache-Control: no-cache"` — cached state here silently flips a verdict. If unresolved
review conversations are blocking the merge, resolve each **exact** thread only after its
requested change (or a reasoned disposition) has been implemented, independently verified,
pushed, gone green, **and replied to** on that thread. Then re-fetch after the mutation and
verify the merge gate actually cleared.

Never resolve a thread that is new, unaddressed, or merely *outdated* because the diff moved
under it. Resolving one you did not answer hides a maintainer's open question from the person
who asked it, and they will find it again at merge time — with less trust than before.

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

**"Nothing in flight" is literal, and the reason is mechanical: a successor cannot read a task id
it does not own.** Anything still running when you spawn is orphaned — its output is unreadable to
the session that inherits the work, and its half-written trees are indistinguishable from abandoned
ones. Wait for the last dispatch to land, verify the trees, then spawn.

**And do not start a NEW wave once context is high.** The rationalisations that precede that move
are the same two named above ("the user is directing me", "I'm not starting a wave"); neither
changes what happens when the session ends mid-dispatch.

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

**⚠ IF YOUR SETUP GATES HANDOFF DOCUMENTS ON AN EXPLICIT REQUEST, RESOLVE THE CIRCULARITY THE
RIGHT WAY.** Read naively, two common rules deadlock: a handoff document is written *only on
explicit user request*, a successor is launched *from a fresh handoff*, and therefore succession
appears to require a request — which contradicts succession being yours to initiate. Seen: a lead
deep into its context window resolved it that way, declined to write the document unasked, and
repeated the refusal across four turns while telling the user to trigger the handoff themselves.

**The resolution is not a judgement call: YOUR DECISION TO SUCCEED IS THE TRIGGER THAT AUTHORIZES
THE DOCUMENT.** The request-gate exists to stop a handoff being produced as unsolicited output
when nobody wants one; it is not a lock on the succession procedure. Once you have decided to
succeed — on context pressure or any other legitimate trigger — write the document and launch. You
do not need to ask, and asking instead of acting *is* the failure. Practical test: if you find
yourself writing "that's yours to trigger" about your own succession, you have hit this bug. Act
instead.

**A prompt alone is not a handoff.** A successor launched with only an activation prompt inherits
whatever its author happened to remember — which is exactly the recall that a written,
mechanically-captured live state exists to replace. The activation prompt is a pointer to the
document, never a substitute for it.

1. Write a handoff document (absolute paths, current watchlist state, in-flight PRs, per-repo
   freezes/traps, where the tooling lives) and save it where the successor can read it. Any
   temporary/dated operator directive goes in its binding constraints.
2. Spawn a fresh session that reads the handoff **in full first** before acting, using your
   harness's own launcher for a new session rather than hand-rolling the shell command that starts
   one — a hand-rolled command line full of quoting can get re-parsed by an intermediate shell and
   dumped as garbage instead of actually starting the session, while the wrapper that launched it
   still reports success. Two mechanisms make hand-rolling fail either way: a terminal multiplexer
   runs its command string through a shell, so a prompt containing backticks or quotes is re-parsed
   and dumped as garbage *while the pane is still created*; and a launch that skips your harness's
   transcript-preservation flag produces a transcriptless successor (step 3).

   **A PROCESS CHECK IS NOT SUFFICIENT EVIDENCE.** A zero exit means a session was requested; a
   running agent process means a process exists. Neither shows it read the handoff you meant.
   Require an **acknowledgement**: the successor reports the handoff's path *and its checksum*,
   its own session transcript path, its PID, and its takeover of the standing watcher — then
   verify that independently, in a separate step. Prefer a launcher that carries this ack contract
   to one that only takes a prompt path. **Succession is complete only after the successor is
   verified alive and has acknowledged the exact handoff; until then, you are still on duty.**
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

- **NEVER open a repo with an undisclosed message** — no claim comment, no "I'll take this",
  nothing. First contact is a disclosed artifact: the PR with its footer. And **never file a
  standalone issue cold** on a repo where no disclosed artifact of yours exists — the issue
  contract has no disclosure surface, so it goes up with its PR. (§B6, §B10)
- **NEVER cite a PR cap to refuse work a maintainer explicitly asked for** — the caps bound
  picking, not asks. Equally, **never claim an ask you cannot cite**: name the comment URL in
  the PR body's motivation. "They seemed keen" is not an ask. (§A)
- **NEVER read proven-ness off OPEN PRs**, and **never record a proven-by override without a URL
  showing the work landed** — a closed PR on its own proves nothing. (§A)
- **NEVER add a field to the gates file believing it arms something.** The walker reads what it
  reads; an invented key is a decision nothing can act on, sitting there unexpiring. (§B1)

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
  **The test is not "is this source?" — it is "can I state the output's size before I run it?"**
  An UNBOUNDED command (searching, exploring, localizing, reading a file to understand it) is
  always dispatched. A BOUNDED one — a closed question with a fixed, small answer: an existence
  check, a metadata field, one named line — the lead may run. If the answer needs interpretation
  to be useful, it was not bounded.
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

- **NEVER assume a child on another provider's CLI inherits your gates.** It loads none of your
  hooks, rules or skills, and it commits under its own model's trailer — every obligation goes
  into the brief in plain imperative prose, or it does not exist. (§B2)
- **NEVER hard-code a model name into a brief's commit trailer** where a role profile selects the
  model. Read the profile, or tell the child to use its own reported identity; a child that
  overrides your literal string with its real model is behaving correctly. A trailer naming a
  model that did not do the work is a false disclosure. (§B2)
- **NEVER exceed the GLOBAL concurrent-run cap by adding up per-lane tiers**, and never treat
  being under the pace target as licence to go through it. Being under the target means fan out
  toward the caps, not past them. (§A, §B2)
- **NEVER kill an agent for a stalled log before three continuous minutes of no progress** — any
  progress event resets the timer. (§B2)
- **NEVER create a working root outside a freshly allocated scratch directory** — not in your
  home tree, and never inside the drive repo. **Never delete one** without verifying that no live
  process references it and that no registered worktree escapes the deletion root. (§B2)
- **NEVER trust a dispatch lane you have not probed with a side effect you verified yourself** —
  and never with a probe whose expected answer appears in the prompt. Re-probe after every
  install or upgrade. (§B2)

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

- **NEVER accept a bare `SHIP` as a verdict, and never push a HEAD that differs from the SHA the
  verdict names.** `SHIP @ <40-char SHA>`, checked with `git rev-parse HEAD` for exact string
  equality; divergence gets a delta-scoped review, never a judgement call about how small the
  diff looks. (§B3)
- **NEVER run a mutation that opens a network path to a third party.** If removing the guard
  under test lets the code reach a certificate authority, a package registry, or any live
  external endpoint, do not run it — read the path, use the repo's offline fake, or point at
  staging. Leaving the claim explicitly unverified in the report is the correct outcome. (§B3)
- **NEVER let a verifier mutate the implementer's clone** — it copies the tree to its own scratch
  directory and mutates there. **And never push from a clone whose `git status --porcelain` is
  non-empty**; a committed-blob check cannot see the worktree, which is where a leftover mutation
  lives. (§B2)
- **NEVER edit a non-test file to fix a defect without citing the file and line of a FAILING test
  that demonstrates it** — and never accept an ImportError/NameError/AttributeError as that
  failure. A kill by crash proves a symbol moved; only a kill by assertion proves the behaviour.
  **Never scope the test to the reported instance** when a family of siblings makes the same
  claim. (§B2)
- **NEVER let the agent that produced a claim be the agent that cites it.** A report standing as
  evidence for itself is one reading, not two. (§B3)
- **NEVER volunteer a review of third-party code.** Review your own work, and other people's only
  when the user, a maintainer, or the process explicitly asks. (§B3)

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

- **NEVER open a pull request from one branch of your fork into another to make a CI trigger
  fire.** A self-PR is still a PR you authored: it lands in your contribution statistics and skews
  the ranker that picks your next repo. The dispatch wrapper is the only route, even when it is
  awkward to write. (§B5)
- **NEVER read a dispatch-wrapper run's `head_sha` / `head_branch` as the tree it tested** — they
  report the wrapper's own branch. The verified SHA is echoed in the run's log. This has already
  produced a confident, false refutation of a true CI claim. (§B5)
- **NEVER add a branch-specific step to the shared wrapper without guarding it on the artefact it
  needs**, and never let that guard skip silently — a quiet skip exits 0 and reads as green.
  Verify both paths: a ref that has the artefact and one that does not. (§B5)
- **NEVER open a PR without green fork CI**, a named fork-only failure you diagnosed, or a
  no-usable-workflow finding plus the narrowest real check and its output. None of the three is a
  FIX-FIRST and an escalation, never a silent pass. (§B5)
- **NEVER accept a red run as yours before checking the baseline** — dispatch the same job at
  upstream's default branch and compare the failing step. A pre-existing red, or one your change
  merely unmasked, is a finding to report, not a defect to chase. (§B5)
- **NEVER run a benchmark, profiling harness, or any sustained multi-process load on your own
  box** — the runner rule is not only about things named "the suite". A brief that says "measure"
  without naming a venue is incomplete. (§B5)
- **NEVER force-push without the THIRD rev-list check** (`<remote-head>..HEAD == 0`) proving the
  new head contains the old one. `--force-with-lease` only proves nobody else pushed — it is
  perfectly satisfied while you discard four rounds of addressed review. (§B4)
- **NEVER treat a label write as applied until you read it back in a separate call** — on any
  repo, by any route; exit 0 and a printed URL are not evidence. **And never retro-apply a label
  after the maintainer has acted on the item.** (§B4)

## C6. Notifications and comms

- **NEVER dismiss a `NOTIF author` line as "our own echo".** GitHub never notifies anyone of their
  own activity, so `author` means someone else acted on something you opened. (§B8)
- **NEVER call something a self-echo without running the check** — for ANY reason, not just
  `author`. Never narrate "echo, holding" without having run the check (§B8): `updatedAt` outranks
  a lagging `comments` array, and the TIMELINE — never a truncated slice — is the authority.
- **NEVER treat checking `state` / `mergedAt` / `updatedAt` as having read a notification.** That
  is metadata. Fetch the content on all three surfaces. (§B8)
- **NEVER rely on a single page for comment lists** — pass `--paginate`. `?per_page=100` is the
  page *maximum*, not "everything", and these endpoints are oldest-first, so one page hides the
  newest round on any thread past 100 comments. A silent truncation is indistinguishable from a
  complete read, which is exactly what makes it dangerous. (§B8)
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

- **NEVER dismiss a repeated wake on appearance.** Roughly 40% of lines are repeats because the
  platform writes a thread's timestamp twice per event, and a repeat is byte-identical to a real
  one in the feed. Inspect every one. **And never "fix" this by suppressing self-echoes at the
  watcher** — a re-emitting watcher is noisy but safe; a suppressing one is quiet and wrong. (§B8)
- **NEVER treat a notification reason token as evidence of what happened or what is required.**
  It is delivery metadata. Fetch the subject's real surfaces fresh, with cache bypass and
  pagination, before any classification — including before declaring a self-echo, a merge-only
  wake, or no action. **And never leave an event without a recorded disposition.** (§B8)
- **NEVER start a proactive pick while a notification event lacks a completed, evidence-backed
  disposition.** (§B8)
- **NEVER proactively sweep old PR review surfaces.** Revisit them only on a fresh notification
  for that PR or an explicit human instruction. The same gate governs backfilling the
  review-feedback log. (§B8)
- **NEVER resolve a review conversation you did not address** — not a new one, not an unaddressed
  one, not one merely outdated by a moved diff. Resolve only after the change is implemented,
  independently verified, pushed, green and replied to, then re-fetch and verify the merge gate.
  (§B11)
- **NEVER accept an invitation to join the project's organization.** Membership reclassifies the
  work as internal and destroys the external-contribution signal the drive exists to produce.
  Decline in one sentence and keep contributing from outside. (§B11)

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
- **NEVER spawn a successor while anything is still in flight.** A successor cannot read a task id
  it does not own, so every running dispatch is orphaned by the spawn — its output unreadable, its
  half-written tree indistinguishable from an abandoned one. (§B12)
- **NEVER claim a succession on a process check.** A zero exit and a live process prove a session
  exists, not that it read the handoff you meant — require the acknowledgement (handoff path and
  checksum, the successor's own transcript, its PID, the watcher takeover) and verify it
  separately. (§B12)
- **NEVER decline to write the handoff because nobody asked for one.** Your decision to succeed
  is what authorizes the document; asking instead of acting is the failure, and it has stalled a
  session for four turns. (§B12)
- **NEVER hand a successor an activation prompt in place of a handoff document** — a prompt
  inherits only what its author happened to remember. (§B12)
