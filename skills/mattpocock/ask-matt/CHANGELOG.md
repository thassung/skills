# ask-matt — Changelog

## Unreleased

- Main flow explains `/no-comments` (before review, offered first by `/wrap-up`), `/why`, and the ADR rule in `domain-modeling`.
- Main flow explains the definition of done: settled in grilling and approved by the user, recorded by to-spec and to-tickets, and checked by the independent verifier in implement-spec and orchestrator.

## v1.3.0 — 2026-11-26

- "Pick a mode" no longer sends every new feature to rebuild: a feature that plugs into an existing seam is surgical.

## v1.2.0 — 2026-11-23

- Added `/orchestrator` as a third way to work tickets after `/to-tickets`, next to `/implement` and `/implement-spec`, and noted its review cadence in the closing paragraph.

## v1.1.0 — 2026-11-18

- Added "Anything not named above": the router reads every deployed `~/.claude/skills/*/SKILL.md` frontmatter, user-invoked ones included, so it can recommend skills the map doesn't name (pstack, osmani, thananon, custom). `scripts/validate.py` checks the section stays.

## v1.0.0 — 2026-10-28

- Added a "Pick a mode" section: maps flows to `/mode surgical` and `/mode rebuild`, documents `/mode default`, and tells the router to name and offer the fitting mode when it routes.
