# Back-test: does the line-research skill find the reviewer's Y'shtola changes on its own?

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scope | The `mtg-line-research` process, tested on Y'shtola, Night's Blessed v1.2 |
| Bracket | 5 (researched as the old bracket 4) |
| Status | adopted (process mostly works; four gaps listed below) |
| Source | back-test |
| Why unplayed | n/a (process test) |
| Replaces or competes with | The reviewer's round-1 feedback and what v1.3 added |
| Package | none |

## Hypothesis
Run blind on v1.2 (no `research/` files, no `packages/`, no v1.3, no strategy v3), with no budget or stopping rule, the skill's steps 1–4 find the reviewer's additions independently: the Curiosity package (Curiosity, Ophidian Eye, Tandem Lookout), Bloodletter of Aclazotz, more mana-positive rocks, streamlined win packages, and a control-or-turbo decision.

## Method
- Read the skill, the v1, v1.1 and v1.2 lists, `staples/esper.md`, strategy v1–v2, METHOD.md. Commander text from Scryfall via `scripts/deck_check.py`.
- Hook and edge searches by hand with the Scryfall API (`hook_search.py` and `combo_graph.py` don't exist yet).
- Commander Spellbook: `find-my-combos` with the whole v1.2 list (its `q=card:` search didn't filter).
- EDHREC's Y'shtola page, used only in step 3 ("why unplayed"), never to generate candidates.
- A blind snapshot of the step 1–4 results was saved before any forbidden file was opened.

## Results against the reviewer

| Reviewer item | Result | Where and how |
|---|---|---|
| Curiosity | **hit** | Step 2, first hook query: `id<=wub o:"deals damage to an opponent" o:"draw a card"` (edge: Y'shtola causes damage to each opponent). Verdict: adopt |
| Tandem Lookout | **hit** | Same query. Also noticed independently that Delney doubles Lookout's granted trigger but not the auras'. Verdict: second angle |
| Ophidian Eye | already in v1.2 | Same query; kept |
| Bloodletter of Aclazotz | **hit** | Step 2, second hook query: `id<=wub o:"would lose life"` (multiplier for "opponent loses life"). Verdict: second angle (a non-combo clock) |
| More mana-positive rocks | **partial** | Rock queries found Thran Dynamo, Relic of Legends, Basalt and Grim Monolith, framed as "rocks of mana value 3+ also trigger her" (see [trigger density](2026-12-11-yshtola-trigger-density.md)). Grim Monolith was set aside because v1.2 had deliberately cut it. **Missed Mox Amber** (mana value 0; the query required mana value 3–4 or excluded it), and the land count (36 → 33) wasn't examined at all: the skill has no manabase step |
| Streamline the win packages | **partial** | Found the same imbalance: 3 "gain → lose" payoffs (Bond, Vito, Tenacity) but only one Exquisite Blood. Proposed Bloodthirsty Conqueror for Enduring Tenacity ([finding](2026-12-11-yshtola-conqueror-balance.md)). v1.3 instead cut Vito so Enlightened Tutor finds every piece. Same diagnosis, different cut |
| Control or turbo | **miss (as a decision)** | Step 1 rated lock + drain as the commander's routes, and the new combo found (Displacer Kitten loop) is control-compatible, but nothing in the skill asks for an archetype decision, so the question was never posed |

Errors made blind:
- **Helm of the Ghastlord** was classified "overlooked, optional". It is anti-synergy: +1/+1 twice puts Y'shtola at power 4 and turns Delney off. `rejected.md` already had this. The skill has no step that checks a candidate against the deck's existing hooks.

## Every candidate and its classification (step 3)
Test (went to step 4) in **bold**.

| Candidate | Class | One line |
|---|---|---|
| **Curiosity** | overlooked | 1-mana Ophidian Eye; 3 cards per trigger |
| **Tandem Lookout** | overlooked | creature copy of the effect; Delney doubles it; re-pairs |
| Helm of the Ghastlord | (overlooked) → actually anti-synergy | power 4 breaks Delney (missed blind) |
| Thieving Otter, Thieving Magpie, Lu Xun, Looter il-Kor, Surge Mare | worse | draw only on their own damage |
| **Bloodletter of Aclazotz** | overlooked | doubles every life loss on your turn |
| Archfiend of Despair | worse | same job as Bloodletter at mana value 8 |
| Selenia, the Cursed Heart | worse | 6 mana; curse hits one opponent |
| **Roaming Throne** | overlooked | doubles Y'shtola (choose Cat or Warlock); stacks with Delney |
| **Wizard's Staff** | anti-synergy | prowess raises her power and turns Delney off |
| Elesh Norn MoM, Panharmonicon, Teysa, Drivnod and other conditional doublers | worse | wrong trigger condition |
| Dr. Beverly Crusher, Boon Reflection, Rhox Faithmender, The Wind Crystal, Alhammarret's Archive | worse | life-gain doublers; the Blood loop is already infinite |
| **Bloodthirsty Conqueror** | overlooked | second copy of the scarce combo half |
| Marauding Blight-Priest, Starscape Cleric, Cliffhaven Vampire, Vizkopa Guildmage, Defiant Bloodlord, Epicure of Blood | worse | more of the abundant combo half |
| Aetherflux Reservoir | needs a different deck | outlet for Scepter/Top loops (packages had it) |
| Beacon of Immortality, Shard of the Nightbringer, Revival // Revenge, Serra Avatar, Soul of Eternity, Enduring Angel, Peer into the Abyss | worse | kill one opponent, not the table |
| Approach of the Second Sun | needs a different deck | already an open backlog question |
| **Displacer Kitten** (with Teferi, Time Raveler) | overlooked | one card makes a second infinite, with Y'shtola as an outlet |
| Hullbreaker Horror | worse | same loop as Kitten at 7 mana |
| **Sensei's Divining Top** (with Citadel and Sheoldred) | overlooked | 3-card draw loop |
| Psychosis Crawler, Queza, Gixian Puppeteer, Kang, Sygg, Indulging Patrician, Lunar Convocation | worse | small drains or draws, no loop |
| Papalymo Totolymo | overlooked | power 1, triggers on every noncreature spell; **not compared** (backlog) |
| Jin-Gitaxias | worse | 5-mana creature for what Curiosity does for 1 |
| **Thran Dynamo**, **Relic of Legends** | overlooked | rocks of mana value 3+ that trigger her |
| Basalt Monolith | needs a different deck | mana-neutral alone; a piece of the Kitten or Power Artifact loops |
| Grim Monolith | (previously cut) | v1.2 removed it deliberately; not re-tested |
| Chromatic Lantern, Commander's Sphere, Coalition Relic | worse | slower than the Talismans for the same colours |
| **Treachery**, **Unwind**, **Rewind**, **Flawless Maneuver** | overlooked | mana value 3+ spells that cost nothing net |
| Gush | worse | bounces two of the deck's few Islands |
| Mindbreak Trap, Foil, Thwart, Misdirection, Force of Despair, Contagion, Commandeer | worse | situational, or worse than the free spells already in |
| Geist of Saint Thalia | worse | discount on a 2-mana creature |
| Exsanguinate, Debt to the Deathless | worse | finisher that the Blood loop already outclasses |
| Witch of the Moors | needs a different deck | edicts every turn she gains life; a creature-control shell |
| The Mindskinner | anti-synergy | prevents her damage (turns it into mill) |
| Power Artifact, Stasis + Tithe, Knowledge Pool, Omen Machine, Ad Nauseam | needs a different deck / anti-synergy | turbo or lock shells |

## Stopping data
- **Requests:** about 33 (Scryfall searches 23 including paging, Scryfall collection lookups about 5, Commander Spellbook 2, EDHREC 1, plus 2 unproductive).
- **Candidates generated:** about 75 cards, grouped into 47 rows above.
- **Fully compared (step 4):** 13 cards in 8 comparisons: Curiosity package (Curiosity, Lookout), Bloodletter, Roaming Throne / Wizard's Staff, Conqueror, Kitten loop, Sensei's Top, rocks (Thran Dynamo, Relic of Legends), free spells (Treachery, Unwind, Rewind, Flawless Maneuver).
- **Rejected:** about 60 (everything not adopted or second angle); the new ones are in [rejected.md](../rejected.md).
- **Why I stopped:** saturation. The last three query families (new sets, mana-neutral spells, Commander Spellbook near-misses) returned cards that fell into hooks I'd already catalogued, and every new card was a weaker or costlier version of one already classified. Each hook had a multiplier, payoff and enabler search, and each edge (damage, life loss, life gain, draw, spell cast) had a "triggers on" search.

## What the process lacked
1. **No anti-synergy check against the deck's own hooks** (Helm's power raise vs Delney). Step 3's "anti-synergy" class only fires if you think of it.
2. **No archetype question** (control vs turbo). Step 1 rates routes but never asks which one the deck commits to.
3. **No manabase or ramp-count step.** Mana-positive rocks were found only because the trigger hook pointed at rocks of mana value 3+. Mox Amber (mana value 0) couldn't be found that way.
4. **The step-4 package template is in `packages/`,** which the blind rule forbids, so comparisons were written in the findings format instead.

## Verdict
The process finds the card-level suggestions (Curiosity, Lookout, Bloodletter) early, in the first two hook queries. It half-finds the structural ones (rocks, streamlining) and misses the archetype decision. Fix the four gaps above before trusting it on Grand Arbiter.
