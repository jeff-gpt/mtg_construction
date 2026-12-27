#!/usr/bin/env python3
"""Convert a decks/*.txt list to Archidekt's import format.

Each "# Section" heading becomes an Archidekt category, e.g.
"1x Sol Ring [Ramp]". The card under "# Commander" goes to
"[Commander{top}]" so Archidekt sets it as the commander.

Usage: python3 scripts/to_archidekt.py decks/<deck>.txt > out.txt
"""
import re
import sys


def convert(path):
    category = None
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            name = line.lstrip("#").strip()
            name = re.sub(r"\s*\(\d+\)$", "", name)  # drop "(10)" counts
            name = name.split(":")[0].strip()        # "Win plan: ..." -> "Win plan"
            category = name.replace(",", "")         # commas split categories
            continue
        m = re.match(r"(\d+)x?\s+(.+)", line)
        if not m:
            continue
        qty, card = m.groups()
        # Scryfall marks some foil-only printings with a star ("67★");
        # Archidekt's importer doesn't accept it, so use its foil tag.
        card = re.sub(r"\) (\S+?)★$", r") \1 *F*", card)
        if category == "Commander":
            tag = "[Commander{top}]"
        elif category:
            tag = f"[{category}]"
        else:
            tag = ""
        out.append(f"{qty}x {card} {tag}".rstrip())
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    sys.stdout.write(convert(sys.argv[1]))
