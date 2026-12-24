# Piloting Grand Arbiter v1.5 (final, 2026-12-24)

How to play [grand-arbiter-b5-v1.5.txt](grand-arbiter-b5-v1.5.txt): bracket 5, turbo combo protected by cheap one-sided locks. Read with the list open. The last section gives every card's job; a card without one is a cut.

## The plan in one line
**Win on turns 3–5 with a two-card rock combo. Until then, spend spare mana on cheap pieces that stop the table winning first, and on the combo turn shut off their responses.**

In order of importance:
1. **Win:** assemble combo A or B.
2. **Don't lose first:** cheap locks and counters stop the table's fast kills.
3. **Win through interaction:** go off when opponents can't respond.

## The two combos
Each combo has **four parts**. Count all four when you judge a hand or plan a turn.

### A. Isochron Scepter + Dramatic Reversal (main)
| Part | Cards |
|---|---|
| 1. Isochron Scepter | Cast it while **Dramatic Reversal is in your hand**, and imprint Reversal as Scepter enters. A Scepter cast without Reversal in hand is wasted |
| 2. Dramatic Reversal | imprinted on Scepter |
| 3. Mana from nonland permanents: **3 or more** | **Alone:** Mana Vault, Grim Monolith, Basalt Monolith or Thran Dynamo (each makes 3). **Or:** Sol Ring plus any other rock. **Or:** three 1-mana rocks (Signets, Talisman, Arcane Signet, Fellwar Stone, Mind Stone, Chrome Mox, Mox Diamond, Mox Opal). Lotus Petal doesn't count: it's sacrificed |
| 4. An outlet | **Walking Ballista** (cast it for a huge X, or pay {4} to add counters, as often as you like). Or **Aetherflux Reservoir** already on the battlefield (each Reversal copy is a spell cast, so your life goes very high; then pay 50 life for 50 damage, again and again) |

**How it runs:** tap the rocks, pay {2} and tap Scepter to cast the Reversal copy for free. It untaps every nonland permanent you control, Scepter and rocks included. Each loop nets 1 or more mana: any amount of mana, and any number of spells cast. The Signets, Talisman and Arcane Signet make that mana coloured.

**What stops it:** Silence effects, Rule of Law, Ethersworn Canonist and Damping Sphere (the copies are cast); artifact removal; Null Rod and Collector Ouphe (Scepter's ability).

### B. Power Artifact + Grim or Basalt Monolith (backup)
| Part | Cards |
|---|---|
| 1. Power Artifact ({U}{U}) | enchants the monolith |
| 2. Grim Monolith or Basalt Monolith | Basalt: taps for 3, untaps for {1} (+2 a loop). Grim: taps for 3, untaps for {2} (+1 a loop) |
| 3. Mana | the monolith itself |
| 4. Walking Ballista | the only outlet: the mana is colourless, and Aetherflux needs spells cast |

**Made of activated abilities,** so Silence and Rule of Law don't stop the loop. They do stop **casting Ballista.** Against a Silence deck, have Ballista on the battlefield first (cast it for X=1 early) and pay {4} for counters.

**What stops it:** artifact or enchantment removal, Null Rod, Collector Ouphe, Stony Silence, Karn.

### Which combo to aim for
| Situation | Aim for |
|---|---|
| A monolith in hand or on the battlefield | **B** if you can find Power Artifact (Enlightened, Idyllic, Muddle); the monolith is also A's mana |
| Reversal or Scepter in hand | **A**; the monolith tutors double as A's mana |
| An opponent with Silence effects, Rule of Law, Damping Sphere or Canonist | **B**, with Ballista on the battlefield first |
| An opponent's Null Rod, Collector Ouphe or Stony Silence | **Neither.** Remove it first (see "The table's answers") |

## Mulligans
Commander's first mulligan is free: draw a new 7 and put nothing on the bottom. After that, London mulligan: draw 7, put one card on the bottom per mulligan.

Sort the hand into three kinds of card:
- **Pieces and tutors:** Isochron Scepter, Dramatic Reversal, Power Artifact, Grim and Basalt Monolith, Walking Ballista, Aetherflux Reservoir; Mana Vault and Thran Dynamo (they power combo A alone); any tutor.
- **Engines:** Rhystic Study, Mystic Remora, The One Ring, Sensei's Divining Top.
- **Interaction:** Force of Will, Force of Negation, Fierce Guardianship, Mana Drain, Counterspell, Swan Song, Flusterstorm, Spell Pierce, Mental Misstep, Muddle the Mixture, Mindbreak Trap; a lock; Teferi, Time Raveler; Grand Abolisher. **Not Pact of Negation** (below).

**Mana** means at least one coloured source, and either 2 lands or 1 land plus 2 fast mana (Sol Ring, Mana Vault, a mox, Lotus Petal). Ancient Tomb and Urza's Saga count as lands.

**Keep a 7** (the first two hands, since the first mulligan is free) with mana and either of:
1. **The combo plan:** a piece or tutor, plus one more piece, tutor, engine or interaction.
2. **The hold plan:** 2 or more interaction and an engine. It finds the pieces while stopping the table. Example: Tundra, Flooded Strand, Lotus Petal, Force of Will, Mental Misstep, Drannith Magistrate, The One Ring.

**Mulligan** anything else, for example:
- Sol Ring, Azorius Signet, Grand Abolisher, Silence, Orim's Chant and two lands: mana, but no piece, tutor or engine.
- One land and no fast mana, however good the spells.

**Keep a 6** (the third hand: draw 7, bottom 1) with mana and any piece, tutor or engine. Put on the bottom, in this order: a land beyond the third, Orim's Chant, a second protection spell (Silence, Teferi's Protection), a lock that doesn't fit the table.

