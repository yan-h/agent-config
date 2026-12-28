---
name: design-review
description: Review a change for correctness and for whether a different design would leave less long-term debt. Use when asked to review a diff, branch or PR.
---

# Review the design, not only the diff

The target is the PR, branch or path the invocation names, or the current branch's diff against the primary branch when it names none.
In Claude that text is `$ARGUMENTS`; in Codex it is the text following `$design-review`.

Read the project's local contract and roadmap, the intent records of the areas the change touches, and the issue or PR description behind it, before starting.
A recorded decision the change collides with is weighed as the global preferences say: superseding it is an alternative like any other, or a question where they make it the owner's.
None is reopened here otherwise, except a decision this change is the first to build, as `references/design-pass.md` says.

## Correctness

Run a correctness review in parallel with the design pass, in a fresh subagent:
brief it to run the review tool the project contract names, or the host's review command, or where neither exists to review the diff against the project contract.
Have it say of each finding whether its case lies within the use and load the stakes record states, and the worst the case does.
Name the commit, and brief it as the global delegation guidance says of a subagent that shares a checkout.
Do not run that tool in your own session: Claude Code's `/code-review` loads into the calling context, so the author reviews its own change.

## Design

Do this pass yourself, unless you wrote or shaped the change: its author is anchored to the design it chose.
If you wrote or shaped it, brief a fresh agent with the change at a named commit, the owner's words from the issue or conversation, the project contract, the intent records of the areas the change touches, and `references/design-pass.md`, and use its result as the design pass.
Leave your own view of the change out: no alternatives you suspect, no list of things to weigh, no cost prior, no fix direction for a defect you know of (state the defect alone), and no choice of yours described as the owner's; send design-pass.md itself, not a summary.
Passes given the author's view patched what they were pointed at and returned the author's own suspicion as their top finding.
Do not edit the checked-out tree while it reads, or it reviews a tree that moves under it.
In Claude, run that agent as an Opus subagent, risky changes included: Fable matched Opus at several times the quota, and the defects both missed came from other hosts' reviewers (yan-h/agent-config#149).

The pass itself, and the shape of the report, are in [references/design-pass.md](references/design-pass.md).

## Other hosts' reviewers

Only the PR or branch coordinator runs outside reviewers on PATH, never subagents or review passes.
Codex runs Gemini and Claude Code. Claude runs Codex and Gemini. Gemini/Antigravity runs Codex.
Start two background passes per reviewer, all in parallel with each other and the host's, each limited to one hour.
Review correctness against the merge base with the freshly fetched primary branch.
Give design reviewers the Design section's fresh-agent brief including `references/design-pass.md` in full.
Include global rules on guarantees and tradeoffs and the text of cited issues, since reviewers may lack global instructions and network access.
Run each outside the host's sandbox for network and credentials as `<this skill's folder>/scripts/review-pass codex|gemini|claude <checkout> <full head SHA> <full merge base SHA> <output file> <brief file>`.
Never assemble flags yourself because zsh passed flags held in a variable as one word.
Set `ANTHROPIC_MODEL` per Claude invocation as global preferences specify.
Wait for all before acting. Report launch failures, errors and timeouts without blocking.

- **Codex** (`codex`): its passes found confirmed defects no other did (yan-h/agent-config#124).
  Its correctness pass takes no brief.
- **Gemini** (`agy`) and **Claude Code** (`claude`) take the Correctness brief with the PR description. Have them review directly against the contract.

Run each outside pass once, on the first head requiring that pass. Verify findings equally regardless of verdict. Only the host's verdict directs the work.
Attribute findings and report each reviewer's model, verdict and alternatives alongside the host's.

## Report

Report as that file says.

Change no code in this pass; run from `review-and-merge`, that skill says what follows it.
The owner chooses which alternatives to take; offer to implement them, and file those placed in a follow-up as issues.
