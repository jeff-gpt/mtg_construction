# Doubling Y'shtola's burn: Delney and Bloodletter

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | Y'shtola, Night's Blessed |
| Bracket | 5 (researched as the old bracket 4) |
| Status | adopted, not yet measured |
| Source | Delney: EDHREC lift (in v1). Bloodletter: hook search on "life loss" while answering reviewer round 1 |
| Why unplayed | Bloodletter: likely the {1}{B}{B}{B} cost in a three-colour deck |
| Replaces or competes with | Exquisite Blood as the only real way to win |
| Package | none yet; in the Y'shtola v1.3 notes ("Burn amplifiers") |

## Hypothesis
Y'shtola's burn alone is too slow: 20 qualifying spells to kill from 40. Each amplifier halves that.

## Evidence
- **Delney:** "If a triggered ability of a creature you control with power 2 or less triggers, that ability triggers an additional time." Y'shtola is a 2/4.
- **Bloodletter:** "If an opponent would lose life during your turn, they lose twice that much life instead. (Damage causes loss of life.)"
- **Damage per spell to each opponent:** 2 alone, 4 with one, 8 with both. That's 20, 10 or 5 spells from 40 life.
  - Only Delney's doubling also applies on opponents' turns.
- **Bloodletter's cost** {1}{B}{B}{B} needs 33 black sources to cast on curve. The deck has 28.75.

## Comparison
Not yet measured. The assembly simulation is needed to compare "Y'shtola plus one amplifier, then N spells" against "assemble Exquisite Blood and a payoff".

## Verdict
**Adopted** in v1.3 on reasoning. Re-test when the assembly simulation exists. Bloodletter is also reviewer question 2 in the v1.3 notes.

## Back-test (2026-12-11)
The [blind back-test](2026-12-11-yshtola-backtest.md) found Bloodletter independently, in step 2's second hook query: `id<=wub o:"would lose life"`. The same query also returned Selenia, the Cursed Heart, rejected at 6 mana.
- Blind verdict: second angle (a clock that doesn't need Exquisite Blood).
- The same pass rejected two more doublers; see [extra doublers](2026-12-11-yshtola-extra-doublers.md).
- Archfiend of Despair (reviewer question 2) was classed as worse than Bloodletter at mana value 8.
