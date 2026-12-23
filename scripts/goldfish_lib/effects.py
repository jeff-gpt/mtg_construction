"""Non-mana effects a goldfish needs: tutors, card draw, draw engines and cost modifiers.

Parsed from rules text, with overrides.json for cards whose text doesn't parse (`effects` key).
Unparsed effects are simply absent: the card is then only a body that can be cast.
"""
import re
from dataclasses import dataclass, field

TYPE_WORDS = ("artifact", "enchantment", "instant", "sorcery", "creature", "planeswalker", "land", "battle")
NUM = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}


@dataclass
class Tutor:
    types: tuple = ()          # any of these card types; empty = any card
    mv_max: int = None
    dest: str = "hand"         # hand | top | battlefield
    when: str = "cast"         # cast (instants, sorceries) | etb (permanents)
    excludes: tuple = ()       # e.g. ("creature", "land") for "noncreature, nonland"

    def finds(self, card):
        if card.is_("Land") and "land" not in self.types:
            return False
        if self.types and not any(card.is_(t.capitalize()) for t in self.types):
            return False
        if any(card.is_(t.capitalize()) for t in self.excludes):
            return False
        return self.mv_max is None or card.cmc <= self.mv_max


@dataclass
class Draw:
    draw: int = 1              # cards put into hand
    look: int = 1              # cards seen to choose them from (>= draw)
    when: str = "cast"


@dataclass
class EngineEffect:
    kind: str                  # opp_spell | opp_noncreature | opp_first_noncreature | opp_draw_treasure | upkeep | ring | necro | top
    n: int = 1


@dataclass
class CostMod:
    who: str                   # you | all | opp
    match: str                 # a colour letter, a card type, "noncreature", or "" (every spell)
    delta: int


@dataclass
class Effects:
    tutor: Tutor = None
    draw: Draw = None
    engines: list = field(default_factory=list)
    cost_mods: list = field(default_factory=list)


def _own_text(card):
    return re.sub(r'\([^)]*\)|"[^"]*"', "", card.oracle)


def parse(card, override=None):
    e = Effects()
    if card.is_("Land"):
        return e
    o = _own_text(card)
    lo = o.lower()
    permanent = not (card.is_("Instant") or card.is_("Sorcery"))
    when = "etb" if permanent else "cast"

    # tutors (not land searches: those are fetches and ramp)
    m = re.search(r"search your library for (?:an?|up to one) ((?:[\w,-]+ )*?)cards?"
                  r"(?: with mana value (\d+) or less)?([^.]*\.[^.]*\.?)", lo)
    if m and "land" not in m.group(1):
        words = m.group(1).replace(",", " ").split()
        types = tuple(w for w in words if w in TYPE_WORDS)
        excl = tuple(w[3:] for w in words if w.startswith("non") and w[3:] in TYPE_WORDS)
        tail = m.group(3)
        dest = "top" if "on top" in tail else "battlefield" if "onto the battlefield" in tail else "hand"
        if not permanent or re.search(r"when (this|\w+)[^.]*enters", lo):
            e.tutor = Tutor(types, int(m.group(2)) if m.group(2) else None, dest, when, excl)

    # card draw from casting or entering (not triggered engines)
    if not permanent or re.search(r"when [^.]*enters[^.]*draw", lo):
        look = 0
        if m2 := re.search(r"look at the top (\w+) cards", lo):
            look = NUM.get(m2.group(1), 0)
        if m2 := re.search(r"scry (\d)", lo):
            look = int(m2.group(1))
        draws = [NUM.get(x, 0) for x in re.findall(r"\bdraw (a|one|two|three|four|five) cards?", lo)]
        if m2 := re.search(r"put (\w+) of them into your hand", lo):
            e.draw = Draw(NUM.get(m2.group(1), 1), max(look, 1), when)
        elif draws:
            n = sum(draws)
            if m3 := re.search(r"then put (\w+) cards from your hand on top", lo):  # Brainstorm
                keep = n - NUM.get(m3.group(1), 0)
                e.draw = Draw(keep, n, when)
            elif "scry" in lo:
                e.draw = Draw(n, look + n, when)
            else:
                e.draw = Draw(n, max(look, n), when)

    # draw engines
    if re.search(r"whenever an opponent casts their first noncreature spell", lo) and "draw a card" in lo:
        e.engines.append(EngineEffect("opp_first_noncreature"))
    elif re.search(r"whenever an opponent casts a noncreature spell", lo) and "draw a card" in lo:
        e.engines.append(EngineEffect("opp_noncreature"))
    elif re.search(r"whenever an opponent casts a spell", lo) and "draw a card" in lo:
        e.engines.append(EngineEffect("opp_spell"))
    if re.search(r"whenever an opponent draws a card", lo) and "treasure" in lo:
        e.engines.append(EngineEffect("opp_draw_treasure"))
    if re.search(r"at the beginning of your upkeep, you draw (a|one|two) cards?", lo):
        e.engines.append(EngineEffect("upkeep", NUM[re.search(r"you draw (a|one|two)", lo).group(1)]))

    # cost modifiers
    for who_word, n in re.findall(r"(\w+) spells you cast cost \{(\d)\} less", o, re.I):
        e.cost_mods.append(CostMod("you", _match(who_word), -int(n)))
    for m3 in re.finditer(r"(?:^|\n|\. )(\w+ )?spells cost \{(\d)\} more", o, re.I):
        e.cost_mods.append(CostMod("all", _match((m3.group(1) or "").strip()), int(m3.group(2))))

    if override:
        for k, v in override.items():
            if k == "tutor":
                e.tutor = Tutor(**v) if v else None
            elif k == "draw":
                e.draw = Draw(**v) if v else None
            elif k == "engines":
                e.engines = [EngineEffect(**x) for x in v]
    return e


def _match(word):
    w = word.lower()
    colours = {"white": "W", "blue": "U", "black": "B", "red": "R", "green": "G"}
    if w in colours:
        return colours[w]
    return w  # "noncreature", "artifact", "creature", "" ...


def mod_applies(mod, card):
    m = mod.match
    if not m:
        return True
    if m in "WUBRG" and len(m) == 1:
        return m in card.colours
    if m == "noncreature":
        return not card.is_("Creature")
    return card.is_(m.capitalize())
