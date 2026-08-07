# <owner/repo> — reference notes

last-verified: <YYYY-MM-DD>

One file per repo that has proven active (plus a pending file for one-PR probes
still awaiting a response). Read it BEFORE opening anything in the repo.

## Status
- Relationship: <proven | unproven probe | frozen | dropped> — <one line why>
- Our PRs: open <n> (#…), merged <n>
- Freeze/boundary: <none, or the maintainer's exact ask and its date>

## Traps and gates
- <base branch, gate commands from `.github/workflows/`, CI quirks, .gitignore
  traps, toolchain version — anything an implementer brief must carry>

## Notes
- <AI-policy stance, response latency, what they reward in review, queue health>

Rules:
- Update `last-verified:` on fresh activity. An entry older than ~30 days is a
  hypothesis — re-verify before investing (recent commits,
  `gh search prs --repo <owner/repo> --merged --limit 5`).
- A repo gone quiet is NOTED, never deleted — negative knowledge is knowledge.
- Every clock time comes from an API field or log line, copied as UTC with a
  `Z` suffix. Not worth fetching → record the date only, never a guessed time.
