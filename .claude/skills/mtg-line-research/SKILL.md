---
name: mtg-line-research
description: Research novel ways to play and win with a Commander (EDH) commander or colour identity, separately from deck building. Use when asked to look for new lines, unplayed cards, untried win routes, combos, or "what else could this commander do" in the mtg_construction repo, or to back-test or extend the research knowledge base in research/. Not for building or tuning a decklist, which follows construction-strategy/.
---

# Line research for Commander

This skill finds ways of playing and winning that established decklists don't use, and tests each one honestly
against the line it would replace. It is **research, not deck building**:
- `construction-strategy/` holds the core building principles. This skill does not change them.
- Results go in the knowledge base, `research/`.
- A finding that wins its comparison is *proposed* for promotion to `packages/`. The user decides; builds then use it under the normal strategy.

**Novelty is not the goal.** The goal is a reliable process for spotting new lines, and evidence about whether each one is better.
A finding that loses is still a result: record it in `research/rejected.md` so it isn't tested twice.

## 0. Scope and budget (decide before searching)

### Scope
Each session researches **one question**: an item from `research/backlog.md`, or one the user names.
If the request is open-ended ("research Y'shtola"), narrow it to one of these and say which:

| Scope | Example | Default budget |
|---|---|---|
| Focused | one route, one hook, one candidate or one rules question: "can drain and mill beat the Exquisite Blood finish?" | ~15 web requests · ≤20 candidates · ≤3 full comparisons |
| Full discovery pass | every route and hook for one commander and deck version | ~40 web requests · ≤60 candidates · ≤8 full comparisons |
| Reopen | a saturated commander after a new set, a ban or a bracket change | ~15 web requests, covering only the change |

- The user's own limits override these defaults.
- The defaults are calibrated from the first full pass: the Y'shtola back-test used about 33 requests and generated about 75 candidates, 13 of them compared in 8 comparisons, and found everything worth finding inside that.

### Prioritise before comparing
- **Rank first:** when candidates outnumber the comparison budget, rank them by **impact × plausibility × cheapness to test**.
  - **Impact:** a new win route ranks above a one-card swap.
  - **Plausibility:** "needs a different deck" and "too new" rank above "overlooked".
- **Then compare:** fully compare only from the top of the ranking.

### Stopping rules
Stop at the **first** rule that fires, and report which one it was:
1. **Answered:** the scoped question has a clear answer.
2. **Budget:** a budget limit is reached. Record the untested candidates that are left in the backlog.
3. **Diminishing returns:** 5 candidates in a row fail step 3 or 4, and the best remaining one can't plausibly beat the established line.
4. **Saturation:** two conditions together.
   - Every hook has had its multiplier, payoff and enabler searches, and every edge has had its "triggers on" search.
   - The last 3 search families found only weaker or costlier versions of cards already classified.

   On a full pass, saturation marks the commander **saturated** (see step 6).

## Before starting
1. **Read the knowledge base:** `research/README.md` (conventions, commander status and the index), `research/rejected.md` and `research/backlog.md`.
   - Don't redo a rejected idea unless its "reopen if" condition has happened.
   - If the commander is marked saturated, only do a reopen scope.
   - *Blind back-tests read none of these yet:* see Back-testing.
2. **Read the commander's text** from Scryfall (cached by `scripts/deck_check.py` in `data/.scryfall_deck_cache.json`). Never write a card's text from memory.
3. **Note the constraints:** the bracket, as Wizards defined it on 2026-12-14 (`construction-strategy/core.md` §1), and the user's preferences. The user doesn't play Thassa's Oracle combos; price is ignored.
4. **Write down the deck's own hooks and constraints** before generating anything. Step 3's anti-synergy check needs them. This means:
   - the commander's stats, such as power 2 for Delney
   - what the deck's engines trigger on
   - its outlets
   - which zones it uses: graveyard, library, exile
   - which of its own card types are taxed or restricted
   - how its spells are counted: per turn, total cast

## The process

### 1. Map the win routes and the archetype
- **Win routes:** using `research/win-routes.md`, rate what the commander adds to each route: **+++**, **+**, **0** or **−**.
  - The routes: combat, commander damage, drain or burn, infinite combo, alternative win cards, mill, lock-then-win, decking yourself.
  - Routes where the commander adds something but few decks go are where to look.
- **Archetype check:** name the archetype the deck currently plays: turbo, control, stax, midrange, aggro or group drain. Ask whether the commander's text suits a different one better, or whether the deck is torn between two.
  - Report a mismatch as a **question for the user**. The archetype is their decision. Don't build toward it.

### 2. Generate candidates from rules text, not popularity
Popularity plays no part here.

- **Hooks:** split the commander's text into hooks: what it does, what it rewards, conditions and stats.
  - Check `research/hooks.md` for hooks already catalogued.
  - For each hook, search the whole card pool in the colour identity for multipliers, payoffs and enablers.
  - Use the Scryfall API: `/cards/search`, with queries such as `id<=wub o:"whenever an opponent loses life"`, and `otag:` functional tags.
- **Edges:** for each event the commander or a key card *causes* (gain life, lose life, damage, untap, a creature entering, a spell cast, a blink), search for cards that *trigger on* it.
  - A cycle of cause and trigger is a combo candidate. A chain is an engine candidate.
- **Known combos:**
  - Use Commander Spellbook's **find-my-combos** with the whole decklist and the commander (`backend.commanderspellbook.com/find-my-combos`).
  - Read its "almost included" results (combos missing one card) as candidates.
  - Its plain card search (`q=card:...`) doesn't filter reliably, so don't rely on it.
