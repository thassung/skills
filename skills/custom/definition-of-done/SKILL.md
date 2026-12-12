---
name: definition-of-done
description: Settle, record, and verify a code change's definition of done. The user approves the observable outcomes and the proof each needs before the build, and a verifier that did not write the code returns PASS, PASS+NOTES, or FAIL at the end. Use when planning a code change (grilling, a wayfinder destination, to-spec, to-tickets), and before an implementation run calls its work done.
---

# Definition of done

The user approves what done means before the build, and someone other than the builder checks it after. This is adapted from pstack's `poteto-mode`: the guide's "state the finish condition up front" and the shipping playbook's independent verifier.

## Plan: settle it with the user

When the plan is a code change, the definition of done is one question in the grilling. Ask it once the destination and the user-visible behaviour are settled, not before.

- **Draft it as your recommended answer.** Each **item** is an outcome the user can observe, plus the proof that will show it (see the table). Size it to the change: a small fix needs one item.
- **The user approves it.** You suggest, the user decides. Until the user approves it, a definition of done is only a draft.
- **The approved items are the whole bar.** Add no check above them, and never drop or weaken one to make a run pass.

| Change | Proof |
|---|---|
| UI or user flow | Screenshots or a recording of the running app, on base and on head, reaching the feature the way a user would. One capture shows both the trigger and the end state. |
| Bug fix | The same repro command, failing on base and passing on head, with the output quoted verbatim |
| CLI, API, or script | The exact command or request and its actual output, on base and on head |
| Stored data or state | A second read of the real value, not the write's return value |
| Performance | Numbers from the same benchmark on base and on head, vetted with `benchmark-checklist` |
| Refactor with no behaviour change | The same output and test results on base and on head |

## Record it

It travels with the plan the same way `Mode:` does.

- **Spec:** a `## Definition of Done` section, listing the approved items in order and numbered. `to-spec` copies it from the conversation.
- **Tickets:** each ticket's acceptance criteria name the items it proves (`DoD 2`). Every item is proved by at least one ticket.
- **Wayfinder map:** the Notes section, once the destination is settled. Every session reads it from there. A resolution that would change it goes back to the user, and the spec the map hands off copies it.

## Verify: an independent verdict

Run this after the last review gate, before an implementation run marks its PR ready or resolves its tickets.

1. **Spawn one verifier subagent** on `fable`, or on `opus` if the implementers ran on `fable`. It must not be an agent that wrote the code: an author checks what it meant to build. Its brief contains:
   - the spec's Definition of Done, copied word for word, never paraphrased;
   - the base and head SHAs;
   - how to launch the app: the project's `verify-<app>` skill if it has one, otherwise the `run` skill;
   - an evidence folder outside the repo that survives cleanup.

   Leave the implementers' reports out of the brief.
2. **The verifier drives every item through the real entry point**, on base and on head, and saves the evidence.
   - Per item, it returns `PASS`, `FAIL`, or `NOT RUN`, with the evidence path.
   - Overall, it returns `PASS` when every item passed, `PASS+NOTES` when every item passed but something deserves the user's eye, and `FAIL` otherwise.
   - Green CI, a passing suite, and a reviewer's approval are not verdicts.
   - A check that could not run, or that ran against a stale build or the wrong surface, is `NOT RUN`, never `PASS`.
3. **Act on the result.**
   - A `FAIL` goes back to the build as a finding, with its evidence as the repro.
   - A `NOT RUN` goes to the user with its reason. The user decides whether to accept it; don't stall the run waiting.
4. **A verdict covers the SHA it ran on.** Any code change after that SHA needs a new verdict.
5. **Report it.** Post the verdict with its evidence paths as a PR comment when there is a PR, and put the evidence in the PR body's Evidence section. The run's final report lists each item with its verdict and evidence.
