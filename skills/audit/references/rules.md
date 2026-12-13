# Weigh a design

Read the owner's goals, Stakes and supplied ratings. A guarantee is something the user can depend on, recorded or implicit. Look for what shipped defaults allow, what tests insist on, what a past fix restored and what saved data means.

List affected guarantees once in user terms. Record the source of each, accepted substitutes, machinery kept solely for it and examples of the loss without it. Separate the owner's words from inferences. Give goals-first designers the promises without the implementation details.

- **Must keep.** Preserve the guarantee or a substitute the owner accepted. Where no design can do so, show the cost of that constraint.
- **Would trade.** Demonstrate the simplification and the price on real cases. Give both outcomes to the owner.
- **Don't care.** Count the loss. The rating allows considering removal in a rework.
- **Unrated or unclear.** Investigate freely. Flag conflicts and preserve existing must-keeps pending resolution. Silence changes no rating.

Only the owner sets ratings and run-specific tolerances. Apply tolerances only to that run. Update affected agents, records and conclusions if an answer changes.

Any design decision can be questioned. Identify which reason has lapsed, which need the alternative still meets, or which change needs the owner's word. Keep a trade conditional until decided. Apply project protections throughout.
Judge by what users can achieve, recurring resources, maintenance and risk. State upfront work separately. Prefer the smaller alternative if it leaves no lasting disadvantage or the broader design costs more to own than its additional gains justify.

## After a challenge

- A false premise, or proof no design meets a binding need, defeats the proposal. Cite the evidence.
- If a mechanism breaks, a must-keep is lost or the design mishandles a case protected by Stakes, challenge the design. Try a different representation, wider change or combination before giving up the goal. Check whether pieces answer each other's objections.
- An owner trade stays visible even if the change would contradict today's implementation.

Attack each materially different proposal supporting the verdict once. Changing the underlying rule, adding a risk or combining proposals can require a fresh whole-design challenge. Rewording or a local repair to an attacked case gets direct verification. If the replacement still breaks, report it open with the counterexample, untested remedy and next decisive question. Stop there. Mark speculative proposals untested.
