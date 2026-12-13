---
name: no-comments
description: "Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints."
disable-model-invocation: true
---

# No comments

Spawn Comment Sicko. Act on accepted findings. Edit comments only: every code change is a proposal in the report.

Defer to Comment Sicko's fresh perspective.

## Scope

Use the caller's files or diff. Otherwise run `git diff -W <base>` (base branch, default `main`), which compares the working tree to the base and shows every changed function in full, with the comment block above it. Every comment in that output is in scope, including ones on lines the change didn't touch: a comment next to changed code is the one most likely to have gone stale. Git may show more than the changed function (a whole class, or the next function's header) when the repo has no diff driver for the language. Those comments are in scope too.

## Steps

1. Spawn `Agent` with `subagent_type: "comment-sicko"`. Pass the scope. Do not restate its rules.
2. Inspect its report and diff. Reject application-code edits, scope escapes, exception-protected deletions, misstated `MUST KILL` reasons, and flags that treat kept intentional code as guilty. Reshape flags on our-code surprises stay actionable. Do not restore those comments. A keep survives only when it fits the list in the Comments and names section of `~/.claude/skills/mode/SKILL.md` and is proven true today. Audit missed scoped lint and TypeScript suppressions. Correctness or safety suppressions stay actionable `MUST KILL`s. Restore deletions only with exact exceptions and scoped proof. Before accepting thin `IMPORTANT` or `do not remove` kills or keeps, trace their symbol or follow `~/.claude/skills/why/SKILL.md` on it. If a kill is ambiguous, do not restore. If a keep is refuted or still ambiguous, delete it. Revert and rerun one rejected report with the failure named. Reject a second, report it open, and fail `/no-comments`.
3. Do not edit code. For each accepted flag, write a proposal in the report: the smallest root-cause fix (delete a dead path, use the real API, rename, retire a workaround), why, and what it touches. A rename of anything that existed before the change (a function, method, class, parameter, field, or module-level name) lists the call sites found in this checkout, marked as possibly incomplete: callers can live outside it, in a parent repo of a submodule, behind dynamic lookups, or in keyword arguments. If a fix needs a shape, sketch it once for the accepted set and stop at the sketch. In surgical mode, a shape the design doesn't have is the signal to escalate per `surgical.md`. The user decides which proposals to apply. The **principle-fix-root-causes** skill guides what to propose; it does not authorize applying it. Never propose symptom guards.
4. A comment whose deletion would leave a proposed fix unexplained stays until the fix lands, marked in the report as waiting on that proposal. So does any comment a tool reads (a lint, type-checker, compiler, or bundler directive): reject a deletion of one, since removing it without the code fix breaks the project's checks.
5. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. Offer the cheapest in-scope type, runtime, test, or CI lint only for a constraint that must hold, never for an observation that merely holds today (rule 3 of Comments and names). Wait for interactive approval. Unattended and eval require caller pre-approval. If approved, encode, then cut the comment to its reason, or delete it when the encoding says everything. Otherwise delete, report the constraint open, and sketch out-of-scope work.
6. Report the deletion count, restored comments, reruns, sketch, code proposals (renames included), comments kept waiting on a proposal, encoding offers, encodings, unenforced constraints, and other open work.
