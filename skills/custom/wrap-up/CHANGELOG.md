# wrap-up — Changelog

## Unreleased

- Step 1 offers `/no-comments` first, so comments are stripped before any review reads the diff. It is user-invoked, so a menu pick runs it by reading its SKILL.md path.

## v1.2.0 — 2026-10-29

- Step 5 tells the user to type `/retro` instead of invoking it. `retro` is user-invoked, so the agent cannot start it.

## v1.1.0 — 2026-10-21

Updated 5-step session close-out:

1. Skill menu — scrutinize, security-review, management-talk, shipping-and-launch
2. Tracker sync — check feature-tracker for stale pages
3. Blast-radius check — run /blast-radius on significant changes
4. PR — delegates to /pr
5. Suggest retro — offer /retro for session improvements
