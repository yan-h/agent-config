# Investigate the cost of a capability

Begin with the user's task. Name an outcome that would be hard to predict, hard to preserve or valuable to add. Work independently of the other investigators' conclusions. Carry a claim past the boundary of the area that suggested it.

## Where change lands

For a broad audit or a question about change costs, have the coordinator run the [history map](../scripts/history-map.py) from the project at the pinned revision. It follows renames. Choose a representative window, exclude generated files, and pass every relevant path or omit path filters.

```sh
python3 "$skill/scripts/history-map.py" "$revision" --since "1 year ago" --exclude '\.lock$'
```

Here `skill` is the audit directory. Use `--max-count N` instead of a date or repeat `--path` for an area.
Read the commits behind coupled files, repeated repairs and wide changes to a single concept. Use `git show --stat` to find which places had to change independently and which just relayed a fact. After consolidation, look for new spellings of the same rule. Sample before counting.
For stable code, walk a concrete next change through its callers or show the cost of reasoning, operation, resource use or a blocked capability today.

## What still deserves to exist

For an intent question have the coordinator commission a separate [blind description](describer.md) from code alone. Compare it with today's needs and observations before looking up the original rationale.
Trace the relevant mechanisms, constants, settings and exceptions to their introducing changes with `git log -S` or `-G`. Read closed issues and superseded records for the owner's reasons. In changes removing features, inspect what they explicitly preserved. Check remaining uses individually.

- Who decides each fact? Who writes, derives, copies, invalidates and observes it? Look for previews, tests and tools reconstructing a decision. Find one representation serving unrelated readers.
- Which values do current producers and supported saved data actually supply? Where does an offer become stale before use? Check reuse of names and identifiers, asynchronous handoffs, and whether a refusal leaves partial effects.
- What could disappear by changing the representation or owner? Look for compensation across layers, callers enforcing the same invariant, abstractions with one user and options frozen after a setting went away.
- Which tests, procedures or docs assert a mechanism whose reason has gone? Check fixtures against real defaults and operational instructions against the paths agents run. Ask which recurring class of defect a structural change could eliminate.

For each proposed cut and close call, give the reason it exists, evidence of use, worst consequence without it, code and tests removable, and recommendation. A working safeguard can explain the absence of incidents.

## What the user can still do

Try to reconstruct a demanding real example under the simpler design. Check the result, how to make and vary it, interactions with other features and the cost at the required load. Separate a changed default, a different route to the result, a less useful way of controlling it and a capability no setting reaches. An empty search of examples cannot rule out private use.

Return the observable cost or discrepancy, evidence with source locations or reproduction, design cause, strongest alternative and strongest reason to keep today's design. Distinguish estimates from measurements. Identify a discriminating probe and what you did not verify.
