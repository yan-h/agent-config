---
name: audit-premises
description: Audit a project for overhauls that become possible if recorded decisions may be superseded and behaviour guarantees given up — designs a different premise would make simpler, faster or impossible to get wrong. Produces tested rework candidates for the owner, not fixes. Started only by the repository owner invoking it explicitly.
disable-model-invocation: true
---

# Audit the premises

**The owner starts this.** A session that suspects a wrong premise says an audit looks due and stops there;
it does not run the procedure below by hand instead.

Follow the named sections of [`audit-shared`](../audit-shared/SKILL.md). If missing, say so and stop.
Start with "Read the contract" and "Read the intent records".
The `propose-rework` skill uses the rules and the tester brief by name; rename them only together with that skill.

## What this audit is

It asks whether a group of decisions shares a premise that a different design would not need.
It has no bar that a change must already have paid for the cost: a candidate may come from the goals alone, from prior art, or from what would change the cost class.

**Every recorded decision is open for investigation, subject to must-keeps.** Reshape a broken candidate before cutting it down.
[The rules](references/rules.md) say what that means and how a candidate is judged; read them completely, and give every agent that file.

The output is tested rework candidates for the `propose-rework` skill. This audit changes no code beyond scratch probes.

## Before starting

**Cost.** A run is 30 to 40 agents of about 260k tokens each, inventory agents and red teams included, besides the coordinating session; invoking the skill is the owner accepting a run of that order.
State the number of agents before the inventory and before each wave, so the owner can interrupt,
counting workflow investigators, one inventory agent per area and one red team for each form the verdict rests on in the last round below.
Run both waves or neither, since the strongest early candidates often fail under attack.

**Where the report lives.** The run writes to the tracker: one tracking issue, each agent's report as a comment on it, an issue for each defect reproduced on the way, and later rewrites of the tracking issue's body.
Without a tracker, the report is a Markdown file in the repository with each agent's report as a file beside it,
on a branch, as a draft pull request where the project has them, and a defect is a section of the report instead of an issue.

**What earlier runs settled.** Read the last premises audit's report, the open rework issues, and the declined candidates in the intent records.
Do not pass them to the readers, who would anchor on them. Use them between the waves:
an earlier decline, defeat or set-aside settles a candidate only while its recorded reason holds here.
Neither a decision or guarantee this audit holds open nor an audit's or review's weighing of upfront effort is such a reason;
the owner's own reason is, whichever process showed the owner the candidate, unless the owner has since reopened the question.
A settled candidate is raised again only with evidence that was not there before, and says what changed.

## Choose the scope

The text after the invocation names one area (`$ARGUMENTS` in Claude, the text after `$audit-premises` in Codex); with none, audit every area.
Take the area map as the `audit-shared` skill's "Map the areas" section describes.
Split an area too large for one reader to read whole along its own seams.

With one area named, follow its premises and outcomes across boundaries. Leave unrelated work out.

If the `audit-maintainability` skill is installed, run the history map in its directory as its "Map where change lands" section describes,
once for the project and once per area, and hand each reader its slice: a reader that counts history by hand splits every renamed file's history in two.

## Rate the guarantees

Run one inventory agent per area with [the inventory brief](references/inventory.md), the area's paths, docs and history slice, the ratings already recorded in the intent records,
the measurements earlier audits made of the area (sizes and costs, not their candidates or verdicts), and a path for its report.
Size it as judgement, not lookup: the guarantees that matter most are often ones no record states.
Merge the lists, keeping a product-wide guarantee once.

Combine the inventory, standing ratings and volunteered answers into a ratings file in user terms, including accepted substitutes and any tolerances stated for this run. Omit code pointers to avoid anchoring the clean-room designer.
Mark new or conflicting ones unresolved and flag conflicts with must-keeps. Investigate alternatives without assuming permission to give anything up.
Save consequential questions for the report, with measured losses and the simplification each would buy.

Record explicit ratings in each affected intent record under `audit-shared`'s "Record the answers" section. A don't-care permits considering removal in a rework. Run-specific tolerances stay in the file alone.
On a changed rating update the file and records, notify affected agents and recheck dependent candidates.

## First wave: readers who propose

Read [the reader brief](references/reader.md) and [the stances](references/stances.md) completely before delegating.
Give each agent its brief, the revision and the paths of the rules and ratings, with the owner's standing preferences from the project contract and the global preferences, and a path for its report.
Do not ask for fewer or surer candidates than its brief does: a brief asking only for survivors had to be amended mid-run.
Run these in parallel:

- **One reader per area,** with the area's paths, docs and history slice.
  Give it questions to hold, not your own guesses at its answer: an agent handed a hypothesis returns it confirmed.
- **Workflow investigators** following `audit-shared`'s "Test the workflows" section. Include cases crossing the areas and check outcomes a proposed guarantee would predict. Keep candidate designs and earlier verdicts from them.
- **One agent per stance,** told which section of the stances file is its own, with the whole history map for the process and decision-history stances.

Each report lists what its agent read whole. From those lists, find the subsystems no one read, and send a reader to each that matters:
in one run every reader had skipped a subsystem holding nearly a third of the central data record.