**Keep any 5** (the fourth hand) with mana.

**Pact of Negation never counts toward a keep.** Cast it only:
- on our combo turn, or
- to stop an opponent's winning spell when we will have {3}{U}{U} at our next upkeep. Count our untapped rocks and lands; otherwise we lose.

## Turn by turn
### Turns 1–2: mana, then one cheap lock
- **Play mana first:** Sol Ring, Mana Vault and the moxen.
  - **Mox Diamond** discards a land; **Chrome Mox** imprints a spare coloured card (a second counter, not a combo piece or tutor).
  - **Mox Opal** wants 3 artifacts: count them before relying on it.
- **Then one lock, chosen for the fastest opponent** (read their commanders):

  | Their deck | Lead with | Why |
  |---|---|---|
  | Commander-centric (Kinnan, Najeela, Thrasios) or Underworld Breach / flashback | **Drannith Magistrate** | They can't cast from the command zone, graveyard or exile |
  | Graveyard and reanimation (Entomb, Breach) | **Grafdigger's Cage** | No casting from graveyards or libraries; no creatures from them |
  | Green dorks, rocks, Treasures, haste | **Blind Obedience**; **Thalia** | Blind Obedience: their artifacts and creatures enter tapped. Thalia: their creatures and nonbasic lands enter tapped (not artifacts) |
  | Rock and artifact combos (Kinnan, Urza, Basalt, Isochron) | **Karn, the Great Creator** | Their artifact abilities can't be activated; ours still work |
  | Big noncreature spells off few lands | **Lavinia** | They can't cast noncreature spells costing more than their land count |
  | Thassa's Oracle with Demonic Consultation or Tainted Pact | **Hold up a counter.** On Consultation or Pact: Flusterstorm, Swan Song, Spell Pierce, Muddle (Mental Misstep hits only Consultation, mana value 1). On Oracle itself, a creature: Force of Will, Pact of Negation, Mana Drain, Counterspell. On Oracle's trigger: Tishana's Tidebinder | None of the locks stop it. It's the deck's weakest matchup: hold a counter whenever such a deck has 3 mana open |

- **Draw engines in spare mana:** Mystic Remora on turn 1, Rhystic Study and Esper Sentinel early. Drop Remora when its upkeep costs more than it gives.

### When mana allows only one play
Each turn, take the first that applies:
1. **Win** if you can (see "The combo turn").
2. **Fast mana** that costs 0–1.
3. **Hold up a counter** if an opponent could win on their next turn and you have one.
4. **The lock for the fastest opponent,** if it costs 2 or less.
5. **Grand Arbiter,** if you hold Fierce Guardianship, or next turn's tutors and locks need his discount.
6. **A tutor** for the missing piece. Instant-speed ones (Mystical, Enlightened) at the end of the opponent's turn before yours.
7. **A draw engine,** or a lock costing 3 or more (Thalia, Karn, Ranger-Captain).

