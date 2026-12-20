# Grand Arbiter Augustin IV: Bracket 4 stax, version 1

> Built 2026-12-11 with [construction-strategy/v3.md](../construction-strategy/v3.md), the first deck built from v3. Price is ignored.
> - Decklist: [grand-arbiter-b4-v1.txt](grand-arbiter-b4-v1.txt), 100 cards. Its sections are the packages.
> - Check it with `/usr/bin/python3 scripts/deck_check.py decks/grand-arbiter-b4-v1.txt` and `/usr/bin/python3 scripts/mana_sim.py decks/grand-arbiter-b4-v1.txt`.
> - Card page: `/usr/bin/python3 scripts/build_deck_html.py decks/grand-arbiter-b4-v1.txt`.

**Commander:** Grand Arbiter Augustin IV {2}{W}{U}, a 2/3 and a Game Changer.
- White spells you cast cost 1 less. Blue spells you cast cost 1 less, so a white-and-blue spell costs 2 less.
- Spells your opponents cast cost 1 more.

## Strategy steps (v3, section 8)
1. **Bracket and commander:**
   - **Bracket 4:** Game Changers are unlimited, and mass land destruction and two-card combos are allowed.
   - **Commander data:** on EDHREC (fetched 2026-12-11), Grand Arbiter has 1,631 bracket-4 decks and 258 cEDH decks. His tags: Stax 290, Control 199, Hatebears 76, Pillow Fort 51, Combo 42 and Prison 42.
2. **Archetype: stax.**
   - **Commander-fit test:** he passes about as cleanly as possible, because his text *is* a stax piece. He taxes opponents and discounts his own spells, so symmetric taxes become one-sided.
   - **Win turn:** stax wins late. The target is turn 8 or later, with the combo as the closer.
3. **Win packages** (from [packages/](../packages/README.md)):
   - **Main:** Dramatic Scepter, with outlets Walking Ballista and Aetherflux Reservoir.
   - **Backup:** Power Artifact with Grim or Basalt Monolith. It shares the Ballista outlet.
   - **Tutor coverage:** every piece can be found by at least 2 tutors (table below).
4. **Commander audit:** see the section below.
5. **Game Changers:** 18, including the commander.
6. **Mana:**
   - **Lands:** 32 plus 11 ramp pieces, the low end of v3's stax range of 32–34. The formulas say 34. The rocks make up the difference.
   - **Casting the commander:** castable by turn 4 in 71% of games on the play, which meets v3's target of about 70% by his mana value.
7. **Checks:** 100 cards, all legal, no problems. Average mana value 2.19.

## How the deck plays
1. **Turns 1–3:** fast mana and cheap stax pieces. Thalia, Drannith Magistrate and Lavinia cost 2. Opponents start paying.
2. **Commander:** Grand Arbiter lands around turn 3 or 4.
   - Each opponent's spell now costs 1 more, and 2 more with Thalia or Vryn Wingmare.
   - Your white and blue spells pay nothing extra under those taxes, because his discount cancels them.
3. **Hold the table:**
   - **Pillow fort:** Propaganda, Ghostly Prison, Windborn Muse and Archon of Absolution keep attackers off.
   - **Counterspells:** they stop what gets through.
   - **Card draw:** Rhystic Study, Mystic Remora, Esper Sentinel and Smothering Tithe turn opponents' attempts to pay into cards and mana for you.
4. **Finish:**
   - Tutor for Isochron Scepter and Dramatic Reversal. With 3 or more mana from rocks, the loop gives infinite mana and spell casts.
   - **Outlets:** Aetherflux Reservoir gains growing life, then deals 50 damage a shot. Walking Ballista takes the mana.
   - **Protection:** Grand Abolisher or a kicked Orim's Chant stop opponents answering on the combo turn.
   - **Backup:** Power Artifact on a monolith, then Ballista.

## Packages

| Package | Cards | Role |
|---|---|---|
| Dramatic Scepter | Isochron Scepter, Dramatic Reversal, Orim's Chant, Walking Ballista, Aetherflux Reservoir | Main win. Orim's Chant is the second thing Isochron Scepter can hold: imprinted, it locks one opponent out of spells each turn |
| Power Artifact monoliths | Power Artifact, Grim Monolith, Basalt Monolith | Backup win. The monoliths are ramp until then |
| Stax pieces | Thalia, Guardian of Thraben; Vryn Wingmare; Lavinia; Drannith Magistrate; Aven Mindcensor; Thalia, Heretic Cathar; Spelltithe Enforcer; Winter Orb; Rest in Peace | Taxes, restrictions, graveyard and tutor hate |
| Pillow fort | Propaganda, Ghostly Prison, Windborn Muse, Archon of Absolution | Attacks cost mana that opponents' taxed turns don't have |
| Tutors | Enlightened, Mystical, Idyllic Tutor, Fabricate, Spellseeker | Find the combo |
| Card advantage | Rhystic Study, Mystic Remora, Esper Sentinel, The One Ring, Narset, Fact or Fiction, Brainstorm, Ponder, Preordain, Sensei's Divining Top | Taxing draw engines, plus smoothing |
| Ramp | Sol Ring, Mana Vault, Chrome Mox, Mox Diamond, Mox Amber, Lotus Petal, Arcane Signet, Talisman, Azorius Signet, Fellwar Stone, Smothering Tithe | Also powers the Scepter loop and breaks Winter Orb |
| Interaction | 8 counterspells, 7 removal, 3 wipes, 2 protection | Teferi, Time Raveler is also a stax piece (opponents can only cast at sorcery speed) |

