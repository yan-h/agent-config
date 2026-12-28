# Intent record: the rules

The owner's answers about this repository's own rules: the global files, the
authoring contract and the skills. One line per decision, as the `audit`
skill's "Record the answers" section says. Nothing the owner did not answer is here.

## Growth

- **A word ceiling for every rule file, enforced by `scripts/check.py` and run on every pull request.** Yes. 2026-11-14, drift audit #103 (G1); tracked in #105.
- **This repository is pulled when a session starts on the Mac, as in cloud sessions.** Yes. 2026-11-14, #103 (G2); in #104.
- **Evidence in skills.** As in the always-loaded files: each rule keeps one reason clause, and counts and further anecdotes stay in the pull request. 2026-11-15, PR #116.

## What goes to the owner

- **Superseding a recorded decision when nothing the owner sees or hears changes.** The session decides and reports the record and the reason; it asks first only when he would see or hear the change. 2026-11-14, #103 (D1); in #104.
- **Whether behaviour and speed hold between a rework's migration steps.** Only at the end, unless he says otherwise; not asked. 2026-11-14, #103 (D2); in #104.
- **A listening or looking check as a gate on a merge.** It does not hold a merge unless he asked for it to. 2026-11-14, #103 (D3); in #104.
- **A command a session could run itself.** It is run, not handed to him. 2026-11-14, #103 (D4); in #104.
- **Filing an issue or adding a comment in his own repositories.** Needs no word from him, and is not severe in the stakes record. 2026-11-14, PR #101.
- **Editing, closing or reopening an issue in his own repositories.** Needs no word from him ("I basically always approve edits when they ask"; "Close and reopen can happen autonomously too"); a session leaves his own words in an issue unchanged. 2026-11-18, PR #126, superseding PR #101's lines on issue edits and closures.
- **Merges.** Still need his word; one agreement covers the set it describes. 2026-11-14, PR #101.
- **Design choices, what he sees or hears, and what to do next.** Stay questions. 2026-11-14, #103.

## Always-loaded files

- **Evidence in `global/AGENTS.md` and `global/claude/CLAUDE.md`.** Each rule keeps one reason clause; counts stay in the pull request that measured them. 2026-11-14, #103 (A1); in #104.
- **Zed in the stakes record's Use line.** Dropped. 2026-11-14, #103 (A2); in #104.
- **Five sentences stated elsewhere** (frequency and severity, the producer check, "keep existing behaviour is not a reason", two lifecycle details, overage and the `resumable` cache). Cut or folded in. 2026-11-14, #103 (A3); in #104.

## Review-and-merge chain

- **Whether each PR of a set must work on its own before the next merges.** No ("I don't care about intermediate states working"): the set gates once on its combination and merges together. 2026-11-27.
- **The effort of Claude's review and design passes.** High where Codex or Gemini read the same change beside them, xhigh otherwise; audit surveys stay at xhigh. 2026-11-27, #146, superseding PR #143's xhigh for every review.
- **The effort of Gemini's and Codex's review and design passes.** Stay at xhigh even when another host's reviewers read the same change ("Let's stay at xhigh"); the `high` exception moves to `global/claude/CLAUDE.md`. 2026-12-11.
- **Gemini beside Claude's reviews.** Kept after its trial (#137), without the per-PR trial comment. 2026-11-27, #146.
- **Other hosts' reviewers from Gemini and Codex sessions.** Gemini runs Codex's passes in parallel with its own, and Codex runs Gemini's, as Claude runs both. 2026-12-11. The Codex choice is superseded below.
- **Reviewers from Codex sessions.** Run Claude Code alongside Gemini for correctness and design. 2026-12-27.
- **Sizing the reviewer panel by a change's risk.** No: Codex and Gemini read every change that gets a review, since their quota is spare. 2026-11-27, #146.
- **Who settles a review question that is the owner's.** Only his own words: chat, an issue or comment he wrote, a recorded decision, an intent record, the global preferences. An agent-written issue or PR description does not. 2026-11-14, #103 (B1); in #104.
- **"Autonomously", and a fix the stakes record pays for.** The fix is made, or the PR stays open. 2026-11-14, #103 (B2); in #104.
- **The unasked API call before a design reaches the owner.** Kept at November 2026's pace of spending; when the month's credits run out, sessions fall back to a subagent. 2026-11-14, #103 (B3).
- **The unasked API call on a plan before building it.** Where the plan chooses between designs differing in lasting cost and the owner did not choose; skipped once the credits run out. 2026-11-21.
- **Which model runs a change's design pass, when a fresh agent runs it.** An Opus subagent; Fable instead where the agent judges the change hard enough to need it, over `ask-api` unless only a subagent can carry the context, and always where the change touches a case its stakes record calls severe, persistence, concurrency or a public interface; a Fable subagent once the credits run out ("make it use a fable subagent", 2026-11-30), with an Opus subagent beside each Fable pass while the trial (#149) runs. The credits otherwise go to Fable work, since a credit dollar on Fable saves about 1.5 times the quota one on Opus does, from the limit that fills first, and November's ran out by the 18th. Fable stays for architecture choices, reworks and designs going to the owner, which nothing has yet compared. 2026-11-20, PR #130; the Fable check on an Opus pass's conclusions replaced by the agent's judgement, PR #131; Opus off the API, 2026-11-21; the Fable bar, 2026-11-21; Opus goes over `ask-api` only on the owner's word, as the reset date varies.

## Audits

- **Fixes swept from a drift or maintainability audit.** They get the design pass, as performance fixes do. 2026-11-14, #103 (C1); in #104.
- **Proving that shorter audit text finds the same things by replaying a past audit.** Dropped as too expensive ("stop the expensive verifications"); the same brief also did not reproduce its own findings. The change that condenses them (#110) is gated instead on a line-by-line trace of the old text into the new and a read of existing transcripts for whether each method step ran; no further replays or pooled runs. 2026-11-14, #110 (1).
- **The audits' shared text.** Moved word for word into one place, with every difference between the copies listed; then cut by a list with word counts that he takes whole or strikes from. 2026-11-14, #110 (2).
- **The audit commands.** Today's five are kept, for now. 2026-11-14, #110 (3). Reopened below.
- **`audit-premises` and `audit-merges` in that change.** Premises comes under the shared text, and its length waits for a draft; the merge audit's wording is left alone. 2026-11-14, #110 (4).
- **Audit redesign.** Combine area surveys with independent end-to-end investigations, challenge the checks, compare simpler designs on realistic work and track findings together. Bring consequential decisions in one batch. 2026-12-12.
- **Audit structure.** Reopen the five-command decision for a complete overhaul. Judge the system by how well it helps maintain the owner's projects. 2026-12-12, reopening #110 (3) and the initial redesign.

## Rework skills

- **`propose-rework` rating guarantees up front, and either rework skill asking for tolerances.** Dropped; tolerances are taken only when he states them. `audit-premises` keeps its rating step until a run has tested it. 2026-11-14, #103 (E1); in #104. Superseded for premises ratings by the next entry.
- **Premises ratings.** Keep the inventory and reuse recorded ratings. Investigate unrated guarantees without assuming consent. Ask about consequential losses with the recommendation. 2026-12-12.
- **Attack rounds in `audit-premises` (now `audit`).** One per form; further rounds belong to `propose-rework`. 2026-11-14, #103 (E2); in #104, and the round cap is tracked in #89.