## Between the waves: do not rank yet

Agreement among readers is weak evidence: they read the same records.

Group the candidates by the premise each questions, across areas, and set aside what earlier runs settled.
Check each report's central claims yourself by reading the cited lines; a search that matches a word is not a check, and has put false statements to the owner.

Write the groups, independent workflow observations and evidence gaps to a file for the second wave.
Tell the owner what is under test and the agent count. Leave rankings until after the attacks.

## Second wave: test, and reshape what breaks

Read [the tester brief](references/tester.md) completely before delegating.
Give each tester the paths of the rules, of that brief and of the ratings, the write-up, the reports behind its group, its task, a directory for outputs and a path for its report.

- **One red team per premise group that holds a strong or plausible candidate:** challenge its necessity as well as whether it works.
  A group with only speculative candidates is listed in the report as untested.
- **An experiment, wherever the product can already answer:**
  - competing disposable implementations under the same real workload where the comparison could reverse the choice, checking capabilities and change costs alongside timings;
  - a profile before trusting an inferred split or ratio;
  - an emulation using existing features where it represents the change faithfully;
  - a scratch prototype of a proposed check or mechanism against deliberately reintroduced historical defects;
  - a rendering of every real case, for the owner to look at, where the question is taste.
- **Fact-finding** for each "not checked" item a candidate rests on.

Give each agent writing scratch code its own worktree. Keep long builds and decisive timings in the coordinating session. Time serially with other intensive work paused.

Check what comes back as you checked the readers.
Follow `audit-shared`'s "Track findings" section. Reproduce each reported defect before reporting it as such and file each confirmed defect once.
Check a defeat's central claim too: a red team is an agent handed a hypothesis, and a false defeat stays in the report as a reason not to propose something again.

A prototype worth keeping goes on a branch as a draft pull request, which the report lists, not in a worktree that can be reclaimed.

## Recombine, and attack each form once

Take each red team's verdict in turn:

- **Defeated on the problem:** the candidate ends. Where the reason is the owner's, say where it is recorded.
- **Gives up a guarantee:** apply the rules. Carry consequential unresolved trades into the owner's batch with their sizes and any substitute.
- **Conditional:** combine it with the piece it names.
- **Breaks, with no answering shape found:** look for the answer among the other candidates' pieces before setting it aside with the attack recorded.
- **Smaller form:** compare both under the rules. Show what the smaller leaves in place.

Build the combined forms whose pieces answer each other's objections.
A reshaped or combined form is a new candidate, whoever designed it. Send one fresh red team, briefed as in the second wave with the current ratings file, at each form the report's verdict would rest on,
aimed at what the form adds or revises and what that touches; a combined form is attacked whole, since one combined rework never was.
State the running total of agents before the round.

A form holds if the attack leaves the problem and design standing and keeps must-keeps. Mark dependence on owner choices explicitly, including unresolved ratings.
A new risk, mechanism or combination needs an attack. Rewording a question or filling in implementation details leaves the same form.
Each form is attacked once here, and further rounds belong to `propose-rework`:
a form that does not hold is reported open, with its attack, the shape that would answer it and what the next attack would aim at, and goes to that skill as a standing candidate does.
Where that shape removes less than the form attacked, report the two side by side, unless it is a smaller form the verdict above accepts: reshaping toward what survives is the shrinking the rules warn of.
A form defeated on the problem ends, and one with no answering shape is set aside with its attack recorded, as the verdicts above say.
Every other reshaped or combined form is marked untested wherever it appears.

## Report

Written as the current state:

- **Integrated verdict first,** then what to do next, in order.
- **One decision batch.** Recommend an answer to each consequential trade. Show the outcomes on each answer, including open ratings. Never infer a rating from silence.
- **The ratings,** including inventory gaps, disputed estimates, what each guarantee costs, what it rules out and which candidates would give it up. Mark untested claims.
- **Each standing candidate:** the premise, evidence of today's cost, the target, what disappears and what replaces it, losses, confidence, estimated scope,
  how it treats each superseded record under the rules, what was tested and how, what is untested, and which reader or stance proposed it.
- **Defeated or set aside,** one line each with the reason, so it is not proposed again unchanged.
- **Load-bearing and right:** what no candidate touches and why.
- **Measurements,** issues filed on the way, open prototype pull requests, and what nobody checked.
- **Record:** the area map, each agent's report unedited, and where local outputs are.

Write what stands, not how the audit got there: a report patched with corrections had to be rewritten.
When a later round or a new instruction from the owner changes the verdicts, rewrite the report, and keep the earlier text apart from it, marked superseded: on a tracker, as a comment.
Open your next message to the owner with anything you told them that turned out wrong.

Offer `propose-rework` for a standing candidate. Link its outcomes, evidence, current ratings and unresolved choices from its report section. Separate run-specific tolerances from standing answers.
When the owner answers, record each answer as the `audit-shared` skill's "Record the answers" section describes, in the intent record of every area the candidate touches;
a declined candidate is recorded there with the owner's reason, in the owner's words.
This report has no index to tick: rewrite the answered decision's line in the report instead.
