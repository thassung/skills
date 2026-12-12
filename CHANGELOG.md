# Changelog

## Unreleased

### Added
- definition-of-done (custom, model-invoked), adapted from pstack's `poteto-mode`:
  - The user approves what done means while planning: observable outcomes, each with its proof.
  - The spec, tickets and wayfinder map carry it.
  - Before finishing, a verifier that didn't write the code returns PASS, PASS+NOTES or FAIL.
- Wired into the skills:
  - grill-with-docs and wayfinder ask the definition-of-done question.
  - to-spec gains a Definition of Done section, and to-tickets names the items each ticket proves.
  - implement-spec (new step 8) and orchestrator (step 10, replacing the undefined "live checks") run the verifier.
  - ask-matt explains the whole flow.

### Fixed
- Backported edits made directly to deployed skills, which a forced redeploy would have overwritten:
  - feature-tracker: the one-session-per-feature rule.
  - pr: evidence runs on the branch merged with the base tip.
  - interrogate: v1.3.0, where repros must assert the claimed value.

### Changed
- pstack synced from c742dd6 to c6a1d76 (cursor/plugins main, 2026-12). Unmodified skills took upstream as-is: 14 principles shortened, and `sharpen` and `unslop` reworded. Modified skills got three-way merges:
  - benchmark-checklist, blast-radius, technical-writing: merged cleanly.
  - show-me-your-work: merged, and the "another vendor's model" reviewer was adapted to a different Claude model.
  - statechart: gains Lean 4 proofs and native-Windows support, and `scripts/test/` stays dropped.
  - arena, recall, swarm: upstream changed only Cursor model routing, so the local Claude Code versions are kept.
- New upstream skills `no-prose` and `reframe` are not vendored yet.

## v1.2.0 — 2026-11-26

### Added
- orchestrator (custom, v1.1.0): `/implement-spec` with a model and effort per ticket, `scrutinize` and `blast-radius` gates per ticket, `code-review` per wave, and a final review-fix loop capped at 5 iterations
- ask-matt routes to `/orchestrator` as a third way to work tickets, and falls back to every deployed skill's frontmatter when its map has no fit

### Changed
- Modes are decided while planning, not only while coding. Grilling calls `mode` first and starts surgical; switching to rebuild loads `rebuild.md`'s planning principles. A spec records `Mode:` as its first Implementation Decision, tickets repeat it, a wayfinder map keeps it in Notes, and implementers (including `/orchestrator`'s) use the spec's mode instead of picking one.
- surgical now covers new features that fit an existing seam; rebuild is for features that need a data shape, seam, or module the code doesn't have (CLAUDE.md, ask-matt v1.3.0)
- grill-with-docs: calls `mode` first when the plan is a code change (now marked modified from upstream)
- context-mode demoted from core to an optional plugin

### Fixed
- Local edits to deployed skills backported to the repo; cheatsheet corrections

## v1.1.0 — 2026-10-22

### Added
- 3 new skills: ci-cd-and-automation (osmani), observability-and-instrumentation (osmani), unslop (pstack)
- Folder structure: skills organized by source (mattpocock/, pstack/, osmani/, thananon/, custom/)
- Per-skill CHANGELOG.md for modified skills
- LICENSE, .gitignore, CHANGELOG.md at root
- Helper scripts: update-upstream.sh, validate.sh, check-staleness.sh, affected-files.sh, check-status.sh
- Retro: route learnings to skill file edits

### Changed
- Dotfiles moved from dotfiles/ to repo root
- Invocation modes fixed per design:
  - blast-radius, correct, show-me-your-work → model-invoked (auto quality gates)
  - constraint-driven-development, shipping-and-launch → user-invoked (project setup)
  - ci-cd-and-automation, observability-and-instrumentation → user-invoked (reference)
  - management-talk, post-mortem, diagram-design, writing-for-agents → user-invoked (situational)
- setup.ps1 updated for new folder structure + encoding fix
- manifest.json updated with new skills and modifications

### Fixed
- setup.ps1 em-dash encoding bug

## v1.0.0 — 2026-10-21

### Added
- Initial environment: 39 skills from 4 upstreams + custom
- Vendor-copy with provenance manifest (manifest.json)
- Setup script (scripts/setup.ps1)
- Cheatsheet (docs/cheatsheet.md)
- scrutinize: merged with DDD fresh-context doubt mechanic (6-step flow)
- wrap-up: updated menu, delegates to /pr, suggests /retro, blast-radius check
- CLAUDE.md: Karpathy Guidelines + prove-it-works, blast-radius, encode-structurally
