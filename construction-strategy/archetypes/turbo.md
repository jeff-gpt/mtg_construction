# Archetype: turbo

> Applies on top of [core.md](../core.md) and takes priority over it wherever they differ. Evidence: one deck, [Grand Arbiter v1.5](../../decks/grand-arbiter-b5-v1.5.md) (Azorius, bracket 5). It was rebuilt from stax in v1.4 after a three-reviewer critique, then tightened in v1.5 after a blind test: a reviewer given only the list and the [piloting guide](../../decks/grand-arbiter-b5-v1.5-pilot.md) scored v1.4 at 5/10 for cohesion. **No human review and no game data yet.** Every number here is ⚙️.

## In one line
Win on turns 3–5 with compact combos made of the deck's mana. Until then, spend spare mana on cheap pieces that stop the table winning first, and on the combo turn shut off their responses.

## Numbers (bracket 5) ⚙️
| | Range | Evidence |
|---|---|---|
| Lands | 28–31 | Grand Arbiter v1.5: 31, with the commander castable on turn 4 in 72% of games. 30 is untested |
| Ramp (of which mana-positive) | 12–15 (8 or more) | Grand Arbiter v1.5: 14 rocks plus Smothering Tithe. Sol Ring, Mana Vault, the moxen, Lotus Petal, the monoliths and Thran Dynamo are mana-positive |
| Castability target | the turn the combo needs the commander, not his mana value | Grand Arbiter's combos don't need him; he's protection (his tax makes free counters cost {1}) |
| Target win turn | 3–5 | each combo is two pieces, mana and an outlet |
| Average mana value | about 2.0 | Grand Arbiter v1.5: 2.01 |

## Role counts (bracket 5) ⚙️
As built in Grand Arbiter v1.5.

| Role | Count | Note |
|---|---|---|
| Win | 8 | two combos sharing an outlet (Walking Ballista); the monoliths and Thran Dynamo double as the main combo's mana |
| Early lock | 6 | cheap and one-sided; each stops one class of fast deck |
| Tutors | 9 | every combo part 2 or more; the bottleneck pieces 3–4 |
| Card advantage | 9 | |
| Ramp | 12 | plus the 3 rocks in the win packages |
| Counterspells | 11 | 7 free or 1 mana |
| Removal | 7 | aimed at hate pieces; one one-sided wipe |
| Protection and hate | 6 | the combo turn: Silence effects, Grand Abolisher; graveyard hate |
| Lands | 31 | |

## How it wins
- **Two compact combos that share an outlet.** Grand Arbiter v1.5: Isochron Scepter with Dramatic Reversal; Power Artifact on a monolith. Both feed Walking Ballista.
- **Count every combo as four parts:** two pieces, the mana, and an outlet. The v1.4 guide said "2 cards plus rocks", and the blind test kept hands that couldn't win.
- **One line made of activated abilities** (Power Artifact), so Silence effects and Rule of Law don't stop both lines. That only works if the outlet is already on the battlefield: casting Ballista is a spell.
- **Go off when opponents can't answer:** behind a "can't respond" piece (Teferi, Time Raveler; Grand Abolisher; Silence), or when they're tapped out.

## The lock's job in turbo
- **The lock must arrive before the table's kill turn, or it doesn't matter.** From Grand Arbiter v1.3 → v1.4: the mana-denial lock took about 10 mana and 3 turns, while the combo needed 4 mana.
- **No symmetric stax.** v1.4 kept Winter Orb and one Armageddon. The blind test showed both slowing the deck's own lands, counters and commander, and the Armageddon stall was a long-game plan. v1.5 cut both. **Every lock in a turbo deck should hit only opponents.**
- **Pick locks for the field's fastest kills,** one class each: casting from the command zone and graveyard (Drannith Magistrate, Grafdigger's Cage); opposing rocks, dorks and haste (Blind Obedience, Thalia); artifact combos (Karn, the Great Creator); big spells off few lands (Lavinia).
- **Locks don't stop Thassa's Oracle lines;** counters do: Tishana's Tidebinder on the trigger, 1-mana counters on Consultation or Tainted Pact.
- **No pillow fort, no land denial.** Combat isn't how bracket 5 kills, and tuned opponents run as many rocks as you.

## Commander fit
- **Good signs:** the commander makes the combo cheaper or safer without being part of it. Grand Arbiter discounts the tutors and cheap locks, makes opponents' free counters cost {1}, and turns on Fierce Guardianship.
- **Incidental is fine in bracket 5,** but say so (core §2).
- **Tension:** a commander that rewards expensive or slow cards (Y'shtola) is wrong for turbo. See [the Y'shtola package map](../../decks/yshtola-packages.md).

## Packages that fit
- [Dramatic Scepter](../../packages/dramatic-scepter.md): the main combo
- [Power Artifact monoliths](../../packages/power-artifact.md): the backup; the monoliths are ramp until then

## Rules and anti-patterns
- **Don't hand opponents mana.** Path to Exile and An Offer You Can't Refuse were cut in v1.4.
- **Cut a third combo line that costs more than the second.** Rings of Brighthearth with Basalt Monolith needed two 3-drops and 2 mana to start; Power Artifact does the job for {U}{U}. Cut in v1.5, and Trophy Mage with it.
- **Give the bottleneck piece 3–4 tutors.** Dramatic Reversal had 2 in v1.3; 4 in v1.4. Power Artifact went from 2 to 3 in v1.5.
- **Protection spells aren't combo pieces.** Silence fits Isochron Scepter, but there's only one Scepter: never imprint it while Reversal is in reach.
- **No wipes that hit your own creatures** when your locks are creatures (Supreme Verdict, cut in v1.4).

## Testing a deck's cohesion: the blind test
From Grand Arbiter v1.4 → v1.5.
1. **Write a piloting guide** that ends with every card's job. Writing it is a test in itself: a card you can't give a job is a cut.
2. **Give only the list and the guide** to a reviewer who hasn't seen the design notes. Ask for a card-purpose audit, a guide audit, and play by the guide's rules through 3–4 random opening hands.
3. **Check every claim** against the card text before acting on it.
4. Re-run after the changes, with fresh hands.

## Open questions
- Is 31 lands right, or does 30 keep the target? Test with `scripts/mana_sim.py`.
- Six locks: enough against cEDH, or should one become a counter?
- A second turbo deck in other colours, to check the numbers.
