# How the staple lists were built

## What a "staple" means here
A **staple** is a card that a large share of decks with a given colour identity play, across many different commanders. It is not tied to one commander or theme.

That idea is measured with EDHREC's **inclusion rate**: the number of decks that run the card, divided by the number of decks with *exactly* that colour identity. For example, Azorius staples are counted only in WU decks, so Esper or five-colour decks don't dilute the numbers. Inclusion measures popularity, not synergy. EDHREC's newer **lift** metric (which replaced "synergy" in 2025–26) does the opposite and highlights commander-specific cards, so it was not used.

Sources checked for this definition:
- EDHREC FAQ: inclusion and "potential decks" are filtered by colour identity and by card release date.
- "From Synergy to Lift: The Math Behind EDHREC's New Era" (Dec 2025): the old synergy score was inflated by ubiquitous staples, so it was replaced by lift.
- The header counts on EDHREC pages confirm the denominator. For example, Swords to Plowshares appears in 235K of 342,764 Azorius decks, which is 69%.

## Data pulled (EDHREC, 2026-12-10, default 2-year window)
For each of the 32 colour identities:

| Section | EDHREC page | Brackets |
|---|---|---|
| Lands | `/lands/{id}/popularity` | all |
| Mana rocks | `/mana-rocks/{id}` | all |
| Staples | `/staples/{id}/optimized` + `/staples/{id}/upgraded` | 4 + 3 |

The staples pages do not include mana rocks (Sol Ring and others are on the rocks page). They do include utility lands, which are marked "(land)".

## How the staples lists are grouped
The top 40 of the Optimized (bracket 4) list and the top 40 of the Upgraded (bracket 3) list were merged:
- **Core**: in both top-40s, sorted by average rank. These are the most reliable staples for the colour identity.
- **Optimized-leaning**: only in bracket 4. These are mostly tutors, free counterspells, fast mana, Ancient Tomb and The One Ring. Many of them are on Wizards' Game Changers list, which limits how many a deck can run in brackets 1–3.
- **Upgraded-leaning**: only in bracket 3. These are more often ramp spells, value cards and commander-themed cards.

## Patterns across the 32 lists
- **Universal**: Sol Ring (71–94%) and Arcane Signet in every identity. Command Tower (83–94%) in every multicolour identity, plus Exotic Orchard and Path of Ancestry in three or more colours. Lightning Greaves, Swiftfoot Boots, Reliquary Tower and Rogue's Passage show up almost everywhere.
- **What each colour contributes**:
  - White: Swords to Plowshares, Path to Exile, Smothering Tithe, Esper Sentinel, Teferi's Protection, Enlightened Tutor.
  - Blue: Counterspell, Cyclonic Rift, Rhystic Study, An Offer You Can't Refuse, Swan Song, Mystic Remora.
  - Black: Dark Ritual, Demonic and Vampiric Tutor, Toxic Deluge, Reanimate, Bojuka Bog, Urborg.
  - Red: Chaos Warp, Blasphemous Act, Jeska's Will, Deflecting Swat.
  - Green: Beast Within, Heroic Intervention, Birds of Paradise, Nature's Lore, Farseek, Three Visits, Cultivate, plus Boseiju and Yavimaya as lands.
- **Mono-colour**: each colour's Medallion is a top-3 staple. Nykthos, War Room and colour-specific utility lands replace dual lands. Mono-green plays almost no mana rocks besides Sol Ring.
- **Two-colour manabase**: Command Tower, then the check land, slow or battle land, shock land, pain land, snarl or reveal land, and the pair's Signet and Talisman.
- **Three-colour and up**: the tri-land or Triome, Exotic Orchard, shock lands and fetch lands. In green identities, the land ramp spells (Farseek, Nature's Lore, Three Visits) replace Signets.

## Limitations
- EDHREC only shows a % for about the top 10 of each list. Lower entries are ranked but have no %.
- Lands and rocks cover all brackets, because those pages have no bracket filter in use. Staples are bracket-filtered.
- Four-colour identities have small samples: Dune-Brood has 584 Optimized decks and Glint-Eye has 914. One or two popular commanders can skew their lists, as noted in those files.
- This is a snapshot from 2026-12-10. Rerun the same URLs to refresh it.
- The data shows what people play, not what is optimal. Use it as a baseline before tuning for a specific commander.
