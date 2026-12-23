"""The goldfish engine: one game of a Commander deck against opponents who do nothing.

Opponents don't interact. They take turns, draw, and cast `opp_spells` spells a turn, which
matters only for your engines (Rhystic Study, Smothering Tithe...); with `opp_pays` off they never
pay. The play policy is greedy and readable (Game.main_phase); `trace` prints each decision.
"""
from dataclasses import dataclass

from .cards import Card, ManaModel
from .effects import Effects, mod_applies
from .mana import ANY, C, Cost, pay

BASIC_TYPES = ("Plains", "Island", "Swamp", "Mountain", "Forest")
ONESHOT_WEIGHT = 5  # spend one-shot mana last


@dataclass
class Config:
    free_mulligan: bool = True     # Commander's free first mulligan
    max_turn: int = 8
    compat: bool = False           # mimic mana_sim.py's simplifications (regression check); lands and rocks only
    trace: bool = False
    opponents: int = 3
    opp_spells: float = 1.0        # spells each opponent casts per turn
    opp_noncreature: float = 0.6   # share of those that are noncreature
    opp_pays: bool = False         # do opponents pay for Rhystic Study, Smothering Tithe...?
    cast_commander: bool = True


@dataclass
class Perm:
    card: object
    tapped: bool = False
    sick: bool = False
    used: bool = False             # a one-shot that has been used (stays, tapped)
    lore: int = 0                  # Urza's Saga
    luck: bool = False             # Gemstone Caverns
    imprint: frozenset = None      # Chrome Mox
    counters: int = 0              # The One Ring burden, Mystic Remora age


TREASURE = Card("Treasure", "Token Artifact — Treasure", Cost(), 0, "", has_cost=False,
                mana=ManaModel([ANY], oneshot=True, sac=True), fx=Effects())


