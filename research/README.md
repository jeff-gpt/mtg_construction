# Research: new ways to play and win

This is the knowledge base for **line research**: finding ways of playing and winning that established decklists don't use, and testing each one against the line it would replace.

It's a separate branch from deck building:

| Folder | Holds | Changes when |
|---|---|---|
| [construction-strategy/](../construction-strategy/) | Core building principles: core, archetypes, history | The principles themselves change |
| **research/** (here) | Hypotheses, evidence, verdicts, rejected ideas | Any research session |
| [packages/](../packages/README.md) | Proven, reusable card packages | A finding here is adopted |
| [decks/](../decks/) | Decklists built from the strategy with packages | A deck goes through build and review |

The only way from research into a deck: **a finding is adopted, then promoted to a package, then a deck picks it up through its normal build and review.**
Research never edits a decklist or the strategy directly.

**Novelty is not the goal.** A finding is adopted only when it beats, or usefully complements, the line it would replace.
A losing idea is still a result; it goes in [rejected.md](rejected.md).

## How to run research
Use the project skill **`mtg-line-research`** (`.claude/skills/mtg-line-research/SKILL.md`). Each session:
0. **Scope and budget:** one question per session (focused, full pass or reopen), with default limits. It stops on the first rule to fire: answered, budget reached, diminishing returns, or saturation.
1. Map the win routes, and check the archetype (a mismatch becomes a question for the user).
2. Generate candidates from rules text: hooks, edges, Commander Spellbook's find-my-combos, new sets, plus one mana pass.
3. Run an anti-synergy check against the deck's own hooks, then classify why each candidate is unplayed.
4. Compare the top-ranked candidates with the established line.
5. Record the results here. Promotions to `packages/` are proposed to the user, not made.
6. Update the commander status.
7. Report, including which stopping rule fired.

## Files
| File | Contents |
|---|---|
| [win-routes.md](win-routes.md) | Every way to win, and what each studied commander adds to it |
| [hooks.md](hooks.md) | Catalogue of commander hooks, with multipliers, payoffs, enablers and rules notes |
| [findings/](findings/) | One file per tested idea ([template](findings/TEMPLATE.md)) |
| [rejected.md](rejected.md) | Ideas rejected, with reasons and what would reopen them |
| [backlog.md](backlog.md) | Open questions, planned tooling, back-tests |

## Commander status
Updated by the skill's step 6. A saturated commander is only reopened for a change: a new set, a ban, a bracket change, or a hook found elsewhere. A reopen covers just that change.

| Commander | Deck version researched | Status | Notes |
|---|---|---|---|
| Y'shtola, Night's Blessed | v1.2 | saturated (2026-12-11, card pool to December 2026) | Full pass via the blind back-test; it stopped on saturation. Untested leftovers are in the backlog |
| Grand Arbiter Augustin IV | v1.5 | open | Not yet researched. v1.4 and v1.5 came from a critique and a blind test, recorded in the deck notes, not research passes |

## Finding statuses
- **candidate:** generated, not yet compared
- **testing:** being compared
- **adopted:** better than the established line; promoted to a package
- **second angle:** about equal, but attacks on an axis the usual answers miss; promoted
- **rejected:** worse, or anti-synergy; also listed in rejected.md

## Findings index
| Date | Finding | Commander / scope | Status | Package |
|---|---|---|---|---|
| 2026-12-11 | [Curiosity package on a damage-each-opponent commander](findings/2026-12-11-curiosity-on-yshtola.md) | Y'shtola | adopted (reviewer-sourced) | [curiosity](../packages/curiosity.md) |
| 2026-12-11 | [Doubling Y'shtola's burn: Delney and Bloodletter](findings/2026-12-11-yshtola-burn-amplifiers.md) | Y'shtola | adopted, not yet measured | — (in deck notes) |
| 2026-12-11 | [Back-test: the skill run blind on Y'shtola v1.2](findings/2026-12-11-yshtola-backtest.md) | process | adopted (4 gaps found) | — |
| 2026-12-11 | [Displacer Kitten and Teferi: one-card second combo](findings/2026-12-11-yshtola-kitten-teferi-loop.md) | Y'shtola | second angle | — (not yet promoted) |
| 2026-12-11 | [Trigger density at no net mana](findings/2026-12-11-yshtola-trigger-density.md) | Y'shtola | second angle | — (not yet promoted) |
| 2026-12-11 | [Bloodthirsty Conqueror: a second Exquisite Blood half](findings/2026-12-11-yshtola-conqueror-balance.md) | Y'shtola | second angle | [exquisite-blood](../packages/exquisite-blood.md) (already a backup) |
| 2026-12-11 | [Roaming Throne and Wizard's Staff](findings/2026-12-11-yshtola-extra-doublers.md) | Y'shtola | rejected | — |
| 2026-12-11 | [Sensei's Top with Citadel and Sheoldred](findings/2026-12-11-yshtola-top-citadel-sheoldred.md) | Y'shtola | rejected | — |
| 2026-12-11 | [Dramatic Scepter under symmetric taxes](findings/2026-12-11-scepter-under-tax.md) | Grand Arbiter | adopted (rules finding) | [dramatic-scepter](../packages/dramatic-scepter.md) |
