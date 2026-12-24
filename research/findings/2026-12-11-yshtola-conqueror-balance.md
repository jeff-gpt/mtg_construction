# Balancing the Exquisite Blood combo: a second "lose → gain" half

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | Y'shtola, Night's Blessed; any deck running the [Exquisite Blood drain](../../packages/exquisite-blood.md) |
| Bracket | 5 (researched as the old bracket 4) |
| Status | second angle (reasoned) |
| Source | Hook search `id<=wub o:"whenever an opponent loses life"`, plus Commander Spellbook `find-my-combos` on v1.2. Conqueror pairs with 3 of the deck's cards. Found during the [blind back-test](2026-12-11-yshtola-backtest.md) |
| Why unplayed | overlooked: 8% of Y'shtola decks. It's a creature, and the package favours enchantments for Enlightened Tutor |
| Replaces or competes with | Enduring Tenacity (v1.3) or Vito (v1.2): a third copy of the abundant half |
| Package | the package already lists Conqueror as a backup |

## Hypothesis
The loop needs one "opponent loses → you gain" card and one "you gain → opponent loses" card.
- v1.2 has 1 of the first (Exquisite Blood) and 3 of the second (Bond, Vito, Tenacity).
- v1.3 has 1 and 2.

Every combo goes through the single Exquisite Blood. A second copy of that half removes the single point of failure for the cost of one payoff.

## Evidence
Card text checked on Scryfall:
- **Bloodthirsty Conqueror** {3}{B}{B}, 5/5: "Flying, deathtouch. Whenever an opponent loses life, you gain that much life. (Damage causes loss of life.)"
- **Exquisite Blood** {4}{B}: "Whenever an opponent loses life, you gain that much life."
- **Enduring Tenacity** {2}{B}{B}: "Whenever you gain life, target opponent loses that much life." It returns as an enchantment when it dies as a creature.

Two-card combos available (Commander Spellbook):
- v1.3 as is: Blood × {Bond, Tenacity} = 2.
- With Conqueror in for Tenacity: {Blood, Conqueror} × {Bond} = 2.

That's the same count. But exiling Exquisite Blood no longer ends the combo plan, and the deck keeps one payoff (Bond) that Enlightened finds.

## Comparison
| Measure | Blood + Conqueror, with Bond | Blood, with Bond + Tenacity (v1.3) |
|---|---|---|
| Cards and mana | 2 cards; Conqueror 5, Bond 5 | 2 cards; Blood 5, Tenacity 4 |
| Tutor coverage | Enlightened: Blood, Bond. Black tutors: any. Conqueror isn't found by Enlightened | Enlightened finds all three |
| Assembly turn | same (reasoned) | same |
| Resilience | survives one Exquisite Blood exile or counter. Spread over two card types | one enchantment exile on Blood ends the combo. Tenacity survives creature wipes |
| Speed | same loop. Conqueror is also a 5/5 flying deathtouch body | same loop |
| Bracket fit | no change | — |
| Slots displaced | Enduring Tenacity | — |

## Verdict
**Second angle.** Swap Enduring Tenacity for Bloodthirsty Conqueror when the table's removal is aimed at enchantments, or when Exquisite Blood keeps getting answered. Keep v1.3's enchantment-only package when Enlightened Tutor coverage matters more.

v1.3 trimmed the same surplus (it cut Vito) but kept the single point of failure. Re-test with the assembly simulation: probability of a live combo by turn N, with one removal spell aimed at the scarce piece.
