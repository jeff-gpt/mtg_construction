"""Goals a goldfish game is measured against, loaded from decks/<deck>.goals.json.

castable  a card can be paid for this turn (one-shot mana in hand counts)
combo     every slot is filled from the battlefield or hand, and everything still to cast,
          plus any activation and starter, can be paid this turn
online    at least `count` cards of a section on the battlefield (optionally with the commander)
any       reached when any of the named goals is (e.g. "win")
"""
import json, pathlib
from dataclasses import dataclass, field

from .mana import Cost, parse_cost


def total(costs):
    pips, generic = [], 0
    for c in costs:
        pips += list(c.pips); generic += c.generic
    return Cost(tuple(pips), generic)


@dataclass
class Castable:
    card: str
    name: str = ""

    def __post_init__(self):
        self.name = self.name or f"castable: {self.card}"

    def cards(self):
        return {self.card}

    def check(self, g):
        if self.card == g.d.commander and not g.cmd_in_zone:
            return True
        return g.try_with_burst(lambda gg: gg.can_pay(gg.cost_of(self.card)))


@dataclass
class Combo:
    name: str
    slots: list                         # each slot: cards that can fill it
    after: set = field(default_factory=set)    # cast free once the combo makes infinite mana
    deploy: set = field(default_factory=set)   # pieces worth casting ahead of time
    activation: str = ""                # e.g. "{2}" for Isochron Scepter
    rock_mana: int = 0                  # nonland mana permanents must make at least this much
    starter: dict = None                # a spell from hand to set it off: {"not_types": [...], "mv_min": 3}
    win: bool = False

    def cards(self):
        return {n for s in self.slots for n in s}

    def assign(self, g):
        used, plan, missing = set(), [], []
        for slot in self.slots:
            opts = [n for n in slot if n not in used]
            on = [n for n in opts if g.on_bf(n)]
            if on:
                used.add(on[0]); plan.append((on[0], "bf")); continue
            held = [n for n in opts if n in g.hand or (n == g.d.commander and g.cmd_in_zone)]
            if held:
                n = min(held, key=lambda x: g.cost_of(x).total)
                used.add(n); plan.append((n, "hand")); continue
            missing.append(slot)
        return plan, missing

    def starter_card(self, g, plan):
        names = {n for n, _ in plan}
        f = self.starter
        cands = [x for x in g.hand if x not in names and not g.card(x).land
                 and not any(g.card(x).is_(t) for t in f.get("not_types", ()))
                 and g.card(x).cmc >= f.get("mv_min", 0)]
        return min(cands, key=lambda x: g.cost_of(x).total) if cands else None

    def check(self, g):
        plan, missing = self.assign(g)
        if missing:
            return False
        to_cast = [n for n, z in plan if z == "hand" and n not in self.after]
        if self.starter:
            s = self.starter_card(g, plan)
            if not s:
                return False
            to_cast.append(s)
        if self.rock_mana and g.capacity(extra=to_cast) < self.rock_mana:
            return False
        cost = total([g.cost_of(n) for n in to_cast] + [parse_cost(self.activation)])
        return g.try_with_burst(lambda gg: gg.can_pay(cost))

    def why(self, g):
        """Why the combo isn't ready (for the miss report)."""
        plan, missing = self.assign(g)
        if missing:
            return "missing " + " + ".join("/".join(s) for s in missing)
        to_cast = [n for n, z in plan if z == "hand" and n not in self.after]
        if self.starter and not self.starter_card(g, plan):
            return "no starter spell in hand"
        if self.rock_mana and g.capacity(extra=to_cast) < self.rock_mana:
            return f"rocks make < {self.rock_mana}"
        return "can't pay for it this turn"

    def missing(self, g):
        plan, missing = self.assign(g)
        base = 10 * (len(self.slots) - len(missing))  # closer to complete = more wanted
        out = []
        for slot in missing:
            prio = base + (3 if len(slot) == 1 else 0)  # a piece nothing else can replace
            if all(n in self.after for n in slot):
                prio -= 3  # finishers that only matter once the mana is infinite: last
            out.append((slot, prio))
        return out


@dataclass
class Online:
    name: str
    section_cards: set
    count: int
    with_commander: bool = False

    @property
    def deploy(self):
        return self.section_cards

    def cards(self):
        return set(self.section_cards)

    def check(self, g):
        if self.with_commander and g.cmd_in_zone:
            return False
        return sum(1 for n in self.section_cards if g.on_bf(n)) >= self.count

    def why(self, g):
        if self.with_commander and g.cmd_in_zone:
            return "commander not cast"
        return f"{sum(1 for n in self.section_cards if g.on_bf(n))} of {self.count} on the battlefield"

    def missing(self, g):
        if self.check(g):
            return []
        return [([n for n in self.section_cards if not g.on_bf(n)], 5)]


@dataclass
class AnyOf:
    name: str
    of: list

    def cards(self):
        return set()

    def check(self, g):
        return any(n in g.reached for n in self.of)


def load(path, deck):
    """Goals from decks/<deck>.goals.json; without one, just 'commander castable'."""
    p = pathlib.Path(path).with_suffix(".goals.json")
    if not p.exists():
        return [Castable(deck.commander)], None
    spec = json.loads(p.read_text())
    sub = lambda n: deck.commander if n == "$commander" else n
    goals = []
    for g in spec["goals"]:
        t = g["type"]
        if t == "castable":
            goals.append(Castable(sub(g["card"]), g.get("name", "")))
        elif t == "combo":
            goals.append(Combo(g["name"], [[sub(n) for n in s] for s in g["slots"]], set(g.get("after", [])),
                               set(g.get("deploy", [])), g.get("activation", ""), g.get("rock_mana", 0),
                               g.get("starter"), g.get("win", False)))
        elif t == "online":
            goals.append(Online(g["name"], set(deck.sections[g["section"]]), g["count"],
                                g.get("with_commander", False)))
        elif t == "any":
            goals.append(AnyOf(g["name"], g["of"]))
        else:
            raise ValueError(f"unknown goal type {t}")
    names = {n for g in goals for n in g.cards()}
    unknown = names - set(deck.cards)
    if unknown:
        raise ValueError(f"goals name cards not in the deck: {sorted(unknown)}")
    return goals, p
