# Construction strategy

How a Commander deck gets built in this repo, from choosing a commander to a reviewed list. Start here.

The short version: **pick one plan, build it from reusable packages, check it with the scripts, then try to break it with reviewers before calling it done.** Every lesson from a review is written back into the strategy so the next deck starts smarter.

## Ground rules
- **Price doesn't matter.** This is theoretical deckbuilding: Reserved List cards and the most expensive fast mana are fair game. Banned cards are not.
- **The bracket is a hard rule.** Wizards' brackets (updated 2026-12-14) decide Game Changers, two-card combos, extra turns and mass land denial. See [core §1](core.md#1-bracket-rules-come-first). `scripts/deck_check.py` reports the lowest bracket a list allows.
- **One plan, every card serves it.** A deck that tries to do two things does neither. If a card can't be given a job in the plan, it's a cut.

## How the strategy is organised
The strategy is in layers. Each layer applies to fewer decks and is more specific than the one above it.

| Layer | Where | Applies to | Holds |
|---|---|---|---|
| 1. Core | [core.md](core.md) | every deck | Bracket rules, choosing an archetype, packages, the commander audit, mana method, role skeleton, build order, review loop |
| 2. Archetype | [archetypes/](archetypes/README.md) | decks of one archetype | Working numbers (lands, fast mana, castability target, role counts), how the deck wins and interacts, which packages fit, anti-patterns |
| 3. Packages | [packages/](../packages/README.md) | any deck that can play the cards | Reusable win, engine and mana packages, each tagged with the archetypes it fits |
| 4. Colour | `staples/*.md` and [core § mana by colour](core.md#mana-positive-sources-by-colour) | one colour combination | Staples, Game Changers, lands, what fast mana the colours can play |
| 5. Deck | `decks/*.md` | one deck | The list, its package map, the commander audit, reviewer questions, version history |

### Precedence
**The more specific layer wins.** A deck's own decision beats its archetype file, and the archetype file beats core: its numbers, its role counts and its rules. Core gives the defaults and the method; an archetype file says where its archetype departs from them. Repeating a key point in more than one layer is fine, as long as the more specific version is the one followed.

Alongside, not part of the strategy: [research/](../research/README.md) looks for novel lines. A research finding only reaches a deck after it's promoted to a package and built under the normal strategy.

## The process, end to end

### 1. Set the frame
1. **Bracket:** read its rules in [core §1](core.md#1-bracket-rules-come-first) as hard limits.
2. **Colours:** read the colour identity's `staples/*.md` file: staples, the price-insensitive manabase, the cEDH staples.
3. **Commander:** read its EDHREC page sorted by lift, and its rules text.

### 2. Choose one archetype
- Control, stax, turbo, midrange, aggro or group drain. The archetype sets the land count, how much fast mana, the target win turn, the role counts and which packages fit ([profile table](archetypes/README.md)).
- **Run the commander-fit test** ([core §2](core.md#2-choose-the-archetype)): does the commander's text reward this archetype's cards, or is it incidental?
- **Check the archetype against the bracket's speed.** In bracket 5, tuned decks win on turns 2–5, so a plan that needs eight turns to set up has to stop them first.
- When the commander could support more than one archetype, **the user chooses.** Write the choice and the reason into the deck notes.
- Open the archetype's file. If it has none yet, use its row in the profile table and say the numbers are untested.

### 3. Write the plan in one line
Before choosing cards, write how the deck wins and what it does until then, in one sentence. Every package must serve a step of it. For example: *"Win on turns 3–5 with a two-card rock combo; until then, cheap pieces stop the table winning first, and on the combo turn they can't respond."*

### 4. Build from packages
- **One main win package and at most one backup,** ideally sharing pieces or an outlet ([core §3](core.md#3-build-from-packages)). Take them from the [package library](../packages/README.md), or write new ones from Commander Spellbook.
- **Count every combo as all its parts:** the pieces, the mana it needs, and the outlet that ends the game.
- **Tutor coverage:** every win piece findable by at least 2 of the deck's tutors, and the hardest-to-find piece by 3–4.

### 5. Audit the commander
Split its text into hooks, then search for multipliers, payoffs and enablers for each ([core §4](core.md#4-audit-the-commanders-text)). Check every card for anti-synergy with the deck's own hooks: a card that taxes your own spells, empties a zone you use, or stops your own combo goes.

### 6. Mana
Start from the archetype's land range, trade lands for mana-positive rocks, then use `scripts/mana_sim.py` to find the fewest lands that still cast the commander on time and give enough coloured sources ([core §5](core.md#5-plan-lands-and-rocks-together)). Test one change at a time.

### 7. Fill the roles, cut to 99
Use the archetype's role counts (removal, counters, draw, protection), preferring cards that fill two roles ([core §6](core.md#6-fill-the-roles)). Then cut to 99 by the one-line plan: whatever serves it least goes.

### 8. Check
| Tool | What it checks |
|---|---|
| `scripts/deck_check.py decks/<deck>.txt` | 100 cards, singleton, legality, colour identity, Game Changers by category, the lowest bracket allowed, curve, price |
| `scripts/mana_sim.py decks/<deck>.txt` | Coloured sources against Karsten's table, the land formulas, how often the commander is castable by each turn |
| Commander Spellbook's find-my-combos, with the whole list | Every combo the list contains, including ones nobody intended |

Run them with `/usr/bin/python3`.

### 9. Write it down
- **The list** (`decks/<commander>-b<bracket>-v<version>.txt`): its `#` sections are the packages, and they become Archidekt categories.
- **The notes** (`.md`): the plan, the packages and tutor coverage, the commander audit, the anti-synergies checked, the simulator numbers, what was tested and rejected, questions for the reviewer.
- **A piloting guide:** how to mulligan, what to do each turn, the combo turn, and **every card's job**. Writing the guide is itself a test: a card you can't give a job is a cut.
- **Exports:** `scripts/to_archidekt.py` for Archidekt, `scripts/build_deck_html.py` for a card-image page in `data/`.

### 10. Try to break it
A list isn't done when it passes the scripts. Three kinds of review, in this order:
1. **Critique:** independent reviewers, each with one angle and no basic advice. Is it one plan? How does each opposing archetype beat it? Which card choices are worse than an available alternative?
2. **Blind test:** a reviewer who sees only the list and the piloting guide audits every card's purpose and the guide's rules, then plays 3–4 random opening hands by the guide alone and scores cohesion out of 10. Re-run on the next version with fresh hands.
3. **Human review:** the reviewer's notes are the strongest input. Each version's notes record what they said and what changed.

**Check every reviewer claim against the card text before acting on it.** Reviewers, human or not, get card costs and rules wrong; the deck notes list the claims that were corrected.

### 11. Revise and generalise
- **Version every list.** Keep old lists so they can be compared and re-simulated; keep only the current version's notes, guide and export.
- **Each version's notes** record the feedback and the change it led to, the simulator before and after, each cut and add with a reason, and what was tested and rejected.
- **File each lesson at the narrowest layer it holds for** (table below), then check the other decks it applies to.

## Where a lesson goes
After each review or build, file every lesson at the narrowest layer it's true for:

| The lesson holds for | Write it in |
|---|---|
| every deck | `core.md` |
| one archetype | that `archetypes/*.md` file, with the deck it came from as evidence |
| a group of cards that works together | `packages/` |
| one colour combination | its `staples/*.md` file |
| one deck only | that deck's notes |

A lesson moves up a layer only when a second deck shows it holds more widely.

## An example: Grand Arbiter
Grand Arbiter Augustin IV, Azorius, is the deck that shaped most of this process.
- **v1:** built as stax from strategy v3.
- **v1.1–v1.3:** human reviews.
  - "More ways to break parity" gave the stax rule that every symmetric lock needs a breaker in the list.
  - "The stax plan isn't helping you win" gave the rule that the lock must feed the win, and "one plan, every card serves it".
- **Critique against the new bracket 5:** the mana lock took three turns while tables win in four, so the deck was rebuilt as turbo with cheap one-sided locks.
- **Blind test:** a reviewer with only the list and the piloting guide scored that version 5/10. The leftover symmetric stax and a weak third combo pulled against the plan, and the guide had rules errors.
- **v1.5:** cut both and fixed the guide; a second blind test scored it 6/10. Its [notes](../decks/grand-arbiter-b5-v1.5.md) and [piloting guide](../decks/grand-arbiter-b5-v1.5-pilot.md) are the current state, and [turbo.md](archetypes/turbo.md) holds the lessons.

## Versions of the strategy
- **Core v4** (2026-12-20): v3 split into a general core and archetype files. Nothing was dropped; archetype-specific rules moved to their archetype.
- **Bracket rules** updated 2026-12-24 to Wizards' 2026-12-14 update.
- Older versions are kept in [history/](history/): [v1](history/v1.md), [v2](history/v2.md) (sourced research), [v3](history/v3.md) (the first reviewer round generalised). Deck notes built from v3 cite its section numbers.
