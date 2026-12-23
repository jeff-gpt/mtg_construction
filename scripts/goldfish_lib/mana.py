"""Mana costs and paying them from a pool of coloured units.

A *unit* is one mana: a frozenset of the colours it can be (W U B R G, or C for colourless).
"Any colour" is WUBRG. Generic costs take any unit; a {C} pip needs a unit that can be C.
"""
import re
from dataclasses import dataclass, field

COLOURS = "WUBRG"
ANY = frozenset(COLOURS)
C = frozenset("C")


@dataclass(frozen=True)
class Cost:
    pips: tuple = ()     # each a frozenset of acceptable colours (hybrid = two colours)
    generic: int = 0
    x: int = 0           # number of {X} symbols (paid as 0 unless the goal says otherwise)

    @property
    def total(self):
        return len(self.pips) + self.generic

    def colours(self):
        out = set()
        for p in self.pips:
            out |= p - C
        return out

    def plus(self, n):
        """Generic cost changed by n (taxes positive, discounts negative); never below 0."""
        return Cost(self.pips, max(0, self.generic + n), self.x)


def parse_cost(s):
    pips, generic, x = [], 0, 0
    for sym in re.findall(r"\{([^}]+)\}", s or ""):
        if sym.isdigit():
            generic += int(sym)
        elif sym == "X":
            x += 1
        elif sym in COLOURS or sym == "C":
            pips.append(frozenset(sym))
        elif "/P" in sym:
            continue  # Phyrexian: a goldfish pays 2 life
        elif re.fullmatch(r"2/[WUBRG]", sym):
            pips.append(frozenset(sym[-1]))  # pay the coloured half
        elif re.fullmatch(r"[WUBRG]/[WUBRG]", sym):
            pips.append(frozenset(sym.split("/")))
        # {S} (snow) and anything else: ignored
    return Cost(tuple(pips), generic, x)


def pay(units, cost):
    """Choose which units pay `cost`.

    units: list of (colours, weight). Lower weight is spent first (weight marks one-shot or
    valuable mana). Returns the list of indices used, or None if the cost can't be paid.
    """
    if len(units) < cost.total:
        return None
    order = sorted(range(len(units)), key=lambda i: (units[i][1], len(units[i][0])))
    pips = sorted(cost.pips, key=lambda p: sum(1 for u, _ in units if u & p))
    match = {}  # unit index -> pip index

    def try_pip(pi, seen):
        for ui in order:
            if ui in seen or not (units[ui][0] & pips[pi]):
                continue
            seen.add(ui)
            if ui not in match or try_pip(match[ui], seen):
                match[ui] = pi
                return True
        return False

    for pi in range(len(pips)):
        if not try_pip(pi, set()):
            return None
    rest = [i for i in order if i not in match]
    if len(rest) < cost.generic:
        return None
    return list(match) + rest[:cost.generic]
