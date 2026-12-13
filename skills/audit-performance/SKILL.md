---
name: audit-performance
description: Audit a project, or one named area or workload, for measurable latency, throughput and recurring resource costs. Started only by the repository owner invoking it explicitly.
disable-model-invocation: true
---

# Audit performance and capacity

Only an explicit owner invocation starts this. Follow the named sections of [`audit`](../audit/SKILL.md). If missing, say so and stop. Start with its "Establish the baseline" section.

Use the named area or workload, otherwise cover the workloads the product depends on. Draw them from actual use, benchmarks, contract and roadmap. Map them to the areas they cross, at present and committed sizes.

## Measure first

Measure the build users run with the project's profiling and validation commands. In a performance audit, profile each workload before searching code for slow patterns.

Measure the whole activity through the first correct result observed independently by the consumer. Include transitions and peaks that a steady workload hides.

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

Alongside the survey follow `audit`'s "Test the workflows" section on the measured activities.
Read [the surveyor brief](references/surveyor.md) completely before delegating.
Give each surveyor that brief, one workload's or area's profile, and the workload sizes.
Include Stakes and the pinned revision.

## Prove, sort, then fix

Follow `audit`'s "Track findings" section. A finding needs a measurement at a realistic load. List suspicions with the missing measurement and leave them unfixed.
If the choice could turn on a comparison, prototype the strongest simpler and broader options on the same workload. Weigh recurring savings against new ownership, invalidation and maintenance costs.

Unless the owner restricts the run, make local behaviour-preserving fixes while the harness and baseline are available. Follow `audit`'s "Review repairs" section. Paired measurements and output checks must still cover the reviewed path before any separately authorised merge.

- **Behaviour-preserving and local:** fix it, measure again, and keep the fix only if the gain clears the noise and justifies its complexity.
  A fix that changes what a user sees belongs in the next group instead.
- **Trades behaviour for speed** — staler data, less precision, new limits, visible laziness:
  a yes/no question for the owner, with the gain measured from a throwaway prototype and what is given up.
  Not fixed in this run.
- **Needs a data-model, interface or cross-area change:** a rework candidate.
  One paragraph each: the measured cost, the change it needs, a rough upfront cost, and what it would gain.

## Report

Follow `audit`'s "Report" and "Record the answers" sections. For one workload report directly unless a tracker is needed. Include baselines, numbers at stated loads, clean checks and any harness. Link the cause and resulting PR, trade or candidate for each measured finding.
