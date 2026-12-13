---
name: audit
description: Investigate a project's behaviour, maintainability and design assumptions together. Only on explicit owner invocation. Produces verified findings and tested redesign options.
disable-model-invocation: true
---

# Audit a project

Only an explicit invocation by the owner starts this audit. A session that notices a problem may suggest a run. A caller borrowing named sections follows just those sections. Borrowing grants no permissions.

Take the owner's goal, scope and restrictions from the invocation. A feature, question or previous report narrows the starting point. Follow causes and consequences across boundaries. With no target, cover the product.
Use disposable experiments. Publish findings and record answers. Even when the subject is speed or recent merges, make mechanical fixes only on request. A redesign needs separate implementation approval. No audit authorizes merging.

## Establish the baseline

Carry the owner's limits through delegation, probes, publication, repairs, review and any separately requested merge. Report the checks those limits preclude.
Fetch and pin remote primary, or local primary without a remote. Use that revision for agents, probes and citations. Read the project contract, Stakes, roadmap, decisions and affected intent records.
Refresh related issues, PRs and the last reports, including declined work. Reuse still-valid evidence and settled answers. Reopen a conclusion when the inputs, reasons or alternatives change and say which changed. An issue alone establishes no requirement.

One coordinator owns scope, verification, publication and follow-through. Give investigators distinct questions in fresh contexts, varying the evidence each sees. Use different models where authorised and useful. Flag leaks into blind assignments.
Pass the revision, project constraints and Stakes to everyone making judgments. Keep shared checkouts read-only. Never swap a shared installation during a probe. Keep identifying details out of web queries. Give each probe an isolated scratch path and disposable inputs. Reserve tracker writes and delegation to the coordinator.

## Choose the work

Start with what the owner makes, changes, saves and relies on. Map these to the mechanisms and guarantees behind them. Use the guide, shipped defaults, actual use, previous coverage and [change history](references/investigate.md). Reuse the prior area map for orientation.

For a broad run account for each product area. Include ordinary use, severe failure paths, recent interactions and a neglected capability or stable mechanism chosen independently of past findings. For a focused run do this within scope.
Distinguish a complete census from a sample. For a finite obligation such as stable identifiers across writers, enumerate the producers and check the population. A representative workflow cannot prove universal coverage.

Choose the investigations most likely to change a decision or expose a serious unknown. State the scope, first questions and planned agent count. Split by independent question or work too large to examine closely.
Use the [investigation brief](references/investigate.md) for history, ownership and drift. For design work inventory affected guarantees under the [decision rules](references/rules.md) first. Include implicit promises and capabilities nobody proposed to change. Have fresh investigators work from both ends.

- **Trace real use.** Predict outcomes and test whole activities under the next section, including the strongest existing check for a consequential promise.
- **Rebuild from the goals.** Before showing today's mechanisms, commission an independent design for the central problem. Supply user needs, load, must-keeps and constraints in user terms. For a broad redesign seek two structurally different answers, including one that drops the costliest assumption. Withhold proposed solutions, verdicts and code. Then confront it with the real implementation and the reasons for it.

For a narrow factual question use only the relevant work. When the owner calls for a full survey, assign readers to cover the remaining areas alongside the cross-cutting investigations. Pursue surprising results through sibling paths. Redirect effort as evidence changes. Check for severe paths and requested areas nobody examined before stopping. State remaining gaps.

## Test the workflows

Give an independent investigator a user goal, trigger and this section. Withhold the suspected cause. Predict an observable outcome independently of the code and tests. Trace a real producer through each handoff to the final effect, including what survives cancellation, replacement, interruption or reopening where relevant.
Vary the order of actions and the point at which another actor can intervene. Reduce a failure to a distinguishing sequence with a nearby working control.

