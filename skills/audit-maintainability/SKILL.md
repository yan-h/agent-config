---
name: audit-maintainability
description: Audit a project or named area for a simpler design worth owning, grounded in changes, rules, state, recurring resource costs and capabilities. Started only by the repository owner invoking it explicitly.
disable-model-invocation: true
---

# Audit the cost of owning the design

**The owner starts this.** A session noticing costly structure can suggest an audit and stops there. Codex ignores `disable-model-invocation`.

Follow the named sections of [`audit-shared`](../audit-shared/SKILL.md). If missing, say so and stop.
Start with "Read the contract".

## Choose the scope

Use the named area (`$ARGUMENTS` in Claude, the text after `$audit-maintainability` in Codex), otherwise every area.
Follow `audit-shared`'s "Map the areas" and "Read the intent records" sections.
Follow a dependency across the boundary far enough to explain the cost and compare a solution. Leave unrelated work outside scope.

Read the last maintainability report, earlier rework issues and open audit trackers. Recheck a prior dismissal when its reason, cost or alternatives have changed.
Keep prior verdicts from independent investigators. Earlier clean checks cover only the cases exercised.

## Map where change lands

Survey the last year or few hundred commits, whichever better reflects the project's pace.
Run [the history map](scripts/history-map.py) in the project for the pinned primary revision, once overall and once per area:

```sh
python3 <this skill's directory>/scripts/history-map.py <revision> --since "1 year ago" \
  --exclude '^docs/' --exclude '\.lock$' [--path <file or directory> ...]
```

It follows renames. Use `--max-count N` instead of a date for the last N changes. Exclude generated files, lockfiles and regenerated prose.
Include every path the area spans. Where paths cannot isolate it, supply the whole map.

Use hotspots to locate files and clusters of fixes, since counts alone show no cost. Find cross-directory coupling, the file lists of wide changes to a single concept, and consolidations since the last audit. Look for copies written after a rule was shared.

## Investigate in parallel

Read [the auditor brief](references/auditor.md) completely. Give one auditor per area that brief, the contract, the area's intent, history slice, one-concept changes and consolidations.
Split oversized areas along their seams. Run a few at a time, verifying earlier results as others read.

Alongside them follow `audit-shared`'s "Test the workflows" section. Give workflow investigators the tasks area boundaries divide, including a guarantee whose strongest check may share an assumption with the product.
For costly mechanisms that rarely change, give a fresh designer the goals, Stakes and required capabilities first. Have them sketch what they would build from scratch before confronting the code and its recorded reasons.

## Compare what would remain

Group findings by design cause across areas. Verify each finding yourself, including claimed history, callers outside the area and the reason an apparently redundant mechanism exists.
Pursue a changed reason when it affects the choice. Leave wider historical cleanup for drift.

Compare keeping today's design, the strongest local simplification and a substantially different design. Test whether changing a requirement would remove more. Price each loss on real examples. Respect the owner's words and identify choices only the owner can make.

Where a measurement could reverse the recommendation, try the competing approaches in disposable copies against the same workload.
For a disputed cost of change, implement the same representative extension under both designs. Choose it from actual use, history or a concrete capability the structure obstructs.
Compare independent decisions, duplicated rules, production and test changes, failure opportunities, runtime and the results users can still achieve.
Check each variant actually delivers the requested extension. Name omissions and separate estimates from observations. Take decisive timings yourself, serially under comparable load with other probes paused.

## Verify, then sort

Follow `audit-shared`'s "Track findings" section. Reproduce live defects including incidental ones, filing each verified defect separately from a refactor. Link existing issues.

- **Mechanical:** local, behaviour-preserving, needing no owner choice. File one grouped issue per area.
- **Rework:** one recommendation per shared cause, ranked by lasting benefit. Give the evidence, alternatives, confidence, what disappears, what replaces it, capability losses, next change and upfront scope. Explain why retained machinery still earns its place.
- **Owner decision:** combine related choices. State what each answer would change for the user and recommend one.
- **Seen and left:** give the reason and what evidence could change it. An absence of past edits alone settles nothing.

## Report

Follow `audit-shared`'s "Report so it can be taken piecemeal" section. Include checks that held, unresolved evidence and drift items.
When the owner requests fixes, use its "Fix what needs no answer" section. Build a rework only on the owner's instruction.
Use its "Record the answers" section, including the reason for a decline in each affected area.
