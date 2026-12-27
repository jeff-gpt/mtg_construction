# Grand Arbiter Augustin IV: Bracket 5 turbo Scepter, version 1.5

> **Bracket:** 5 (Unlimited), under [Wizards' 2026-12-14 brackets](../construction-strategy/core.md#1-bracket-rules-come-first): 20 Game Changers and two-card combos. It plays against tuned cEDH.

> Built 2026-12-11; v1.1–v1.3 were stax and answered review rounds; v1.4 turned turbo after a three-reviewer critique; **v1.5 (2026-12-24) answers a blind test of v1.4**: a reviewer given only the list and a piloting guide scored cohesion 5/10. Price is ignored.
> - Decklist: [grand-arbiter-b5-v1.5.txt](grand-arbiter-b5-v1.5.txt), 100 cards; sections are the packages. Archidekt: [grand-arbiter-b5-v1.5.archidekt.txt](grand-arbiter-b5-v1.5.archidekt.txt).
> - **How to play it:** [the piloting guide](grand-arbiter-b5-v1.5-pilot.md), with every card's job.
> - Check: `/usr/bin/python3 scripts/deck_check.py decks/grand-arbiter-b5-v1.5.txt` and `/usr/bin/python3 scripts/mana_sim.py decks/grand-arbiter-b5-v1.5.txt`. Card page: `scripts/build_deck_html.py`.
> - Archetype: [turbo](../construction-strategy/archetypes/turbo.md). Untested numbers.

**Commander:** Grand Arbiter Augustin IV {2}{W}{U}, a 2/3 and a Game Changer.
- White spells you cast cost 1 less; blue spells 1 less; white-and-blue 2 less. **Generic mana only.**
- Opponents' spells cost 1 more, **alternative costs included**: their Force of Will and Fierce Guardianship cost {1} while he's out.

## The game plan in one line
**Win on turns 3–5 with a two-card rock combo. Until then, spend spare mana on cheap pieces that stop the table winning first, and on the combo turn shut off their responses.**

Every card does one of five jobs: **Win** (a combo part), **Find**, **Mana**, **Lock** (stop the table winning first) or **Protect** (the combo turn). The [guide](grand-arbiter-b5-v1.5-pilot.md#every-cards-job) lists each card's job.

## Changes in v1.5
### Why: the blind test
An Opus 5.5 reviewer read only the v1.4 list and its piloting guide, then audited every card, audited the guide and played four random opening hands by the guide's rules. Score: **5/10 for cohesion.** Its verdict: "the combo core and tutor web are tight; the stax package and the backup combo pull against a turbo deck, and the guide has real rules errors." Each claim was checked against card text; two were wrong (Karn costs 4, not 5; the guide did list answers to Damping Sphere and Rule of Law).

| Finding | Change |
|---|---|
| Winter Orb and Armageddon are symmetric stax in a turbo deck whose {U}{U} counters and commander need its own lands; the Armageddon stall is a long-game plan | Cut both. The deck has no mass land denial now |
| The Rings of Brighthearth line needs two 3-drops and 2 mana to start, and Power Artifact does the same job; the guide's "Rings makes Scepter cheaper" was false (each copy still costs {2}) | Cut Rings, and Trophy Mage, which only found Basalt or Rings |
| Mox Amber has few legends early | Cut |
| Exotic Orchard depends on opponents' lands | Reflecting Pool |
| Power Artifact, the only backup now, had 2 tutors | Idyllic Tutor back: 3 tutors |
| No hand threatened a win before turn 5; hand 23's only rock was Arcane Signet | Mind Stone: one more rock toward combo A's 3 mana |
| The table's fast kills (Thassa's Oracle lines) are hard to stop with locks | Tishana's Tidebinder (counters the Oracle trigger), Spell Pierce, Mental Misstep |
| Silence and Orim's Chant were listed as "Win", inviting the pilot to count them as combo pieces | Moved to Protection and hate; the guide says never to imprint them while Reversal is in reach |

### The guide's errors, fixed
| v1.4 guide said | Correct |
|---|---|
| "2 cards plus rocks" per combo | **Four parts:** two pieces, mana, and an outlet. The mulligan rule now counts progress cards |
| Combos B and C beat an opposing Silence | Only with Ballista already on the battlefield: casting Ballista is a spell |
| Under Lavinia, opponents' moxen still resolve | Lavinia counters spells cast with no mana spent, moxen included, but only while Grand Arbiter isn't out (his tax makes them cost {1}) |
| Armageddon with Teferi's Protection keeps the lock | Protection phases out Lavinia too, for the whole turn cycle. Moot now: Armageddon is cut |
| Grafdigger's Cage stops Oracle lines | It stops graveyard and library casting and reanimation, not Oracle with Consultation |
| Cyclonic Rift for {U} | {1}{U}; {U} with Grand Arbiter |
| Pact of Negation both keeps hands and is combo-turn only | Never counts toward a keep; cast it on the combo turn, or to stop a winning spell when {3}{U}{U} is ready at our next upkeep |
| Missing decisions | Added: when to cast the commander, tutor order with no pieces, Muddle counter vs transmute, cards on top and fetchlands, answers to tutor hate and cost increasers, the free first mulligan |

### Cuts and adds
| Out (6) | In (6) |
|---|---|
| Winter Orb | Tishana's Tidebinder |
| Armageddon | Spell Pierce |
| Rings of Brighthearth | Idyllic Tutor |
| Trophy Mage | Mental Misstep |
| Mox Amber | Mind Stone |
| Exotic Orchard | Reflecting Pool |

### Tested and rejected
| Idea | Result |
|---|---|
| Prairie Stream for Exotic Orchard | Same colour count as Reflecting Pool, but enters tapped without two basics: turn-4 casting 71% vs 72% |
| Island for Exotic Orchard | Loses a white source (28.75) |
| Dovin's Veto | Considered as an uncounterable counter for the combo turn; Spell Pierce and Mental Misstep are cheaper and also stop fast kills |
| Displacer Kitten (with Teferi, Time Raveler and a rock: a third combo) | Still out: no tutor in the deck finds a 4-mana creature, and it dies to everything. Question for the reviewer |
| Cutting Thalia, Karn, Fellwar Stone (the blind test's "review" list) | Kept: Thalia and Karn each stop a class of fast deck (dorks and haste; artifact combos), and with Armageddon gone Fellwar Stone is a plain colour rock |

### Simulator, before and after
| | v1.4 | v1.5 |
|---|---|---|
| Lands | 31 | 31 |
| White / blue sources (Karsten) | 29.5 / 29.5 | 29.75 / 29.75 |
| Short on curve | 5 cards, by 0.5 | 5 cards, by 0.25: Counterspell, Mana Drain, Muddle, Power Artifact ({U}{U}), Grand Abolisher ({W}{W}) |
| Commander castable on the play, turns 3 / 4 / 5 | 40 / 70 / 79% | 42 / 72 / 81% |
| Average mana value (nonland) | 2.04 | 2.01 |
| Game Changers | 21 | 20 (Mox Amber out) |

Commander Spellbook (find-my-combos, 2026-12-24): combo A, and Power Artifact on each monolith; nothing unintended. Its "Karn + Aetherflux Reservoir" combo needs a lifelink source the deck lacks.

## Packages
| Package | Cards | Job |
|---|---|---|
| Dramatic Scepter | Isochron Scepter, Dramatic Reversal, Walking Ballista, Aetherflux Reservoir | Combo A and its outlets |
| Power Artifact monoliths | Power Artifact, Grim Monolith, Basalt Monolith, Thran Dynamo | Combo B; the monoliths and Dynamo also power A alone |
| Early lock | Lavinia; Thalia, Heretic Cathar; Drannith Magistrate; Ranger-Captain of Eos; Blind Obedience; Karn, the Great Creator | One-sided; each stops a class of fast deck |
| Tutors | Trinket Mage, Tribute Mage, Enlightened, Mystical, Merchant Scroll, Muddle the Mixture, Idyllic, Fabricate, Spellseeker | Every combo part has 2 or more |
| Card advantage | Rhystic Study, Mystic Remora, Esper Sentinel, The One Ring, Narset, Brainstorm, Ponder, Preordain, Sensei's Divining Top | |
| Ramp | Sol Ring, Mana Vault, Chrome Mox, Mox Diamond, Mox Opal, Lotus Petal, Arcane Signet, Talisman of Progress, Azorius Signet, Fellwar Stone, Mind Stone, Smothering Tithe | Combo A's mana |
| Counterspells | Force of Will, Force of Negation, Fierce Guardianship, Pact of Negation, Mana Drain, Counterspell, Swan Song, Flusterstorm, Mindbreak Trap, Mental Misstep, Spell Pierce | 7 free or 1 mana |
| Removal | Swords, Fateful Absence, Teferi, Time Raveler, Generous Gift, Council's Judgment, Prismatic Ending, Cyclonic Rift | Mostly for hate pieces |
| Protection and hate | Silence, Orim's Chant, Grand Abolisher, Tishana's Tidebinder, Teferi's Protection, Grafdigger's Cage | The combo turn, and graveyard decks |

### Tutor coverage
| Part | Found by |
|---|---|
| Isochron Scepter | Tribute Mage, Enlightened, Fabricate, Muddle |
| Dramatic Reversal | Mystical, Merchant Scroll, Spellseeker, Muddle |
| Power Artifact | Enlightened, Idyllic, Muddle |
| Grim Monolith | Tribute Mage, Enlightened, Fabricate, Muddle |
| Basalt Monolith, Thran Dynamo, Aetherflux Reservoir | Enlightened, Fabricate |
| Walking Ballista | Trinket Mage, Ranger-Captain, Enlightened, Fabricate |
| Silence, Orim's Chant | Mystical, Spellseeker |

## Anti-synergies checked
- **Every lock is one-sided** now: Lavinia, Thalia, Drannith, Blind Obedience, Karn, Narset, Teferi and Grand Abolisher affect only opponents. No symmetric stax and no mass land denial remain.
- **Lavinia under Grand Arbiter:** his tax makes opponents spend mana on free spells, which switches off her second ability. Her land-count cap still works, and the tax itself does the job her second ability would.
- **Grafdigger's Cage** doesn't touch the deck: tutors put cards into the hand, and Urza's Saga's artifacts aren't creatures.
- **Opposing cost increasers** tax each Reversal copy; Grand Arbiter's blue discount cancels {1}. Combo B is abilities and isn't taxed.
- **Still left out:** spells-per-turn locks, Cursed Totem (stops Ballista), Sphere of Resistance and Thorn of Amethyst (tax our artifacts).

## Manabase
- **31 lands:** 8 basics, 7 fetchlands, Tundra, Hallowed Fountain, Command Tower, City of Brass, Mana Confluence, Reflecting Pool, Adarkar Wastes, Glacial Fortress, Sea of Clouds, Deserted Beach, Floodfarm Verge, Otawara, Eiganjo, Ancient Tomb, Urza's Saga, Gemstone Caverns.
- **Colours:** 29.75 white and 29.75 blue sources against 30 needed for the {W}{W} and {U}{U} cards on curve. Accepted.
- **Rocks:** 14 mana sources besides lands: 11 in Ramp (Smothering Tithe aside), plus Grim, Basalt and Thran Dynamo; Mana Vault and the monoliths make 3 each.

## Proxy printings
Every card has a printing, chosen by v1.3's rules: old border wherever a printing exists, otherwise painted art in the oldest frame available, and no borderless, showcase or crossover art. That's 70 old-border cards and 30 without one.

- **Kept from v1.3:** every card that stayed.
- **Old border, added in v1.4–v1.5 (10):** Thran Dynamo, Merchant Scroll, Mind Stone and Reflecting Pool from their original printings (Urza's Destiny, Homelands, Weatherlight, Tempest); Blind Obedience and Muddle the Mixture from Ravnica Remastered's retro frame; Silence (Time Spiral Remastered), Flusterstorm (Modern Horizons 3), Karn, the Great Creator (Secret Lair, Mark Zug) and Mental Misstep (Eternal Weekend 2023 promo, Kai Carpenter).
- **No old-border printing (6):** the 2003 frame for Mindbreak Trap and Spell Pierce (Zendikar) and Grafdigger's Cage (Dark Ascension); otherwise the original printing: Drannith Magistrate (Ikoria), Fateful Absence (Midnight Hunt), Tishana's Tidebinder (Lost Caverns of Ixalan).
- **7th Edition foils** (Counterspell, Adarkar Wastes, Island) export with Archidekt's `*F*` tag; Archidekt may show the white-bordered picture.

**v1.6-pretty** ([list](grand-arbiter-b5-v1.6-pretty.txt), [Archidekt](grand-arbiter-b5-v1.6-pretty.archidekt.txt)) is the same 100 cards, each in its most expensive paper printing by Scryfall's USD prices (2026-12-27 bulk data; non-foil, foil or etched). Left out: gold border, Collector's Edition, 30th Anniversary Edition, oversized and memorabilia. About $57,000. Scryfall has no price for some Alpha and Beta cards, so a few picks (Tundra from Unlimited) aren't the true top printing.

## Questions for the reviewer
1. **Cohesion:** does every card now serve "win, don't lose first, or protect the combo turn"? The blind test will be re-run on v1.5.
2. **Locks:** six one-sided locks. Enough against cEDH, or should one become a counter?
3. **Displacer Kitten** as a third combo with Teferi?
4. **Lands:** 31 with 14 rocks; try 30?

## Version history
- v1 (2026-12-11): first build from strategy v3.
- v1.1 (2026-12-20): first review round's general advice re-applied.
- v1.2 (2026-12-23): "more ways to break parity".
- v1.3 (2026-12-24): "the stax plan isn't helping you win": one plan.
- v1.4 (2026-12-24): three-reviewer critique against bracket 5: stax → turbo, 13 swaps.
- v1.5 (2026-12-24): blind test of v1.4 (5/10): symmetric stax and the Rings line cut, 6 swaps; the guide rewritten.

## Earlier changes
Kept from earlier notes, as written then.

### Changes in v1.4
#### Why: three reviewers, one verdict
v1.3 was judged against the new bracket 5, where tuned decks win on turns 2–5. Read-only reviewers looked at cohesion, at how other archetypes beat it, and at card efficiency. Their reports are summarised here, and every claim was checked against the list and the card text.

| Finding | What it meant | Change |
|---|---|---|
| "A slow Scepter combo deck in a stax costume" | The combo needs 4 mana and 3 cards; the lock needed about 10 mana and 3 turns first (commander, Lodestone Golem, an Orb). The lock delayed the win instead of protecting it | Change archetype to turbo: cheap locks on turns 1–2, combo on turns 3–5 |
| Lodestone Golem set the slow sequencing | "Rocks, then commander, then lock" existed only because Lodestone taxes the commander. It also taxes all our nonartifact spells if he dies | Cut Lodestone Golem |
| Land locks don't break parity against cEDH | Tuned decks run 10–15 rocks and dorks, so Winter Orb, Hokori, Static Orb and land wipes barely touch them. Lavinia after a land wipe was the one real lock | Cut Static Orb, Hokori and Ravages; keep Winter Orb (turn 1, and our rocks ignore it) and one Armageddon, used with Lavinia. Add one-sided locks that hit rocks and dorks: Karn, the Great Creator, Blind Obedience |
| Pillow fort answers combat, which isn't how bracket 5 kills | Propaganda, Ghostly Prison and Archon of Absolution were three dead slots against combo | Cut all three |
| Dramatic Reversal had two tutors | The combo's chokepoint was the one piece no mage finds | Merchant Scroll and Muddle the Mixture: four tutors now |
| Cards that handed opponents the mana the lock takes | Path to Exile gives a land; An Offer You Can't Refuse gives two Treasures | Fateful Absence; Flusterstorm |
| Turbo combo opponents were the worst matchup | Before the commander lands, nothing slows a turn-2–4 Thassa's Oracle or Underworld Breach kill | Drannith Magistrate back (stops Breach and commanders), Flusterstorm and Mindbreak Trap (free against a storm turn), Grafdigger's Cage (graveyard hate, found by Trinket Mage) |
| Supreme Verdict and Farewell | Verdict killed about 13 of our own creatures; Farewell was a 6-mana sorcery in a fast deck | Cut both; Cyclonic Rift stays as the one-sided wipe |
| One more combo line was free | Rings of Brighthearth and Basalt Monolith make infinite colourless mana; Trophy Mage finds both | Rings in for Idyllic Tutor, whose only combo target Enlightened already found |

#### Cuts and adds
| Out (13) | In (13) | Why |
|---|---|---|
| Lodestone Golem | Karn, the Great Creator | A one-sided rock lock: opponents can't activate their artifacts' abilities, which stops their rocks, Basalt and Kinnan lines and Aetherflux; ours still work. 4 colourless mana, the kind the deck has spare |
| Static Orb | Thran Dynamo | Static Orb limited our own rocks and moxen too. Dynamo makes 3 mana alone, enough to start the Scepter loop |
| Hokori, Dust Drinker | Blind Obedience | Hokori was a second Winter Orb. Blind Obedience costs {W} with the discount and makes opponents' rocks, dorks and Treasures enter tapped |
| Ravages of War | Silence | The second Armageddon was a stall card. Silence protects the combo turn and, on Isochron Scepter, stops all opponents casting on one turn each round |
| Propaganda | Drannith Magistrate | Combat taxes → no casting from the command zone, graveyard or exile. {W} with the discount |
| Ghostly Prison | Rings of Brighthearth | A third combo line (with Basalt Monolith), and it copies Scepter and Ballista activations |
| Archon of Absolution | Grafdigger's Cage | The deck had no graveyard hate since Rest in Peace was cut; Cage stops Breach, reanimation and Oracle-from-library lines and doesn't touch ours |
| Idyllic Tutor | Merchant Scroll | {U} with the discount; finds Dramatic Reversal, Mystical Tutor or any counter |
| Supreme Verdict | Muddle the Mixture | A wipe that hit our own creatures → a counterspell whose transmute finds Scepter, Reversal, Power Artifact or Grim Monolith |
| Farewell | Flusterstorm | {U}; wins the stack fight against Consultation, Tainted Pact, Breach and Ad Nauseam |
| Path to Exile | Fateful Absence | {W} with the discount; gives no land |
| An Offer You Can't Refuse | Mindbreak Trap | Offer gave two Treasures. Trap is free against a storm or Ad Nauseam turn |
| Strip Mine | Exotic Orchard | A colourless land → a source of both colours (counts ¾), for the {W}{W} and {U}{U} cards |

#### Tested and rejected
| Idea | Result |
|---|---|
| Fellwar Stone → Thran Dynamo (reviewer's top swap) | White and blue sources fell from 28.75 to 27.75 and turn-4 casting from 70% to 68%. Dynamo came in for Mental Misstep instead, and Fellwar Stone stays. After our own Armageddon it makes nothing, but Armageddon is now a rare stall |
| Mental Misstep | In the first draft; cut for Fellwar Stone's colour. The weakest of the new counters |
| Mind Stone for Mindbreak Trap | +2 points of turn-3 casting (43% vs 40%), but loses the free answer to a storm turn |
| Mishra's Workshop for Gemstone Caverns | Makes mana only for artifact spells, so not for Reversal, Power Artifact or the commander; another colourless land in a deck already short of colour |
| Stifle or Tale's End for Swan Song | Countering the Oracle trigger is narrow; Flusterstorm and Mindbreak Trap cover more of the same kills |
| Displacer Kitten | Commander Spellbook: Kitten + Teferi, Time Raveler + any rock is a fourth combo, one card away. Not added: a Game Changer creature that dies to everything, and slots are short. A question for the reviewer |

#### Reviewer claims corrected
- Thran Dynamo costs 4, so Trophy Mage (exactly 3) can't find it; only Enlightened and Fabricate do.
- Grafdigger's Cage costs 1: Trinket Mage finds it, not Tribute Mage.
- Teferi, Time Raveler doesn't stop Thassa's Oracle with Consultation: both can be cast at sorcery speed, one after the other.
- Farewell's modes are chosen, so it never had to hit our own enchantments. It was cut for speed.

#### Simulator, before and after
| | v1.3 | v1.4 |
|---|---|---|
| Lands | 31 | 31 |
| White / blue sources (Karsten) | 28.75 / 28.75 | 29.5 / 29.5 |
| Short on curve | 4 cards, by 1.25 | 5 cards, by 0.5: Counterspell, Mana Drain, Muddle, Power Artifact ({U}{U}), Grand Abolisher ({W}{W}) |
| Commander castable on the play, turns 3 / 4 / 5 | 40 / 70 / 79% | 40 / 70 / 79% |
| Average mana value (nonland) | 2.22 | 2.04 |
| Curve 0 / 1 / 2 / 3 / 4 / 5+ | — | 7 / 17 / 19 / 17 / 7 / 1 |

The commander matters less now: the combo doesn't need him. The simulator still leaves out Mana Vault, the monoliths, Thran Dynamo and Mox Amber, so real mana is better than these numbers.


### Changes in v1.3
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

### Changes in v1.2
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

### Changes in v1.1
Re-applies the first review round's general advice (strategy v3, section 7: fewer lands, more mana-positive rocks; section 6: synergy). Each swap was tested with the simulator.

| Out | In | Why |
|---|---|---|
| Port Town | Mox Opal | Trade a land for a mana-positive rock. The deck has 20 artifacts, so metalcraft is realistic. (Opal does *not* turn on Mox Amber: Amber needs a legendary creature or planeswalker, and Opal is an artifact.) 31 lands is the fewest that keeps turn-4 casting at 70% |
| Vryn Wingmare | Ranger-Captain of Eos | Vryn was a second copy of Thalia's tax on the deck's own artifacts. Ranger-Captain is a creature (no self-tax), a third tutor for Walking Ballista, and a one-turn lock to protect the combo turn |

Tested and rejected:
- **Swapping a 2-mana rock (Fellwar Stone, Arcane Signet) for Mox Opal:** turn-4 casting fell to 67–69%. In Azorius the 2-mana rocks fix colours that the colourless fast mana doesn't, so they stay.
- **Monologue Tax:** it pays only when an opponent casts a second spell in a turn, which the stax pieces exist to prevent.
