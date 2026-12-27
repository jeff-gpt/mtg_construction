#!/usr/bin/env python3
"""Check a Commander decklist: size, singleton, legality, colour identity, Game Changers, bracket, curve and price.

Decklist format: one card per line as "1 Card Name", optionally followed by a printing,
"1 Card Name (set) collector-number", which parse() drops (to_archidekt.py keeps it). Lines starting with "#" are section headings;
the card under "# Commander" is the commander. Blank lines are ignored.

usage: /usr/bin/python3 scripts/deck_check.py decks/<deck>.txt

Bracket: the lowest of Wizards' 2026-12-14 brackets the Game Changers and the known mass land denial
cards allow (see construction-strategy/core.md section 1). It can't see two-card combos or extra turns,
which also keep a deck out of brackets 1-3, so check those by hand.
Uses Scryfall's card API (cached in data/.scryfall_deck_cache.json) and, if present,
the Card Kingdom price list that build_html.py saves in data/ck/.
"""
import collections, json, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / ".scryfall_deck_cache.json"


def load_gc():
    """Game Changers by Wizards category, from the '# Category (n)' headings in game_changers.txt."""
    cat, out = None, {}
    for line in (ROOT / "scripts" / "game_changers.txt").read_text().splitlines():
        line = line.strip()
        if line.startswith("# ") and "(" in line and line.split("(")[0][2:].strip() in CATEGORIES:
            cat = line.split("(")[0][2:].strip()
        elif line and not line.startswith("#"):
            out[line] = cat
    return out


CATEGORIES = {"Permanent Fast Mana", "Disruption", "Tutors", "Resource Advantage", "Combo Pieces"}
GC_CAT = load_gc()
GC = set(GC_CAT)
# Mass land denial: allowed only in bracket 5. Wizards gives examples, not a list (Armageddon, Ruination,
# Sunder, Winter Orb, Blood Moon); the rest is our reading of "destroy, bounce, keep tapped or change lands".
MASS_LAND_DENIAL = {
    "Armageddon", "Ravages of War", "Catastrophe", "Decree of Annihilation", "Jokulhaups", "Obliterate",
    "Ruination", "Global Ruin", "Wildfire", "Destructive Force", "Boom // Bust", "Impending Disaster",
    "Sunder", "Upheaval", "Cataclysm", "Rising Waters", "Winter Orb", "Static Orb", "Hokori, Dust Drinker",
    "Tangle Wire", "Blood Moon", "Magus of the Moon", "Back to Basics", "Contamination",
    "Stasis", "Mana Breach", "Ankh of Mishra", "Tsabo's Decree",
}


def bracket_floor(names):
    """Lowest bracket the Game Changers and mass land denial allow, with the reasons."""
    gcs = [n for n in names if n in GC]
    fast = [n for n in gcs if GC_CAT[n] == "Permanent Fast Mana"]
    mld = sorted(n for n in names if n in MASS_LAND_DENIAL)
    if mld:
        return 5, f"mass land denial: {', '.join(mld)}"
    if len(gcs) > 6 or len(fast) > 3:
        return 5, f"{len(gcs)} Game Changers, {len(fast)} fast mana (bracket 4 allows 6 and 3)"
    if len(gcs) > 3 or fast:
        return 4, f"{len(gcs)} Game Changers, {len(fast)} fast mana (bracket 3 allows 3 and 0)"
    if gcs:
        return 3, f"{len(gcs)} Game Changers"
    return 1, "no Game Changers or mass land denial"
BASICS = {"Plains", "Island", "Swamp", "Mountain", "Forest", "Wastes"}


def parse(path):
    section, cards = None, []
    for line in pathlib.Path(path).read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            section = line.lstrip("# ").split(" (")[0]
            continue
        m = re.match(r"^(\d+)\s+(.+)$", line)
        if not m:
            sys.exit(f"bad line: {line}")
        name = re.sub(r"\s+\([a-z0-9]+\)\s+\S+(?:\s+\*F\*)?$", "", m.group(2).strip())  # drop "(set) number [*F*]"
        cards.append((section, int(m.group(1)), name))
    return cards


