"""Run many games and summarise when each goal was reached."""
import collections, random, statistics

from .engine import Config, Game


def simulate(deck, goals, games, cfg, seed=1):
    deck.goal_cards = set().union(*(g.cards() for g in goals))
    out = {}
    for on_play in (True, False):
        turns = {g.name: [] for g in goals}
        whys = {g.name: collections.Counter() for g in goals}
        for i in range(games):
            rng = random.Random(f"{seed}-{i}-{on_play}")
            game = Game(deck, on_play, rng, cfg, goals)
            reached = game.play()
            for g in goals:
                turns[g.name].append(reached.get(g.name, 99))
                if g.name not in reached and hasattr(g, "why"):
                    whys[g.name][g.why(game)] += 1
        out[on_play] = turns
        out[("why", on_play)] = whys
    return out


def report(deck, goals, res, cfg, games):
    lines = [f"Deck: {deck.path} · commander {deck.commander} · {games:,} games each"
             + (" · compat mode (mana_sim's simplifications)" if cfg.compat else "")]
    for g in goals:
        lines.append(f"{g.name}")
        for on_play in (True, False):
            ts = res[on_play][g.name]
            cum = [100 * sum(1 for t in ts if t <= k) / len(ts) for k in range(1, cfg.max_turn + 1)]
            med = statistics.median(ts)
            lines.append(f"  {'on the play' if on_play else 'on the draw'}: "
                         + " · ".join(f"T{k} {c:.0f}%" for k, c in enumerate(cum, 1))
                         + (f"  (median T{med:g})" if med < 99 else "  (median: not reached)"))
        why = res[("why", True)][g.name]
        if why:
            n = sum(why.values())
            lines.append(f"  missed by T{cfg.max_turn} on the play ({100 * n / games:.0f}%): "
                         + "; ".join(f"{r} {100 * k / n:.0f}%" for r, k in why.most_common(4)))
    return "\n".join(lines)
