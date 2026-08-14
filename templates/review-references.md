# review-references

One short entry per maintainer feedback round on your PRs **or issues** — a
CHANGES_REQUESTED review, a load-bearing comment (a correction, a constraint,
a "next time" note), or a nitpick (they are a way to improve) — the failure
and the learning point, no narration. Newest first.

**When the verifier reads this: AFTER its independent review, never before.**
`SKILL.md` (§A, the self-learning loop, and §B3) sets that order and this file
does not override it — the unaided verdict goes into the report first, then the
entries here are checked against the diff and the outcome is APPENDED. Reading
the log first anchors the reviewer to past failures: it finds the old problem
and misses the new one.

Keep entries for misses you have since fixed — negative knowledge is
knowledge, and a deleted entry is a lesson you will pay for twice.

**Backfilling is gated the same way re-reading old feedback is** (§B8): fill in a
round when a fresh notification for that PR, or a human-directed inspection,
authorizes reading it — not by sweeping a repo's whole feedback history on your
own initiative. A verifier may proceed with the entries currently available, and
records that older unnotified history was intentionally not swept.

## Format

```
## <owner/repo>#<PR> — <date> (<one-line context>)
- Asked: <what the maintainer requested>
- Miss: <what you shipped wrong; "—" when the entry records THEIR framing>
- Lesson: <the check that would have caught it>
```

## Example entries (invented)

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
