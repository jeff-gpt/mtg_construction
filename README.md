# mtg_construction

Notes and data for building Magic: The Gathering Commander decks.

## Staples by colour identity
Each file lists the manabase first (lands, then mana rocks) and then general staples, using EDHREC data from its Upgraded and Optimized filters (the old brackets 3 and 4; see METHOD.md for how they map to Wizards' current brackets). Each file also has a price-insensitive manabase and the cEDH staples (the top of bracket 5), because this project ignores card price. [METHOD.md](METHOD.md) explains how a staple is defined and where the data comes from.

| Colours | Identity |
|---|---|
| — | [Colorless](staples/colorless.md) |
| W · U · B · R · G | [Mono-White](staples/mono-white.md) · [Mono-Blue](staples/mono-blue.md) · [Mono-Black](staples/mono-black.md) · [Mono-Red](staples/mono-red.md) · [Mono-Green](staples/mono-green.md) |
| Allied pairs | [Azorius WU](staples/azorius.md) · [Dimir UB](staples/dimir.md) · [Rakdos BR](staples/rakdos.md) · [Gruul RG](staples/gruul.md) · [Selesnya GW](staples/selesnya.md) |
| Enemy pairs | [Orzhov WB](staples/orzhov.md) · [Izzet UR](staples/izzet.md) · [Golgari BG](staples/golgari.md) · [Boros RW](staples/boros.md) · [Simic GU](staples/simic.md) |
| Shards | [Bant GWU](staples/bant.md) · [Esper WUB](staples/esper.md) · [Grixis UBR](staples/grixis.md) · [Jund BRG](staples/jund.md) · [Naya RGW](staples/naya.md) |
| Wedges | [Abzan WBG](staples/abzan.md) · [Jeskai URW](staples/jeskai.md) · [Sultai BGU](staples/sultai.md) · [Mardu RWB](staples/mardu.md) · [Temur GUR](staples/temur.md) |
| Four-colour | [Yore-Tiller (no G)](staples/yore-tiller.md) · [Glint-Eye (no W)](staples/glint-eye.md) · [Dune-Brood (no U)](staples/dune-brood.md) · [Ink-Treader (no B)](staples/ink-treader.md) · [Witch-Maw (no R)](staples/witch-maw.md) |
| Five-colour | [WUBRG](staples/five-color.md) |

## Construction strategy
How to build a deck: start at [construction-strategy/](construction-strategy/README.md). It's in layers:
- [core.md](construction-strategy/core.md): the general method for every deck (bracket rules, archetype choice, packages, commander audit, mana, roles, build order, review loop)
- [archetypes/](construction-strategy/archetypes/README.md): what changes per archetype. Written so far: [control](construction-strategy/archetypes/control.md) and [stax](construction-strategy/archetypes/stax.md)
- older versions in [history/](construction-strategy/history/)

Reusable card packages: [packages/](packages/README.md).

Research into new ways to play and win, kept separate from the strategy: [research/](research/README.md) (knowledge base: findings, hooks, win routes, rejected ideas, backlog). Run it with the project skill `mtg-line-research` (`.claude/skills/mtg-line-research/`). Adopted findings become packages; decks pick them up through normal builds.

## Decks
- [Y'shtola, Night's Blessed — Bracket 5 control, v1.3](decks/yshtola-b5-v1.3.md) ([list](decks/yshtola-b5-v1.3.txt); [packages](decks/yshtola-packages.md); earlier lists kept for comparison)
- [Grand Arbiter Augustin IV — Bracket 5 turbo Scepter, v1.5](decks/grand-arbiter-b5-v1.5.md) ([list](decks/grand-arbiter-b5-v1.5.txt); [piloting guide](decks/grand-arbiter-b5-v1.5-pilot.md); stax until v1.3)

Check a list with `/usr/bin/python3 scripts/deck_check.py decks/<deck>.txt` (legality, Game Changers, curve, price) and `/usr/bin/python3 scripts/mana_sim.py decks/<deck>.txt` (coloured sources, land-count formulas, casting simulation). Build a card page with an Archidekt export button: `/usr/bin/python3 scripts/build_deck_html.py decks/<deck>.txt` (writes `data/deck-<deck>.html`); plain Archidekt text: `scripts/to_archidekt.py`.
