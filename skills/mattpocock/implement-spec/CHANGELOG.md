# implement-spec — Changelog

## Unreleased

- Synced to upstream main (349eb10): fresh-context subagents, and upstream's PR-body rewrite and review-report comment land in our step 9, after the definition-of-done Verify.
- New step 8: `definition-of-done` Verify. An independent verifier checks the spec's Definition of Done on base and head. A FAIL goes back to an implementer, and a NOT RUN goes to the user. Steps 8 and 9 became 9 and 10.

## v1.0.0 — 2026-11-18

- Step 5 now has the orchestrator read each implementer's report for lines that ask for the user's call or say something wasn't verified, and put each to the user before the ticket counts as resolved. Backported from the deployed copy, where it was edited on 2026-11-03.