### Grand Arbiter: when to cast him
His jobs, in order:
- **Fierce Guardianship is free only while he's on the battlefield.**
- **His tax includes free spells:** their Force of Will, Fierce Guardianship and Pact cost {1} while he's out, so a tapped-out opponent can't answer our combo.
- **His discount is generic mana only:** blue and white spells cost 1 less, both colours 2 less. It covers Rhystic Study, Fabricate, the mages, Merchant Scroll, Fateful Absence, Blind Obedience, Drannith and Thalia. It gives nothing to colourless artifacts, Karn, or costs with no generic mana ({U}, {W}{W}, {U}{U}).
- **He switches off half of Lavinia:** his tax means opponents always spend mana, so her "counter spells cast with no mana" never triggers. Her land-count cap still works. With both out, the tax does the free-spell job.

When:
- **Cast him turn 2–3,** before the tutoring turns, if you can still hold up a free counter or the table is slow.
- **Hold him** if casting him taps you out against an opponent who can win next turn.
- **On the combo turn,** cast him first if you can afford him and still go off: he makes tapped-out opponents' free counters cost {1} and turns on Fierce Guardianship. If he'd cost the mana the combo needs, skip him: the combo works without him.
- **If he dies:** recast him once (6 mana) if you're holding Fierce Guardianship or several tutors; otherwise play on without him.

### Turns 2–4: assemble
**Tutor order.** Use each tutor on what only it can find, and spend the flexible ones last:

| Tutor | First choice | Speed |
|---|---|---|
| Merchant Scroll | Dramatic Reversal (or Mystical, or a counter) | sorcery, to hand: our main phase |
| Mystical Tutor | Reversal (or Silence) | instant, card on top: end of the opponent's turn before yours |
| Spellseeker | Reversal (or Silence) | creature, to hand |
| Tribute Mage | Grim Monolith (piece for B, mana for A) or Scepter | creature, to hand |
| Trinket Mage | Walking Ballista, else Mana Vault or Sol Ring | creature, to hand |
| Idyllic Tutor | Power Artifact | sorcery, to hand |
| Muddle the Mixture | See below | transmute is sorcery-speed |
| Enlightened Tutor | Whatever artifact or enchantment is still missing | instant, card on top |
| Fabricate | Whatever artifact is still missing | sorcery, to hand |

- **With no pieces and two tutors:** aim for **B** if one of them finds Power Artifact (Idyllic, Enlightened, Muddle) and the other finds a monolith (Tribute, Fabricate, Enlightened). It needs 2 pieces and Ballista, and the monolith is mana in the meantime. Otherwise aim for A.
- **Teferi, Time Raveler's +1** lets you cast sorceries at instant speed until your next turn: Merchant Scroll, Idyllic Tutor, Fabricate and Council's Judgment at the end of an opponent's turn. (Not Muddle's transmute: that's an ability.)
- **Cards on top** (Mystical, Enlightened): tutor at the end of the opponent's turn before yours, or draw them now with Brainstorm or Sensei's Divining Top. Crack fetchlands *before* tutoring to the top: the shuffle would bury the card.
- **Muddle the Mixture:** hold it as a counter for {U}{U} while an opponent could win, or once your pieces are in hand. Transmute it ({1}{U}{U}, discard, sorcery speed) on your main phase when you're missing Scepter, Reversal, Power Artifact or Grim Monolith. Mana value 2 also finds Lavinia, Drannith or Blind Obedience.
- **Silence and Orim's Chant are not combo pieces.** Never imprint them on Scepter if Reversal is in hand or one tutor away. There's only one Scepter.

