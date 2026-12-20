#!/usr/bin/env python3
"""Manabase check for a Commander decklist (same format as deck_check.py).

1. Coloured sources per colour, counted the way Frank Karsten does (fetchlands count fully,
   Arcane Signet and Exotic Orchard as 3/4), compared with his 99-card table for the deck's
   hardest costs.
2. Land-count formulas: the Karsten regression quoted by several sites, and EDHREC's (Nate Burgess).
3. A goldfish simulation: how often the commander can be cast by each turn.

usage: /usr/bin/python3 scripts/mana_sim.py decks/<deck>.txt [games]

The simulation is approximate: no opponents, at most one free mulligan (kept if the 7 has 2-5 lands),
lands and rocks only (cantrips, tutors and Urza's Saga's search are ignored), and every fetchland is
treated as a land of any of the deck's colours.
"""
import collections, itertools, random, re, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import deck_check

# Karsten 2022, 99-card column (as reproduced by Moxgate): sources needed by (generic, coloured pips).
KARSTEN = {(5, 1): 14, (4, 1): 15, (3, 1): 16, (2, 1): 18, (5, 2): 20, (1, 1): 19, (4, 2): 22, (0, 1): 19,
           (3, 2): 23, (4, 3): 26, (2, 2): 26, (3, 3): 28, (1, 2): 28, (2, 3): 30, (0, 2): 30, (1, 3): 33,
           (1, 4): 36, (0, 3): 36, (0, 4): 39}
BASIC_COLOUR = {"Plains": "W", "Island": "U", "Swamp": "B", "Mountain": "R", "Forest": "G"}
# Rocks the simulation casts: name -> (cost, mana it makes each turn as a list of colour sets, "C" = colourless)
ANY = "any"


def land_model(card, ident):
    """Return (colours, tapped) for a land; colours is a set, 'CC' for Ancient Tomb-style, or ANY."""
    o, prod = card["oracle"], set(card["produced"]) - {"C"}
    if re.search(r"Search your library for an? (\w+) or (\w+) card", o):
        return ANY, False  # fetchland
    if "two or more opponents" in o or "you may pay 2 life" in o:
        tapped = False  # Battlebond lands (untapped in multiplayer) and shocklands (pay 2 life)
    elif False:
        tapped = False  # Battlebond lands: untapped in multiplayer
    elif "unless you control a" in o:
        tapped = "check"
    elif "enters tapped" in o or "enters the battlefield tapped" in o:
        tapped = True
    else:
        tapped = False
    if card["name"] == "Gemstone Caverns":
        return ANY, "caverns"
    if "{C}{C}" in o and not prod:
        return "CC", tapped
    colours = (prod & ident) if prod else set()
    if prod >= set("WUBRG") or "any color" in o:
        colours = set(ident)
    return colours, tapped


def rock_model(card, ident):
    """Return (cost, outputs) for a mana rock we simulate, else None."""
    n, o, prod = card["name"], card["oracle"], set(card["produced"])
    if "Artifact" not in card["type"] or "Creature" in card["type"] or not prod:
        return None
    if n in ("Chrome Mox", "Mox Diamond"):
        return ("free", [ANY])
    if n in ("Lotus Petal", "Mana Vault", "Grim Monolith", "Lion's Eye Diamond", "Mox Amber"):
        return None  # one-shot, combo, or (Mox Amber) needs a legend first: left out
    if n == "Mox Opal":
        return ("opal", [ANY])  # metalcraft: played only once 2 other simulated rocks are out
    if card["cmc"] > 2:
        return None
    if "{C}{C}" in o:
        return (int(card["cmc"]), ["C", "C"])
    cols = (prod - {"C"}) & ident
    if not cols:
        return (int(card["cmc"]), ["C"])
    return (int(card["cmc"]), [ANY if cols == ident else frozenset(cols)])