- **New cards:** search sets from the last 6–12 months (`date>=YYYY-MM-DD`). Popularity data lags behind them.
- **Mana and structure pass** (one pass, flag only):
  - **Mana-positive sources:** compare the deck's against the colours' fast-mana list in `staples/<colours>.md` (the price-insensitive block). Check legend-dependent ones too (Mox Amber).
  - **Simulator:** run `scripts/mana_sim.py`, and note whether the land count or colour sources look off for the archetype.
  - Report any of these as observations. Land counts are decided in deck building, not here.

Use `/usr/bin/python3` for scripts (it has working SSL certificates). Keep to about 10 requests a second, and send a plain User-Agent with no personal details. Keep a running count of requests for the budget.

### 3. Classify each candidate
First run the **anti-synergy check** against the deck's own hooks and constraints (Before starting, step 4).

| Question | Example of a fail |
|---|---|
| Does it change the commander's stats past a threshold? | Helm of the Ghastlord, or Wizard's Staff's prowess, raising Y'shtola above power 2, so Delney stops |
| Does it restrict the deck's own spells? | Rule of Law against a loop of spell casts |
| Does it empty a zone the deck uses? | Rest in Peace with delve |
| Does it tax or switch off the deck's own card types or outlets? | Sphere of Resistance on rocks; Cursed Totem on Walking Ballista |

Then classify the candidate, with a one-line reason:

| Class | Meaning | Action |
|---|---|---|
| anti-synergy | fails the check above | reject, recording the conflict |
| worse | a strictly worse version of a played card or line | reject |
| worse for this deck | fine in general, but redundant here (the deck already has enough of that piece) or crowds out a needed role | reject, recording what it would need |
| too new | too recent for popularity data | test |
| needs a different deck | strong, but needs a shell nobody builds | test; this is where new ways to play come from |
| overlooked | no reason found | test |

### 4. Compare with the line it would replace
For each candidate ranked high enough to test, fill in the comparison table in `research/findings/TEMPLATE.md`. Score it against the established line:

| Measure | How |
|---|---|
| Cards and mana to assemble | count from its pieces |
| Tutor coverage | which tutors at this bracket find each piece |
| Assembly turn | the simulator if available (see Tooling), else reason it out and **say it's reasoned** |
| Resilience | which common answers stop it; do opponents' usual answers already cover it? |
| Speed | the turn it wins, or how many turns once set up |
| Bracket fit | Game Changers (count, and Permanent Fast Mana in brackets 3–4), two-card combos (brackets 4–5 only), mass land denial (bracket 5 only), expected turns of setup |
| Cost in slots | what it displaces |

**Verdict:**
- **adopt:** better on the measures that matter for the archetype.
- **second angle:** roughly equal, but attacks on an axis the table's usual answers miss.
- **reject:** with the reason.

Give a reason either way. Don't adopt anything for being different. Any rules interaction a verdict depends on (loops, replacement effects, mandatory triggers) must be quoted from the cards' text in the finding.

### 5. Record
Merge into what's there; never overwrite.
- **Every candidate** that reached step 4 gets a finding: `research/findings/<date>-<slug>.md` from the template. Add a row to the index in `research/README.md`.
- **Rejected ideas:** one line each in `research/rejected.md`, with the date, the reason and what would reopen them. Group close variants into one row. Don't duplicate rows.
- **New hooks and rules notes** go in `research/hooks.md`.
- **Route ratings** go in `research/win-routes.md`.
- **Leftovers:** untested candidates, new questions and archetype or mana observations go in `research/backlog.md`.
- **Promotions:** list proposed ones in the report. Don't write to `packages/`, decklists or the strategy. The user decides promotions, and deck changes go through the normal build and review process.

### 6. Commander status
`research/README.md` has a **commander status** table. Update it:

| Status | Meaning |
|---|---|
| **open** | still being researched |
| **saturated (date, card pool up to set X)** | a full pass ended on the saturation rule |
| **reopened (date, reason)** | a new set, a ban, a bracket change, or a hook found elsewhere that applies |

A reopen covers only what changed.

### 7. Report to the user
Keep it short. Lead with anything that should change a deck, and with any archetype question. Then cover:
- the routes found
- the candidates, each with its class
- the verdicts with their evidence
- proposed promotions
- what was recorded where
- the **stopping rule that fired**, with the budget used: requests, candidates, comparisons

Say plainly when the research found nothing better than the established line.

## Back-testing
Re-run the process on a solved case without seeing the answer, to check the process itself before trusting it on new ground.

1. **Choose the case:** a deck version from before some known improvements, such as a reviewer's feedback.
2. **Run blind** until step 4 is done. Read nothing that records the answer:
   - `research/`, except `findings/TEMPLATE.md`
   - `packages/`
   - strategy versions written after the case
   - later deck versions and their notes, and `data/deck-*.html`
3. **Snapshot:** save a short note of your results to the scratchpad before unblinding.
4. **Unblind and score:** score hit, partial or miss for each known improvement. Say at which step and through which search each was found.
5. **Record:** write the result as a finding about the process. Add any gaps in this skill to `research/backlog.md`, under "Skill improvements".

## Tooling
- **Built:**
  - `scripts/deck_check.py`: card data (`D.fetch`), legality, Game Changers
  - `scripts/mana_sim.py`: coloured sources and commander castability
  - `scripts/build_deck_html.py`: card pages
- **Planned:** see `research/backlog.md`.
  - `scripts/hook_search.py`: Scryfall search for each hook
  - `scripts/combo_graph.py`: the cause-and-trigger graph with loop finding, plus Commander Spellbook
  - package assembly by turn in the simulator

  Until they exist, do the same work by hand with the Scryfall API, and say so in the finding.
