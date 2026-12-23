"""Card models: what a goldfish needs to know about each card, inferred from Scryfall text plus
overrides.json. Anything a model can't express is listed in Card.notes so reports can say so."""
import json, pathlib, re
from dataclasses import dataclass, field

from . import effects
from .mana import ANY, C, COLOURS, Cost, parse_cost

OVERRIDES = json.loads((pathlib.Path(__file__).parent / "overrides.json").read_text())


@dataclass
class LandModel:
    units: list                 # units per tap (Ancient Tomb: two C units)
    etb: str = "untapped"       # untapped | tapped | check | slow | fast | reveal
    etb_types: tuple = ()       # land types that a check or reveal land looks for
    special: str = ""           # fetch | saga | caverns
    fetch_types: tuple = ()     # what a fetchland searches for ("basic" or land types)


@dataclass
class ManaModel:
    units: list                 # units per activation ('imprint' / 'amber' resolved in play)
    oneshot: bool = False       # usable once (doesn't untap, or sacrificed)
    sick: bool = False          # a creature: can't tap the turn it arrives
    sac: bool = False           # sacrificed when used (Lotus Petal, Treasure)
    condition: str = ""         # metalcraft | amber | imprint | discard_land


@dataclass
class Card:
    name: str
    type_line: str
    cost: Cost
    cmc: float
    oracle: str
    has_cost: bool = True
    land: LandModel = None
    mana: ManaModel = None
    fx: object = None           # effects.Effects
    notes: list = field(default_factory=list)

    @property
    def types(self):
        return self.type_line.split("—")[0].split()

    @property
    def subtypes(self):
        return self.type_line.split("—")[1].split() if "—" in self.type_line else []

    def is_(self, t):
        return t in self.types

    @property
    def colours(self):
        return self.cost.colours()


def _unit(spec, ident):
    if spec == "any":
        return frozenset(ident) or C
    if spec in ("imprint", "amber"):
        return spec
    return frozenset(spec)


def _restrict(colours, ident):
    """A unit limited to what the deck can use: colours outside the identity are useless."""
    u = frozenset(colours) & (frozenset(ident) | C)
    return u or C


def _add_clauses(oracle):
    """Every '…: Add …' clause as (cost part, produced part)."""
    return re.findall(r"(\{[^:]*\}[^:]*): Add ([^.]+)\.", oracle)


def _units_from_clause(text, ident):
    if "any color" in text or "one mana of any" in text:
        if "commander's color identity" in text or "among" not in text:
            return [_restrict(ANY, ident)]
    syms = re.findall(r"\{([WUBRGC])\}", text)
    if " or " in text:  # "{W} or {U}": one mana, either colour
        return [_restrict(set(syms), ident)]
    return [_restrict({s}, ident) for s in syms] or None


def _mana_from_text(oracle, ident):
    """Best repeatable '{T}: Add' ability: the most units, or the union of colours for 1-unit abilities."""
    options = []
    for cost_part, produced in _add_clauses(oracle):
        if "{T}" not in cost_part:
            continue
        u = _units_from_clause(produced, ident)
        if not u:
            continue
        if re.search(r"\{\d\}", cost_part):  # Signets: {1},{T}: Add {W}{U} -> net one unit of either colour
            u = [_restrict(set().union(*u) - {"C"}, ident)]
        options.append((u, "Sacrifice" in cost_part))
    if not options:
        return None
    big = max(options, key=lambda o: len(o[0]))
    if len(big[0]) > 1:
        return ManaModel(big[0], oneshot=big[1], sac=big[1])
    union = frozenset().union(*(o[0][0] for o in options))
    sac = all(o[1] for o in options)
    return ManaModel([union], oneshot=sac, sac=sac)


def _land_from_text(c, ident):
    o = c.oracle
    m = re.search(r"Search your library for an? (.+?) card", o)
    if m and "Sacrifice" in o:
        want = m.group(1)
        types = ("basic",) if "basic land" in want else tuple(t for t in re.findall(r"[A-Z]\w+", want))
        return LandModel([], etb="tapped" if "battlefield tapped" in o else "untapped",
                         special="fetch", fetch_types=types)
    units = None
    for _, produced in _add_clauses(o):
        u = _units_from_clause(produced, ident)
        if u and (units is None or len(u) > len(units)):
            units = u
        elif u and len(u) == 1 and len(units) == 1:
            units = [units[0] | u[0]]
    if units is None:
        # basics and typed duals: the mana ability is implied by the land types
        cols = {k for k, t in zip(COLOURS, ("Plains", "Island", "Swamp", "Mountain", "Forest")) if t in c.subtypes}
        units = [_restrict(cols, ident)] if cols else [C]
    if len(units) > 1 and all(u == C for u in units) and "Add {C}{C}" not in o:
        units = [C]
    etb, types = "untapped", ()
    if re.search(r"two or more opponents", o) or "you may pay 2 life" in o:
        etb = "untapped"  # Battlebond lands (multiplayer) and shocklands (pay 2 life)
    elif m := re.search(r"enters tapped unless you control an? (.+?)\.", o):
        if "two or more other lands" in m.group(1):
            etb = "slow"
        elif "two or fewer other lands" in m.group(1):
            etb = "fast"
        else:
            etb, types = "check", tuple(re.findall(r"Plains|Island|Swamp|Mountain|Forest", m.group(1)))
    elif "enters tapped unless you control two or more other lands" in o:
        etb = "slow"
    elif m := re.search(r"you may reveal an? (.+?) card from your hand", o):
        etb, types = "reveal", tuple(re.findall(r"Plains|Island|Swamp|Mountain|Forest", m.group(1)))
    elif "enters tapped" in o or "enters the battlefield tapped" in o:
        etb = "tapped"
    return LandModel(units, etb=etb, etb_types=types)


def build(entry, ident):
    """Card model from a deck_check cache entry and the deck's colour identity."""
    c = Card(entry["name"], entry["type"], parse_cost(entry["cost"]), entry["cmc"], entry["oracle"],
             has_cost=bool(entry["cost"]))
    ov = OVERRIDES.get(c.name, {})
    c.fx = effects.parse(c, ov.get("effects"))
    if c.is_("Land"):
        if "land" in ov:
            spec = ov["land"]
            c.land = LandModel([_unit(u, ident) for u in spec["units"]], special=spec.get("special", ""))
        else:
            c.land = _land_from_text(c, ident)
        return c
    if "mana" in ov:
        spec = ov["mana"]
        if spec:
            c.mana = ManaModel([_unit(u, ident) for u in spec["units"]], oneshot=spec.get("oneshot", False),
                               sick=c.is_("Creature"), condition=spec.get("condition", ""),
                               sac=spec.get("sac", False))
        return c
    if c.is_("Artifact") or c.is_("Creature") or c.is_("Enchantment"):
        # the card's own abilities only: not reminder text (Treasure) or granted, quoted abilities
        own = re.sub(r'\([^)]*\)|"[^"]*"', "", c.oracle)
        m = _mana_from_text(own, ident)
        if m:
            m.sick = c.is_("Creature")
            if "doesn't untap during your untap step" in c.oracle:
                m.oneshot = True
            c.mana = m
    return c