def pips(cost):
    out = collections.Counter()
    for sym in re.findall(r"\{([^}]+)\}", cost):
        for col in "WUBRG":
            if sym == col or sym == f"{col}/P":
                out[col] += 1
    generic = sum(int(s) for s in re.findall(r"\{(\d+)\}", cost))
    return out, generic


def main(path, games=40000):
    cards = deck_check.parse(path)
    db = deck_check.fetch({n for _, _, n in cards})
    commander = [n for s, _, n in cards if s == "Commander"][0]
    ident = set(db[commander]["ci"])
    deck = [n for s, q, n in cards if s != "Commander" for _ in range(q)]
    lands = [n for n in deck if "Land" in db[n]["type"]]
    spells = [n for n in deck if "Land" not in db[n]["type"]]
    lm = {n: land_model(db[n], ident) for n in set(lands)}
    rm = {n: rock_model(db[n], ident) for n in set(spells)}
    rm = {n: v for n, v in rm.items() if v}

    # 1. Sources (Karsten counting)
    src = collections.Counter()
    for n in lands:
        cols, _ = lm[n]
        w = 0.75 if n == "Exotic Orchard" else 1
        for c in ident:
            if cols == ANY or (isinstance(cols, set) and c in cols):
                src[c] += w
    for n, (cost, out) in rm.items():
        if cost == "opal":
            continue  # conditional: not counted as a coloured source
        for o in out[:1]:
            for c in ident:
                if o == ANY:
                    src[c] += 0.75 if n == "Arcane Signet" else 1
                elif o != "C" and c in o:
                    src[c] += 1
    print(f"Deck: {path}  ·  commander {commander}")
    print(f"Lands {len(lands)} · other mana sources simulated {len(rm)} "
          f"({', '.join(sorted(rm))})")
    tapped = [n for n in lands if lm[n][1] is True]
    print(f"Lands that enter tapped: {', '.join(tapped) or 'none'}")
    print("Coloured sources (lands + rocks, Karsten counting): "
          + " · ".join(f"{c} {src[c]:g}" for c in "WUBRG" if c in ident))
    worst = {}
    for n in spells + [commander]:
        p, g = pips(db[n]["cost"])
        for c, k in p.items():
            need = KARSTEN.get((min(g, 5), min(k, 4)))
            if need and (c not in worst or need > worst[c][0]):
                worst[c] = (need, n, db[n]["cost"])
    print("Hardest cost per colour (Karsten 99-card table, ~90% on curve):")
    for c in "WUBRG":
        if c in worst:
            need, n, cost = worst[c]
            flag = "ok" if src[c] >= need else f"short by {need - src[c]:g}"
            print(f"  {c}: {n} {cost} needs {need}, deck has {src[c]:g} -> {flag}")
    short = sorted({(n, db[n]["cost"]) for n in spells if any(
        KARSTEN.get((min(pips(db[n]['cost'])[1], 5), min(k, 4)), 0) > src[c] for c, k in pips(db[n]["cost"])[0].items())})
    if short:
        print("  All cards short of Karsten's number on curve: " + ", ".join(f"{n} {c}" for n, c in short))

    # 2. Land-count formulas
    avg = sum(db[n]["cmc"] for n in spells) / len(spells)
    cheap = sum(1 for n in spells if db[n]["cmc"] <= 2 and (n in rm or n in ("Lotus Petal", "Mana Vault")
                or re.search(r"draw", db[n]["oracle"], re.I)))
    karsten = 31.42 + 3.13 * avg - 0.28 * cheap
    free_rocks = sum(1 for n in spells if n in rm and rm[n][0] in ("free", 0)) + spells.count("Lotus Petal")
    burgess = 31 + len(ident) + db[commander]["cmc"] - free_rocks
    print(f"Land-count formulas: Karsten regression 31.42 + 3.13×{avg:.2f} − 0.28×{cheap} cheap ramp/draw "
          f"= {karsten:.1f} · EDHREC (Burgess) 31 + {len(ident)} + {db[commander]['cmc']:g} − {free_rocks} free rocks "
          f"= {burgess:g} · deck has {len(lands)}")

    # 3. Simulation
    need = [c for c in "WUBRG" if f"{{{c}}}" in db[commander]["cost"]]
    generic = int(db[commander]["cmc"]) - len(need)

    def srcs_of(n):
        cols, _ = lm[n]
        if cols == "CC": return ["C", "C"]
        if cols == ANY: return [ANY]
        if not cols: return ["C"]
        return [frozenset(cols)]

    def can_pay(sources):
        if len(sources) < len(need) + generic: return False
        for combo in itertools.permutations(range(len(sources)), len(need)):
            if all(sources[i] == ANY or (sources[i] != "C" and c in sources[i]) for i, c in zip(combo, need)):
                return True
        return False

    def spend(sources, k):
        order = sorted(range(len(sources)), key=lambda i: (sources[i] != "C", sources[i] == ANY))
        drop = set(order[:k])
        return [s for i, s in enumerate(sources) if i not in drop]

    def entered_tapped(n, bf):
        t = lm[n][1]
        if t == "check":
            return not any(lm[x][0] == ANY or any(b in db[x]["type"] for b in BASIC_COLOUR) for x in bf)
        return t is True

    def game(on_play):
        lib = deck[:]; random.shuffle(lib)
        hand, lib = lib[:7], lib[7:]
        if not 2 <= sum(c in lm for c in hand) <= 5:
            lib = hand + lib; random.shuffle(lib); hand, lib = lib[:7], lib[7:]
        bf, rocks, late = [], [], []
        if not on_play and "Gemstone Caverns" in hand:
            hand.remove("Gemstone Caverns"); bf.append("Gemstone Caverns")
            if hand: hand.pop()  # exile a card from hand
        for turn in range(1, 8):
            if turn > 1 or not on_play:
                hand.append(lib.pop(0))
            opts = [c for c in hand if c in lm]
            if opts:
                pick = max(opts, key=lambda n: (not entered_tapped(n, bf), lm[n][0] == ANY,
                                                len(lm[n][0]) if isinstance(lm[n][0], set) else 0))
                hand.remove(pick)
                (late if entered_tapped(pick, bf) else bf).append(pick)
            for m in [r for r in hand if r in rm and rm[r][0] == "free"]:
                if m == "Mox Diamond":
                    if not any(c in lm for c in hand): continue
                    hand.remove(next(c for c in hand if c in lm))
                hand.remove(m); rocks.append(rm[m][1])
            if "Mox Opal" in hand and len(rocks) >= 2:
                hand.remove("Mox Opal"); rocks.append(rm["Mox Opal"][1])
            sources = [s for n in bf for s in srcs_of(n)] + [s for r in rocks for s in r]
            burst = list(sources)
            if "Lotus Petal" in hand: burst.append(ANY)
            if "Mana Vault" in hand and burst: burst = spend(burst, 1) + ["C", "C", "C"]
            if can_pay(burst):
                return turn
            for r in sorted((r for r in hand if r in rm and rm[r][0] not in ("free", "opal")), key=lambda r: rm[r][0]):
                if len(sources) >= rm[r][0]:
                    sources = spend(sources, rm[r][0]); hand.remove(r); rocks.append(rm[r][1])
            bf += late; late = []
        return 99

    random.seed(1)
    print(f"Simulation ({games:,} games each, one free mulligan): {commander} castable by turn")
    for on_play in (True, False):
        res = collections.Counter(game(on_play) for _ in range(games))
        cum, cols = 0, []
        for t in range(1, 7):
            cum += res[t]; cols.append(f"T{t} {100 * cum / games:.0f}%")
        print(f"  {'on the play' if on_play else 'on the draw'}: " + " · ".join(cols))
    res = collections.Counter()
    for _ in range(games):
        random.shuffle(deck); res[sum(c in lm for c in deck[:7])] += 1
    print("Lands in opening 7: " + " ".join(f"{k}:{100 * res[k] / games:.0f}%" for k in sorted(res)))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 40000)
