# Rules for every agent in the audit

## What is open

Every recorded decision is open: a candidate may supersede any record, any intent entry the owner chose, and any contract the project calls hard.
So is every guarantee, as the next section says by its rating.
The audit proposes; the owner decides.
Treat unclear guarantees as open for investigation. Mark them unclear and identify the decision they require.
For each record a candidate supersedes, identify the reason that lapsed, how the target still meets the need, or the loss needing an owner decision.

## Guarantees and their ratings

A guarantee is what the product promises its user, recorded or not: a behaviour, a look, a capability, identity between runs or builds, a performance target, compatibility with saved data or a host.
Left to themselves, agents hold an unrecorded guarantee fixed, such as seamless output across structural edits or identical output between builds.

Read the supplied ratings first. Flag conflicts, retaining must-keeps until the owner resolves them.

- **Must keep:** losing it is an attack on the shape. Find the form that keeps it, or the form the rating accepts instead.
  Where no form keeps it, the candidate ends, and is reported as what that guarantee costs.
- **Would trade for a large simplification:** open. The candidate names what a user loses, on which real cases, and what goes with it; the owner decides with that size in hand.
- **Don't care:** open, and no attack. The candidate counts what goes.
- **Unrated or unclear:** investigate freely. Size the loss. Only the owner can assign a rating.

Tolerances the owner stated for this run, listed in the file, decide what counts as a cost, over the standing preferences where the two differ.

## How a candidate is judged

- **Upfront effort never decides.** State it as a fact.
  What decides is what lasts: what the design costs to own, what it puts at risk, and what it removes.
- **An attack on the problem ends the candidate in every shape.**
  Its premise is false or obsolete, or no form can meet a binding requirement. A guarantee offered for trade or awaiting a decision is conditional. Keep both outcomes visible.
- **An attack on the shape holds against this design but not against the outcome:**
  a hard case the project's stakes record pays for, as the global preferences say of what a project guarantees, that it gets wrong, a must-keep guarantee it loses, a piece that does not work alone, a binding need this form leaves unmet.
  It is answered by reshaping first: a wider rework, a combination with another candidate or variant, a different mechanism for the same outcome.
  The reshaped candidate is a new candidate, untested until something attacks it.
  A candidate for which no answering shape is found is set aside with the attack recorded, not counted as defeated on the problem.
- **Choose a smaller form** when it leaves no lasting disadvantage or when the larger form's continuing costs and risks outweigh its additional gains. Show the difference.

An agent left to itself judges by whether a piece is worth its cost, and stops at the first form that survives:
red teams have defeated variants one at a time whose objections answered each other once the variants were combined.

## What you may do

- Work read-only on the primary branch unless your task gives you a worktree of your own for scratch code. Leave nothing of it committed. Your report file is your one write outside it.
- No commits, pushes, pull requests or tracker writes. Never change the checked-out branch of a checkout you share.
- No subagents.
- Nothing identifying goes in a web query: no project or owner name, no repository address, no file contents.
- Parallel agents' timings distort each other. Report your own as rough, with the load at the time,
  and hand back as an exact command any timing a verdict rests on, for the coordinating session to take serially.
- Write your report to the path your task names, and return it as your answer too.
  List in it what you read whole, and what you did not check.
