"""Load a decklist (deck_check format) into card models."""
import pathlib, sys
from dataclasses import dataclass, field

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import deck_check  # noqa: E402

from .cards import build  # noqa: E402


@dataclass
class Deck:
    path: str
    commander: str
    ident: str
    cards: dict                     # name -> Card
    library: list                   # the 99, with repeats for basics
    sections: dict                  # section -> [names]
    goal_cards: set = field(default_factory=set)


def load(path):
    rows = deck_check.parse(path)
    db = deck_check.fetch({n for _, _, n in rows})
    commander = next(n for s, _, n in rows if s == "Commander")
    ident = "".join(c for c in "WUBRG" if c in db[commander]["ci"])
    cards = {n: build(db[n], ident) for _, _, n in rows}
    library, sections = [], {}
    for s, q, n in rows:
        sections.setdefault(s, []).append(n)
        if s != "Commander":
            library += [n] * q
    return Deck(path, commander, ident, cards, library, sections)
