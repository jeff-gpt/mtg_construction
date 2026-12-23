# Grand Arbiter Augustin IV: Bracket 4 stax, version 1.1

> Built 2026-12-11 with [construction-strategy v3](../construction-strategy/history/v3.md), the first deck built from v3. v1.1 (2026-12-20) re-applies the first review round's general advice (see "Changes in v1.1"). Price is ignored.
> - Decklist: [grand-arbiter-b4-v1.1.txt](grand-arbiter-b4-v1.1.txt), 100 cards. Its sections are the packages.
> - Check it with `/usr/bin/python3 scripts/deck_check.py decks/grand-arbiter-b4-v1.1.txt` and `/usr/bin/python3 scripts/mana_sim.py decks/grand-arbiter-b4-v1.1.txt`.
> - Card page: `/usr/bin/python3 scripts/build_deck_html.py decks/grand-arbiter-b4-v1.1.txt`.

**Commander:** Grand Arbiter Augustin IV {2}{W}{U}, a 2/3 and a Game Changer.
- White spells you cast cost 1 less. Blue spells you cast cost 1 less, so a white-and-blue spell costs 2 less.
- Spells your opponents cast cost 1 more.

## Changes in v1.1
Re-applies the first review round's general advice (strategy v3, section 7: fewer lands, more mana-positive rocks; section 6: synergy). Each swap was tested with the simulator.

| Out | In | Why |
|---|---|---|
| Port Town | Mox Opal | Trade a land for a mana-positive rock. The deck has 20 artifacts, so metalcraft is realistic. (Opal does *not* turn on Mox Amber: Amber needs a legendary creature or planeswalker, and Opal is an artifact.) 31 lands is the fewest that keeps turn-4 casting at 70% |
| Vryn Wingmare | Ranger-Captain of Eos | Vryn was a second copy of Thalia's tax on the deck's own artifacts. Ranger-Captain is a creature (no self-tax), a third tutor for Walking Ballista, and a one-turn lock to protect the combo turn |

Tested and rejected:
- **Swapping a 2-mana rock (Fellwar Stone, Arcane Signet) for Mox Opal:** turn-4 casting fell to 67–69%. In Azorius the 2-mana rocks fix colours that the colourless fast mana doesn't, so they stay.
- **Monologue Tax:** it pays only when an opponent casts a second spell in a turn, which the stax pieces exist to prevent.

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
   - **Lands:** 31 plus 12 ramp pieces, one below v3's stax range of 32–34. The formulas say 34. The rocks, now including Mox Opal, make up the difference.
   - **Casting the commander:** castable by turn 4 in 70% of games on the play, which meets v3's target of about 70% by his mana value. 31 is the fewest lands that still hit it.
7. **Checks:** 100 cards, all legal, no problems. Average mana value 2.16.

## How the deck plays
1. **Turns 1–3:** fast mana and cheap stax pieces. Thalia, Drannith Magistrate and Lavinia cost 2. Opponents start paying.
2. **Commander:** Grand Arbiter lands around turn 3 or 4.
   - Each opponent's spell now costs 1 more, and 2 more with Thalia, Guardian of Thraben.
   - Your white and blue spells pay nothing extra under those taxes, because his discount cancels them.
3. **Hold the table:**
   - **Pillow fort:** Propaganda, Ghostly Prison, Windborn Muse and Archon of Absolution keep attackers off.
   - **Counterspells:** they stop what gets through.
   - **Card draw:** Rhystic Study, Mystic Remora, Esper Sentinel and Smothering Tithe turn opponents' attempts to pay into cards and mana for you.
4. **Finish:**
   - Tutor for Isochron Scepter and Dramatic Reversal. With 3 or more mana from rocks, the loop gives infinite mana and spell casts.
   - **Outlets:** Aetherflux Reservoir gains growing life, then deals 50 damage a shot. Walking Ballista takes the mana.
   - **Protection:** Grand Abolisher, a kicked Orim's Chant, or sacrificing Ranger-Captain of Eos (opponents can't cast noncreature spells this turn) stop opponents answering on the combo turn.
   - **Backup:** Power Artifact on a monolith, then Ballista.

## Packages

| Package | Cards | Role |
|---|---|---|
| Dramatic Scepter | Isochron Scepter, Dramatic Reversal, Orim's Chant, Walking Ballista, Aetherflux Reservoir | Main win. Orim's Chant is the second thing Isochron Scepter can hold: imprinted, it locks one opponent out of spells each turn |
| Power Artifact monoliths | Power Artifact, Grim Monolith, Basalt Monolith | Backup win. The monoliths are ramp until then |
| Stax pieces | Thalia, Guardian of Thraben; Ranger-Captain of Eos; Lavinia; Drannith Magistrate; Aven Mindcensor; Thalia, Heretic Cathar; Spelltithe Enforcer; Winter Orb; Rest in Peace | Taxes, restrictions, graveyard and tutor hate. Ranger-Captain is a one-turn lock that also tutors |
| Pillow fort | Propaganda, Ghostly Prison, Windborn Muse, Archon of Absolution | Attacks cost mana that opponents' taxed turns don't have |
| Tutors | Enlightened, Mystical, Idyllic Tutor, Fabricate, Spellseeker | Find the combo |
| Card advantage | Rhystic Study, Mystic Remora, Esper Sentinel, The One Ring, Narset, Fact or Fiction, Brainstorm, Ponder, Preordain, Sensei's Divining Top | Taxing draw engines, plus smoothing |
| Ramp | Sol Ring, Mana Vault, Chrome Mox, Mox Diamond, Mox Amber, Mox Opal, Lotus Petal, Arcane Signet, Talisman, Azorius Signet, Fellwar Stone, Smothering Tithe | Also powers the Scepter loop and breaks Winter Orb |
| Interaction | 8 counterspells, 7 removal, 3 wipes, 2 protection | Teferi, Time Raveler is also a stax piece (opponents can only cast at sorcery speed) |

