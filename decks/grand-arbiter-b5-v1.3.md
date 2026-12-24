# Grand Arbiter Augustin IV: Bracket 5 stax, version 1.3

> **Bracket (re-labelled 2026-12-24):** built as the old bracket 4 (Optimized). Under [Wizards' 2026-12-14 brackets](../construction-strategy/core.md#1-bracket-rules-come-first) that is **bracket 5 (Unlimited)**: 21 Game Changers (the new bracket 4 allows 6, at most 3 of them fast mana), and Armageddon, Ravages of War, Winter Orb, Static Orb and Hokori are mass land denial, which only bracket 5 allows. Its files, earlier versions included, were renamed from `b4` to `b5` the same day.

> Built 2026-12-11 with [construction-strategy v3](../construction-strategy/history/v3.md), the first deck built from v3. v1.1 (2026-12-20) re-applies the first review round's general advice (see "Changes in v1.1"). v1.2 (2026-12-23) answers the human reviewer's note "include more ways to break parity" (see "Changes in v1.2"). v1.3 (2026-12-24) answers the reviewer's second note, that the stax plan wasn't helping the deck win (see "Changes in v1.3"). Price is ignored.
> - Decklist: [grand-arbiter-b5-v1.3.txt](grand-arbiter-b5-v1.3.txt), 100 cards. Its sections are the packages.
> - Check it with `/usr/bin/python3 scripts/deck_check.py decks/grand-arbiter-b5-v1.3.txt` and `/usr/bin/python3 scripts/mana_sim.py decks/grand-arbiter-b5-v1.3.txt`.
> - Card page: `/usr/bin/python3 scripts/build_deck_html.py decks/grand-arbiter-b5-v1.3.txt`.

**Commander:** Grand Arbiter Augustin IV {2}{W}{U}, a 2/3 and a Game Changer.
- White spells you cast cost 1 less. Blue spells you cast cost 1 less, so a white-and-blue spell costs 2 less.
- Spells your opponents cast cost 1 more.

## The game plan in one line
**Starve the table of mana while our rocks keep working, then spend that mana on finding and casting a combo made of the same rocks.** Every section serves that line: the locks cut opponents' mana, the rocks ignore the locks and are combo pieces, the tutors are artifact tutors that also find lock pieces, and the counterspells only need to stop what a mana-starved table can still cast.

## Changes in v1.3
Reviewer's note on v1.2: *"Still seems kinda disjointed in terms of game plan. There are combos to end the game, but the stax game plan isn't helping you get there."*

The diagnosis: v1.2 had three plans side by side. Hate pieces (Drannith Magistrate, Aven Mindcensor, Rest in Peace) stopped *opponents'* strategies but did nothing for ours; pillow fort kept attackers off; and two combos were found by five generic tutors. The lock bought time, but nothing in it helped find or cast the combo. v1.3 makes one plan:

- **The lock is about mana.** Winter Orb, Static Orb, Hokori, Armageddon and Ravages of War cut lands; Lavinia then forbids noncreature spells above an opponent's land count; Lodestone Golem and the commander tax what's left. A table on 1–2 mana can't cast its combo, its threats, or a counterspell against ours.
- **Our mana is rocks, and the combo is rocks.** 12 ramp pieces ignore every land lock. Isochron Scepter and Dramatic Reversal need 3 or more mana from rocks; Power Artifact goes on a monolith. The same cards are ramp, lock breaker and win.
- **The tutors find both halves.** Trinket Mage (mana value 1 or less: Walking Ballista, Sol Ring, Mana Vault, the Moxes), Tribute Mage (exactly 2: Isochron Scepter, Grim Monolith, Winter Orb, the signets) and Trophy Mage (exactly 3: Basalt Monolith, Static Orb). Blue creatures, so the commander's discount cancels Lodestone's tax on them.
- **Pillow fort stays, smaller:** under the land lock, Propaganda and Ghostly Prison make attacking cost mana nobody has.

| Out | In | Why |
|---|---|---|
| Drannith Magistrate | Trinket Mage | Hate piece → tutor for Ballista and fast mana |
| Aven Mindcensor | Tribute Mage | Hate piece → tutor for Scepter, Grim Monolith and Winter Orb |
| Rest in Peace | Trophy Mage | Hate piece → tutor for Basalt Monolith and Static Orb |
| Windborn Muse | Ravages of War | Fourth attack tax → second Armageddon |
| Fact or Fiction | Hokori, Dust Drinker | 4-mana draw → a third land lock, on a white creature (3 mana with the discount) |

A table on 1–2 mana needs fewer counterspells and gives the deck more turns, so a turn-10 win is fine against a table on two lands.

Line of play under the lock: **rocks, commander, then Lodestone or an Orb; Armageddon only with 4 or more mana in rocks on the battlefield, or with Teferi's Protection.** After a land wipe, Lodestone Golem (5/3), Archon of Absolution and the mages can attack an opponent who can't rebuild, which is a third, slower way to win.

## Changes in v1.2
Reviewer's note on v1.1: *"Looks like a better starting point. Include more ways to break parity on stax."*

v1.1 had one real parity breaker: the commander's discount. Apart from Winter Orb, its stax pieces were already one-sided (Drannith Magistrate, Lavinia, Aven Mindcensor, Spelltithe Enforcer), so it had little to break. v1.2 adds symmetric locks that hurt the table more than they hurt this deck, each paired with something already in the list that breaks it.

| Out | In | The lock | What breaks it for us |
|---|---|---|---|
| Thalia, Guardian of Thraben | Lodestone Golem | Nonartifact spells cost 1 more | Grand Arbiter's discount cancels it on every white or blue spell, and our 20 artifacts are exempt. Thalia was the reverse: she taxed our artifacts, which no discount covers. Opponents pay 2 more for every nonartifact spell, creatures included |
| Spelltithe Enforcer | Static Orb | Players untap at most two permanents | Sol Ring and Ancient Tomb make 2 each from two untaps; Grim and Basalt Monolith untap with their own abilities; Dramatic Reversal and Power Artifact untap outside the untap step; the commander makes our spells 1–2 cheaper. A 2.19 average mana value lives on 2–4 mana a turn, but opponents' decks don't |
| Dovin's Veto | Armageddon | Destroy all lands | 12 ramp pieces, 9 of them nonland, survive it; Teferi's Protection phases our lands out so they survive too. It costs 3 with the discount. Bracket 5 allows mass land denial (the old bracket 4 did too) |

Sequencing, now the rule for every piece:
- **Rocks, then commander, then the lock.** Lodestone Golem taxes Grand Arbiter himself, because his discount works only on the battlefield. Cast him first.
- **Static Orb and Armageddon are for when you're ahead on board**, not turn-2 plays. Under Static Orb, untap Sol Ring and Ancient Tomb or a monolith, not two lands.
- **Winter Orb and Static Orb stack.** With both, a land-light opponent untaps one land and one other permanent.

Considered and not in v1.2 (now listed in the stax archetype file):
- **Back to Basics:** fits a deck of basics and rocks. This one runs 23 nonbasic lands, Tundra and Hallowed Fountain included, so it would lock us too. It needs a basics-heavy manabase rebuild.
- **Ravages of War:** a second Armageddon. One is enough to test first.
- **Hokori, Dust Drinker; Tangle Wire:** the same untap lock as the two Orbs, at a worse rate for this deck.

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
   - **Bracket 5** (built as the old bracket 4, which had the same freedoms): Game Changers are unlimited, and mass land denial and two-card combos are allowed.
   - **Commander data:** on EDHREC (fetched 2026-12-11), Grand Arbiter has 1,631 decks in EDHREC's Optimized filter (the old bracket 4) and 258 cEDH decks, both now bracket 5. His tags: Stax 290, Control 199, Hatebears 76, Pillow Fort 51, Combo 42 and Prison 42.
2. **Archetype: stax.**
   - **Commander-fit test:** he passes about as cleanly as possible, because his text *is* a stax piece. He taxes opponents and discounts his own spells, so symmetric taxes become one-sided.
   - **Win turn:** stax wins late. The target is turn 8 or later, with the combo as the closer.
3. **Win packages** (from [packages/](../packages/README.md)):
   - **Main:** Dramatic Scepter, with outlets Walking Ballista and Aetherflux Reservoir.
   - **Backup:** Power Artifact with Grim or Basalt Monolith. It shares the Ballista outlet.
   - **Tutor coverage:** every piece can be found by at least 2 tutors (table below).
4. **Commander audit:** see the section below.
5. **Game Changers:** 18, including the commander, on the list of the time. 21 on the 2026-12-14 list (`deck_check.py`): Mana Drain and the fast mana (Mox Opal, Mox Amber, Gemstone Caverns) joined it.
6. **Mana:**
   - **Lands:** 31 plus 12 ramp pieces, one below v3's stax range of 32–34. The formulas say 34. The rocks, now including Mox Opal, make up the difference.
   - **Casting the commander:** castable by turn 4 in 70% of games on the play, which meets v3's target of about 70% by his mana value. 31 is the fewest lands that still hit it.
7. **Checks:** 100 cards, all legal, no problems. Average mana value 2.19 (v1.1: 2.16).

## How the deck plays
1. **Turns 1–3:** fast mana. Rocks first: they're ramp, the lock breakers and combo pieces. Lavinia and Thalia, Heretic Cathar cost 2 and slow opponents' lands and creatures.
2. **Commander:** Grand Arbiter around turn 3 or 4. Opponents' spells cost 1 more; ours cost 1–2 less.
3. **The lock:** Lodestone Golem (opponents' nonartifact spells now cost 2 more), then Winter Orb, Static Orb or Hokori. Armageddon or Ravages of War once our rocks make 4 or more, or with Teferi's Protection.
   - **Taxing draw engines:** Rhystic Study, Mystic Remora, Esper Sentinel and Smothering Tithe ask for payments a starved table can't make.
   - **Pillow fort:** Propaganda and Ghostly Prison make attacks cost mana nobody has.
4. **Assemble:** one tutor a turn with the spare rock mana. The mages find artifacts, Mystical Tutor and Spellseeker find Dramatic Reversal, Enlightened and Idyllic find Power Artifact.
5. **Finish:** Isochron Scepter with Dramatic Reversal and 3 or more mana from rocks, for infinite mana, into Walking Ballista or Aetherflux Reservoir. Backup: Power Artifact on a monolith, into Ballista.
   - **Protection:** opponents with no mana rarely have an answer. Grand Abolisher, a kicked Orim's Chant or sacrificing Ranger-Captain of Eos cover free spells.
6. **If the combo is far away:** after a land wipe, attack with Lodestone Golem, Archon and the mages.

## Packages

| Package | Cards | Role |
|---|---|---|
| Dramatic Scepter | Isochron Scepter, Dramatic Reversal, Orim's Chant, Walking Ballista, Aetherflux Reservoir | Main win. Orim's Chant is the second thing Isochron Scepter can hold: imprinted, it locks one opponent out of spells each turn |
| Power Artifact monoliths | Power Artifact, Grim Monolith, Basalt Monolith | Backup win. The monoliths are ramp until then, and break the land lock |
| Lock | Lodestone Golem; Ranger-Captain of Eos; Lavinia; Thalia, Heretic Cathar; Winter Orb; Static Orb; Hokori; Armageddon; Ravages of War | Cut opponents' mana, then tax what's left. The symmetric ones are broken by the rocks and the commander. Ranger-Captain is a one-turn lock that also tutors |
| Pillow fort | Propaganda, Ghostly Prison, Archon of Absolution | Attacks cost mana the lock has taken away |
| Tutors | Trinket, Tribute and Trophy Mage; Enlightened, Mystical, Idyllic Tutor; Fabricate; Spellseeker | Find the combo and the lock. The mages are creatures, so they also attack after a land wipe |
| Card advantage | Rhystic Study, Mystic Remora, Esper Sentinel, The One Ring, Narset, Brainstorm, Ponder, Preordain, Sensei's Divining Top | Taxing draw engines, plus smoothing |
| Ramp | Sol Ring, Mana Vault, Chrome Mox, Mox Diamond, Mox Amber, Mox Opal, Lotus Petal, Arcane Signet, Talisman, Azorius Signet, Fellwar Stone, Smothering Tithe | The heart of the deck: ramp, lock breaker and combo mana |
| Interaction | 7 counterspells, 7 removal, 3 wipes, 2 protection | Teferi, Time Raveler is also a lock piece (opponents can only cast at sorcery speed) |

### Tutor coverage

| Piece | Found by |
|---|---|
| Isochron Scepter | Tribute Mage, Enlightened, Fabricate |
| Dramatic Reversal | Mystical, Spellseeker |
| Walking Ballista | Trinket Mage, Ranger-Captain of Eos, Fabricate, Enlightened. *Not* Urza's Saga: it needs a mana cost of exactly {0} or {1}, and Ballista's is {X}{X} (Scryfall ruling) |
| Aetherflux Reservoir | Enlightened, Fabricate |
| Power Artifact | Enlightened, Idyllic Tutor |
| Grim Monolith | Tribute Mage, Enlightened, Fabricate |
| Basalt Monolith | Trophy Mage, Enlightened, Fabricate |
| Lock pieces | Winter Orb: Tribute Mage. Static Orb: Trophy Mage. Both: Enlightened, Fabricate |

## Commander audit (v3, section 6)

| Hook | Multipliers | Payoffs | Enablers |
|---|---|---|---|
| Opponents' spells cost more | Lodestone Golem (a tax he offsets for you, which skips our artifacts) | Rhystic Study, Mystic Remora, Smothering Tithe, Esper Sentinel: opponents can't afford both the tax and the payment | — |
| Your white and blue spells cost less | — | cheap counters, tutors and pillow fort | 48 of the 68 nonland cards have white or blue in their cost; the other 20 are colourless artifacts plus Pact of Negation (cost 0) |
| Colourless spells get **no** discount | — | — | Anti-synergy with taxes on noncreature spells: Thalia and Vryn Wingmare tax your own artifacts, so both are cut. Lodestone Golem taxes only nonartifact spells |

### Anti-synergies checked
- **Thalia, Guardian of Thraben** taxed your own artifacts: Isochron Scepter, the rocks, The One Ring. v1.1 cut Vryn Wingmare, the second copy of that tax, and v1.2 replaced Thalia with Lodestone Golem, which taxes opponents' creatures too and skips our artifacts.
- **Lodestone Golem** taxes Grand Arbiter himself (his discount only works once he's on the battlefield) and everything cast before him. Cast him first.
- **The combo under Lodestone Golem:** the copied Dramatic Reversal is a spell cast without paying its mana cost, so the tax still adds 1. Grand Arbiter's discount removes it: blue costs 1 less. Keep him on the battlefield when comboing under Lodestone. (v1.1 said "keep him out", a typo for the same rule.)
- **Winter Orb** only stops lands untapping. Rocks untap normally, so the deck's nonland ramp breaks the symmetry. Static Orb and Armageddon are broken the same way (see "Changes in v1.2").
- **Rest in Peace** turned off delve and flashback, which is why Dig Through Time was cut for Preordain in v1. Rest in Peace itself was cut in v1.3.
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

## Proxy art (2026-12-23)
The list carries a printing for every card, as `1 Card (set) number`, chosen from every paper printing on Scryfall for a cohesive proxy deck. The scripts ignore the printing; the Archidekt export keeps it. Gallery: `data/proxy-grand-arbiter-v1.3.html` (git-ignored).

- **The frame does most of the work: old border wherever a printing exists.** That's 62 of the 92 non-basic cards and all 8 basics, from original printings (Alpha, Arabian Nights, Mirage, Tempest, Onslaught and others) or modern retro reprints (Brothers' War Retro Artifacts, Modern Horizons 2 and 3, Time Spiral Remastered, Ravnica Remastered, Secret Lair). It suits a deck built on Tundra, Winter Orb, Armageddon and the Monoliths. Black border, with one exception: 7th Edition cards use the black-bordered foil numbers (★), but Ravages of War's only old-frame printing (Portal Three Kingdoms) has a white border.
- **The other 30 have no old-border printing.** For those, painted art in the oldest frame available: the 2003 frame where one exists (Grand Arbiter from Dissension, Isochron Scepter, Fabricate, Ghostly Prison, Idyllic Tutor, Sensei's Divining Top, Gemstone Caverns), otherwise the original printing. No borderless, showcase or crossover art.
- **Groups inside the deck:** the rocks are Dan Frazier's jewel series (Sol Ring, Mox Diamond, Chrome Mox, Mox Opal, the signets, Talisman, Fellwar Stone), with Mox Amber by Steven Belledin to match. The basics and three fetches are Rob Alexander. John Avon paints Armageddon and Adarkar Wastes.
- **The palette is cool where there was a choice:** blue and white skies, ice and stone (Static Orb by Terese Nielsen, Counterspell from 7th Edition, the Ice Age cantrips).
- **To go further:** a proxy tool that renders any card in the old frame (Card Conjurer, Proxyshop) can put the 29 into the same frame, using the art named here.

## Cost
About $5,787 at Card Kingdom. The biggest costs are Mox Diamond ($1,500), Tundra ($850) and Grim Monolith ($650).

## Questions for the reviewer
1. **One plan:** does the mana-lock-into-rock-combo line read as one plan now (see "Changes in v1.3")?
2. **Lock density:** 9 lock pieces, 5 of them land locks. Too many symmetric pieces to deploy early?
3. **Dramatic Reversal** has only two tutors (Mystical, Spellseeker) and is now the hardest piece to find. Add Merchant Scroll, or a third finisher that a mage can find?
4. **Hate pieces cut:** Drannith Magistrate, Aven Mindcensor and Rest in Peace are out. Is the mana lock enough to stop opposing combos?
5. **Lands:** 31 lands plus 12 ramp pieces, with {W}{W} and {U}{U} cards 1.25 sources short. Right balance, or one land back?

## Version history
- v1 (2026-12-11): first build from strategy v3.
  - One simulator-driven change: Wasteland → Floodfarm Verge for colour.
  - One anti-synergy fix: Dig Through Time → Preordain, because of Rest in Peace.
- v1.1 (2026-12-20): re-applied the first review round's general advice. Port Town → Mox Opal (31 lands), Vryn Wingmare → Ranger-Captain of Eos.
- v1.2 (2026-12-23): reviewer's note "more ways to break parity". Thalia → Lodestone Golem, Spelltithe Enforcer → Static Orb, Dovin's Veto → Armageddon.
- v1.3 (2026-12-24): reviewer's note "the stax plan isn't helping you win". One plan: mana lock, rock combo, artifact tutors. Drannith Magistrate → Trinket Mage, Aven Mindcensor → Tribute Mage, Rest in Peace → Trophy Mage, Windborn Muse → Ravages of War, Fact or Fiction → Hokori, Dust Drinker.