### The combo turn
1. **Who can respond?** Count opponents' untapped mana and cards in hand. With Grand Arbiter out, a tapped-out opponent can't cast Force of Will or Fierce Guardianship.
2. **Shut off responses,** best first:
   - **Teferi, Time Raveler** on the battlefield: opponents cast only at sorcery speed, so not on our turn.
   - **Grand Abolisher:** on our turn, opponents can't cast spells or activate abilities of artifacts, creatures or enchantments. *Abilities of lands, including channel from hand (Otawara-style), still work.*
   - **Silence:** opponents can't cast spells this turn. Abilities still work.
   - **Ranger-Captain of Eos:** sacrifice it: no noncreature spells from opponents this turn.
   - **Tishana's Tidebinder** (flash) counters one triggered or activated ability aimed at us, such as an artifact sacrificed to destroy Scepter. It can't stop static pieces like Null Rod.
3. **Hold one counter** for the answer that gets through: Force of Will, Fierce Guardianship (free with Grand Arbiter out), Pact of Negation, Spell Pierce, Flusterstorm. *Force of Negation is free only on opponents' turns: on ours it costs {1}{U}{U}.*
4. **Order the pieces:** cast first the piece they're most likely to answer (usually Scepter or Power Artifact), keeping a counter up. Cast Ballista last unless you fear Silence effects.

