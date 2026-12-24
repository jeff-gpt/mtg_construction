#!/usr/bin/env python3
"""Check a Commander decklist: size, singleton, legality, colour identity, Game Changers, curve and price.

Decklist format: one card per line as "1 Card Name", optionally followed by a printing,
"1 Card Name (set) collector-number", which parse() drops (to_archidekt.py keeps it). Lines starting with "#" are section headings;
the card under "# Commander" is the commander. Blank lines are ignored.

usage: /usr/bin/python3 scripts/deck_check.py decks/<deck>.txt
Uses Scryfall's card API (cached in data/.scryfall_deck_cache.json) and, if present,
the Card Kingdom price list that build_html.py saves in data/ck/.
"""
import collections, json, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / ".scryfall_deck_cache.json"
GC = {l.strip() for l in (ROOT / "scripts" / "game_changers.txt").read_text().splitlines()
      if l.strip() and not l.startswith("#")}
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
        name = re.sub(r"\s+\([a-z0-9]+\)\s+\S+$", "", m.group(2).strip())  # drop "(set) number"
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
