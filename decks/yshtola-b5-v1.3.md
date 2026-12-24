# Y'shtola, Night's Blessed: Bracket 5, version 1.3

> **Bracket (re-labelled 2026-12-24):** built as the old bracket 4 (Optimized). Under [Wizards' 2026-12-14 brackets](../construction-strategy/core.md#1-bracket-rules-come-first) that is **bracket 5 (Unlimited)**: 25 Game Changers, against the new bracket 4's 6 (at most 3 of them fast mana), and the two-card Exquisite Blood combo. Its files, earlier versions included, were renamed from `b4` to `b5` the same day.

> Version 1.3 answers the reviewer's first round of feedback. The direction is **grindy control** with Y'shtola as the engine. Price is ignored.
> - Decklist: [yshtola-b5-v1.3.txt](yshtola-b5-v1.3.txt), 100 cards. Its sections are the packages.
> - Package map: [yshtola-packages.md](yshtola-packages.md), with every win and engine package, including the turbo ones not taken.
> - Check it with `/usr/bin/python3 scripts/deck_check.py decks/yshtola-b5-v1.3.txt` and `/usr/bin/python3 scripts/mana_sim.py decks/yshtola-b5-v1.3.txt`.
> - Card page: `/usr/bin/python3 scripts/build_deck_html.py decks/yshtola-b5-v1.3.txt`, which has an Archidekt export.

**Commander:** Y'shtola, Night's Blessed {1}{W}{U}{B}, a 2/4 with vigilance.
- Whenever you cast a noncreature spell with mana value 3 or more, she deals 2 damage to each opponent and you gain 2 life.
- At each end step, if any player lost 4 or more life that turn, you draw a card.

## Reviewer feedback and what changed

| Feedback | Change in v1.3 |
|---|---|
| Fewer lands, more mana-positive rocks | 36 → 33 lands. Added Grim Monolith and Mox Amber (Lotus Petal kept). 12 ramp pieces. |
| Streamline the win packages, define them precisely | One combo package (W1, 3 cards) and one engine (W4). Cut Vito. Sheoldred moved to Tax and drain. All packages are written up in yshtola-packages.md. |
| Choose control or turbo | **Control.** Y'shtola's trigger is the engine, and the turbo packages (Dramatic Scepter, Power Artifact) are documented but not played. |
| More synergy: the Curiosity package | Added Curiosity and Tandem Lookout alongside Ophidian Eye, plus Bloodletter of Aclazotz as a second amplifier. |

## How the deck plays
1. **Early game:** fast mana and cheap interaction, then cast Y'shtola on turn 3 or 4. Tax pieces slow the table (Propaganda, Ghostly Prison, Esper Sentinel, Rhystic Study, Smothering Tithe).
2. **Engine:** every noncreature spell with mana value 3 or more (28 in the deck) triggers Y'shtola.
   - **Curiosity package** on her: each trigger draws 3 cards per piece, one per opponent.
   - **Delney** makes her trigger twice. **Bloodletter** doubles all life loss on your turn.
   - Damage to each opponent per spell: 2 alone, 4 with one amplifier, 8 with both.
   - Her end-step draw switches on easily, since 4 life lost is just two triggers.
3. **Finish:** either the burn reaches lethal, or tutor for **Exquisite Blood** plus Sanguine Bond or Enduring Tenacity. The next Y'shtola trigger (gain 2) then drains the table in a loop.
   - Enlightened Tutor finds all three combo pieces.
   - Kambal also starts the loop.

## Packages (the decklist's sections)

| Package | Cards | Role |
|---|---|---|
| Exquisite Blood drain | Exquisite Blood, Sanguine Bond, Enduring Tenacity | The one combo finisher; all three are enchantments |
| Burn amplifiers | Delney, Streetwise Lookout; Bloodletter of Aclazotz | Turn Y'shtola's trigger into a clock |
| Curiosity package | Curiosity, Ophidian Eye, Tandem Lookout | Turn the trigger into cards |
| Tax and drain | Kambal, Propaganda, Ghostly Prison, Sheoldred, Lotho | Slow the table, punish its spells |
| Tutors | Demonic, Vampiric, Enlightened, Mystical, Imperial Seal | Find the finisher or the engine |
| Card advantage | 12 | Rhystic, Remora, Necropotence, The One Ring and others |
| Ramp | 12 | 8 mana-positive (Sol Ring, Vault, Grim, Chrome, Diamond, Amber, Petal, Tithe) plus Signet and 3 Talismans |
| Interaction | 8 counters, 10 removal, 3 wipes, 3 protection | Unchanged from v1.2 |

## Manabase
33 lands and 12 ramp pieces. Checked with `scripts/mana_sim.py`.

- **Colours:** 28.75 white, 28.75 blue and 28.75 black sources by Karsten's counting.
  - Every single-pip card and Y'shtola herself (16 of each needed) are well covered.
  - The {U}{U} counters and Grand Abolisher {W}{W} need 30, so they are about 1 source short. That's acceptable, because they are rarely cast on turn 2.
  - Necropotence {B}{B}{B} and Bloodletter {1}{B}{B}{B} need 33–36 to be cast on curve. Treat them as later plays.
- **Land count:** the formulas still say 35–36. 33 is the reviewer's call, and it relies on the rocks.
- **Lands cut:** Bojuka Bog, Underground River and Adarkar Wastes.
  - The white–black painland and check land (Caves of Koilos and Isolated Chapel) were kept, because white and black were the scarcer colours.
- **Casting Y'shtola:** the simulation counts only lands and the cheap rocks. It leaves out Grim Monolith, Mana Vault and Mox Amber, so the real numbers are somewhat better.

| Y'shtola castable by | turn 3 | turn 4 | turn 5 |
|---|---|---|---|
| v1.2 (36 lands), on the play | 36% | 75% | 85% |
| v1.3 (33 lands), on the play | 34% | 69% | 79% |
| v1.3, on the draw | 44% | 78% | 85% |

The lower land count costs about 5 points on turn-4 Y'shtola in the simulation. The extra rocks win some of it back, but in ways the model can't measure.

## Cuts and adds from v1.2

| Out | In | Why |
|---|---|---|
| Vito, Thorn of the Dusk Rose | Tandem Lookout | Streamlines W1 to enchantments Enlightened can find. Lookout completes the Curiosity package |
| Frantic Search | Curiosity | Filtering doesn't fit control. Curiosity draws 3 per trigger |
| Bojuka Bog | Bloodletter of Aclazotz | Fewer lands. Bloodletter doubles the burn |
| Underground River | Grim Monolith | Fewer lands, more mana-positive rocks |
| Adarkar Wastes | Mox Amber | Mox Amber works with 6 other legends (Delney, Kambal, Lotho, Sheoldred, Teferi; Y'shtola herself) |

Game Changers: 22 (Grim Monolith added) on the list of the time; 25 on the 2026-12-14 list, which added Mana Drain, Mox Amber and Gemstone Caverns. Card Kingdom total: about $8,025.

## Questions for the pro (round 2)
1. **Curiosity auras:** they lose you two cards if Y'shtola dies. Is Tandem Lookout plus one aura enough, or keep both auras?
2. **Bloodletter:** {1}{B}{B}{B} is hard to cast in three colours. Is it worth it, or should Archfiend of Despair or another amplifier take the slot?
3. **Land count:** 33 lands plus 12 ramp pieces. Does the reviewer want lower still (cEDH runs 28–30), knowing Y'shtola costs 4 in three colours?
4. **Trigger density:** 28 spells trigger Y'shtola. Should cheap, non-triggering cards (Brainstorm, Swan Song, Dovin's Veto) give way to more 3+ instants?
5. **Second finisher:** is one combo (Exquisite Blood) plus the burn enough, or should Aetherflux Reservoir come in as a backup?

## Version history
- v1 (2026-12-10): first build from the strategy. List: [yshtola-b5-v1.txt](yshtola-b5-v1.txt).
- v1.1 (2026-12-10): cut the Thassa's Oracle combo. Added Ghostly Prison, Ophidian Eye and Syphon Mind. List: [yshtola-b5-v1.1.txt](yshtola-b5-v1.1.txt).
- v1.2 (2026-12-10): manabase from the strategy-v2 research.
  - 36 lands.
  - Cut Dark Ritual, Grim Monolith and Exotic Orchard.
  - Added Gemstone Caverns, Morphic Pool and Sea of Clouds.
  - List: [yshtola-b5-v1.2.txt](yshtola-b5-v1.2.txt).
- v1.3 (2026-12-11): reviewer round 1.
  - Committed to control.
  - Organised the deck into packages.
  - Added the Curiosity package and Bloodletter.
  - 33 lands, with Grim Monolith and Mox Amber added and Lotus Petal kept.
