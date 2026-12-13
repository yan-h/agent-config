---
name: audit-performance
description: Audit a project, or one named area or workload, for measurable latency, throughput and recurring resource costs. Started only by the repository owner invoking it explicitly.
disable-model-invocation: true
---

# Audit performance and capacity

**The owner starts this.** A session noticing a slowdown can suggest an audit and stops there. Codex ignores `disable-model-invocation`.

Follow the named sections of [`audit-shared`](../audit-shared/SKILL.md). If missing, say so and stop.
Start with "Read the contract". Use its build, profiling and validation commands. Measure the build users run.

## Choose the scope

The text after the invocation names an area or a workload (`$ARGUMENTS` in Claude, the text after `$audit-performance` in Codex).

With none, audit every workload the product depends on.
Draw them from the project's benchmarks, its contract and roadmap, and what the product is for,
each with the input sizes it meets today and the largest the roadmap commits to.
Usually three to eight.
Put the list at the top of the report so the owner can correct it next time.

Intent records are kept per area, so place each workload in the areas its hot path crosses:
take the area map as the `audit-shared` skill's "Map the areas" section describes.
Read those areas' intent records as its "Read the intent records" section describes, so a trade the owner has already declined is not asked again,
and the open tracking issues and rework issues from earlier audits, so a candidate already listed is linked rather than listed twice.

## Measure first

Before anyone reads code for slow patterns, build per the contract, run each workload, and profile it.

Measure the whole activity through its observable result. Follow `audit-shared`'s "Test the workflows" section alongside profiling. Include transitions and peaks that a steady workload hides.

Separate normal use, the supported limit and stress beyond it. Measure latency, throughput and recurring resource use where relevant.
Distinguish allocations from memory retained. Measure marginal cost per additional unit or instance and remaining capacity.
Map overlapping stages. Credit latency only on the critical path. Off it, count demonstrated resource savings at realistic loads.

Record wall time, memory, and where the time goes.
Run each measurement enough times to know its noise, and report the median and spread;
a difference inside the noise is not a finding, and where the noise is larger than the effect, say so rather than ranking by it.
Compare A against B in alternating back-to-back pairs rather than in separate rounds, since a shared machine's load swings within the hour,
and record the machine's load beside every number.

Check settings took effect, warnings and fallbacks. Independently verify equivalent inputs, completed tasks and output quality. Count reduced output or lost capabilities as trades.

If the project has no repeatable way to run a workload, the first deliverable is a minimal harness that does, since every later finding is proved with it.

Only the caller takes decisive timings, serially. Pause all other intensive work by the session and its agents, including workflow probes, until those measurements finish.
Stop the caller's own background runs by PID, children included, and check they are gone before the next timing.

## Survey, in parallel

Read [the surveyor brief](references/surveyor.md) completely before delegating.
Give each surveyor that brief, one workload's or area's profile, and the workload sizes.
Include Stakes and the pinned revision.

## Prove, sort, then fix

Follow `audit-shared`'s "Track findings" section. A finding needs a measurement at a realistic load. List suspicions with the missing measurement and leave them unfixed.
If the choice could turn on a comparison, prototype the strongest simpler and broader options on the same workload. Weigh recurring savings against new ownership, invalidation and maintenance costs.

Sort the findings.
Local fixes are made in the run without being asked, because the baseline and harness that prove them exist only then;
they go up as PRs, reviewed as the `audit-shared` skill's "Review and merge the fixes" section describes,
and are not merged here unless the owner's own message asked for the fixes to be merged.

- **Behaviour-preserving and local:** fix it, measure again, and keep the fix only if the gain clears the noise and justifies its complexity.
  A fix that changes what a user sees belongs in the next group instead.
- **Trades behaviour for speed** — staler data, less precision, new limits, visible laziness:
  a yes/no question for the owner, with the gain measured from a throwaway prototype and what is given up.
  Not fixed in this run.
- **Needs a data-model, interface or cross-area change:** a rework candidate.
  One paragraph each: the measured cost, the change it needs, a rough upfront cost, and what it would gain.

## Report

Lead with one recommendation and one batch of consequential choices. For each finding give the observable gain or recurring cost, numbers at a stated load, cause and resulting PR, question or candidate.
Include baselines, clean checks and any new harness.

For a run covering several workloads, lay the report out as `audit-shared`'s "Report so it can be taken piecemeal" section describes,
one section per workload, with the rework candidates ranked together after the index.
Record the owner's answers as that skill's "Record the answers" section describes,
in the intent record of the area the traded behaviour belongs to.
