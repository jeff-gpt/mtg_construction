# Construction strategy

How to build a Commander deck in this repo. Start here.

## How it's organised
The strategy is in layers. Each layer applies to fewer decks and is more specific than the one above it.

| Layer | Where | Applies to | Holds |
|---|---|---|---|
| 1. Core | [core.md](core.md) | every deck | Bracket rules, choosing an archetype, packages, the commander audit, mana method, role skeleton, build order, review loop |
| 2. Archetype | [archetypes/](archetypes/README.md) | decks of one archetype | Working numbers (lands, fast mana, castability target, role counts), how the deck wins and interacts, which packages fit, anti-patterns |
| 3. Packages | [packages/](../packages/README.md) | any deck that can play the cards | Reusable win, engine and mana packages, each tagged with the archetypes it fits |
| 4. Colour | `staples/*.md` and [core.md § mana by colour](core.md#mana-positive-sources-by-colour) | one colour combination | Staples, Game Changers, lands, what fast mana the colours can play |
| 5. Deck | `decks/*.md` | one deck | The list, its package map, the commander audit, reviewer questions, version history |

### Precedence
**The more specific layer wins.** Where two layers disagree, a deck's own decision beats its archetype file, and the archetype file beats core: its numbers, its role counts and its rules. Core gives the defaults and the method; an archetype file says where its archetype departs from them.

Overlap between layers is fine. A key point can be repeated where it matters, as long as the more specific version is the one followed. A package's notes are advice about those cards, not rules about the deck.

Alongside, not part of the strategy: [research/](../research/README.md) looks for novel lines. A research finding only reaches a deck after it's promoted to a package and built under the normal strategy.

## Using it
1. Read [core.md](core.md) and follow its build order.
2. At core step 2, choose the archetype, then open that archetype's file.
3. If the archetype has no file yet, use its row in the [profile table](archetypes/README.md) and say in the deck notes that the numbers are untested.

## Where a lesson goes
After each review or build, file every lesson at the narrowest layer it's true for:

| The lesson holds for | Write it in |
|---|---|
| every deck | `core.md` |
| one archetype | that `archetypes/*.md` file, with the deck it came from as evidence |
| a group of cards that works together | `packages/` |
| one colour combination | its `staples/*.md` file |
| one deck only | that deck's notes |

A lesson moves up a layer only when a second deck shows it holds more widely. Repeating a key point in more than one layer is fine; precedence decides which wins.

## Versions
- **Core v4** (2026-12-20): v3 split into a general core and archetype files. Nothing was dropped; archetype-specific rules moved to their archetype.
- Older versions are kept in [history/](history/): [v1](history/v1.md), [v2](history/v2.md) (sourced research), [v3](history/v3.md) (the first reviewer round generalised). Deck notes built from v3 cite its section numbers.