def fetch(names):
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    todo = sorted(n for n in names if n not in cache or "oracle" not in cache[n])
    for i in range(0, len(todo), 75):
        batch = todo[i:i + 75]
        body = json.dumps({"identifiers": [{"name": n.split(" // ")[0]} for n in batch]}).encode()
        req = urllib.request.Request("https://api.scryfall.com/cards/collection", data=body, headers={
            "Content-Type": "application/json", "Accept": "application/json", "User-Agent": "mtg-deck-check/1.0"})
        data = json.load(urllib.request.urlopen(req))
        for c in data["data"]:
            face = c.get("card_faces", [{}])[0]
            entry = {"name": c["name"], "cmc": c.get("cmc", 0), "ci": c["color_identity"],
                     "type": c.get("type_line") or face.get("type_line", ""),
                     "legal": c["legalities"]["commander"],
                     "cost": c.get("mana_cost") or face.get("mana_cost", ""),
                     "oracle": c.get("oracle_text") or face.get("oracle_text", ""),
                     "produced": c.get("produced_mana", [])}
            for n in [c["name"]] + [f["name"] for f in c.get("card_faces", [])]:
                cache[n] = entry
        for nf in data.get("not_found", []):
            print("NOT FOUND on Scryfall:", nf.get("name"))
        time.sleep(0.2)
    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_text(json.dumps(cache, indent=0, sort_keys=True))
    return cache


def ck_prices():
    sys.path.insert(0, str(ROOT / "scripts"))
    try:
        import build_html
        if build_html.CK_FILE.exists():
            return build_html.ck_prices()[0], build_html.ck_lookup
    except Exception as exc:  # prices are optional
        print("prices skipped:", exc)
    return None, None


def main(path):
    cards = parse(path)
    db = fetch({n for _, _, n in cards})
    commander = [n for s, _, n in cards if s == "Commander"]
    total = sum(q for _, q, _ in cards)
    problems = []
    if total != 100:
        problems.append(f"deck has {total} cards, not 100")
    for _, q, n in cards:
        if q > 1 and n not in BASICS:
            problems.append(f"not singleton: {q} {n}")
    ci = set(db[commander[0]]["ci"]) if commander and commander[0] in db else set()
    for _, _, n in cards:
        c = db.get(n)
        if not c:
            continue
        if c["legal"] != "legal":
            problems.append(f"not legal in Commander: {n} ({c['legal']})")
        if not set(c["ci"]) <= ci:
            problems.append(f"outside colour identity: {n} ({''.join(c['ci'])})")

    main_deck = [(s, q, n) for s, q, n in cards if s != "Commander"]
    lands = [(q, n) for _, q, n in main_deck if "Land" in db.get(n, {}).get("type", "")]
    spells = [(q, n) for _, q, n in main_deck if "Land" not in db.get(n, {}).get("type", "")]
    gcs = sorted(n for _, _, n in cards if n in GC)
    curve = collections.Counter(min(int(db[n]["cmc"]), 7) for _, n in spells if n in db)
    avg = sum(db[n]["cmc"] * q for q, n in spells if n in db) / max(1, sum(q for q, _ in spells))

    print(f"Deck: {path}")
    print(f"Commander: {', '.join(commander)}  (identity {''.join(sorted(ci))})")
    print(f"Cards: {total} · lands {sum(q for q, _ in lands)} · nonland {sum(q for q, _ in spells)}")
    print(f"Average mana value of nonland cards: {avg:.2f}")
    print("Curve (nonland): " + "  ".join(f"{k}{'+' if k == 7 else ''}:{curve[k]}" for k in range(8)))
    print(f"Game Changers ({len(gcs)}): {', '.join(gcs)}")
    by_cat = collections.Counter(GC_CAT[n] for n in gcs)
    print("  by category: " + " · ".join(f"{c} {by_cat[c]}" for c in sorted(CATEGORIES) if by_cat[c]))
    floor, why = bracket_floor({n for _, _, n in cards})
    print(f"Lowest bracket allowed: {floor} ({why}). Two-card combos and extra turns are not checked.")
    by_section = collections.Counter()
    for s, q, _ in main_deck:
        by_section[s] += q
    print("Sections: " + " · ".join(f"{s} {q}" for s, q in by_section.items()))

    prices, lookup = ck_prices()
    if prices:
        found = [(n, lookup(prices, n)) for _, _, n in cards]
        missing = [n for n, p in found if not p]
        tot = sum(p["price"] * q for (_, q, _), (_, p) in zip(cards, found) if p)
        print(f"Card Kingdom (cheapest NM printing each): about ${tot:,.0f}"
              + (f" (no price for: {', '.join(missing)})" if missing else ""))
        top = sorted(((p["price"], n) for n, p in found if p), reverse=True)[:8]
        print("  Most expensive: " + ", ".join(f"{n} ${v:,.0f}" for v, n in top))
    print("Problems: " + ("none" if not problems else ""))
    for p in problems:
        print("  - " + p)
    return db


if __name__ == "__main__":
    main(sys.argv[1])
