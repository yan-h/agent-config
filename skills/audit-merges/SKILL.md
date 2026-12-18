---
name: audit-merges
description: Audit a batch of merges for defects created where otherwise-correct branches interact. Started only by the repository owner invoking it explicitly.
disable-model-invocation: true
---

# Audit the combined merge range

Only an explicit owner invocation starts this. Follow the named sections of [`audit`](../audit/SKILL.md). If unavailable, say so and stop.
Start with `audit`'s "Establish the baseline" section. Use the pinned primary commit as `<end>`. Audit the combined diff for failures created by interactions across merges.

## Choose the range

Use the first supplied ref (Claude `$0`, Codex text following `$audit-merges`) as `since`.
Otherwise use `<end>` from the newest first-parent subject beginning `Merge audit <since>..<end>`.
Without a marker, start after the latest earlier audit repairs or, failing that, inspect the last 12 first-parent commits.

```sh
git log --first-parent --format=%s "$end" |
  awk '/^Merge audit [0-9a-f]+\.\.[0-9a-f]+([: ]|$)/ && !seen++'
git log --oneline --first-parent -12 "$end"
git diff --stat "$since..$end"
```

Check subjects alone because a body can quote a marker. First-parent history excludes branch catch-up merges.

Compare each change's producers, consumers and assumptions about shared data, ownership, ordering and timing, including across disjoint files. Stop early only when no interaction is plausible. Report the range and what ruled interactions out.

## Survey, in parallel

Read [the merge-auditor brief](references/merge-auditor.md) completely. Give each surveyor the brief, range, Stakes and a set of interactions to trace.
In parallel follow `audit`'s "Test the workflows" section across merges. Give that investigator a sequence of user actions. Prefer a different model where authorised and available, such as Codex when Gemini coordinates.

## Prove and repair in the calling agent

Follow `audit`'s "Track findings" section. Identify which changes each failure needs. Try each suspicion once at the pinned end. Drop it with a reason if the input works. File inconclusive cases with the missing evidence.
Open each finding with the real trigger and wrong output. Without a reachable symptom, file the required state unranked.

For each confirmed defect apply `review-and-merge`'s "Weigh a fix" section before repair or referral. Carry the evidence, disposition and any unsettled choice into the issue so a later sweep can challenge the premise.
Repair confirmed, reachable integration defects in the audit PR where Stakes warrant it and no owner decision remains. See the check fail before and pass after. Follow `audit`'s "Review repairs" section.
File remaining findings, including verified single-change and pre-existing defects, separately from repairs.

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

After reporting, apply `audit`'s "Mechanical fixes" section unasked to this run's confirmed integration and documentation issues that need no answer. Exclude suspicions, unreachable cases, and incidental, single-change or pre-existing defects. Add the PRs to the report.
Keep them apart from the audit's and not titled `Merge audit`, so they neither bury its findings nor pose as its marker.
