# Goldfish simulator

A general goldfish for Commander decks: play a deck against opponents who do nothing, many times, and report when it reaches each of its **goals**. One engine for every archetype; what differs per deck is the goals it's measured against (the same core-plus-archetype split as [the strategy](../../construction-strategy/README.md)).

Run: `/usr/bin/python3 scripts/goldfish.py decks/<deck>.txt [--games N] [--trace] [--compat]`

## Design
1. **The engine knows the rules, the goals know the deck.** Goals are declared per deck (`decks/<deck>.goals.json`), with defaults from the archetype file; the deck's goals take precedence.
2. **Goals are written in terms of the decklist's sections**, which are already its packages.
3. **Card behaviour is inferred from Scryfall text, with a small override file** (`overrides.json`) for cards that don't parse (Mox Diamond, Urza's Saga, Gemstone Caverns, Mana Vault…).
4. **Comparisons use common random numbers:** the same shuffles for both lists, so a 1–2 point difference in a swap test is real.
5. **Honest about limits:** every report says what isn't modelled, and why missed games missed.

**Defaults (decided 2026-12-20):** goals in `decks/<deck>.goals.json`; opponents never pay or interact (Rhystic Study draws, Smothering Tithe makes treasure), switchable; clocks last.

## Goals
| Goal | Meaning | Default for |
|---|---|---|
| `castable` | a card (usually the commander) can be paid for, colours included | every deck |
| `assembled` | every piece of a package is on the battlefield or in hand, plus N spare mana, castable in one turn | combo, turbo, stax finisher |
| `online` | at least K cards from a section on the battlefield | stax (lock pieces plus commander), control engines |
| `clock` | 120 damage (40 per opponent) from combat, burn triggers or drain | aggro, voltron, slug, Y'shtola's burn |

Report per goal: cumulative % by turn, on the play and on the draw; median turn; top reasons for missing.

## Phases
| # | Phase | Done when | Status |
|---|---|---|---|
| 1 | Engine: zones, turns, coloured mana and payment, cost modifiers, lands and rocks from text plus overrides, London mulligan, `castable` goal | reproduces `mana_sim.py` within ~1 point with `--compat`; then models the rocks it left out | **done** 2026-12-20 (cost modifiers moved to phase 3, where spells are cast) |
| 2 | Card flow: cantrips, tutors (by type), rituals and one-shot mana, simple draw engines, play policy, `--trace` | traced games look like sensible play | **done** 2026-12-20, except rituals (no deck uses them yet) |
| 3 | Goals file, `assembled` and `online`, archetype goal templates, miss reasons, `--compare` with common random numbers | both decks report combo and lock turns | **mostly done**: goals files, `combo`, `online`, `any`, miss reasons. Still to do: `--compare`, archetype goal templates |
| 4 | Clocks: goldfish combat, triggered damage via overrides, infinite combos as immediate kills | Y'shtola's burn kill turn | |
| 5 | Strategy integration: core §5 and build step 9 use it; archetype goal templates; deck-notes goldfish table; retire or wrap `mana_sim.py` | | |
| 6 | Calibrate on both decks; sanity checks against known numbers; record limitations | | |

## Out of scope (for now)
- Opponents and interaction (a "one removal per turn cycle" stress test may come later).
- Optimal play: the policy is greedy and readable, not a search.
- Full rules: odd cards go into `overrides.json` or are reported as not modelled.

## Phase 1 results (2026-12-20)
**Regression:** `--compat` against `mana_sim.py`, 20,000 games, commander castable by turn, on the play:

| Deck | Tool | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|
| Grand Arbiter v1.1 | mana_sim | 8% | 39% | 70% | 79% | 86% |
| | goldfish `--compat` | 9% | 39% | 69% | 78% | 84% |
| Y'shtola v1.3 | mana_sim | 3% | 34% | 69% | 79% | 86% |
| | goldfish `--compat` | 4% | 34% | 69% | 78% | 85% |

Within 1 point to turn 4 and 2 points after. Compat mode copies mana_sim's simplifications: fetchlands as any-colour lands, Chrome Mox without an imprint card, Urza's Saga kept as a land, Mox Amber and Grim Monolith left out, slow and reveal lands always tapped, one free redraw then keep.

**Full model** (40,000 games): adds the London mulligan, real fetches from the library, imprint, Urza's Saga's chapter III, Sol Ring paying for itself the turn it's cast, Mana Vault and Grim Monolith held as stored mana. Mox Amber is modelled but stays dead until phase 3 casts legendary creatures and planeswalkers, so these numbers are still a little pessimistic.

| Commander castable by turn 4 | mana_sim | goldfish | |
|---|---|---|---|
| Grand Arbiter v1.1, play / draw | 70% / 78% | 74% / 83% | v1.1's land cut has about 4 points of headroom |
| Y'shtola v1.3, play / draw | 69% / 78% | 70% / 79% | |

**Bugs found while checking traces:** Treasure reminder text was read as Smothering Tithe's own mana ability (fixed: reminder and quoted text are stripped from nonland cards).

## Phases 2–3 results (2026-12-20)
**Added:** spells other than rocks are cast, by a fixed priority each main phase:
1. land, free mana, Sol Ring-type rocks, The One Ring
2. goal check
3. commander
4. other rocks
5. one tutor for the most wanted missing piece
6. pieces the goals deploy, then draw engines
7. cantrips
8. Mana Vault and Grim Monolith held as stored mana
9. goal check

- **Effects** (`effects.py`): tutors (types, mana value limit, to hand or library top), draw with selection, draw engines (Rhystic Study, Mystic Remora with cumulative upkeep, Esper Sentinel, Smothering Tithe treasures, The One Ring, Necropotence, Sensei's Top), and cost modifiers (Grand Arbiter, Thalia).
- **Opponents:** each casts 1 spell a turn (60% noncreature) and never pays. Change with `--opp-pays`.
- **Goals:** `decks/<deck>.goals.json`. Miss reasons are in the report.

**Checks:**
- 20 or so traced games read as sensible play.
- One counted win was verified by hand (Grand Arbiter T7: rocks make 7, stored mana pays Scepter + activation).
- Combo rates match a hypergeometric estimate: about 21 cards seen by turn 8, about 3 outs per piece, so about 8% for all three pieces, before the rocks condition.

**Results** (4,000 games, on the play):

| Deck | Goal | by T6 | by T8 | by T10 | by T12 | median |
|---|---|---|---|---|---|---|
| Grand Arbiter v1.1 | lock: commander + 2 stax pieces | 37% | 56% | 69% | 79% | T8 |
| | Dramatic Scepter | 1% | 5% | 14% | 26% | — |
| | Power Artifact | 3% | 7% | 14% | 25% | — |
| | **win (either)** | 4% | 11% | 23% | 36% | after T12 |
| Y'shtola v1.3 | engine: commander + a Curiosity piece | 32% | 47% | 62% | 75% | T9 |
| | **Exquisite Blood loop (win)** | 3% | 21% | 44% | 63% | T11 |

**Not modelled yet** (all make the real numbers somewhat better): Teferi and Narset's abilities, instant-speed tutoring at end of turn, more than one tutor a turn, Y'shtola's damage triggers with Curiosity, her end-step draw, and the burn clock (phase 4).