## The table's answers, and ours
| Their card | Ours |
|---|---|
| Null Rod, Collector Ouphe, Stony Silence | Swords, Fateful Absence (Ouphe); Council's Judgment, Generous Gift, Prismatic Ending (Rod, Stony); Teferi's −3, Otawara, Cyclonic Rift (any). Karn's +1 makes their Null Rod a creature for Swords |
| Damping Sphere, Rule of Law, Ethersworn Canonist | Remove it, or win with B (Ballista on the battlefield first) |
| Cost increasers (their Thalia, Lodestone Golem, Sphere of Resistance) | Each Reversal copy costs {1}, so a loop costs 3. **With Grand Arbiter out,** his blue discount cancels it: 3 mana from rocks is still enough. **Without him,** you need 4 mana from rocks for the loop to gain mana. Combo B is abilities and isn't taxed |
| Aven Mindcensor, Opposition Agent | Kill them before tutoring (Swords, Fateful Absence, Rift). Our mages and Ranger-Captain search when they enter, so hold them |
| Silence or Orim's Chant on our turn | B with Ballista already out; or wait a turn |
| A turn-2–4 combo kill | Free counters; Tidebinder on a trigger; Drannith and Cage beforehand; Flusterstorm and Mindbreak Trap on a storm turn |
| Wipes | Teferi's Protection; our rocks survive creature wipes. Karn's −2 returns a face-up artifact of ours from exile, such as a Ballista hit by Swords (Commander has no sideboard, so that's all it does) |

## Every card's job
Each card's job in the plan: **Win** (a combo part), **Find** (tutors and draw), **Mana**, **Lock** (stop the table winning first), or **Protect** (make the combo turn safe).

### Win (8)
| Card | Job |
|---|---|
| Isochron Scepter | Combo A |
| Dramatic Reversal | Combo A |
| Walking Ballista | The outlet for both combos; pings X/1 creatures |
| Aetherflux Reservoir | Combo A's second outlet, for when Ballista is gone; needs no mana |
| Power Artifact | Combo B |
| Grim Monolith | Combo B; powers A alone; 3 mana from a 2-drop |
| Basalt Monolith | Combo B; powers A alone |
| Thran Dynamo | Powers A alone. Not a combo B piece (it has no untap ability), though the list files it with the monoliths |

### Lock (6)
| Card | Job |
|---|---|
| Lavinia, Azorius Renegade | Opponents can't cast noncreature spells costing more than their land count: strongest on turns 1–4. She also counters spells cast with no mana spent, such as their moxen and Force of Will, but only while Grand Arbiter isn't out, because his tax makes every spell cost mana |
| Thalia, Heretic Cathar | Opponents' creatures and nonbasic lands enter tapped: slows dorks, haste and their fast lands |
| Drannith Magistrate | Opponents can't cast from anywhere but their hands: no commanders, Breach, flashback |
| Blind Obedience | Opponents' artifacts and creatures enter tapped: rocks, dorks, Treasures |
| Karn, the Great Creator | 4 mana, so a turn-3–4 lock: opponents can't activate their artifacts' abilities; +1 animates one for our removal; −2 returns a face-up exiled artifact of ours |
| Ranger-Captain of Eos | Finds Ballista; sacrifice it so opponents can't cast noncreature spells on the combo turn |

### Find (18)
| Card | Job |
|---|---|
| Trinket Mage | Ballista, Sol Ring, Mana Vault, moxen, Top, Cage |
| Tribute Mage | Scepter, Grim Monolith, Mind Stone, Signets, Talisman |
| Enlightened Tutor | Any artifact or enchantment: every piece but Reversal |
| Mystical Tutor | Reversal, Silence, a counter |
| Merchant Scroll | Reversal or any blue instant, for {U} with Grand Arbiter |
| Muddle the Mixture | Counter, or transmute for a mana-value-2 piece |
| Idyllic Tutor | Power Artifact |
| Fabricate | Any artifact |
| Spellseeker | Reversal, Silence, Swords |
| Rhystic Study, Mystic Remora, Esper Sentinel | Draw engines while opponents still cast spells |
| The One Ring | Protection from everything for a turn cycle, then cards |
| Narset, Parter of Veils | Opponents draw at most one card a turn (stops wheels); −2 digs for a piece |
| Brainstorm, Ponder, Preordain | Dig; Brainstorm also draws a tutored card from the top |
| Sensei's Divining Top | Arranges the top, draws a tutored card |

### Mana (12, plus 31 lands)
| Card | Job |
|---|---|
| Sol Ring | 2 from 1; with any other rock, powers A |
| Mana Vault | 3 from 1; powers A alone (Reversal untaps it) |
| Chrome Mox, Mox Diamond, Mox Opal | 0-mana acceleration and coloured mana; 1 each toward A |
| Lotus Petal | One burst of coloured mana, turn 1 or the combo turn |
| Arcane Signet, Talisman of Progress, Azorius Signet, Fellwar Stone, Mind Stone | 2-mana rocks: 1 each toward A, and coloured mana for the loop (Mind Stone colourless) |
| Smothering Tithe | Treasures when opponents draw |
| Lands | Duals and fetches for colour; **Ancient Tomb** (2 mana); **Urza's Saga** (puts a 0–1 cost artifact onto the battlefield: Sol Ring, Mana Vault, a mox, Top, Cage); **Gemstone Caverns** (a coloured source before turn 1 when not first); **Otawara** (instant bounce for a hate piece); **Eiganjo** (white source that kills an attacker); **Reflecting Pool** |

### Protect (24, plus the commander)
| Card | Job |
|---|---|
| Grand Arbiter Augustin IV | Commander: tax on free spells, Fierce Guardianship, discount on tutors and locks |
| Teferi, Time Raveler | Opponents only at sorcery speed: our combo turn is safe; −3 bounces a hate piece |
| Grand Abolisher | No spells or permanent abilities from opponents on our turn |
| Silence | No spells from opponents this turn: the combo turn |
| Orim's Chant | A second Silence against one player, or kicked to stop attacks; a Scepter imprint only when Reversal is out of reach |
| Tishana's Tidebinder | Flash: counters a triggered or activated ability (Thassa's Oracle's trigger, a sacrifice-to-destroy) |
| Teferi's Protection | Survive anything for a turn cycle |
| Grafdigger's Cage | Stops graveyard and library casting and reanimation (Breach, Entomb lines). Not Oracle with Consultation |
| Force of Will, Force of Negation, Fierce Guardianship | Free counters: Force of Negation only on opponents' turns, Fierce only with Grand Arbiter out |
| Pact of Negation | Free counter, under the rules in Mulligans |
| Mana Drain, Counterspell | Hard counters; Drain adds mana next main phase |
| Swan Song, Flusterstorm, Spell Pierce, Mental Misstep | 1-mana counters for the stack fight: Consultation, Tainted Pact, Breach, Ad Nauseam. Mental Misstep only hits mana value 1 (Consultation, Swords, Entomb, Sol Ring) |
| Mindbreak Trap | Free against a storm or Ad Nauseam turn |
| Swords to Plowshares, Fateful Absence | Kill a hate creature or a combo creature: {W}; Fateful Absence is {1}{W}, or {W} with Grand Arbiter |
| Generous Gift, Council's Judgment, Prismatic Ending | Remove a hate artifact or enchantment |
| Cyclonic Rift | {1}{U} ({U} with Grand Arbiter): bounce one thing at instant speed; overloaded ({6}{U}), clear opponents' board |
