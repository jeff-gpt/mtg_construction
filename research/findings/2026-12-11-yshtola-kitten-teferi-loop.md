# Displacer Kitten and Teferi: a one-card second combo for Y'shtola

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | Y'shtola, Night's Blessed; any Esper deck with Teferi, Time Raveler and a cheap rock |
| Bracket | 5 (researched as the old bracket 4) |
| Status | second angle (reasoned, not simulated) |
| Source | Commander Spellbook `find-my-combos` on v1.2 (almost-included: Teferi + Displacer Kitten + Sol Ring / Mana Vault), then a rules check against Y'shtola's trigger. Found during the [blind back-test](2026-12-11-yshtola-backtest.md) |
| Why unplayed | overlooked: 9% of Y'shtola decks on EDHREC; Teferi sits in the removal slots, so the deck doesn't look like a combo deck |
| Replaces or competes with | Exquisite Blood drain as the only combo |
| Package | none yet (would be a new package) |

## Hypothesis
Teferi, Time Raveler (already in the deck) plus one new card, Displacer Kitten, gives an infinite loop at sorcery speed under Teferi's own "opponents cast only at sorcery speed". Y'shtola can be its outlet, so the combo doesn't need any of the enchantments.

## Evidence
Card text checked on Scryfall:
- **Displacer Kitten** {3}{U}, 2/2: "Whenever you cast a noncreature spell, exile up to one target nonland permanent you control, then return that card to the battlefield under its owner's control."
- **Teferi, Time Raveler:** "Each opponent can cast spells only any time they could cast a sorcery." / "−3: Return up to one target artifact, creature, or enchantment to its owner's hand. Draw a card."
- **Sol Ring** {1}: taps for {C}{C}. **Mana Vault** {1}: taps for {C}{C}{C}. **Arcane Signet** {2}: one mana of a commander colour. **Basalt Monolith** {3}: taps for {C}{C}{C}.

The loop (main phase, stack empty):
1. Tap the rock for mana. Teferi −3: return the rock to hand, draw a card.
2. Recast the rock. Kitten triggers: blink Teferi. He returns as a new object with 4 loyalty and can activate again.
3. Net per loop: Sol Ring +1, Mana Vault +2 colourless. Arcane Signet −1 colourless but +1 coloured, so alternating Vault and Signet loops gives unbounded mana of any of her colours.

Finishes:
- **Y'shtola as the outlet:** loop a colourless permanent of mana value 3+ (The One Ring, already in v1.2, or Basalt Monolith if added). Each cast triggers her: 2 to each opponent.
  - Basalt Monolith is mana-neutral (cast 3, tap 3), so each loop is one trigger and one card drawn.
  - With only v1.2 cards: 2 Vault loops pay for one One Ring loop, which is 3 draws per trigger.
- **Or** use the mana and draws to cast Exquisite Blood and a payoff from hand.
- **Decking limit (reasoned):** Teferi's draw is mandatory. From 40 life, Y'shtola needs 20 triggers alone, 10 with Delney, 5 with Delney and Bloodletter. That's 20–60 draws, depending on the rock. Basalt or an amplifier keeps it safely inside the library; One Ring loops alone from 40 life would not. Simulate this before trusting it.
- **Delney doubles Kitten's trigger** (power 2). That's harmless: the second blink can target another permanent.

## Comparison
| Measure | Kitten loop | Exquisite Blood drain (established) |
|---|---|---|
| Cards and mana to assemble | Kitten 4 + Teferi 3 + Sol Ring/Vault 1 (+ Signet 2 or Basalt 3). Only Kitten is a new slot | Exquisite Blood 5 + Bond 5 or Tenacity 4: 9–10 mana |
| Tutor coverage | Demonic, Vampiric, Seal find Kitten or Teferi; Enlightened finds the rock only | Enlightened finds both pieces; black tutors find either |
| Assembly turn | reasoned: turn 5–6 with Sol Ring out early; Teferi is often already on the battlefield as removal | reasoned: turn 5–6 |
| Resilience | Teferi stops instant-speed responses to the loop itself (only abilities can interrupt). Kitten is a 2/2 that dies to any removal before the combo turn. Wipes hit both | each loop step is a trigger that can be answered by instant-speed enchantment removal. Survives creature wipes |
| Speed | wins the turn it's assembled, at sorcery speed | wins on the next life gain, at any speed |
| Bracket fit | bracket 5. Displacer Kitten became a Game Changer (Combo Pieces) on 2026-12-14, so it adds one; when this was researched it added none | same; no Game Changers in the core |
| Slots displaced | 1 (Kitten) | — |

The two lines are stopped by different answers: the Blood loop by enchantment removal, the Kitten loop by creature removal before it starts. The Kitten loop is also the one way the deck uses Y'shtola herself as the kill.

## Verdict
**Second angle.** For one slot it adds a combo that attacks on a different axis (creature + planeswalker, protected by Teferi's static) and draws through the deck on the way. Kitten also has value alone: each noncreature spell can re-buy Orcish Bowmasters or Opposition Agent.

What would change it:
- **Reject** if the package-assembly simulation shows decking before lethal without Basalt Monolith or an amplifier.
- **Adopt** if the table's removal is mostly enchantment-based.
