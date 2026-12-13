---
name: audit-merges
description: Audit a batch of merges for defects created where otherwise-correct branches interact. Started only by the repository owner invoking it explicitly.
disable-model-invocation: true
---

# Audit the combined merge range

**The owner starts this.** Without an explicit invocation, suggest a run and stop there. Codex ignores `disable-model-invocation`.

Follow the named sections of [`audit-shared`](../audit-shared/SKILL.md). If unavailable, say so and stop.
Start with "Read the contract". Use the pinned primary commit as `<end>`. Audit the combined diff for failures created by interactions across merges.

## Choose the range

Use the first ref supplied after the invocation when one is present.
In Claude that argument is `$0`;
in Codex it is the text following `$audit-merges`.
Otherwise start where the last audit ended:
the `<end>` of the newest first-parent commit whose subject begins `Merge audit <since>..<end>`.
If no commit carries the marker, start after the newest commit the log shows to be an earlier audit's fixes,
and failing that inspect the last 12 first-parent commits on the primary branch.

```sh
git log --first-parent -1 --format=%s -E --grep='^Merge audit [0-9a-f]+\.\.[0-9a-f]+' <end>
git log --oneline --first-parent -12 <end>
git diff --stat <since>..<end>
```

`--first-parent` keeps branch catch-up merges out of the list.

Compare each change's producers, consumers and assumptions about shared data, ownership, ordering and timing, including across disjoint files. Stop early only when no interaction is plausible. Report the range and what ruled interactions out.

## Survey, in parallel

Read [the merge-auditor brief](references/merge-auditor.md) completely. Give each surveyor the brief, range, Stakes and a set of interactions to trace.
Alongside them follow `audit-shared`'s "Test the workflows" section on activities spanning the changes.

## Prove and repair in the calling agent

Follow `audit-shared`'s "Track findings" section. For each candidate identify the changes required together. File pre-existing and single-change defects separately when verified. Leave them outside this run's repairs.
Give each suspicion one focused attempt on the pinned end, using a disposable scratch harness if needed. Drop it with a reason if the input works correctly. If inconclusive, file it with the missing evidence.
Repair confirmed, reachable integration defects in the audit PR where Stakes warrant it and no owner decision remains. Observe the failing check before fixing and see it pass afterwards.

Check prior filings including closed issues the owner declined. Link existing issues. File anything left unfixed unless dropped with a reason.

### Repair the prose agents execute; file the rest

**Repair** the prose a session runs on:
`AGENTS.md`, `CLAUDE.md`, the agent configuration directory, the skills, and the helper scripts,
and any step in another document that one of these sends a session to run.
A wrong path or false claim there misroutes the next agent, and nothing else checks it.

**File, rather than fix in the audit's pull request,** drift in reference documentation and long-form design notes:
one grouped issue per audit, naming each file and the claim that no longer holds.
Fixed in the audit's pull request, this drift, the easiest thing to find, buries the defects the audit exists to catch.
Where the search shows a document's drift filed before, file, as an issue of its own for the owner, the question whether that document still earns its place,
so the grouped issue needs no decision.

Comments in source files follow the code they sit beside:
repair one in a file the audit is already changing, file it with the drift otherwise.

## Lead every finding with what someone would have noticed

Open with the wrong output or failed action and its real trigger.

**A finding with no such line is filed as an issue rather than fixed here,**
saying what it would take to reach the state it needs:
a defect nobody reaches is real but unranked, and competes better as an issue than as a hunk in a diff about something else.

## Report the result

Give one recommendation and batch owner decisions. Include each failure, trigger, reproduction and fix.
List the issues filed and the suspicions dropped, with their reasons.
Also name the areas and hypotheses checked clean, and record the `<since>..<end>` range and the pull requests or merges it contains.
Where the range's fixes return to a mechanism that earlier fixes also corrected, name it and those PRs and say a maintainability audit of it looks due:
repeated corrections are the debt that audit exists to find.

Title the pull request `Merge audit <since>..<end>: <what it fixes>`, with `<end>` the abbreviated hash of the primary-branch commit the audit read rather than the branch's own head.
It merges only on the owner's word, and the commit that lands on the primary branch must keep that subject, since the next audit starts from it.

If nothing is found, report the range and the specific clean list, and open no audit pull request.
A clean audit leaves no marker anywhere: the next audit surveying the range again is a cheaper failure than a marker outside the history that can skip work.

## Fix what it filed

After reporting, apply `audit-shared`'s "Fix what needs no answer" section unasked to this run's confirmed integration and documentation issues that need no answer. Throughout the sweep exclude suspicions, unreachable cases and incidental defects, including new discoveries. Add the PRs to the report.
Keep them apart from the audit's and not titled `Merge audit`, so they neither bury its findings nor pose as its marker.
