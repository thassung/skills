# domain-modeling — Changelog

## Unreleased

- Synced to upstream main (349eb10). Step 4 of "When a change contradicts an ADR" now follows upstream's "When a decision changes": a new ADR lists the old approach under Considered Options and the old ADR is deleted, instead of marking it `superseded`.
- New section "When a change contradicts an ADR": the single rule the other skills point at. Check the reason (run `Re-check:` if present), follow it if it holds, otherwise flag with evidence and ask before going against it; on yes, supersede it with a new ADR. Ask before changing behaviour others rely on even when the reason fails.
- ADR-FORMAT gains `Date:` and an optional `Re-check:` line, so a reader can test whether the decision still holds.
