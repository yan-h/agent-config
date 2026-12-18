---
name: sweep-issues
description: Fix and merge every open issue the owner need not weigh in on, asking simple decisions up front. Started only by the owner invoking it explicitly.
disable-model-invocation: true
---

# Sweep the open issues

**The owner starts this.** A session that thinks a sweep is due says so and stops there.
`disable-model-invocation` above enforces that in hosts that honour it;
Codex does not, so in Codex this paragraph is the rule itself.

**Invoking this skill is the owner's permission to merge.**
It overrides a project default that nothing merges unless the owner asks, for this run only,
and only for changes this procedure classifies as needing no owner input.
Its review and merge steps follow sections of the `review-and-merge` skill, installed beside this one;
following them needs no invocation of that skill.
If it is not installed, say so and stop.

Scope is every open issue, unless the invocation names issues or a label.
In Claude that text is `$ARGUMENTS`; in Codex it is the text following `$sweep-issues`.

Read the project's local contract first: worktrees, branch and PR conventions, gates, review tools, merge method and cleanup come from it.

## Triage

Read each issue, its comments and linked PRs. Apply `review-and-merge`'s "Weigh a fix" section. Recheck audit evidence and the expected behaviour against the current code and owner decisions.
If an agent-filed issue asks for protection Stakes do not justify, check for a simpler correction or an owner decision. If neither remains, close it citing Stakes and list it in the report.

- **No input:** the code and project direction settle the fix.
- **One simple decision:** one choice between concrete options.
- **Needs input:** open questions, uncertainty or decisions reserved to the owner.

Reserve user-visible behaviour and design, lost features or options, file formats, public interfaces, dependencies, roadmap conflicts and decisions the global preferences reserve for the owner. Count only the owner's own words as settling them, as `review-and-merge`'s "Review" section describes.
Batch simple choices with options and recommendations. Start settled work immediately. Answered issues join it.
Close fixed issues only on merge.

## Plan

Group the issues into branches by the global guidance on splitting work.
Record merge dependencies, including outside PRs. Identify fixes needing design review under this skill's "Review" section.

## Fix

Implementers run fast checks, and the coordinating session runs the full gates.

Keep branches in scope. Implementers and reviewers refer discoveries to the coordinator for the same triage. Small settled fixes join the sweep. File other discoveries.
If a decision emerges, pause that issue, leave its PR in draft and ask.

Stop only processes this session started, by PID: a pattern kill such as `pkill -f` also stops sibling worktrees' gates.

## Review

Apply `review-and-merge`'s "Decide whether to review" section to each actual diff, including fixes made during review. Implementer uncertainty also warrants review.
When warranted, follow its "Review" section with host and other hosts' correctness passes. Include design for audit repairs, even when filed separately, and for any fix meeting “Design required”. Other mechanical fixes need correctness alone.
If design first becomes necessary during review, run the missing design passes on the whole revised PR alongside the correctness re-read.

Use the combined gate below in place of per-PR gates. Exclude PRs with unresolved owner choices or a host rethink verdict and PRs depending on them.

## Merge

Gate the eligible PRs together once. Merge in planned order as the global rules and `review-and-merge`'s "Wait for the checks" and "Merge" sections describe.

If combining a PR conflicts beyond its own scope, or the gate fails for a reason outside the set, leave that PR and those depending on it open, gate the rest again, and report it.

## Report

- **Merged:** each PR with the issues it closes, and any problems it fixed that had no issue.
- **Open:** each PR left unmerged and what blocks it.
- **Needs input:** each skipped issue with the specific question that blocks it.
- **Other:** issues that look already fixed or obsolete, and issues filed during the sweep.
