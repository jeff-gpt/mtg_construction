# Y'shtola, Night's Blessed: card packages

A **package** is a small set of cards that does one job together: a way to win, an engine, or a
mana base. Writing them down lets us see which lines the deck can take, how many cards each one
needs, what finds them, and what stops them. It also shows which cards do nothing outside their package.

Written for v1.2 (control was chosen for v1.3), in response to the reviewer's feedback (2026-12-11):
1. fewer lands, more mana-positive rocks
2. streamline the win packages, and define them precisely
3. choose a grindy control game or a turbo game
4. more synergy, for example the Curiosity package

## The commander, precisely

> Vigilance. At the beginning of each end step, if a player lost 4 or more life this turn, you draw a card.
> Whenever you cast a noncreature spell with mana value 3 or greater, Y'shtola deals 2 damage to each opponent and you gain 2 life.

- 2/4, so **Delney** (abilities of creatures with power 2 or less trigger again) doubles both of her abilities.
- Her damage is noncombat and hits each opponent, so "whenever this creature deals damage to an
  opponent" cards trigger once per opponent: **three times per spell** in a four-player game.
- She rewards noncreature spells of mana value 3 or more. That pulls against a turbo deck, which wants cheap cards.

## How each package is described

| Field | Meaning |
|---|---|
| Core | The cards that must be on the battlefield (or cast) together |
| Backups | Other cards that can fill a core slot |
| Needs | Total cards and mana to assemble it from nothing |
| Found by | The deck's tutors that can find each piece |
| Stopped by | Common answers at the table |
| Fits | Control, turbo or both |

## Win packages

### W1. Exquisite Blood drain (in v1.2)
- **Core:** Exquisite Blood, plus one of Sanguine Bond, Vito or Enduring Tenacity.
- **How it wins:** any life gain or loss starts a loop that drains each opponent in turn. Y'shtola's own trigger (gain 2) starts it.
- **Needs:** 2 cards and about 8–9 mana (Exquisite Blood 5, plus Vito 3, Tenacity 4 or Bond 4).
- **Found by:** Demonic, Vampiric, Imperial Seal (either piece); Enlightened (Exquisite Blood, Bond, Tenacity).
- **Weakness:** only one Exquisite Blood. Answered by enchantment removal or instant-speed removal in response to the loop.
- **Fits:** both. It's the only finisher Enlightened Tutor can find, which makes it the best tutor target.
- **Note:** Sheoldred is filed under the win plan in v1.2 but is not part of this combo; she is a value or drain card.

### W2. Dramatic Scepter (candidate)
- **Core:** Isochron Scepter with Dramatic Reversal imprinted, plus rocks making 3 or more mana (Sol Ring and any one other rock is enough).
- **How it wins:** gives infinite mana and infinite spell casts. Needs an outlet: Aetherflux Reservoir (each copy cast gains growing life, then 50 damage at a time) or Walking Ballista.
- **Needs:** 3 cards plus rocks; 6 mana to set up.
- **Found by:** Mystical (Reversal), Enlightened (Scepter), and the black tutors.
- **Why it's here:** it rewards exactly the extra mana-positive rocks the reviewer wants.
- **Fits:** turbo. Neither piece triggers Y'shtola (Reversal has mana value 2).

### W3. Power Artifact monoliths (candidate)
- **Core:** Power Artifact on Grim Monolith or Basalt Monolith, giving infinite colourless mana.
- **Outlet:** Walking Ballista, shared with W2.
- **Needs:** 2 cards plus an outlet; about 5 mana.
- **Found by:** Enlightened (Power Artifact), Demonic and Vampiric.
- **Why it's here:** the monoliths are mana-positive rocks anyway, so the combo costs few extra slots.
- **Fits:** turbo.

### W4. Y'shtola burn (engine, in v1.2 by default)
- **Core:** Y'shtola, plus a density of noncreature spells of mana value 3 or more (29 in v1.2).
- **Amplifiers:** Delney (×2) and Bloodletter of Aclazotz (×2 for life loss on your turn).
- **Damage to each opponent per spell:** 2 alone, 4 with one amplifier, 8 with both. From 40 life that is 20, 10 or 5 spells.
- **End step:** any player losing 4 or more draws you a card, twice with Delney.
- **Fits:** control. It's slow alone and becomes a real clock with one amplifier.