### Tutor coverage

| Piece | Found by |
|---|---|
| Isochron Scepter | Enlightened, Fabricate |
| Dramatic Reversal | Mystical, Spellseeker |
| Walking Ballista | Fabricate, Urza's Saga (mana value 0) |
| Aetherflux Reservoir | Enlightened, Fabricate |
| Power Artifact | Enlightened, Idyllic Tutor |
| Grim and Basalt Monolith | Enlightened, Fabricate |

## Commander audit (v3, section 6)

| Hook | Multipliers | Payoffs | Enablers |
|---|---|---|---|
| Opponents' spells cost more | Thalia, Vryn Wingmare (taxes he offsets for you); Spelltithe Enforcer | Rhystic Study, Mystic Remora, Smothering Tithe, Esper Sentinel: opponents can't afford both the tax and the payment | — |
| Your white and blue spells cost less | — | cheap counters, tutors and pillow fort | 48 of the 67 nonland cards have white or blue in their cost; the other 19 are colourless artifacts plus Pact of Negation (cost 0) |
| Colourless spells get **no** discount | — | — | Anti-synergy: Thalia and Vryn tax your own artifacts |

### Anti-synergies checked
- **Thalia and Vryn Wingmare** tax your own artifacts: Isochron Scepter, the rocks, The One Ring. Play the rocks first and the taxes after.
- **The combo under Thalia:** the copied Dramatic Reversal is a spell cast without paying its mana cost, so Thalia still adds 1. Grand Arbiter's discount removes it: blue costs 1 less. Keep him out when comboing under Thalia.
- **Winter Orb** only stops lands untapping. Rocks untap normally, so the deck's 11 ramp pieces break the symmetry.
- **Rest in Peace** turns off delve and flashback. That's why Dig Through Time was cut for Preordain.
- **Locks left out because they stop the combo:**
  - Damping Sphere, Rule of Law, Archon of Emeria and Ethersworn Canonist all limit spells per turn, and the Scepter loop casts many.
  - Cursed Totem would turn off Walking Ballista.
  - Sphere of Resistance and Thorn of Amethyst tax every artifact, the deck's own included.

## Manabase
- **Lands:** 32, including 8 basics, 7 fetchlands, Tundra and Hallowed Fountain.
  - **Utility:** Strip Mine, Urza's Saga, Ancient Tomb, Otawara and Eiganjo.
  - **Acceleration:** Gemstone Caverns.
- **Colours:** 29.75 white and 29.75 blue sources. The {W}{W} and {U}{U} cards (Grand Abolisher, Counterspell, Mana Drain, Power Artifact) need 30, so they're a quarter of a source short. That's fine.
- **Swaps:** I tested swaps with the simulator. Wasteland became Floodfarm Verge, which added a source of each colour.
- **Casting the commander:**

  | Grand Arbiter castable by | turn 3 | turn 4 | turn 5 |
  |---|---|---|---|
  | on the play | 39% | 71% | 81% |
  | on the draw | 49% | 79% | 87% |

  The simulation leaves out Mana Vault, Grim Monolith, Mox Amber and Lotus Petal bursts, so the real numbers are somewhat better.

## Cost
About $5,494 at Card Kingdom. The biggest costs are Mox Diamond ($1,500), Tundra ($800) and Grim Monolith ($650).

## Questions for the reviewer
1. **Lock density:** is 9 stax pieces plus 4 pillow-fort cards enough, or should it lean harder? Armageddon or Ravages of War with the rocks, or Static Orb?
2. **Thalia and Vryn:** they tax the deck's own artifacts. Are they worth it, or should they be Archon of Emeria-style pieces? Those conflict with the combo.
3. **Combo or lock:** does the Scepter finisher fit, or should a stax deck at bracket 4 win with creatures, like Archon of Absolution and Windborn Muse beatdowns behind the lock?
4. **Lands:** 32 lands plus 11 ramp pieces in a two-colour deck. Go lower?
5. **Graveyard hate:** Rest in Peace is the only piece. Is that enough, or should Drannith Magistrate's coverage carry it?

## Version history
- v1 (2026-12-11): first build from strategy v3.
  - One simulator-driven change: Wasteland → Floodfarm Verge for colour.
  - One anti-synergy fix: Dig Through Time → Preordain, because of Rest in Peace.
