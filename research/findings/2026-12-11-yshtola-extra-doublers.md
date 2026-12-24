# More trigger doublers for Y'shtola: Roaming Throne and Wizard's Staff

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | Y'shtola, Night's Blessed |
| Bracket | 5 (researched as the old bracket 4) |
| Status | rejected |
| Source | Hook search `id<=wub o:"additional time"` during the [blind back-test](2026-12-11-yshtola-backtest.md) |
| Why unplayed | Roaming Throne: overlooked (11% of Y'shtola decks). Wizard's Staff: anti-synergy (found by this comparison) |
| Replaces or competes with | Delney, Streetwise Lookout (the established doubler) |
| Package | — |

## Hypothesis
A second doubler stacks with Delney, so her trigger happens 3 times (6 damage to each opponent per spell), and gives a backup if Delney dies.

## Evidence
Card text checked on Scryfall:
- **Roaming Throne** {4}, 4/4 artifact creature, ward {2}: "As this creature enters, choose a creature type… If a triggered ability of another creature you control of the chosen type triggers, it triggers an additional time." Y'shtola is a Cat Warlock.
  - It stacks with Delney: each applies once, so her trigger happens 3 times.
  - It also doubles Tandem Lookout's granted trigger on her.
- **Wizard's Staff** {1}{U}, equipment: "Equipped creature has prowess… If a triggered ability of equipped creature triggers, that ability triggers an additional time. Equip Wizard {1}. Equip {3}." Y'shtola isn't a Wizard, so the equip cost is {3}.
  - **Anti-synergy:** prowess makes her 3/5 after the first noncreature spell in a turn. From then on Delney stops doubling her for the rest of that turn, so the Staff mostly replaces Delney's doubling rather than adding to it.
  - Same failure as Helm of the Ghastlord (see [rejected.md](../rejected.md)).

## Comparison
| Measure | Roaming Throne | Wizard's Staff | Delney (established) |
|---|---|---|---|
| Cards and mana | 4 | 2 + equip 3 | 3 |
| Tutor coverage | Enlightened, black tutors | Enlightened, black tutors | black tutors |
| Resilience | ward {2}; artifact or creature removal | stays on the battlefield; re-equip 3 | 2/2, dies to anything |
| Speed | ×1.5 on top of Delney (2 → 3 triggers) | breaks Delney after the first spell | ×2 |
| Bracket fit | fine | fine | fine |
| Slots displaced | one engine or value slot | one slot | — |

## Verdict
**Reject both.**
- **Wizard's Staff:** anti-synergy with Delney.
- **Roaming Throne:** a 4-mana card that adds +50% only when Delney is already out. Bloodletter (×2 on your turn) or Curiosity pieces give more per slot.
- **Reopen Throne** if Delney is cut, or if the deck goes all-in on the burn clock.