### W5. Citadel–Top–Aetherflux (candidate)
- **Core:** Bolas's Citadel (in v1.2), Sensei's Divining Top and Aetherflux Reservoir.
- **How it wins:** recast Top from the top of the library with Citadel paying life; each cast gains more life through Aetherflux, so the loop draws through the deck with rising life and fires 50 damage.
- **Fits:** both, but it's a 3-card combo. It's worth it only if Aetherflux is already in for W2.

## Engine packages

### E1. Curiosity package (candidate, reviewer's point 4)
- **Cards:** Curiosity (1 mana), Ophidian Eye (3, flash, in v1.2) and Tandem Lookout (3, soulbond).
- **On Y'shtola:** each of her damage triggers draws **3 cards per piece** (one per opponent).
  - Delney doubles Y'shtola's trigger, so each spell is 6 cards per piece.
  - Tandem Lookout's draw is granted to Y'shtola, so Delney doubles it as well.
- **Risks:**
  - The auras lose you two cards if Y'shtola is removed. Tandem Lookout re-pairs with another creature.
  - Curiosity's mana value is 1, so it doesn't trigger Y'shtola. Ophidian Eye does.
- **Fits:** control. It turns W4 into the deck's main source of cards.

### E2. Trigger amplifiers
- **Cards:** Delney (in v1.2) and Bloodletter of Aclazotz (candidate).
- **Role:** they multiply both W4 and E1. Losing one makes the engine slower but doesn't stop it.

### E3. Tax and drain (in v1.2)
- **Cards:** Propaganda, Ghostly Prison, Kambal, Esper Sentinel, Smothering Tithe and Rhystic Study.
- **Role:** slows the table and turns opponents' spells into life, treasure and cards.
- **Fits:** control only. Dead weight in a turbo build.

## Mana package (reviewer's point 1)

- **Mana-positive rocks already in:** Sol Ring, Mana Vault, Chrome Mox, Mox Diamond, Lotus Petal.
- **Candidates:**

  | Card | Net mana | Note |
  |---|---|---|
  | Grim Monolith | +1 turn 2 → 3 | Game Changer; also W3 |
  | Basalt Monolith | +0 turn 3, then untaps | W3 piece |
  | Mox Amber | +1 at 0 | Game Changer since 2026-12-14. Needs a legend. v1.2 has Y'shtola, Delney, Kambal, Lotho, Vito, Sheoldred, Teferi |
  | Mox Opal | +1 at 0 | Game Changer since 2026-12-14. Only with 3+ artifacts; weak here |
  | Mind Stone, Fellwar Stone | neutral rocks | Ramp, not mana-positive |

- **Lands:**
  - Control with 3–4 more rocks: about 32–33 lands.
  - Turbo: about 29–31 lands, the cEDH range.
  - Re-run `scripts/mana_sim.py` after the change. v1.2 has 36.

## The decision: control or turbo

| | Grindy control | Turbo |
|---|---|---|
| Win packages | W4 engine, closed by W1 | W2 + W3 (shared Ballista/Aetherflux), W1 backup |
| Engines | E1 Curiosity, E2 amplifiers, E3 tax | none: fast mana and tutors |
| Y'shtola's role | The engine; the deck is built around her trigger | Incidental value; the deck would work with another Esper commander |
| Spell profile | More noncreature spells of mana value 3+ | Cheapest possible; most combo pieces don't trigger her |
| Lands | 32–33 | 29–31 |
| Cuts | Lotus Petal and cheap filler that doesn't trigger her | Propaganda, Ghostly Prison, Kambal, slow card advantage |
| Bracket | Bracket 5, low end (the old bracket 4) | Bracket 5, toward the cEDH end (fast mana and 2-card combos aimed at turns 4–6) |

**Recommendation: control.** Two of the reviewer's four points (synergy, the Curiosity package) only pay off
in a Y'shtola engine deck. Her trigger wants spells of mana value 3 or more, which turbo cuts. And dropping
Thassa's Oracle already moved the deck away from cEDH-style kills. The fast-mana point applies to both directions.
