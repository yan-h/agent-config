---
name: audit-merges
description: Audit a batch of merges for defects created where otherwise-correct branches interact. Started only by the repository owner invoking it explicitly.
disable-model-invocation: true
---

# Audit the combined merge range

Only an explicit owner invocation starts this. Follow the named sections of [`audit`](../audit/SKILL.md). If unavailable, say so and stop.
Start with `audit`'s "Establish the baseline" section. Use the pinned primary commit as `<end>`. Audit the combined diff for failures created by interactions across merges.

## Choose the range

Use the first ref supplied after the invocation when one is present.
In Claude that argument is `$0`;
in Codex it is the text following `$audit-merges`.
Otherwise start where the last audit ended:
the `<end>` of the newest first-parent commit whose subject begins `Merge audit <since>..<end>`.
If no commit carries the marker, start after the newest commit the log shows to be an earlier audit's fixes,
and failing that inspect the last 12 first-parent commits on the primary branch.

```sh
git log --first-parent --format=%s "$end" |
  awk '/^Merge audit [0-9a-f]+\.\.[0-9a-f]+([: ]|$)/ && !seen++'
git log --oneline --first-parent -12 "$end"
git diff --stat "$since..$end"
```

Use `end` and `since` for the revisions above. Check subjects alone, since a body can quote a marker. `--first-parent` excludes branch catch-up merges.

Compare each change's producers, consumers and assumptions about shared data, ownership, ordering and timing, including across disjoint files. Stop early only when no interaction is plausible. Report the range and what ruled interactions out.

## Survey, in parallel

Read [the merge-auditor brief](references/merge-auditor.md) completely. Give each surveyor the brief, range, Stakes and a set of interactions to trace.
Alongside them follow `audit`'s "Test the workflows" section on activities spanning the changes.

## Prove and repair in the calling agent

Follow `audit`'s "Track findings" section. For each candidate identify the changes required together. File pre-existing and single-change defects separately when verified. Leave them outside this run's repairs.
Give each suspicion one focused attempt on the pinned end, using a disposable scratch harness if needed. Drop it with a reason if the input works correctly. If inconclusive, file it with the missing evidence.
Repair confirmed, reachable integration defects in the audit PR where Stakes warrant it and no owner decision remains. Observe the failing check before fixing and see it pass afterwards.

File anything left unfixed unless dropped with a reason. Follow `audit`'s "Review repairs" section for the main repair PR.

Open each finding with the wrong output or failed action and its real trigger. If no reachable symptom is known, file the required state and leave it unranked.

Apply the same integration and repair criteria to stale operational steps, including agent instructions, skills, helper scripts and procedures they invoke. Group reference and design drift in one issue. Where it recurs, ask the owner in a separate issue whether to keep the document. Fix source comments alongside code already being repaired and group others with the drift.

## Report the result

Give one recommendation and batch owner decisions. Include each failure, trigger, reproduction and fix.
List the issues filed and the suspicions dropped, with their reasons.
Also name the areas and hypotheses checked clean, and record the `<since>..<end>` range and the pull requests or merges it contains.
When earlier repairs touched the same mechanism, cite them and suggest a focused `audit`. Follow `audit`'s "Record the answers" section.

Only open an audit PR for actual repairs. Title it `Merge audit <since>..<end>: <what it fixes>` with both revisions as abbreviated commit hashes. Use the pinned end, never the repair branch's head.
It merges only on the owner's word, and the commit that lands on the primary branch must keep that subject, since the next audit starts from it.

If nothing is found, report the range and the specific clean list, and open no audit pull request.
A clean audit leaves no marker anywhere: the next audit surveying the range again is a cheaper failure than a marker outside the history that can skip work.

## Fix what it filed

After reporting, apply `audit`'s "Mechanical fixes" section unasked to this run's confirmed integration and documentation issues that need no answer. Exclude suspicions, unreachable cases, and incidental or pre-existing defects. Add the PRs to the report.
Keep them apart from the audit's and not titled `Merge audit`, so they neither bury its findings nor pose as its marker.
