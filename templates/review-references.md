# review-references

One short entry per maintainer feedback round on your PRs — a
CHANGES_REQUESTED review, a load-bearing comment (a correction, a constraint,
a "next time" note), or a nitpick (they are a way to improve) — the failure
and the learning point, no narration. The verifier reads the repo's entries
before verifying; entries are its recurrence checks. Newest first.

Keep entries for misses you have since fixed — negative knowledge is
knowledge, and a deleted entry is a lesson you will pay for twice.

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