Check inputs actually reach the disputed state and the check runs where relied on. Could both sides agree while wrong? Change the observation, use an independent reference or deliberately break the claim in scratch and see whether the check notices.
The coordinator verifies decisive claims at the pin. Reproduce reported defects before presenting them as confirmed. Distinguish reachable, reproduced, inferred and unknown. Apply Stakes separately to whether the failure merits permanent protection. Preserve severe and saved-work guarantees. Record the cost of cases left unprotected.

## Decide what should survive

Group findings by common cause before recommending repairs. When several areas preserve the same premise, challenge it across them before accepting local fixes.
Compare keeping the design, the strongest local simplification and a substantially different design. Try dropping a requirement or feature. Research how others solve the underlying problem. Revisit every use of machinery whose original purpose disappears.

Where evidence could reverse the choice, implement competing versions in scratch. Compare the same workload, hardest user outcome and, for disputed maintenance costs, the same realistic next change. Check that each variant actually delivers them. Count independent decisions, copies of rules, state, production and test changes, risks and recurring costs. For timing claims borrow only [`audit-performance`](../audit-performance/SKILL.md)'s "Measure first" section.

Have a fresh challenger use the [tester brief](references/tester.md) against each consequential design underpinning the recommendation, including the combined design as a whole. Verify objections and proposed remedies yourself.
Investigate until the verdict rests on checked evidence or a named uncertainty requiring unavailable evidence or owner judgment. Mark untested alternatives explicitly. Leave further design work for `propose-rework` when needed.

## Track findings

Keep one register in the report across the wave. In a partial recheck retain untouched entries and their original evidence dates. Match prior work by cause and symptom. For each distinct finding give the effect, evidence and revision, Stakes, owner, disposition and verification status. Link rather than refile. For each confirmed defect without a repair PR, including incidental findings, file or link one issue. Group mechanical cleanups by area.

Separate independent fixes, work absorbed by a redesign, agreed limitations and obsolete findings. Mark unresolved calls pending. A proposal or draft leaves implementation issues open. Verify the result on primary before closing them. Cite evidence for obsolescence or the owner's agreement for a limitation.
Update the report as evidence, decisions and verification change. Before releasing scratch space, preserve decisive diffs, commands, outputs and reusable blind descriptions under the project's evidence conventions. Link them and name the next unresolved question.

## Report

Use one tracking issue per run or continue the named one. Without a tracker use a durable project report with findings in place of issues. Follow the project's publication conventions.
Lead with one integrated recommendation and one batch of consequential decisions. Show what the owner would experience under either answer. Index supporting evidence by outcome so decisions can be read separately.

For each rework include the reason to change, what disappears and replaces it, losses, rejected alternatives with evidence, confidence, unresolved risks, estimated scope and lean landing sequence. Link ratings, probes and challenges for reuse. Distinguish confirmed fixes from proposals.
Include what held up, what was sampled or missed and the most valuable unexplored interaction for next time. A clean result is valid.

## Record the answers

The session receiving an answer in chat or on the tracker records it in every affected area's intent record. Follow project conventions, otherwise use `docs/intent/<area>.md` with behaviour, answer, date and issue.
Record only actual answers, including keeps, struck cuts and reasons for declines. Mark superseded entries with their successors in the same commit. Update the report and index, file follow-ups and submit records by project PR conventions.

## Mechanical fixes

After reporting, proceed only for fixes authorised by the owner or the invoking command. For the authorised subset of findings follow `sweep-issues`' sections from "Triage" through "Fix". Limit the sweep to that set. File incidental discoveries separately. Keep questions and reworks out. If unavailable, say so and leave the issues filed.
If a mechanical fix proves wrong, explain why on its issue and link the draft. Follow this skill's "Review repairs" section.

## Review repairs

For each repair PR apply `review-and-merge`'s sections from "Decide whether to review" through "Review", including design. Repeat any evidence invalidated by review before accepting or merging a fix. Leave drafts unless the owner's own message explicitly requested merging those PRs. Only then apply `sweep-issues`' "Merge" section to that set. If either skill is missing, say so and leave PRs unmerged. Following sections invokes neither command.