### Tutor coverage

| Piece | Found by |
|---|---|
| Isochron Scepter | Enlightened, Fabricate |
| Dramatic Reversal | Mystical, Spellseeker |
| Walking Ballista | Fabricate, Ranger-Captain of Eos (mana value 1 or less). *Not* Urza's Saga: it needs a mana cost of exactly {0} or {1}, and Ballista's is {X}{X} (Scryfall ruling) |
| Aetherflux Reservoir | Enlightened, Fabricate |
| Power Artifact | Enlightened, Idyllic Tutor |
| Grim and Basalt Monolith | Enlightened, Fabricate |

## Commander audit (v3, section 6)

| Hook | Multipliers | Payoffs | Enablers |
|---|---|---|---|
| Opponents' spells cost more | Thalia (a tax he offsets for you); Spelltithe Enforcer | Rhystic Study, Mystic Remora, Smothering Tithe, Esper Sentinel: opponents can't afford both the tax and the payment | — |
| Your white and blue spells cost less | — | cheap counters, tutors and pillow fort | 48 of the 68 nonland cards have white or blue in their cost; the other 20 are colourless artifacts plus Pact of Negation (cost 0) |
| Colourless spells get **no** discount | — | — | Anti-synergy: Thalia taxes your own artifacts. Vryn Wingmare was cut in v1.1 for the same reason |

### Anti-synergies checked
- **Thalia, Guardian of Thraben** taxes your own artifacts: Isochron Scepter, the rocks, The One Ring. Play the rocks first and Thalia after. v1.1 cut Vryn Wingmare, the second copy of that tax: at 3 mana it doubled the self-tax on the 20 artifacts, which matters more now the deck leans harder on rocks.
- **The combo under Thalia:** the copied Dramatic Reversal is a spell cast without paying its mana cost, so Thalia still adds 1. Grand Arbiter's discount removes it: blue costs 1 less. Keep him out when comboing under Thalia.
- **Winter Orb** only stops lands untapping. Rocks untap normally, so the deck's 11 ramp pieces break the symmetry.
- **Rest in Peace** turns off delve and flashback. That's why Dig Through Time was cut for Preordain.
- **Locks left out because they stop the combo:**
  - Damping Sphere, Rule of Law, Archon of Emeria and Ethersworn Canonist all limit spells per turn, and the Scepter loop casts many.
  - Cursed Totem would turn off Walking Ballista.
  - Sphere of Resistance and Thorn of Amethyst tax every artifact, the deck's own included.

## Manabase
- **Lands:** 31, including 8 basics, 7 fetchlands, Tundra and Hallowed Fountain.
  - **Utility:** Strip Mine, Urza's Saga, Ancient Tomb, Otawara and Eiganjo.
  - **Acceleration:** Gemstone Caverns.
- **Colours:** 28.75 white and 28.75 blue sources (Mox Opal is conditional and not counted). The {W}{W} and {U}{U} cards (Grand Abolisher, Counterspell, Mana Drain, Power Artifact) need 30, so they're 1.25 sources short on curve. None of them needs to be cast on curve, so this is accepted.
- **Swaps:** I tested swaps with the simulator. Wasteland became Floodfarm Verge, which added a source of each colour.
- **Casting the commander:**

  | Grand Arbiter castable by | turn 3 | turn 4 | turn 5 |
  |---|---|---|---|
  | on the play | 40% | 70% | 79% |
  | on the draw | 49% | 78% | 85% |

  The simulation leaves out Mana Vault, Grim Monolith and Mox Amber, and counts Mox Opal only once two other simulated rocks are out (it ignores Scepter, the monoliths and other artifacts), so the real numbers are somewhat better.

## Cost
About $5,876 at Card Kingdom. The biggest costs are Mox Diamond ($1,500), Tundra ($850) and Grim Monolith ($650).

## Questions for the reviewer
1. **Lock density:** is 9 stax pieces plus 4 pillow-fort cards enough, or should it lean harder? Armageddon or Ravages of War with the rocks, or Static Orb?
2. **Thalia:** v1.1 cut Vryn Wingmare but kept Thalia, who still taxes the deck's own artifacts. Is she worth it at 2 mana, or should the slot go too?
3. **Combo or lock:** does the Scepter finisher fit, or should a stax deck at bracket 4 win with creatures, like Archon of Absolution and Windborn Muse beatdowns behind the lock?
4. **Lands:** 31 lands plus 12 ramp pieces, with {W}{W} and {U}{U} cards 1.25 sources short. Right balance, or one land back?
5. **Graveyard hate:** Rest in Peace is the only piece. Is that enough, or should Drannith Magistrate's coverage carry it?

## Version history
- v1 (2026-12-11): first build from strategy v3.
  - One simulator-driven change: Wasteland → Floodfarm Verge for colour.
  - One anti-synergy fix: Dig Through Time → Preordain, because of Rest in Peace.
- v1.1 (2026-12-20): re-applied the first review round's general advice. Port Town → Mox Opal (31 lands), Vryn Wingmare → Ranger-Captain of Eos.