class Game:
    def __init__(self, deck, on_play, rng, cfg, goals):
        self.d, self.on_play, self.rng, self.cfg, self.goals = deck, on_play, rng, cfg, goals
        self.lib = list(deck.library)
        self.rng.shuffle(self.lib)
        self.hand, self.bf, self.pool, self.gy = [], [], [], []
        self.cmd_in_zone = True
        self.turn, self.land_played = 0, False
        self.reached = {}
        self.log = []
        self.muted = False

    # ---------- helpers ----------
    def say(self, msg):
        if self.cfg.trace and not self.muted:
            self.log.append(f"T{self.turn}: {msg}")

    def card(self, n):
        return TREASURE if n == "Treasure" else self.d.cards[n]

    def draw(self, k=1):
        for _ in range(k):
            if self.lib:
                self.hand.append(self.lib.pop(0))

    def lands_bf(self):
        return [p for p in self.bf if p.card.land and not p.used]

    def land_types_bf(self):
        out = set()
        for p in self.lands_bf():
            out |= set(p.card.subtypes)
        return out

    def on_bf(self, name):
        return any(p.card.name == name for p in self.bf if not (p.used and p.card.land))

    # ---------- what the deck wants (from its goals) ----------
    def missing(self):
        """Card names that would complete an unmet goal, with a priority (higher = more wanted)."""
        want = {}
        for g in self.goals:
            if g.name in self.reached or not hasattr(g, "missing"):
                continue
            for names, prio in g.missing(self):
                for n in names:
                    want[n] = max(want.get(n, 0), prio)
        return want

    def need(self, n, want):
        """How much the deck wants card n right now (for tutoring, digging, keeping)."""
        if n in want:
            return 100 + want[n]
        c = self.card(n)
        lands = len(self.lands_bf()) + sum(1 for x in self.hand if self.card(x).land)
        if c.land:
            return 60 if lands < 4 else 25 if lands < 6 else 1
        if c.mana:
            return 45 if self.capacity() < 6 else 5
        if c.fx.tutor and want:
            return 50
        if n in self.d.goal_cards:
            return 35
        if c.fx.engines or c.fx.draw:
            return 20
        return 10 - min(c.cmc, 9)

    # ---------- mulligan ----------
    def mana_count(self, hand):
        lands = sum(1 for n in hand if self.card(n).land)
        fast = sum(1 for n in hand if self.card(n).mana and self.card(n).cmc == 0)
        return lands, fast

    def keep(self, hand):
        lands, fast = self.mana_count(hand)
        if self.cfg.compat:
            return 2 <= lands <= 5
        return lands >= 1 and 2 <= lands + fast <= 5

    def mulligan(self):
        if self.cfg.compat:  # mana_sim: one free redraw if not 2-5 lands, then keep
            self.draw(7)
            if not self.keep(self.hand):
                self.lib += self.hand; self.hand = []; self.rng.shuffle(self.lib); self.draw(7)
            return
        bottom = 0
        for attempt in range(5):
            self.draw(7)
            if self.keep(self.hand) or attempt == 4:
                break
            self.say(f"mulligan: {', '.join(self.hand)}")
            self.lib += self.hand; self.hand = []; self.rng.shuffle(self.lib)
            if attempt > 0 or not self.cfg.free_mulligan:
                bottom += 1
        want = self.missing()
        for _ in range(bottom):  # London: put the least wanted cards on the bottom
            pick = min(self.hand, key=lambda n: self.need(n, want))
            self.hand.remove(pick); self.lib.append(pick)
        self.say(f"keep {len(self.hand)}: {', '.join(self.hand)}")

    # ---------- mana ----------
    def perm_units(self, p):
        """Units this permanent can make right now (None if it can't)."""
        c = p.card
        if p.tapped or p.used:
            return None
        if c.land:
            if c.land.special == "fetch":
                return [frozenset(self.d.ident) or C]  # compat only: real fetches are sacrificed on entry
            if c.land.special == "caverns" and p.luck:
                return [frozenset(self.d.ident) or C]
            return list(c.land.units)
        m = c.mana
        if not m or (m.sick and p.sick):
            return None
        if m.condition == "metalcraft" and sum(1 for q in self.bf if q.card.is_("Artifact")) < 3:
            return None
        if m.condition == "amber":
            if self.cfg.compat:
                return None  # mana_sim left Mox Amber out
            cols = set()
            for q in self.bf:
                if "Legendary" in q.card.types and (q.card.is_("Creature") or q.card.is_("Planeswalker")):
                    cols |= q.card.colours
            return [frozenset(cols)] if cols else None
        if m.condition == "imprint":
            if self.cfg.compat:
                return [frozenset(self.d.ident)]  # mana_sim: any colour, no imprint needed
            return [p.imprint] if p.imprint else None
        return list(m.units)

    def capacity(self, extra=()):
        """Mana the nonland permanents could make if all were untapped (what an untap combo reuses)."""
        n = 0
        for p in self.bf:
            m = p.card.mana
            if p.card.land or not m or m.sac:
                continue
            saved = (p.tapped, p.used)
            p.tapped = p.used = False
            us = self.perm_units(p)
            p.tapped, p.used = saved
            n += len(us or [])
        for x in extra:
            m = self.card(x).mana
            if m and not m.sac and not m.condition:
                n += len(m.units)
        return n

    def available(self, include_oneshot=True):
        """(unit, weight, source) for every mana unit available now: floating pool, then sources."""
        out = [(u, 0, None) for u in self.pool]
        for p in self.bf:
            us = self.perm_units(p)
            if us is None:
                continue
            w = ONESHOT_WEIGHT if (p.card.mana and p.card.mana.oneshot) else 0
            if w and not include_oneshot:
                continue
            out += [(u, w, p) for u in us]
        return out

    def spend(self, cost, include_oneshot=True):
        """Pay a cost if possible, tapping sources; unused mana from a tapped source floats."""
        av = self.available(include_oneshot)
        idx = pay([(u, w) for u, w, _ in av], cost)
        if idx is None:
            return False
        used = set(idx)
        tapped = {id(av[i][2]): av[i][2] for i in used if av[i][2] is not None}
        new_pool = [av[i][0] for i in range(len(av)) if av[i][2] is None and i not in used]
        for p in tapped.values():
            if p.card.mana and p.card.mana.sac:
                self.bf.remove(p)
            elif p.card.mana and p.card.mana.oneshot:
                p.used = True
            else:
                p.tapped = True
            new_pool += [av[i][0] for i in range(len(av)) if av[i][2] is p and i not in used]
        self.pool = new_pool
        return True

    def can_pay(self, cost, extra=()):
        av = [(u, w) for u, w, _ in self.available()] + list(extra)
        return pay(av, cost) is not None

    def cost_of(self, n):
        """n's cost after the cost modifiers on the battlefield."""
        c = self.card(n)
        delta = 0
        for p in self.bf:
            for m in p.card.fx.cost_mods if p.card.fx else ():
                if m.who in ("you", "all") and mod_applies(m, c):
                    delta += m.delta
        return c.cost.plus(delta)

    def snapshot(self):
        return (list(self.hand), list(self.bf), [(p, p.tapped, p.used, p.imprint) for p in self.bf],
                list(self.pool), list(self.lib), self.cmd_in_zone, list(self.gy))

    def restore(self, snap):
        hand, bf, states, pool, lib, cz, gy = snap
        self.hand, self.bf, self.pool, self.lib, self.cmd_in_zone, self.gy = hand, bf, pool, lib, cz, gy
        for p, t, u, i in states:
            p.tapped, p.used, p.imprint = t, u, i

    def burst(self):
        """Cast the one-shot mana in hand (Lotus Petal; Mana Vault and Grim Monolith if affordable),
        for a check that will be rolled back."""
        for n in sorted([x for x in self.hand if self.card(x).mana and self.card(x).mana.oneshot],
                        key=lambda x: self.card(x).cost.total):
            if self.cfg.compat and n == "Grim Monolith":
                continue
            if n in self.hand:
                self.cast(n, include_oneshot=True)

    def try_with_burst(self, fn):
        """fn(game) -> bool, tried now, then again with one-shot mana from hand; state restored."""
        snap, self.muted = self.snapshot(), True
        try:
            ok = fn(self)
            if not ok:
                self.burst()
                ok = fn(self)
        finally:
            self.restore(snap); self.muted = False
        return ok

    # ---------- lands ----------
    def play_land(self):
        opts = [n for n in self.hand if self.card(n).land]
        if not opts or self.land_played:
            return
        def score(n):
            L = self.card(n).land
            untapped = not self.enters_tapped(n)
            width = max((len(u - C) for u in L.units), default=0) if L.units else 5
            return (untapped, L.special == "fetch", width, -sum(1 for x in self.hand if x == n))
        n = max(opts, key=score)
        self.hand.remove(n); self.land_played = True
        self.put_land(n)

    def enters_tapped(self, n):
        L = self.card(n).land
        if self.cfg.compat and L.etb in ("slow", "fast", "reveal"):
            return L.etb != "fast"  # mana_sim read these as "enters tapped"
        if L.etb == "tapped":
            return True
        if L.etb == "check":
            if self.cfg.compat:  # mana_sim: any basic type, or any any-colour land, satisfies it
                return not any(set(BASIC_TYPES) & set(q.card.subtypes) or q.card.land.special == "fetch"
                               or any(u == frozenset(self.d.ident) for u in q.card.land.units)
                               for q in self.lands_bf())
            return not (set(L.etb_types) & self.land_types_bf())
        if L.etb == "slow":
            return len(self.lands_bf()) < 2
        if L.etb == "fast":
            return len(self.lands_bf()) > 2
        if L.etb == "reveal":
            return not any(set(L.etb_types) & set(self.card(x).subtypes) for x in self.hand)
        return False

    def put_land(self, n):
        L = self.card(n).land
        if L.special == "fetch" and not self.cfg.compat:
            target = self.fetch_target(L.fetch_types)
            self.gy.append(n)
            if target:
                self.lib.remove(target); self.rng.shuffle(self.lib)
                tapped = L.etb == "tapped" or self.card(target).land.etb == "tapped"
                self.bf.append(Perm(self.card(target), tapped=tapped))
                self.say(f"land {n} -> fetch {target}")
            return
        p = Perm(self.card(n), tapped=self.enters_tapped(n))
        if L.special == "saga":
            p.lore = 1
        self.bf.append(p)
        self.say(f"land {n}{' (tapped)' if p.tapped else ''}")

    def fetch_target(self, types):
        cands = []
        for x in set(self.lib):
            c = self.card(x)
            if not c.land:
                continue
            ok = "Basic" in c.types if types == ("basic",) else bool(set(types) & set(c.subtypes))
            if ok:
                width = max(len(u - C) for u in c.land.units)
                cands.append((c.land.etb != "tapped", width, x))
        return max(cands)[2] if cands else None

    # ---------- casting ----------
    def castable(self, n):
        return self.can_pay(self.cost_of(n))

    def cast(self, n, include_oneshot=False, from_zone="hand"):
        """Cast n if affordable: pay, move it, apply its on-cast/ETB effects. Returns True if cast."""
        c = self.card(n)
        m = c.mana
        if m and m.condition == "discard_land" and not [x for x in self.hand if x != n and self.card(x).land]:
            return False
        if not self.spend(self.cost_of(n), include_oneshot):
            return False
        if from_zone == "command":
            self.cmd_in_zone = False
        else:
            self.hand.remove(n)
        note = ""
        if c.is_("Instant") or c.is_("Sorcery"):
            self.gy.append(n)
        else:
            p = Perm(c, sick=c.is_("Creature"))
            if m and m.condition == "discard_land":
                land = min((x for x in self.hand if self.card(x).land),
                           key=lambda x: max(len(u - C) for u in self.card(x).land.units or [ANY]))
                self.hand.remove(land); self.gy.append(land)
            if m and m.condition == "imprint":
                choices = [x for x in self.hand if not self.card(x).land and not self.card(x).is_("Artifact")
                           and self.card(x).colours & set(self.d.ident) and x not in self.d.goal_cards]
                if choices:
                    want = self.missing()
                    pick = min(choices, key=lambda x: self.need(x, want))
                    self.hand.remove(pick)
                    p.imprint = frozenset(self.card(pick).colours & set(self.d.ident))
                    note = f", imprinting {pick}"
            self.bf.append(p)
        self.say(f"cast {n}{note}")
        self.resolve(c)
        return True

    def resolve(self, c):
        fx = c.fx
        if not fx:
            return
        if fx.tutor:
            self.tutor(fx.tutor, c.name)
        if fx.draw:
            self.dig(fx.draw.look, fx.draw.draw, c.name)

    def tutor(self, t, source):
        want = self.missing()
        cands = [x for x in set(self.lib) if t.finds(self.card(x))]
        if not cands:
            return
        pick = max(cands, key=lambda x: (self.need(x, want), -self.card(x).cmc))
        self.lib.remove(pick); self.rng.shuffle(self.lib)
        if t.dest == "top":
            self.lib.insert(0, pick)
        elif t.dest == "battlefield":
            self.bf.append(Perm(self.card(pick), sick=self.card(pick).is_("Creature")))
        else:
            self.hand.append(pick)
        self.say(f"  {source} finds {pick} ({t.dest}; wanted {self.need(pick, want)}"
                 f"{'' if pick in want else ', no goal piece findable'})")

    def dig(self, look, take, source):
        want = self.missing()
        seen = self.lib[:look]
        best = sorted(seen, key=lambda x: -self.need(x, want))[:take]
        for x in best:
            self.lib.remove(x); self.hand.append(x)
        for x in [x for x in seen if x not in best]:  # the rest to the bottom (close enough for Ponder)
            self.lib.remove(x); self.lib.append(x)
        self.say(f"  {source}: sees {len(seen)}, takes {', '.join(best)}")

    # ---------- turn structure ----------
    def untap(self):
        for p in self.bf:
            if not (p.card.mana and p.card.mana.oneshot):
                p.tapped = False
            p.sick = False
        self.pool = []

    def engines(self, p):
        return p.card.fx.engines if p.card.fx else ()

    def upkeep(self):
        for p in list(self.bf):
            if "Cumulative upkeep {1}" in p.card.oracle:  # Mystic Remora: pay 1, then 2; let it go after
                p.counters += 1
                if p.counters > 2 or not self.spend(Cost(generic=p.counters)):
                    self.bf.remove(p); self.gy.append(p.card.name)
                    self.say(f"{p.card.name} goes (cumulative upkeep)")
                    continue
            for e in self.engines(p):
                if e.kind == "upkeep":
                    self.draw(e.n); self.say(f"  {p.card.name}: draw {e.n}")
                elif e.kind == "top":  # arrange the top cards: most wanted first
                    want = self.missing()
                    self.lib[:e.n] = sorted(self.lib[:e.n], key=lambda x: -self.need(x, want))

    def saga_step(self):
        for p in list(self.bf):
            if p.card.land and p.card.land.special == "saga" and not p.used:
                p.lore += 1
                if p.lore >= 3 and not self.cfg.compat:  # mana_sim kept the Saga as a C land
                    self.saga_fetch()
                    us = self.perm_units(p)  # tap it in response to chapter III, then it's sacrificed
                    if us:
                        self.pool += us
                    p.used = True

    def saga_fetch(self):
        def exact_0_or_1(c):  # actual mana cost {0} or {1}: no coloured pips, no X (Scryfall ruling)
            return c.is_("Artifact") and c.cmc <= 1 and not c.cost.pips and not c.cost.x and c.has_cost
        want = self.missing()
        cands = [x for x in set(self.lib) if exact_0_or_1(self.card(x))]
        if not cands:
            return
        pick = max(cands, key=lambda x: (self.need(x, want), bool(self.card(x).mana)))
        m = self.card(pick).mana
        if m and m.condition == "discard_land" and not any(self.card(x).land for x in self.hand):
            return
        self.lib.remove(pick); self.rng.shuffle(self.lib)
        p = Perm(self.card(pick))
        if m and m.condition == "imprint":
            choices = [x for x in self.hand if not self.card(x).land and self.card(x).colours & set(self.d.ident)]
            if choices:
                pk = max(choices, key=lambda x: self.card(x).cmc)
                self.hand.remove(pk); p.imprint = frozenset(self.card(pk).colours & set(self.d.ident))
        self.bf.append(p)
        self.say(f"Saga chapter III: {pick}")

    def check_goals(self):
        for g in self.goals:
            if g.name not in self.reached and g.check(self):
                self.reached[g.name] = self.turn
                self.say(f"GOAL {g.name}")

    def mana_cards(self, oneshot):
        return [x for x in self.hand if self.card(x).mana and self.card(x).mana.oneshot == oneshot]

    def deployable(self):
        """Permanents worth casting ahead of time: the goals' deploy lists (pieces that work alone)."""
        out = set()
        for g in self.goals:
            out |= getattr(g, "deploy", set())
        return out

    def cast_each(self, names):
        for n in sorted(names, key=lambda x: self.cost_of(x).total):
            if n in self.hand:
                self.cast(n)

    def main_phase(self):
        cfg = self.cfg
        # 1. land drop, then free mana (Mox Diamond only with a spare land)
        self.play_land()
        for n in sorted([x for x in self.mana_cards(False) if self.card(x).cost.total == 0],
                        key=lambda x: self.card(x).mana.condition):
            if n in self.hand:
                self.cast(n)
        # 2. rocks that pay for themselves this turn (Sol Ring); tap The One Ring
        if not cfg.compat:
            self.cast_each([x for x in self.mana_cards(False) if not self.card(x).mana.sick
                            and 0 < self.card(x).cost.total < len(self.card(x).mana.units)])
            for p in self.bf:
                if any(e.kind == "ring" for e in self.engines(p)) and not p.tapped:
                    p.tapped = True; p.counters += 1; self.draw(p.counters)
                    self.say(f"  The One Ring: draw {p.counters}")
        self.check_goals()
        if cfg.compat:  # lands and rocks only, as mana_sim
            self.cast_each([x for x in self.mana_cards(False) if self.card(x).cost.total > 0])
            return
        # 3. the commander, as soon as it's castable
        if cfg.cast_commander and self.cmd_in_zone and self.castable(self.d.commander):
            self.cast(self.d.commander, from_zone="command")
        # 4. ramp: the rest of the repeatable rocks, cheapest first, without spending one-shot mana
        self.cast_each([x for x in self.mana_cards(False) if self.card(x).cost.total > 0])
        # 5. tutor for the most wanted missing piece (to hand before to top, then cheapest)
        want = self.missing()
        if want:
            libset = set(self.lib)
            tutors = [x for x in self.hand if self.card(x).fx.tutor and self.card(x) and
                      any(w in libset and self.card(x).fx.tutor.finds(self.card(w)) for w in want)]
            tutors.sort(key=lambda x: (self.card(x).fx.tutor.dest != "hand", self.cost_of(x).total))
            for n in tutors[:1]:
                self.cast(n)
        self.check_goals()
        # 6. deploy: permanents the goals ask for, then draw engines
        self.cast_each([x for x in self.hand if x in self.deployable()])
        self.cast_each([x for x in self.hand if self.card(x).fx.engines and not self.card(x).land])
        # 7. card draw with what's left
        self.cast_each([x for x in self.hand if self.card(x).fx.draw])
        # 8. one-shot rocks that cost mana: cast with spare mana, hold untapped
        self.cast_each([x for x in self.mana_cards(True) if self.card(x).cost.total > 0])
        self.check_goals()

    def opponents_turns(self):
        """Each opponent draws, then casts spells; your engines trigger."""
        if self.cfg.opp_pays:
            return
        for _ in range(self.cfg.opponents):
            for p in list(self.bf):
                if any(e.kind == "opp_draw_treasure" for e in self.engines(p)):
                    self.bf.append(Perm(TREASURE))
            spells = int(self.cfg.opp_spells) + (self.rng.random() < self.cfg.opp_spells % 1)
            first_nc = True
            for _ in range(spells):
                nc = self.rng.random() < self.cfg.opp_noncreature
                for p in self.bf:
                    for e in self.engines(p):
                        if e.kind == "opp_spell" or (e.kind == "opp_noncreature" and nc) \
                                or (e.kind == "opp_first_noncreature" and nc and first_nc):
                            self.draw(1)
                if nc:
                    first_nc = False

    def end_step(self):
        for p in self.bf:
            for e in self.engines(p):
                if e.kind == "necro":
                    self.draw(e.n); self.say(f"  Necropotence: {e.n} cards")
        while len(self.hand) > 7:  # discard to hand size: the least wanted card
            want = self.missing()
            self.hand.remove(min(self.hand, key=lambda n: self.need(n, want)))

    def play(self):
        self.mulligan()
        caverns = [n for n in self.hand if self.card(n).land and self.card(n).land.special == "caverns"]
        if caverns and not self.on_play:
            self.hand.remove(caverns[0])
            self.bf.append(Perm(self.card(caverns[0]), luck=True))
            if self.hand:
                want = self.missing()
                self.hand.remove(min(self.hand, key=lambda n: self.need(n, want)))
            self.say("Gemstone Caverns starts on the battlefield")
        for t in range(1, self.cfg.max_turn + 1):
            self.turn, self.land_played = t, False
            self.untap()
            if not self.cfg.compat:
                self.upkeep()
            skip_draw = any(e.kind == "necro" for p in self.bf for e in self.engines(p))
            if (t > 1 or not self.on_play) and not skip_draw:
                self.draw()
            self.saga_step()
            self.main_phase()
            if len(self.reached) == len(self.goals):
                break
            if not self.cfg.compat:
                self.end_step()
                self.opponents_turns()
        return self.reached
