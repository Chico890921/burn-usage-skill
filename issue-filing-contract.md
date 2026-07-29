# Issue Filing Contract

Set by the user, verbatim below. Governs what you write when filing a new issue —
including bugs surfaced under the PR Report Contract's `Bugs Discovered` section
(`pr-report-contract.md`, same directory).

Do not paraphrase, reorder, or "improve" the contract when applying it.

---

Governs what an agent writes when filing a new issue — including bugs surfaced under the PR Report Contract's `Bugs Discovered` section.

**Rules** (same tag system as the PR Report Contract)
1. Section order is fixed — don't reorder, rename, or merge sections.
2. `required` sections always appear, even when the answer is "none" — state that explicitly, don't skip the section.
3. `optional` sections can be dropped entirely if they don't apply. No placeholder, no empty header.
4. `conditional` sections must always be checked, but drop entirely — header included — if the condition isn't met.
5. No new sections. Once a section is included, its internal format is fixed.
6. If the repo already has its own issue template (`.github/ISSUE_TEMPLATE`, `CONTRIBUTING.md`, etc.), use that instead — this contract only applies when no prescribed format exists. No freeforming either way: prescribed template or this one, never neither.

---

## Title `required`
One line, plain language, no ticket-speak, no trailing punctuation. This is the exact string that gets pasted verbatim into a PR's `Bugs Discovered` section — it has to stand on its own, readable with zero other context.

## Description `required`
Observed behavior only — what's actually wrong. Not the fix, not a hypothesis.

## Expected Behavior `required`
What should happen instead.

## Reproduction Steps `conditional`
Numbered steps to trigger it. Drop entirely if not reliably reproducible — note that in Description instead of writing partial steps here.

## Environment / Context `optional`
Version, OS, config, or data conditions — only if they matter to reproducing or understanding the bug.

## Discovered During `required`
Reference to the PR/task/session that surfaced this (link or ID). This is what lets anyone trace the issue back to the work that found it.

## Suggested Fix `optional`
A hypothesis or pointer, clearly marked as unverified. Doesn't replace Description.

---

### Example (filled in)

**Title**
Retry counter not reset after a successful upload

**Description**
After a successful upload following prior failed attempts, the retry counter stays at its last value instead of resetting to 0. The next failure on that item starts backoff from the stale count.

**Expected Behavior**
Retry counter resets to 0 immediately after any successful upload.

**Reproduction Steps**
1. Force 2 failed upload attempts on the same item
2. Let the 3rd attempt succeed
3. Force another failure on the same item
4. Observe backoff timing starts from attempt 3, not attempt 1

**Discovered During**
PR #217 — sync worker backoff fix

---

## Notes on applying it here

- **Rule 6 means CHECK for a template first, every time**: `.github/ISSUE_TEMPLATE/` (and its
  `config.yml`), `CONTRIBUTING.md`. Prescribed template or this contract, never neither, never
  freeform.
- **`Title` is load-bearing** — it is pasted verbatim into `Bugs Discovered`, so it must read
  standalone. Write it last, after Description, once you know what the bug actually is.
- **`Description` is observed behavior ONLY.** Cause, mechanism and "I think it's X" go in
  `Suggested Fix`, marked unverified. A mechanism you actually proved is still not Description —
  Description is what's wrong, not why.
- **`Reproduction Steps` is `conditional`, and an intermittent bug usually fails the condition** —
  drop the section and say so in Description (e.g. "1 failure in 10 runs of the file alone"),
  rather than writing steps that don't reliably trigger it.
- **`Discovered During` is required even when the issue predates any PR** — cite the session or the
  work that surfaced it.
- **No disclosure line in an issue, ever** (see the paired skill file's §C1) — the only two
  disclosure surfaces remain the PR footer and the commit trailer. This contract has no Footer
  section, unlike the PR one.
- **Verify every cited path against their DEFAULT BRANCH before filing** —
  `gh api "repos/<R>/contents/<path>?ref=<default>"`, one call. **A file that exists only in your
  own unmerged PR is not a fact about their tree.** (Seen: an issue named a test file that existed
  only in an open, unmerged PR, as though it were already on the default branch. The maintainer's
  first reply was that the file didn't exist — the underlying defect was still real, but the
  specific citation wasn't, and a wrong cite makes every other claim in the issue cheaper. Same
  caution applies to line numbers: they drift.)
- **An agent's report is a lead, not a source.** Anything you lift from a subagent — especially
  from its `CONCERNS` — gets re-verified with your own command before it enters an issue body.
  (Seen twice: a filed issue carried a false specific sourced from a subagent's report — a path
  that existed only in unmerged work, and an "N modules import X" claim that no module actually
  matched. Both were one cheap command from being caught before filing.)
- **The filing rule (§B10 in the paired skill file) still decides WHETHER to file**; this contract
  only decides the shape.
