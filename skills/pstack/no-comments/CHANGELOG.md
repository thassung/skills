# no-comments — Changelog

## Unreleased

- Vendored from cursor/plugins pstack @ c6a1d76 with Claude Code adaptations: `Agent`, not `Task`; the poteto-mode reasoning-level pointer dropped; `/why` read from `~/.claude/skills/why/SKILL.md` (user-invoked skills can't be loaded through the Skill tool); `/architect`, which is not vendored, replaced by a sketch that escalates per `surgical.md` in surgical mode.
- Scope defaults to `git diff -W` (whole changed functions plus the comment block above), so a stale comment on an untouched line next to changed code is reviewed.
- Keeps follow the Comments and names section of the `mode` skill, which adds one kind to upstream's list: a reason for a non-obvious choice in our own code that no name can carry, with the condition that would undo it.
- Comment-only: every code change, renames included, is a proposal in the report. A comment that explains a proposed fix stays until the fix lands.
- Tool directives (lint, type-checker, compiler, bundler suppressions) stay; a correctness suppression becomes a `MUST KILL` proposal instead of a deletion. Blind A/B round 3 (fresh fixtures in 8 languages): the project still passes its checks 70/70 vs 55/70 without this rule; every other requirement tied.
- comment-sicko keeps a stated reason when unsure it still holds, and flags it, instead of deleting it.
- Evidence (2026-12-13, blind A/B, fixtures and grading by fresh subagents, 10 fixtures x 5 runs per variant, 5+ languages): against the upstream-adapted version this version scored 248/295 vs 169/295. Reasons kept 27/55 vs 8/55; existing names untouched 15/15 vs 2/15; behaviour unchanged 45/55 vs 15/55; no assert for a current fact 25/25 vs 15/25; stale comments fixed 51/55 vs 46/55. It made no code edits in 50/50 runs. An earlier round without comment-only and the reason default tied upstream on keeping reasons (12/40 each).
- Encoding is offered only for constraints that must hold, never for observations that merely hold today.
- Spawns the `comment-sicko` agent, vendored to `agents/pstack/` and deployed to `~/.claude/agents/`.
