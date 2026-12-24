# Curiosity package on a damage-each-opponent commander

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | Y'shtola, Night's Blessed; in general, any commander that damages each opponent |
| Bracket | 5 (researched as the old bracket 4) |
| Status | adopted (reviewer-sourced) |
| Source | Reviewer feedback round 1: "no reason not to play curiosity package". **Our process missed it**, so it's the target of the Y'shtola back-test |
| Why unplayed | overlooked by our build: Ophidian Eye was in v1.1, the other pieces weren't. EDHREC listed Tandem Lookout as a high-lift card |
| Replaces or competes with | Generic card advantage (Frantic Search) |
| Package | [curiosity](../../packages/curiosity.md) |

## Hypothesis
Y'shtola damages each opponent, so "whenever enchanted creature deals damage to an opponent, draw" triggers once per opponent: 3 cards per trigger, per piece.

## Evidence
- **Y'shtola:** "Y'shtola deals 2 damage to each opponent" on each noncreature spell costing 3 or more.
- **Curiosity and Ophidian Eye:** "Whenever enchanted creature deals damage to an opponent, you may draw a card."
- **Tandem Lookout** grants the same ability to both paired creatures.
- **Delney** doubles Y'shtola's trigger: 6 draws per spell per piece. Delney also doubles Tandem Lookout's granted trigger, but not the auras' own triggers (see [hooks.md](../hooks.md) rules notes).

## Comparison
| Measure | Curiosity package | Frantic Search (replaced) |
|---|---|---|
| Cards and mana | 1–3 mana each, on a commander already out | 3, effectively free |
| Card advantage | 3 cards per Y'shtola trigger, per piece | card filtering, no gain |
| Resilience | auras lose two cards if Y'shtola is removed; Lookout re-pairs | — |
| Measured | no: reasoned |

## Verdict
**Adopted** in Y'shtola v1.3. The process lesson: the commander audit should run before the role slots are filled. Strategy v3 now does this (section 6).

## Back-test (2026-12-11)
The [blind back-test](2026-12-11-yshtola-backtest.md) found Curiosity and Tandem Lookout independently, in step 2's first hook query: `id<=wub o:"deals damage to an opponent" o:"draw a card"`. It also derived the Delney rules note (granted trigger doubled, aura trigger not) on its own.
- Blind verdicts: Curiosity adopt, Lookout second angle.
- New risk, reasoned: Lookout's draw is mandatory. With Delney that's up to 12 cards per spell, so in long games watch for decking.
