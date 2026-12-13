# show-me-your-work — Changelog

## Unreleased — synced to cursor/plugins pstack @ c6a1d76

- Dropped the pointer to the Subagents section of `poteto-mode`, which is not vendored.
- Took upstream's wording. Upstream now wants the final reviewer on "another vendor's model"; Claude Code offers only Claude models, so it's `fable` for Opus work, otherwise `opus`, and the reviewer says it shares the family (same rule as arena).

## v1.2.0 — 2026-10-29

- Log text follows `~/.claude/skills/unslop/SKILL.md` by path; `unslop` is user-invoked and cannot be loaded as a skill.

## v1.1.0 — 2026-10-22

- Changed to model-invoked (removed `disable-model-invocation: true`). Claude auto-invokes during autonomous or long-running work to maintain a decision trail.
