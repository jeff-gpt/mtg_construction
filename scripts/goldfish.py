#!/usr/bin/env python3
"""Goldfish a Commander deck: when does it reach each goal, against opponents who do nothing?

usage: /usr/bin/python3 scripts/goldfish.py decks/<deck>.txt [--games N] [--trace] [--compat] [--seed S]

See scripts/goldfish_lib/README.md for the design and phase plan.
"""
import argparse, pathlib, random, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from goldfish_lib.deck import load
from goldfish_lib.engine import Config, Game
from goldfish_lib import goals as G
from goldfish_lib.run import report, simulate


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("--games", type=int, default=20000)
    ap.add_argument("--max-turn", type=int, default=8)
    ap.add_argument("--seed", default="1")
    ap.add_argument("--trace", action="store_true", help="print one game, step by step")
    ap.add_argument("--draw", action="store_true", help="with --trace: on the draw")
    ap.add_argument("--compat", action="store_true", help="mimic mana_sim.py (regression check)")
    ap.add_argument("--opp-pays", action="store_true", help="opponents pay for Rhystic Study, Smothering Tithe...")
    a = ap.parse_args()
    deck = load(a.deck)
    if a.compat:
        goals, gpath = [G.Castable(deck.commander)], None
    else:
        goals, gpath = G.load(a.deck, deck)
    cfg = Config(max_turn=a.max_turn, compat=a.compat, trace=a.trace, opp_pays=a.opp_pays)
    if a.trace:
        deck.goal_cards = set().union(*(g.cards() for g in goals))
        g = Game(deck, not a.draw, random.Random(a.seed), cfg, goals)
        print(g.play()); print("\n".join(g.log)); return
    if gpath:
        print(f"Goals: {gpath}")
    print(report(deck, goals, simulate(deck, goals, a.games, cfg, a.seed), cfg, a.games))


if __name__ == "__main__":
    main()
