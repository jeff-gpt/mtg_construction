# Y'shtola trigger density at no net mana: free 3+ spells and 3+ rocks

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | Y'shtola, Night's Blessed; any "noncreature spell with mana value 3 or more" commander |
| Bracket | 5 (researched as the old bracket 4) |
| Status | second angle (reasoned) |
| Source | Hook search (enablers for "cast a noncreature spell costing 3 or more"): `-t:creature mv>=3 o:"untap up to"`, alternative-cost and rock queries. Found during the [blind back-test](2026-12-11-yshtola-backtest.md). It answers v1.3 reviewer question 4 (trigger density) |
| Why unplayed | overlooked: Unwind 47%, Rewind 38%, Relic of Legends 50% of Y'shtola decks on EDHREC, but not in our lists; Treachery and Thran Dynamo are rarely played with her |
| Replaces or competes with | Cheap cards that don't trigger her (Counterspell, Dovin's Veto, Swan Song, Brainstorm) and the Talismans |
| Package | none yet |

## Hypothesis
Her trigger rewards mana value, not mana spent. Cards with mana value 3+ that refund their mana, or make mana, give a trigger (2 to each opponent, 2 life, a Curiosity draw per opponent) at no net cost. They beat cheap cards of the same role, which never trigger her.

## Evidence
Card text checked on Scryfall:

| Card | Mana value | Net cost | Text that matters |
|---|---|---|---|
| Treachery | 5 | 0 | "When this Aura enters, untap up to five lands. You control enchanted creature." |
| Rewind | 4 | 0 | "Counter target spell. Untap up to four lands." |
| Unwind | 3 | 0 | "Counter target noncreature spell. Untap up to three lands." |
| Flawless Maneuver | 3 | 0 | "If you control a commander, you may cast this spell without paying its mana cost. Creatures you control gain indestructible until end of turn." |
| Frantic Search (in v1.2) | 3 | 0 | draws 2, discards 2, untaps three lands |
| Thran Dynamo | 4 | 4, then +3 a turn | "{T}: Add {C}{C}{C}." |
| Relic of Legends | 3 | 3, then +1 or +2 a turn | "{T}: Add one mana of any color. / Tap an untapped legendary creature you control: Add one mana of any color." |

- **Rewind and Unwind** need 4 or 3 lands open, not 2, but the lands come back. Under Y'shtola each one is a counterspell plus 6 damage and 3 Curiosity cards.
- **Treachery** is the deck's best removal under her: it steals the best creature, costs nothing net, and triggers her.
- **Relic of Legends** can tap Y'shtola herself (she has vigilance and no reason to attack), plus Delney, Kambal, Lotho and Sheoldred.
- **Flawless Maneuver** is free with her on the battlefield. It's a trigger plus partial wipe protection, but it doesn't stop Toxic Deluge or Farewell.

## Comparison
| Measure | Free 3+ spells and 3+ rocks | Cheap non-triggering cards (Counterspell, Dovin's Veto, Talismans) |
|---|---|---|
| Cards and mana | same slot count; Rewind/Unwind need 1–2 more lands open | 2 mana |
| Tutor coverage | Mystical: Rewind, Unwind, Flawless Maneuver. Enlightened: Treachery, Thran Dynamo, Relic | Mystical: counters; Enlightened: Talismans |
| Assembly turn | Thran Dynamo and Relic come down a turn later than a Talisman, so they compete with turn-3 Y'shtola | Talisman on turn 2 is better for casting her early |
| Resilience | Unwind only counters noncreature spells. Dovin's Veto can't be countered | — |
| Speed | each one is a full Y'shtola trigger: 2 to each opponent (4 with one amplifier), 2 life, a Curiosity draw per opponent | no trigger |
| Bracket fit | no Game Changers | — |
| Slots displaced | 1:1 with the cheap cards | — |

Reasoned, not measured. The cost is tempo: the rocks are a turn slower than Talismans, and Rewind and Unwind need more mana open.

## Verdict
**Second angle.**
- **Treachery and Rewind:** adopt over Counterspell or Dovin's Veto in a control build. They are the strongest cases: same role, no net mana, plus a trigger.
- **Thran Dynamo:** adopt in place of a non-triggering card rather than a Talisman, since the Talismans feed turn-3 Y'shtola.
- **Unwind, Relic of Legends and Flawless Maneuver:** keep as options.
- **To change the verdict:** measure Y'shtola's cast turn with the rocks swapped (`scripts/mana_sim.py`), and count triggers per game once the assembly simulation exists.
