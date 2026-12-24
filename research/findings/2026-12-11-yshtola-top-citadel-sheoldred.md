# Sensei's Divining Top with Bolas's Citadel and Sheoldred

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | Y'shtola v1.2 (Citadel and Sheoldred already in) |
| Bracket | 5 (researched as the old bracket 4) |
| Status | rejected |
| Source | Commander Spellbook `find-my-combos` on v1.2 (almost-included) during the [blind back-test](2026-12-11-yshtola-backtest.md) |
| Why unplayed | overlooked; Top is 8% of Y'shtola decks |
| Replaces or competes with | Exquisite Blood drain; also the W5 Citadel–Top–Aetherflux candidate in decks/yshtola-packages.md |
| Package | — |

## Hypothesis
Top adds a third combo from one slot, since Citadel and Sheoldred are already in the deck.

## Evidence
Card text checked on Scryfall:
- **Sensei's Divining Top** {1}: "{T}: Draw a card, then put this artifact on top of its owner's library."
- **Bolas's Citadel:** "You may play lands and cast spells from the top of your library. If you cast a spell this way, pay life equal to its mana value rather than pay its mana cost."
- **Sheoldred, the Apocalypse:** "Whenever you draw a card, you gain 2 life."

Each loop: pay 1 life, draw 1, gain 2. That's +1 life and +1 card. With a "gain → lose" payoff (Sanguine Bond, Vito, Enduring Tenacity), each loop also drains 2.

It's a 3–4 card combo: Citadel 6, Sheoldred 4, Top 1, and a payoff to win outright. Top's mana value 1 never triggers Y'shtola.

## Comparison
| Measure | Top loop | Exquisite Blood drain |
|---|---|---|
| Cards and mana | 3–4 cards, about 11–16 mana | 2 cards, 9–10 mana |
| Tutor coverage | Enlightened: Top, Citadel. Black tutors: any | Enlightened: both |
| Resilience | two of the pieces are creature and artifact, but there are 3–4 of them | 2 enchantments |
| Speed | wins the turn it's assembled | wins on the next life gain |
| Slots displaced | 1 | — |

## Verdict
**Reject.** It needs more cards and more mana than the existing combo for the same result, and Top doesn't feed Y'shtola.
- **Reopen** if Aetherflux Reservoir comes in (the W5 candidate), where Top becomes the shared piece.
