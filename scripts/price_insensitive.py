#!/usr/bin/env python3
"""Add a price-insensitive manabase and the cEDH staples to every staples/*.md file.

The manabase is built from rules (which cycles fit the colour identity), not from EDHREC data.
The cEDH list comes from scripts/cedh_2026-12-10.txt (EDHREC's cEDH filter, the top of bracket 5).
Safe to re-run: it replaces the blocks between its markers.

usage: python3 scripts/price_insensitive.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CEDH = ROOT / "scripts" / "cedh_2026-12-10.txt"

IDENTITY = {
    "mono-white": "W", "mono-blue": "U", "mono-black": "B", "mono-red": "R", "mono-green": "G",
    "colorless": "", "azorius": "WU", "dimir": "UB", "rakdos": "BR", "gruul": "RG", "selesnya": "GW",
    "orzhov": "WB", "izzet": "UR", "golgari": "BG", "boros": "RW", "simic": "GU", "esper": "WUB",
    "grixis": "UBR", "jund": "BRG", "naya": "RGW", "bant": "GWU", "abzan": "WBG", "jeskai": "URW",
    "sultai": "BGU", "mardu": "RWB", "temur": "GUR", "yore-tiller": "WUBR", "glint-eye": "UBRG",
    "dune-brood": "BRGW", "ink-treader": "RGWU", "witch-maw": "GWUB", "five-color": "WUBRG",
}
ORDER = "WUBRG"

# Two-colour cycles, keyed by colour pair.
DUALS = {"WU": "Tundra", "UB": "Underground Sea", "BR": "Badlands", "RG": "Taiga", "GW": "Savannah",
         "WB": "Scrubland", "UR": "Volcanic Island", "BG": "Bayou", "RW": "Plateau", "GU": "Tropical Island"}
SHOCKS = {"WU": "Hallowed Fountain", "UB": "Watery Grave", "BR": "Blood Crypt", "RG": "Stomping Ground",
          "GW": "Temple Garden", "WB": "Godless Shrine", "UR": "Steam Vents", "BG": "Overgrown Tomb",
          "RW": "Sacred Foundry", "GU": "Breeding Pool"}
FETCHES = {"WU": "Flooded Strand", "UB": "Polluted Delta", "BR": "Bloodstained Mire", "RG": "Wooded Foothills",
           "GW": "Windswept Heath", "WB": "Marsh Flats", "UR": "Scalding Tarn", "BG": "Verdant Catacombs",
           "RW": "Arid Mesa", "GU": "Misty Rainforest"}
PAINS = {"WU": "Adarkar Wastes", "UB": "Underground River", "BR": "Sulfurous Springs", "RG": "Karplusan Forest",
         "GW": "Brushland", "WB": "Caves of Koilos", "UR": "Shivan Reef", "BG": "Llanowar Wastes",
         "RW": "Battlefield Forge", "GU": "Yavimaya Coast"}
CHECKS = {"WU": "Glacial Fortress", "UB": "Drowned Catacomb", "BR": "Dragonskull Summit", "RG": "Rootbound Crag",
          "GW": "Sunpetal Grove", "WB": "Isolated Chapel", "UR": "Sulfur Falls", "BG": "Woodland Cemetery",
          "RW": "Clifftop Retreat", "GU": "Hinterland Harbor"}
BATTLEBOND = {"WU": "Sea of Clouds", "UB": "Morphic Pool", "BR": "Luxury Suite", "RG": "Spire Garden",
              "GW": "Bountiful Promenade", "WB": "Vault of Champions", "UR": "Training Center",
              "BG": "Undergrowth Stadium", "RW": "Spectator Seating", "GU": "Rejuvenating Springs"}
HORIZON = {"WB": "Silent Clearing", "UR": "Fiery Islet", "BG": "Nurturing Peatland", "RW": "Sunbaked Canyon",
           "GU": "Waterlogged Grove", "GW": "Horizon Canopy"}
TALISMANS = {"WU": "Talisman of Progress", "UB": "Talisman of Dominance", "BR": "Talisman of Indulgence",
             "RG": "Talisman of Impulse", "GW": "Talisman of Unity", "WB": "Talisman of Hierarchy",
             "UR": "Talisman of Creativity", "BG": "Talisman of Resilience", "RW": "Talisman of Conviction",
             "GU": "Talisman of Curiosity"}
# Three-colour lands with basic land types (enter tapped, but fetchable).
TRIOMES = {"URW": "Raugrin Triome", "RWB": "Savai Triome", "BGU": "Zagoth Triome", "GUR": "Ketria Triome",
           "WBG": "Indatha Triome", "GWU": "Spara's Headquarters", "WUB": "Raffine's Tower",
           "UBR": "Xander's Lounge", "BRG": "Ziatora's Proving Ground", "RGW": "Jetmir's Garden"}
CHANNEL = {"W": "Eiganjo, Seat of the Empire", "U": "Otawara, Soaring City", "B": "Takenuma, Abandoned Mire",
           "R": "Sokenzan, Crucible of Defiance", "G": "Boseiju, Who Endures"}
MEDALLIONS = {"W": "Pearl Medallion", "U": "Sapphire Medallion", "B": "Jet Medallion", "R": "Ruby Medallion",
              "G": "Emerald Medallion"}
BASIC = {"W": "Plains", "U": "Island", "B": "Swamp", "R": "Mountain", "G": "Forest"}
# Colour-specific utility lands.
UTILITY = {
    "W": [],
    "U": ["Minamo, School at Water's Edge"],
    "B": ["Urborg, Tomb of Yawgmoth", "Phyrexian Tower", "Bojuka Bog"],
    "R": [],
    "G": ["Gaea's Cradle", "Yavimaya, Cradle of Growth"],
}
# Only worth it when nearly every land is that colour's basic.
MONO_UTILITY = {"W": ["Serra's Sanctum"], "U": ["Mystic Sanctuary"], "B": ["Cabal Coffers"],
                "R": [], "G": ["Castle Garenbrig"]}


def pairs(ident):
    return [p for p in DUALS if set(p) <= set(ident)]


def sortc(s):
    return "".join(sorted(s, key=ORDER.index))


def manabase(slug):
    ident = IDENTITY[slug]
    out = ["### Price-insensitive manabase",
           "_Built from rules, not EDHREC data: the best lands and fast mana for this identity, ignoring cost. "
           "Banned cards (Mana Crypt, Jeweled Lotus, Dockside Extortionist) are left out._"]
    b = lambda label, cards, note="": cards and out.append(f"- **{label}**{note}: " + " · ".join(cards))

    if not ident:
        b("Colourless lands", ["Ancient Tomb", "City of Traitors", "Urza's Saga", "Urza's Mine", "Urza's Tower",
                               "Urza's Power Plant", "Eldrazi Temple", "Mishra's Workshop", "Crystal Vein"])
        b("Fast mana", ["Sol Ring", "Mana Vault", "Grim Monolith", "Basalt Monolith", "Thran Dynamo", "Lotus Petal",
                        "Mox Diamond", "Mox Opal", "Mind Stone"])
        out.append("- **Basics**: Wastes.")
        return out

    ps = pairs(ident)
    if len(ident) >= 2:
        b("Original duals", [DUALS[p] for p in ps], " (Reserved List, no drawback)")
        b("Shocklands", [SHOCKS[p] for p in ps])
        fetch = sorted(((sum(c in ident for c in p), FETCHES[p], p) for p in FETCHES
                        if any(c in ident for c in p)), key=lambda t: -t[0])
        b("Fetchlands", [f"{n} ({'/'.join(BASIC[c] for c in sortc(p) if c in ident)})" for _, n, p in fetch],
          " (finds the land types shown)")
        if len(ident) >= 3:
            b("Triomes", [n for k, n in TRIOMES.items() if set(k) <= set(ident)], " (enter tapped, but fetchable)")
        b("Any colour", ["Command Tower", "City of Brass", "Mana Confluence", "Exotic Orchard", "Forbidden Orchard"])
        b("Painlands", [PAINS[p] for p in ps])
        b("Checklands", [CHECKS[p] for p in ps], " (untapped with duals and shocks)")
        b("Battlebond lands", [BATTLEBOND[p] for p in ps])
        b("Horizon lands", [HORIZON[p] for p in ps if p in HORIZON])
    utility = [CHANNEL[c] for c in ident] + [u for c in ident for u in UTILITY[c]]
    if len(ident) == 1:
        utility += MONO_UTILITY[ident] + ["Nykthos, Shrine to Nyx"]
    b("Utility", utility + ["Ancient Tomb", "City of Traitors", "Urza's Saga"])
    rocks = ["Sol Ring", "Mana Vault", "Grim Monolith", "Chrome Mox", "Mox Diamond", "Lotus Petal", "Arcane Signet"]
    if len(ident) == 1:
        rocks.append(MEDALLIONS[ident])
    rocks += ["Fellwar Stone"] + [TALISMANS[p] for p in ps] + ["Lion's Eye Diamond"]
    b("Fast mana", rocks, " (Lion's Eye Diamond for combo; Mox Opal only with many artifacts)")
    if len(ident) == 1:
        out.append(f"- **Basics**: mostly {BASIC[ident]}. Fetchlands only thin the deck or trigger landfall here.")
    return out


def load_cedh():
    data, slug = {}, None
    for line in CEDH.read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if line.startswith("@"):
            slug, decks = line[1:].split()
            data[slug] = (int(decks), [])
        else:
            name, _, pct = line.partition("|")
            data[slug][1].append((name, pct))
    return data


def cedh_block(slug, decks, cards, staples_text):
    top = [f"{i}. {n} {p}%" for i, (n, p) in enumerate(cards, 1) if p]
    rest = [n for n, p in cards if not p]
    new = [f"{n} #{i}" for i, (n, _) in enumerate(cards, 1) if n not in staples_text]
    return [f"## cEDH staples (top of bracket 5, {decks:,} decks)",
            f"_Source: edhrec.com/staples/{slug}/cedh, fetched 2026-12-10. cEDH lists are effectively price-insensitive._",
            "",
            "**Top 40**: " + " · ".join(top),
            "Then: " + " · ".join(rest),
            "",
            "**Not in the Upgraded/Optimized lists above**: " + " · ".join(new)]


def replace_block(text, tag, block, before=None):
    start, end = f"<!-- {tag}:start -->", f"<!-- {tag}:end -->"
    chunk = start + "\n" + "\n".join(block) + "\n" + end + "\n"
    if start in text:
        return re.sub(re.escape(start) + r".*?" + re.escape(end) + r"\n", lambda _: chunk, text, flags=re.S)
    if before:
        i = text.index(before)
        return text[:i] + chunk + "\n" + text[i:]
    return text.rstrip("\n") + "\n\n" + chunk


def main():
    cedh = load_cedh()
    assert set(cedh) == set(IDENTITY), set(IDENTITY) ^ set(cedh)
    for slug in IDENTITY:
        path = ROOT / "staples" / f"{slug}.md"
        text = path.read_text()
        text = replace_block(text, "price-insensitive", manabase(slug), before="## Staples")
        s = text.index("## Staples")
        e = text.find("<!-- cedh:start -->")
        staples_text = text[s:e if e != -1 else None]
        decks, cards = cedh[slug]
        text = replace_block(text, "cedh", cedh_block(slug, decks, cards, staples_text))
        path.write_text(text)
        print(f"{slug}: {len(cards)} cEDH cards")


if __name__ == "__main__":
    main()
