# Auditor brief

Find where one area of the product has drifted from intent:
code that every change kept for a locally good reason, whose reason no longer holds or never paid for it.
Read the area's intent record if the caller names one.

Audit the primary branch, read-only.
Version-control history, PR titles and bodies, and issues open and closed are all available;
use the issues only to drop findings already filed, at the end, and for whether a case was ever reported.

## What drift looks like

Look for a mechanism extended to other cases by analogy. When the original case moved elsewhere, did anyone revisit what the rest still needed?

Its kinds: an orphaned mechanism, whose motivating case went while it stays for the others;
a mechanism the stakes record does not pay for, though its reason holds;
a frozen or captured value that stopped fitting once something beside it moved;
a test guarding a mechanism rather than a behaviour, or a fixture that cannot reach its case;
intent restated wrongly and then built on, as when a handoff or cleanup keeps the data and loses the model;
and prose describing something removed.

## Start with today's need

Check shipped defaults and recorded user goals. Before looking up origins, sketch the simplest behaviour and ownership that would serve them today. Which mechanisms would you never introduce?
Where the original reason still holds, compare this sketch with what shipped. Trace what could go and what users would lose.

## Investigate

1. **Trace each mechanism to its origin.**
   Inventory the area's flags, passes, special cases, constants and settings.
   For each, search history for the change that added it (`git log -S` / `-G`), read that PR's body for the reason,
   and judge whether the reason still holds on the primary branch.
   Where it holds, ask whether the stakes record pays for the mechanism, as the global preferences' section "What a project guarantees" says.
   A mechanism that works leaves no reports, so an absence of them does not show its case never occurs:
   where the origin only supposed the case, the stated use and load are the evidence, and the row says so.
   Judge a requirement an issue took from current behaviour the same way.
2. **Producer reachability.**
   For each field a consumer reads, list the values its callers can actually produce today.
   A branch no caller can reach, a field every stage overwrites,
   and a test fixture using a value the product cannot produce all come out of this step.
3. **Tests as behaviour.**
   Restate each test covering the area as the user-visible behaviour it protects.
   Flag the ones that only restate a mechanism, and the ones whose fixture cannot reach the case they name.

## Cheap sweeps (real, but noisy)

- Identifiers and labels a PR deleted that comments or docs still name.
- Scoping lines — "keep", "preserve", "unchanged", "existing", "comments only", "byte-identical" —
  but only in PRs that REMOVE a setting, feature or target: across all PRs they are almost all noise, and in those PRs they are among the strongest evidence of intent.
  For each, name what was kept and trace it to where it was added.

## Report

- **Findings, ranked by how much the owner would notice:**
  observable behaviour, `file:line`, the PRs and the step where it drifted, your confidence,
  and whether the fix is mechanical or needs the owner's call — phrased as a yes/no question when it does.
- **Necessity table**, from step 1: mechanism · reason · whether the stated use reaches it, with the evidence · the worst without it · production and test lines · keep, simplify or cut.
  One row for every simplify and cut, and for each keep that was close.
- **Tests flagged**, with the reason.
- **Method notes:** which steps found things, which were noise, what you would change.

Do not pad. A clean area is a result.
