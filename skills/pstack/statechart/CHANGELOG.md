# statechart — Changelog

## Unreleased — synced to cursor/plugins pstack @ c6a1d76

- Took upstream's Lean 4 proof support (`scripts/lean/`), native-Windows process cleanup (`kill.ts`, `janitor.ts`), and script fixes. `scripts/test/` stays dropped.
- Native Windows now works: on 2026-12-12 a two-state TLA+ spec ran end to end with Node 24.22.1 and mise 2026.10.12 (TLC, chart.mmd, exit 0). Lean mode is untested here.

## v1.0.0 — 2026-10-28

Vendored from cursor/plugins pstack @ c742dd6.

- Dropped `scripts/test/` (TLA+ test corpus, ~380 files / 2.7 MB). The runtime scripts are unchanged; run upstream's tests from the pstack repo if you change the scripts.

- Not runnable on native Windows: the Node driver spawns `/bin/sh` and uses `kill -- -<pgid>` for cleanup. Verified 2026-10-29 with Node 22.23.4 and mise 2026.10.12 (spawn /bin/sh ENOENT). Use Linux, macOS, or WSL.
