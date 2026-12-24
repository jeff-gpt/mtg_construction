# Core construction strategy (version 4)

> The general method: everything here applies to every deck, whatever its archetype or colours. Archetype numbers and rules are in [archetypes/](archetypes/README.md). **Where an archetype file disagrees with this one, the archetype file wins** ([precedence](README.md#precedence)). How the layers fit together: [README.md](README.md).
>
> Written 2026-12-20 by splitting [v3](history/v3.md). Sources are listed at the end. Numbers marked ⚙️ are working numbers from our builds, to be checked as more decks are built.
>
> Updated 2026-12-24: §1 and the other bracket references follow Wizards' 2026-12-14 brackets update.

## The build order
Each step has a section below.

1. **Bracket** (§1): read the bracket as hard rules. Read the colour combination's `staples/*.md` file and its Game Changers, and the commander's EDHREC page sorted by lift.
2. **Archetype** (§2): choose one, run the commander-fit test, then open the archetype's file. Write down the target win turn and castability target.
3. **Win packages** (§3): one main and at most one backup, from the [package library](../packages/README.md) or new entries. Check tutor coverage.
4. **Commander audit** (§4): choose engine packages and set the enabler density target.
5. **Game Changers:** in bracket 3, choose up to 3, none of them Permanent Fast Mana. In bracket 4, choose up to 6, at most 3 of them Permanent Fast Mana. In bracket 5, take what the packages and roles need.
6. **Mana** (§5): the archetype's land range, then trade lands for mana-positive rocks, then check coloured sources with the simulator.
7. **Roles** (§6): fill the rest to the archetype's role counts, preferring cards that fill two roles or count as enablers.
8. **Curve and cut to 99.**
9. **Check:**
   - `scripts/deck_check.py`: legality, Game Changers by category, the lowest bracket they and any mass land denial allow, curve and price. Check two-card combos and extra turns by hand
   - `scripts/mana_sim.py`: coloured sources and castability against the target
   - Commander Spellbook's find-my-combos with the whole list: unintended combos
10. **Write the deck notes** (§7): packages as the decklist's sections (they become Archidekt categories), the package map, the commander audit, anti-synergies checked, questions for the reviewer.
11. **Review** (§7).

## 1. Bracket rules come first
Source: Wizards of the Coast, [Commander Brackets beta update of 2026-12-14](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-december-14-2026), which replaces the 2025-10-21 and 2026-02-09 rules. The brackets are still a beta, and Wizards calls them expectations for a pregame talk rather than a list of rules. This repo treats them as hard rules anyway, so a deck's bracket means the same thing every time.

| Bracket | Game Changers | Turns of setup before losing (about) | Two-card combos | Extra turns | Mass land denial |
|---|---|---|---|---|---|
| 1 Exhibition | 0 | 9 | no | no more than one | no |
| 2 Battlecruiser | 0 | 8 | no | no more than one | no |
| 3 Clash | up to 3, none of them Permanent Fast Mana | 7 | no, at any point in the game | no more than one | no |
| 4 High-Power | up to 6, at most 3 of them Permanent Fast Mana | 5 | yes | yes | no |
| 5 Unlimited | unlimited | not stated | yes | yes | yes |

- **Old and new numbers.** The old brackets 4 (Optimized) and 5 (cEDH) were merged into the new **bracket 5, Unlimited**. It covers cEDH but isn't limited to it: "the strongest possible decks you can, prioritizing victory over everything", with no restrictions. The new **bracket 4, High-Power**, is carved from the top of the old bracket 3: "explosive and powerful decks that are well tuned". Brackets 2 and 3 were renamed from Core and Upgraded to Battlecruiser and Clash.
- **This repo uses the new numbers.** Everything was re-labelled on 2026-12-24: both decks so far were built as the old bracket 4 (Optimized) and are now bracket 5, files renamed from `b4` to `b5`. Only [history/](history/) and the EDHREC filter names in `staples/` (Optimized, Upgraded) keep the old numbering; [METHOD.md](../METHOD.md) maps them.
- **Extra turns:** the old "no chaining extra turns" became an intent test: *"Do you intend to take more than one additional turn?"* Brackets 1–3 answer no. Wizards' rule of thumb: no more than one extra-turn card per deck.
- **Two-card combos:** brackets 1–3 allow none. Bracket 3 lost its "before turn six" exception, so a late two-card combo no longer fits there. A combo that happens with an opponent's cards isn't barred, but Wizards suggests not winning with one by accident in brackets 1–3.
- **Mass land denial:** allowed only in bracket 5. Armageddon, Ravages of War and Winter Orb-style locks put a deck in bracket 5.
- **Fast mana:** "Permanent Fast Mana" is now a Game Changer category: Ancient Tomb, Chrome Mox, Gaea's Cradle, Gemstone Caverns, Grim Monolith, Lion's Eye Diamond, Mana Vault, Mishra's Workshop, Mox Amber, Mox Diamond, Mox Opal and Serra's Sanctum. Bracket 3 allows none and bracket 4 allows 3. Sol Ring isn't on the list: "every Commander deck gets a Sol Ring".
- **Tutors:** no bracket limits tutors directly. The strongest ones are Game Changers, in the Tutors category.
- **Game Changers:** 59 cards in five categories: Permanent Fast Mana (12), Disruption (17), Tutors (15), Resource Advantage (11) and Combo Pieces (4). They're in `scripts/game_changers.txt`, grouped by category.
  - **Added 2026-12-14:** Griselbrand and Sylvan Primordial (both also unbanned), Entomb, Demonic Consultation, Tainted Pact, Displacer Kitten, Mana Drain, Mox Opal, Mox Amber, Gemstone Caverns.
  - **Removed 2026-12-14:** Biorhythm, Coalition Victory, Consecrated Sphinx, Panoptic Mirror.
  - **Next Wizards check-ins:** 2027-03-08, 2027-06-21, 2027-10-04 and 2027-12-13. Re-check the list after each one.
- **Banned:** Jeweled Lotus, Mana Crypt, Dockside Extortionist, Hullbreacher, Iona, Shield of Emeria and Sundering Titan, among others. Griselbrand and Sylvan Primordial were [unbanned on 2026-12-14](https://magic.wizards.com/en/news/announcements/commander-banned-and-restricted-december-14-2026).
- **The big decision:** in bracket 3 it's which 3 Game Changers to take, with fast mana off the table. In bracket 4 it's which 6, and which 3 fast mana pieces.

## 2. Choose the archetype
The archetype decides the land count, how much fast mana, which packages fit, the role counts and the target turn to win. Those numbers are in the [archetype profile table](archetypes/README.md) and each archetype's file.

- **Choose one.** A deck that tries to be two archetypes does neither well. The first Y'shtola review's main structural note was exactly that.
- **Decisions that are the user's:** when the commander could support more than one archetype, ask, then write the choice and the reason into the deck notes.

### Does the commander fit the archetype?
- **The test:** read the commander's text. Does it reward the archetype's typical cards?
  - If yes, the commander is the engine, so build around it (§4).
  - If the deck would work as well with any commander of its colours, the commander is incidental (turbo or good-stuff). That's valid in brackets 4–5, but say so.
- **The tension to look for:** an archetype's typical cards can turn the commander off. Turbo wants the cheapest possible cards; a commander that triggers on expensive spells, on creatures dying or on combat wants something else. Each archetype file lists its own fit signals.
- **Bracket boundaries:** some archetypes change character across brackets. Stax built on mass land denial can only be bracket 5. Turbo in bracket 4 has at most 3 fast mana Game Changers. The archetype files say where.

## 3. Build from packages
A **package** is a small set of cards that does one job together: win, run an engine, or make mana.
- **Why:** without them, a deck fills role slots with good cards that don't work together, and nobody can see which lines it has.
- **Where:** packages are written once in the shared library, [packages/](../packages/README.md), and reused across decks and colour combinations. Each records its kind, colours, core, backups, what it needs, what finds it, what stops it, which archetypes it fits, and what it shares ([template](../packages/TEMPLATE.md)).

### Rules
1. **Win packages:** one main win package and at most one backup. Prefer a backup that shares pieces or tutors with the main one. The archetype file says what shape the win should take.
2. **Every card has a reason:** each card belongs to a package or fills a role. A card that only works with a piece you've cut goes too. That's how Vito left Y'shtola v1.3.
3. **Tutor coverage:** every win piece should be findable by at least 2 of the deck's tutors. Prefer pieces the deck's narrow tutors can find: Enlightened finds artifacts and enchantments, Mystical finds instants and sorceries.
4. **Bracket fit:** two-card combos are out of brackets 1–3 at any point in the game. Check the combo's speed against the bracket's expected turns of setup, and count its Game Changers (Displacer Kitten, Thassa's Oracle, Underworld Breach and the fast mana are on the list).
5. **Archetype fit:** take packages whose "Fits" line includes the deck's archetype.
6. **Size:** a win package should cost 2–5 slots. More than that is a theme, not a package, so count it as the plan's cards instead.

### Where packages come from
- **Combo packages:** Commander Spellbook, filtered by colour identity.
- **Engine packages:** the commander audit (§4). They're grouped by the trigger they serve, so they carry over to any commander with that trigger.
- **Mana packages:** §5's table of mana-positive sources by colour.
- **Research:** a [research](../research/README.md) finding the user promotes.

## 4. Audit the commander's text
Do this for every deck. It finds the synergy that colour-wide staples lists miss.
1. **Split the commander's text into hooks:** each trigger, condition and stat that matters.
   - For Y'shtola: "noncreature spell with mana value 3+", "deals damage to each opponent", "gain life", "a player lost 4+ life", and power 2.
   - For Grand Arbiter: "opponents' spells cost more", "your white and blue spells cost less", and what gets *no* discount (colourless spells).
2. **For each hook, search for three kinds of card:**

   | Kind | Meaning | Example |
   |---|---|---|
   | Multiplier | makes the hook happen twice or count double | Delney (power 2 or less) for Y'shtola |
   | Payoff | turns the hook into cards, mana or damage | Curiosity package for Y'shtola; Rhystic Study under Grand Arbiter's tax |
   | Enabler | meets the condition more often | more noncreature spells costing 3 or more for Y'shtola |

3. **Set a density target for the enablers.** About a third of the 99 for an engine commander: Y'shtola v1.3 has 28 qualifying spells.
4. **Check every card for anti-synergy** with the deck's own hooks and constraints. A card fails if it:
   - pushes the commander past a threshold the deck relies on (Helm of the Ghastlord raises Y'shtola's power to 4 and turns off Delney)
   - restricts the deck's own spells (spells-per-turn locks stop a Scepter loop)
   - empties a zone the deck uses (Rest in Peace stops delve)
   - taxes the deck's own cards or outlets (Thalia on your own artifacts)
   Write the checks into the deck notes, including the cards left out because of them.
5. **Where to search:**
   - the commander's EDHREC page, sorted by lift (cards played unusually often with this commander)
   - Scryfall searches on the hook's wording, such as `o:"deals damage to an opponent" o:"draw"`

### Common hooks and their packages
Reusable across colours; the colour column says what a colour combination needs to play them. Add a row whenever a new deck's audit finds a reusable hook. The fuller list is in [research/hooks.md](../research/hooks.md).

| Hook | Multipliers | Payoffs | Colours |
|---|---|---|---|
| Damage to opponents | Bloodletter of Aclazotz (life loss) | Curiosity package (Curiosity, Ophidian Eye, Tandem Lookout; Keen Sense in green) | U, or G for Keen Sense; B for Bloodletter |
| Life gain | — | Exquisite Blood loop (Sanguine Bond, Vito, Enduring Tenacity, Marauding Blight-Priest) | B |
| Opponents' spells cost more | Thalia, Spelltithe Enforcer | Rhystic Study, Mystic Remora, Smothering Tithe, Esper Sentinel | W, U |
| Low-power creature triggers | Delney, Streetwise Lookout | depends on the trigger | W |
| Enter-the-battlefield triggers | Panharmonicon | depends on the trigger | any |
| Activated abilities | Rings of Brighthearth | depends on the ability | any |

## 5. Plan lands and rocks together
### Land count: start from the formulas, finish with the simulator
| Method | Formula |
|---|---|
| Karsten regression | 31.42 + 3.13 × average mana value of nonland cards − 0.28 × number of cheap (mana value 2 or less) ramp and draw spells |
| EDHREC (Nate Burgess) | 31 + number of colours + commander's mana value, with 0-cost rocks counted as lands |
| Sam Black (cEDH) | 27–30 lands, but 40–50 cards that make mana; about half the sources should be lands |

1. **Start:** take the archetype's land range, and check it against the formulas. The ranges assume a commander costing about 4; add 1–2 lands for one costing 6 or more.
2. **Trade lands for mana-positive rocks** as far as the archetype allows: a rock that makes more mana than it costs (Sol Ring, Grim Monolith, the Moxes).
   - **A colourless rock costs colour.** In Y'shtola v1.3, cutting 3 lands for colourless rocks lowered turn-4 casting by about 5 points before the cuts were chosen to keep the scarcer colours.
   - **Pay for a mana-positive rock with a land, not with a 2-mana colour rock** (Signets, Talismans, Arcane Signet). In Grand Arbiter v1.1, swapping a Signet for Mox Opal lost 2–4 points of turn-4 casting; cutting a land for it lost 1.
   - **Check conditions:** Mox Amber needs legends and Mox Opal needs 3 artifacts. Count them in the deck before adding either.
3. **Finish with the simulator:** take the archetype's castability target, then use `scripts/mana_sim.py` to find the fewest lands that still hit it. Test cuts one at a time.
   - The simulator is conservative: it leaves out Mana Vault, Grim Monolith and Mox Amber, and counts Mox Opal only once two other rocks are out.

### Mana-positive sources by colour
Fast mana isn't spread evenly across colours. Check which of these each colour combination can use before cutting lands.

| Colour | Mana-positive sources |
|---|---|
| Any (colourless) | Sol Ring, Mana Vault, Grim Monolith, Chrome Mox, Mox Diamond, Lotus Petal, Ancient Tomb; Mox Amber (needs legends), Mox Opal (needs 3 or more artifacts), Lion's Eye Diamond (combo only) |
| Green | mana dorks (Birds of Paradise, Llanowar Elves, Delighted Halfling and others), Carpet of Flowers, Utopia Sprawl, Elvish Spirit Guide |
| Red | rituals (Rite of Flame, Jeska's Will), Simian Spirit Guide, treasure makers (Storm-Kiln Artist) |
| Black | Dark Ritual, Cabal Ritual; mostly bursts for combo decks |
| White | Smothering Tithe, Monologue Tax: taxes on opponents rather than fast mana |
| Blue | untap spells (Frantic Search, Snap); otherwise little |

**What this means:** green and green–X combinations can cut lands the furthest. Mono-white and Azorius depend on colourless rocks, and those cost colour, so their 2-mana colour rocks stay.

### Coloured sources
Frank Karsten's 2022 table, 99-card column (via Moxgate): sources needed to cast on curve about 90% of the time.

| Cost | Sources | Cost | Sources | Cost | Sources |
|---|---|---|---|---|---|
| C | 19 | CC | 30 | CCC | 36 |
| 1C | 19 | 1CC | 28 | 1CCC | 33 |
| 2C | 18 | 2CC | 26 | 2CCC | 30 |
| 3C | 16 | 3CC | 23 | 3CCC | 28 |
| 4C | 15 | 4CC | 22 | 4CCC | 26 |
| 5C | 14 | 5CC | 20 | | |

- **Counting:** fetchlands count fully, Arcane Signet and Exotic Orchard count as ¾, and Fellwar Stone as ½.
- **Short by a source or so:** fine for cards that don't need casting on curve, such as {U}{U} counters held for later. Say so in the deck notes.
- **Heavy costs:** in a three-colour deck with 33 lands, costs like {C}{C}{C} miss the table. Treat them as later plays, or check that their package is worth it. In Y'shtola v1.3: Necropotence and Bloodletter.

### Choosing the lands
- **Start from the price-insensitive list** in each `staples/*.md` file:
  1. the original duals, shocklands, and every fetchland that finds a land type in the deck
  2. lands that make any colour
  3. painlands, checklands and Battlebond lands
- **Prefer untapped:** Battlebond lands always enter untapped in multiplayer, and checklands almost always do.
- **When cutting:** cut first the lands that make colours you have in surplus, then lands that enter tapped and Exotic Orchard.
- **Gemstone Caverns:** catch-up acceleration in the 3 games in 4 where you don't start first.
- **Colourless lands** (Ancient Tomb, Urza's Saga): fine when the fixing is good.
- **Basics:** about one per colour, for the fetchlands to find, more in two-colour decks.
- **Life:** count the lands that cost life every time you tap them. Fine in a deck that gains life; trim them otherwise.

## 6. Fill the roles
Roles are what's left after the win, engine and mana packages are chosen. Use the archetype file's role counts where it has them; otherwise these defaults.

### The default skeleton (brackets 2–3, sourced)
| Role | The Command Zone #658 (2025) | EDHREC guide (2024) |
|---|---|---|
| Lands | 38 | 36–38, more if the commander costs 5 or more |
| Ramp | 10 | 8–12 |
| Card advantage | 12 | 8–10 |
| Targeted removal | 12 | 8–10 interaction in total… |
| Board wipes | 6 | …of which at least 2 are wipes |
| Cards that carry the win plan | ~30 | at least 7 cards that answer "how do I win?" |

- **Overlap is intended:** a card can fill two roles, so the counts add up to more than 99.
- **Engine packages count toward roles.** A Curiosity package is card advantage, and Smothering Tithe is ramp.
- **EDHREC's other guidance:** a couple of recursion spells; one or two cards that hate on common strategies; ramp and interaction that ideally cost 2–4 mana.

### How the numbers change by bracket
- **Brackets 2–3:** follow the skeleton: 37–38 lands, about 10 ramp, about 12 card draw, about 12 removal and 3–6 wipes. Bracket 3 needs a clear finisher and some protection for it, and the finisher can't be a two-card combo.
- **Bracket 4 (High-Power, new on 2026-12-14):** between the skeleton and the archetype files' numbers. Six Game Changers and only 3 fast mana pieces mean fewer mana-positive rocks than our decks so far, so expect more lands than the archetype files say. ⚙️ Untested: no deck built for it yet.
- **Bracket 5 (Unlimited, the old brackets 4 and 5):** use the archetype files' numbers. Their decks were built as the old bracket 4, so they're the low end of bracket 5: fewer lands, cheaper and free interaction, tutors, a compact win. At the cEDH end: 27–30 lands but 40–50 mana sources in total; average mana value around 1.7–2.0; tutors in place of cantrips; free interaction; a 2- to 3-card combo. Mostly fast combo, midrange or stax: EDHREC says pure control doesn't really exist in cEDH.
- **Land data points:** EDHREC 2019 average 29–31 lands plus about 4 rocks; preconstructed decks 37 or more; Bennie Smith 36 minimum; Gavin Verhey 39–40; Sam Black 40 or more in casual decks, 27–30 in cEDH.

## 7. The review loop
Each deck goes through: build, review, revise, generalise.
- **Version every list.** Keep old lists, so lists can be compared and the simulator re-run on any of them. Keep only the current version's notes and Archidekt export.
- **Each version's notes** record:
  - a table of the feedback and the change it led to
  - the simulator numbers from before and after
  - the cuts and adds, each with a reason, and what was tested and rejected
  - the next round's questions for the reviewer
- **Generalise:** file each lesson at the narrowest layer it holds for (see [README § Where a lesson goes](README.md#where-a-lesson-goes)): core, archetype, package, colour or deck. Lessons from one deck go in its archetype file until a second deck confirms them more widely.
- **Re-apply:** when a lesson is generalised, check the other decks it applies to. Grand Arbiter v1.1 is that step for the first Y'shtola review.

## Tooling
| Status | Tool | What it does |
|---|---|---|
| Built | `scripts/deck_check.py` | Count, singleton rule, legality, colour identity, Game Changers by category, lowest bracket allowed (Game Changers and known mass land denial; not combos or extra turns), curve, sections, Card Kingdom price |
| Built | `scripts/mana_sim.py` | Coloured sources against Karsten's table, both land formulas, castability simulation (conservative: see §5) |
| Built | `scripts/build_deck_html.py`, `scripts/to_archidekt.py` | Card page with an Archidekt export; plain Archidekt text |
| To build | Commander Spellbook import | Combo packages for each colour identity |
| To build | `deck_check.py` additions | Package completeness and tutor coverage, read from the decklist's sections; enabler density for the commander's hooks |
| To build | `mana_sim.py` additions | A `--target` for the castability goal; a model of monoliths, Mana Vault and Mox Amber |
| To build | Staples pages | A mana-positive sources table and a list of the packages each colour combination can play |

## Open questions
- Check the ⚙️ archetype numbers against more decks: one per archetype, in other colour combinations.
- Re-check the bracket rules and Game Changers list after Wizards' 2027-03-08 check-in.
- Find bracket-4 (High-Power) numbers: land count and fast mana with at most 3 fast mana Game Changers.
- Get The Command Zone #658 numbers from the episode itself.
- Find sourced numbers for archetype land counts. EDHREC's average decks, filtered by commander tag, may give them.
- **One plan, every card serves it** (from [stax](archetypes/stax.md#one-plan-the-lock-must-feed-the-win), Grand Arbiter v1.3; applied again in v1.4's turbo rebuild and v1.5's blind test, where every card had to be given a job in a piloting guide; see [turbo § the blind test](archetypes/turbo.md#testing-a-decks-cohesion-the-blind-test)): write the win plan as one line, then check each package serves it. Promote to the build order once a second deck confirms it.

## Sources
All of v2's sources, plus the Y'shtola review (2026-12-11), whose feedback is recorded in the deck notes.
- [Wizards: Commander Brackets beta update, Dec 14 2026](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-december-14-2026): the current rules
- [Wizards: Commander banned and restricted, Dec 14 2026](https://magic.wizards.com/en/news/announcements/commander-banned-and-restricted-december-14-2026)
- [Wizards: Commander Brackets beta update, Oct 21 2025](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-october-21-2025)
- [Wizards: Commander Brackets beta update, Feb 9 2026](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-february-9-2026)
- [The Command Zone #658 show notes](https://edhrec.com/articles/the-command-zone-commander-deckbuilding-template-for-the-new-era-the-command-zone-658-mtg-edh-magic-gathering)
- [EDHREC: How to Build a Commander Deck](https://edhrec.com/guides/how-to-build-a-commander-deck)
- [EDHREC: Intro to cEDH](https://edhrec.com/guides/intro-to-cedh)
- [EDHREC: Superior Numbers, Land Counts](https://edhrec.com/articles/superior-numbers-land-counts)
- [EDHREC: Guide to mana in cEDH](https://edhrec.com/articles/edhrec-guide-to-mana-in-cedh)
- [Moxgate: Karsten's coloured-source tables](https://www.moxgate.com/guides/play-better/color-sources/)
- [StarCityGames: Let's Talk About Lands Again](https://articles.starcitygames.com/select/lets-talk-about-lands-again/)
- [Commander's Herald: How Many Lands in cEDH?](https://commandersherald.com/?p=29893)
- [Commander Spellbook](https://commanderspellbook.com/)
