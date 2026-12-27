# Piloting Vohar storm

How to play [vohar_storm.txt](vohar_storm.txt): Vohar, Vodalian Desecrator ({U}{B}), bracket 5 (17 Game Changers, two-card combos). Read with the list open. The last section gives every card's job.

Card text was checked against Scryfall's Oracle text (2026-12-27). The two infinite combos were confirmed with Commander Spellbook. The High Tide numbers are worked out here, and no simulator checks them.

## The plan in one line
**Win in one storm turn, usually turns 3–5. Cast High Tide, make blue mana by untapping Islands, refill with a wheel, and finish with Aetherflux Reservoir or Tendrils of Agony. Two infinite combos are shortcuts when they come together. Vohar loots every turn until then, and can later recast the key spell from the graveyard.**

In order of importance:
1. **Mana:** turn a handful of lands into 15–30 mana in one turn.
2. **Cards:** keep drawing so the mana has spells to go into, and the storm count rises.
3. **Finish:** spend the storm count on Aetherflux Reservoir or Tendrils of Agony.
4. **Don't lose first:** free counters and cheap removal buy the turn you need.

## The commander
Vohar costs {U}{B} and has two abilities:
- **{T}: draw, then discard.** If you discard an instant or sorcery, each opponent loses 1 life and you gain 1. Use it every turn from the turn after you cast him (it needs a tap, so summoning sickness applies). It turns spare lands and dead cards into new cards, and it puts Echo of Eons in the graveyard for its flashback.
- **{2}, sacrifice Vohar: cast an instant or sorcery from your graveyard this turn** (it's exiled afterwards). Sorcery speed only, but no tap, so it works the turn he enters. Save it for the storm turn: recast Yawgmoth's Will, High Tide, Timetwister, Windfall or Mind's Desire. Tendrils of Agony is a good last target, because the storm count is highest then.

While he's on the battlefield:
- **Fierce Guardianship** and **Deadly Rollick** are free.
- **Mox Amber** makes {U} or {B}. Geist of Saint Thalia is also legendary, so it works for Amber too.

Recasting him costs {2} more each time. Sacrifice him only when it wins the game or saves it.

## How the deck wins
### 1. High Tide storm (main line)
**High Tide** ({U}, instant): until end of turn, each Island tapped for mana adds an extra {U}. Each further High Tide adds another {U}, including copies and recasts.

Then untap Islands, each worth 2 mana. What each untap card nets under one High Tide:

| Card | Cost | Untaps | Net mana |
|---|---|---|---|
| Twiddle | {U} | 1 land | +1 |
| Psychic Puppetry, spliced onto an Arcane spell | +{U} | 1 land | +1 |
| Psychic Puppetry, cast alone | {1}{U} | 1 land | 0 |
| Snap | {1}{U} | 2 lands (it needs a creature to bounce) | +2 |
| Hidden Strings | {1}{U} | 2 permanents | +2 |
| Toils of Night and Day (Arcane) | {2}{U} | 2 permanents | +1 (+1 more with Puppetry spliced) |
| Frantic Search | {2}{U} | 3 lands, plus draw 2 and discard 2 | +3 |
| Turnabout | {2}{U}{U} | every land | 2 per Island and 1 per other land, minus 4 |
| Time Spiral | {4}{U}{U} | 6 lands, and a fresh 7 cards | +6 |
| Candelabra of Tawnos | {X} | X lands | +X per activation |

Mana engines that add to this:
- **Energybending** ({2}): your lands gain every basic land type this turn, so every land is an Island, and a Swamp too. Your basic Swamps, Urborg and Inundated Archive then count for High Tide. Uncracked fetchlands can tap for mana.
- **Bubbling Muck** ({B}): each Swamp makes an extra {B}. With Urborg or Energybending, every land counts. With High Tide as well, an Island that is also a Swamp taps for 3.
- **Dark Ritual** (+2) and **Cabal Ritual** (+1, or +3 with 7 cards in your graveyard).
- **Lion's Eye Diamond:** +3, but you discard your hand. Use it in response to a wheel, or once your hand is only Echo of Eons (flash it back) or Obsessive Search (madness).
- **Geist of Saint Thalia:** noncreature spells cost {1} less, which makes every untap card above net 1 more.
- **Swarm Intelligence** (7 mana): copies every instant and sorcery you cast. A copied High Tide is a second High Tide, and every untap card above untaps twice. Cast it in the middle of the turn, once the mana is there.

**Refill:**
- **Wheels:** Time Spiral, Timetwister, Windfall, Echo of Eons (flashback {2}{U}).
- **Yawgmoth's Will:** recast High Tide, the cantrips, the rituals and the untap cards from your graveyard. Each High Tide recast adds another {U} per Island.
- **Mind's Desire:** its storm copies each exile a card you may play free this turn. It shuffles your library first, so don't set up the top before casting it.

**Finish:**
- **Aetherflux Reservoir:** cast it early in the turn. Each later spell gains 1 life per spell cast this turn so far. If it was the 5th spell, the 6th to 15th gain 105 life. Then pay 50 life for 50 damage, once for each opponent. Alhammarret's Archive doubles the life gained.
- **Tendrils of Agony:** each copy drains 2 from one player. A storm count of 19 kills one opponent at 40 life. Killing all three at 40 takes about 60 spells, so use Tendrils to finish a player the Reservoir didn't, or after an infinite combo.

**A worked turn.** You have 4 Islands and a Swamp untapped, and your hand is High Tide, Frantic Search, Time Spiral and Aetherflux Reservoir.

| Step | Mana left | Spells cast |
|---|---|---|
| Tap an Island for {U}: High Tide | 0, with 3 Islands and the Swamp untapped | 1 |
| Tap the rest: 3 Islands make 6, the Swamp 1 | 7 | 1 |
| Frantic Search ({2}{U}): untap 3 Islands and tap them again | 7 − 3 + 6 = 10 | 2 |
| Time Spiral ({4}{U}{U}): untap all 5 lands, tap again for 9, draw 7 new cards | 10 − 6 + 9 = 13 | 3 |
| Aetherflux Reservoir ({4}) | 9 | 4 |
| Then every spell from the fresh 7 gains life: the 5th spell gains 5, the 6th 6, and so on | | |

Don't wheel into an opponent's open counterspell, Orcish Bowmasters or Narset. Time Spiral gives each opponent 7 new cards too.

### 2. Isochron Scepter + Dramatic Reversal (infinite)
Cast Scepter while **Dramatic Reversal is in your hand**, and imprint it as Scepter enters. Then pay {2} and tap Scepter to cast a free copy of Reversal, which untaps every nonland permanent you control, Scepter included. Each loop costs {2}, so you need **3 or more mana from nonland permanents**:
- **Alone:** Mana Vault or Grim Monolith.
- **Or:** Sol Ring plus any other rock.
- **Or:** three 1-mana sources, from Arcane Signet, Talisman, Dimir Signet (fed by another rock), the moxen.
- Lotus Petal and Lion's Eye Diamond don't count: they're sacrificed.
- **Candelabra** under High Tide makes the loop infinite with as few as 3 Islands. Reversal untaps Candelabra, which untaps X Islands for 2X mana.

**It gives:** any amount of mana (coloured if a Signet, Talisman or mox is in the loop) and any storm count, because each Reversal copy is cast.

**Finishes:**
- **Aetherflux Reservoir** on the battlefield: any amount of life, then 50 damage per opponent.
- **Tendrils of Agony** with that storm count kills the table. Find it by looting or tutoring.
- **Vohar,** if he's been out since your last turn: each Reversal untaps him, so you loot once per loop. Discard instants and sorceries, 1 drain each time: the deck has 52 of them.

**Imprint something else** only when Reversal is out of reach: High Tide (a High Tide every turn for {2}), Dark Ritual or Mana Drain.

### 3. Bolas's Citadel + Sensei's Divining Top + Aetherflux Reservoir (infinite)
With all three on the battlefield:
1. Tap Top: draw a card, and Top goes on top of your library.
2. Cast Top from the top with Citadel, paying 1 life.
3. Aetherflux gains life for each spell, more every loop.

Repeat until the library is nearly gone, casting spells from the top as you go, then pay 50 life for 50 damage per opponent. Citadel costs {3}{B}{B}{B}, with only 4 Swamps in the deck: cast it with Dark Ritual, Bubbling Muck plus Urborg, or the Scepter loop's coloured mana. Without Aetherflux, Citadel is still a storm engine: play the top card, paying life instead of mana.

### 4. Notion Thief + a wheel (lock and refill)
Notion Thief has flash. While it's out, an opponent who would draw a card (other than their first in each draw step) skips that draw, and you draw instead. Flash it in, then cast a wheel: you draw 7 plus each opponent's 7, and they draw nothing. Alhammarret's Archive doubles your draws. It doesn't win alone, but the storm turn that follows meets empty hands. Waterlogged Teachings finds it.

## Mulligans
The first mulligan is free (draw 7, put none on the bottom). After that, London mulligan: draw 7, put one card on the bottom per mulligan.

**Keep a 7** with both:
1. **Mana:** at least one blue source, and 2 or more mana by turn 2 from lands, Sol Ring, Mana Vault or the moxen. Mox Diamond needs a spare land, Mox Opal three artifacts, Mox Amber Vohar on the battlefield.
2. **A way into the plan:**
   - an engine piece (High Tide, Scepter with Reversal, a wheel, Yawgmoth's Will);
   - a tutor (Demonic, Vampiric, Mystical, Waterlogged Teachings);
   - or two cantrips plus a draw engine (Rhystic Study, Mystic Remora, Anthropological Mission).

**Mulligan:**
- all mana, or all cantrips with one land;
- 0 lands without Sol Ring or Mana Vault plus a mox;
- 5 or more lands;
- a hand whose only blue source is Lotus Petal or Chrome Mox.

The deck has 24 lands, counting Waterlogged Teachings. About 46% of 7-card hands have 0 or 1 land, so the fast mana decides most keeps.

**Keep a 6** with mana and any engine piece or tutor. **Keep any 5** with mana.

**Protection** (Force of Will, Pact, Fierce Guardianship, Mana Drain) is a bonus, not a reason to keep. **Pact of Negation:** cast it on the turn you win, or to stop a win when you can pay {3}{U}{U} at your next upkeep. Otherwise you lose.

## Turn by turn
### Turns 1–2: mana, a draw engine, Vohar
- **Fast mana first:** Sol Ring, Mana Vault, the moxen. Chrome Mox imprints a spare card: not High Tide, Reversal, a wheel or a counter.
- **Draw engine:** Mystic Remora on turn 1 (drop it when its upkeep costs more than it draws), Rhystic Study, Anthropological Mission.
- **Vohar on turn 2** if you can hold up nothing better, so he can loot from turn 3.
- **Cantrips** at the end of an opponent's turn. Crack fetchlands before Brainstorm, or before tutoring to the top (Vampiric, Mystical), so the shuffle doesn't bury the card.

### Which play when mana allows only one
Each turn, take the first that applies:
1. **Win** if you can: count the mana and cards before starting (see "The storm turn").
2. **Fast mana** costing 0–1.
3. **Hold up a counter** if an opponent could win on their next turn.
4. **Vohar,** if he isn't out: he turns on Fierce Guardianship, Deadly Rollick and Mox Amber, and loots every turn.
5. **A draw engine** (Rhystic, Remora, Mission), or **Geist of Saint Thalia**.
6. **A cantrip or tutor** for the missing piece, at the end of an opponent's turn when it's an instant.

### Tutors: what to find
| Tutor | Speed | First choice |
|---|---|---|
| Vampiric Tutor | instant, on top | the missing piece of the storm turn |
| Mystical Tutor | instant, on top | High Tide; Dramatic Reversal with Scepter out; Yawgmoth's Will |
| Demonic Tutor | sorcery, to hand | Scepter or Reversal; Aetherflux; Citadel to finish Top |
| Waterlogged Teachings | instant, to hand (or play it as a tapped land) | High Tide, Dramatic Reversal, Notion Thief, Turnabout, Force of Will |
| Peer Through Depths | instant, top 5 | High Tide, a wheel, Tendrils |
| Flow State, Stock Up, Consult the Star Charts, Dig Through Time | dig | High Tide, an untap card, or the finisher |

### Storing the graveyard
The graveyard is a resource: Echo of Eons flashback, Yawgmoth's Will, Vohar's recast, Cabal Ritual's threshold, Dig Through Time's delve, Visions of Beyond (draw 3 with 20 cards in a graveyard).
- **Fill it** with Vohar's loot, Thought Scour (mill yourself), Consider, Frantic Search, Undercity Sewers and Ideas Unbound's end-step discard.
- **Wheels shuffle it away** (Time Spiral, Timetwister, Echo). Cast Yawgmoth's Will before a wheel, not after.
- **Under Yawgmoth's Will,** cards that would go to your graveyard are exiled instead, so Vohar can't recast them afterwards.

## The storm turn
1. **Check the table:** count opponents' untapped mana and cards in hand. Look for Damping Sphere, Rule of Law, Deafening Silence, Eidolon of Rhetoric, Orcish Bowmasters, Narset and Notion Thief. Remove them first (see "The table's answers").
2. **Count your mana before High Tide:** Islands untapped, untap cards, rituals. You want **4 or more Islands** plus **two untap cards, or one with a wheel**. Cast High Tide with your lands untapped: it affects only Islands tapped after it resolves.
3. **Lead with the spell most likely to be countered,** while protection is still up: High Tide or a wheel. Keep Fierce Guardianship (free with Vohar out), Force of Will or Pact for the answer that matters.
4. **Order:**
   - High Tide;
   - the cheapest untap cards and cantrips;
   - Aetherflux Reservoir as early as you can afford it;
   - wheels and Yawgmoth's Will once the mana is up;
   - Swarm Intelligence if 7 mana is spare;
   - Vohar's recast;
   - the finish.
5. **Mana empties between steps:** play the whole turn in one main phase.
6. **Borne Upon a Wind** gives your spells flash this turn. Cast it to storm at the end of the opponent's turn before yours, to wheel in response, or to bait counters before your own turn.

## The table's answers, and ours
| Their card | What it stops | Ours |
|---|---|---|
| Damping Sphere | High Tide (lands that make 2 or more mana make {C}); each later spell costs more, Scepter copies too | Cyclonic Rift, Chain of Vapor, then storm |
| Rule of Law, Deafening Silence, Archon of Emeria, Eidolon of Rhetoric | storm: one spell a turn (Deafening Silence: one noncreature spell) | Rift or Chain on the enchantment; Deadly Rollick, Snap or Toxic Deluge on the creature |
| Orcish Bowmasters, Narset, an opposing Notion Thief | wheels and extra draws | Rollick, Snap or Deluge on the creature; Rift or Chain on Narset. Don't wheel until it's gone |
| Null Rod, Collector Ouphe | rocks, Scepter, Candelabra, Top, Aetherflux | Rift, Chain; Rollick or Snap on Ouphe. High Tide's lands and Tendrils still work |
| Grafdigger's Cage, Rest in Peace, Drannith Magistrate | Yawgmoth's Will, Echo flashback, Vohar's recast (Drannith also stops Vohar from the command zone) | Rift or Chain; Rollick or Snap on Drannith. Win with High Tide and the wheels instead |
| Thalia, Sphere of Resistance | each spell costs 1 more | Geist of Saint Thalia cancels it; or remove it first |
| Aven Mindcensor, Opposition Agent | tutors | Rollick or Snap before tutoring |
| A turn-2–4 combo kill | | Force of Will, Pact, Fierce Guardianship, Mana Drain; Turnabout on their lands in their upkeep (taps all their lands for the turn) |
| Counterspells on our storm turn | | Lead with bait; Fierce Guardianship; Notion Thief and a wheel first, so they have no cards |

## Every card's job
**Win** (a finisher or infinite-combo part), **Mana**, **Refill** (wheels and replay), **Find** (tutors and draw), **Protect** (counters and removal), **Land**.

### Commander
| Card | Job |
|---|---|
| Vohar, Vodalian Desecrator | Loots every turn (a drain per instant or sorcery discarded); recasts the key spell from the graveyard; turns on Fierce Guardianship, Deadly Rollick and Mox Amber; the outlet for the Scepter loop |

### Win (7)
| Card | Job |
|---|---|
| Aetherflux Reservoir | Main finisher: life for each spell, then 50 damage at a time. Outlet for both infinite combos |
| Tendrils of Agony | Storm finisher; kills the table after an infinite combo |
| Mind's Desire | Storm card advantage: free cards from the library mid-turn |
| Isochron Scepter | Combo 2 |
| Dramatic Reversal | Combo 2 |
| Bolas's Citadel | Combo 3; without Aetherflux, play cards off the top for life |
| Sensei's Divining Top | Combo 3; sets up the top for draws and Vampiric, Mystical |

### Mana (28)
| Card | Job |
|---|---|
| High Tide | The engine: each Island makes an extra {U} |
| Bubbling Muck | Each Swamp makes an extra {B} (every land with Urborg or Energybending) |
| Energybending | Every land is an Island and a Swamp this turn, and draws a card |
| Candelabra of Tawnos | +X mana per activation under High Tide; infinite with Scepter and Reversal |
| Turnabout | Untap all your lands under High Tide; or tap all of an opponent's lands in their upkeep |
| Twiddle, Psychic Puppetry, Snap, Hidden Strings, Toils of Night and Day, Frantic Search | Untap Islands under High Tide (see the table). Snap and Frantic Search also bounce a creature or loot |
| Time Spiral | A wheel that untaps six lands: free without High Tide, +6 with it |
| Dark Ritual, Cabal Ritual | Black mana, including Citadel's {B}{B}{B} |
| Lion's Eye Diamond | 3 mana at instant speed in exchange for your hand: in response to a wheel |
| Swarm Intelligence | Copies every instant and sorcery: a second High Tide, and every untap card untaps twice |
| Geist of Saint Thalia | Noncreature spells cost 1 less; a legendary creature for Mox Amber |
| Sol Ring, Mana Vault, Grim Monolith | Fast mana; each powers the Scepter loop (Sol Ring with any other rock) |
| Chrome Mox, Mox Diamond, Mox Opal, Mox Amber, Lotus Petal | 0-mana acceleration and colour; each but Petal is 1 toward the Scepter loop |
| Arcane Signet, Dimir Signet, Talisman of Dominance | Coloured mana; 1 each toward the Scepter loop, and colour for the infinite mana |

### Refill (6)
| Card | Job |
|---|---|
| Timetwister, Windfall | Cheap wheels: new 7 mid-storm |
| Echo of Eons | Wheel; discard it to Vohar or Lion's Eye Diamond, then flash it back for {2}{U} |
| Yawgmoth's Will | Replay the graveyard: High Tide again, the cantrips and the rituals |
| Notion Thief | Flash: opponents' extra draws become yours; with a wheel, they draw nothing |
| Alhammarret's Archive | Doubles extra draws (wheels, cantrips, Notion Thief) and Aetherflux's life |

### Find (27)
| Card | Job |
|---|---|
| Demonic Tutor, Vampiric Tutor, Mystical Tutor | Find the missing piece (see the tutor table) |
| Waterlogged Teachings | Find High Tide, Reversal, Notion Thief or a counter; or a land |
| Peer Through Depths | An instant or sorcery from the top 5; Arcane, so Puppetry can splice onto it |
| Flow State, Stock Up, Consult the Star Charts, Dig Through Time | Dig for the engine or the finisher |
| Brainstorm, Ponder, Preordain, Opt, Consider, Serum Visions, Sleight of Hand | 1-mana cantrips: smooth draws early, storm count late |
| Gitaxian Probe | A free cantrip (2 life): storm count and a look at a hand before going off |
| Thought Scour | Cantrip that fills your graveyard for Echo, delve and threshold |
| Reach Through Mists | Arcane cantrip, for splicing Puppetry onto |
| Visions of Beyond | Draws 3 once a graveyard has 20 cards, as it often does late in a storm turn |
| Obsessive Search | Cantrip; free with madness when Vohar, Frantic Search, LED or Ideas Unbound discards it |
| Night's Whisper, Ideas Unbound | Draw 2 or 3. Ideas Unbound's discard comes at the end step, after you've won |
| Borne Upon a Wind | Instant-speed storm turn; draws a card |
| Rhystic Study, Mystic Remora | Draw engines while opponents cast spells |
| Anthropological Mission | Draws a card for every noncreature spell (with a discard until it has 3 counters): a storm-turn engine |

### Protect (8)
| Card | Job |
|---|---|
| Force of Will, Fierce Guardianship, Pact of Negation | Free counters: protect the storm turn or stop a win. Fierce is free with Vohar out |
| Mana Drain | Counter; the mana arrives at your next main phase, often enough to start the storm turn |
| Cyclonic Rift, Chain of Vapor | Bounce a hate piece (Damping Sphere, Rule of Law, Null Rod, Cage) |
| Deadly Rollick | Free with Vohar: exile a hate creature or a combo creature |
| Toxic Deluge | Wipe for a creature table; it also kills Geist and Notion Thief |

### Lands (23, plus Waterlogged Teachings)
| Card | Job |
|---|---|
| Island ×8, Underground Sea, Watery Grave, Sunken Hollow, Undercity Sewers, Turbulent Wetlands | Islands for High Tide (13) |
| Flooded Strand, Misty Rainforest, Polluted Delta, Scalding Tarn, Prismatic Vista | Fetch an Island, or a dual for black; thin the deck before Brainstorm |
| Swamp ×4 | Black for the rituals and Citadel; Swamps for Bubbling Muck |
| Urborg, Tomb of Yawgmoth | Makes every land a Swamp for Bubbling Muck |

## Where the list is thin
These are my own judgement from reading the list, not tested in games:
- **Black mana is short:** 19.75 black sources by Karsten's counting, against 28 for Citadel's {B}{B}{B} and 26 for Tendrils' {B}{B}. Blue is 22.75, against 30 for {U}{U} spells. Fast mana and rituals cover some of it.
- **Weakest untap cards:** Psychic Puppetry cast alone, Toils of Night and Day and Hidden Strings net 0–1 mana under High Tide. They're the first cuts if the deck needs room.
- **Lands that enter tapped:** Sunken Hollow, Undercity Sewers and Turbulent Wetlands. Sunken Hollow enters untapped only with 2 basics out; Turbulent Wetlands only when opponents control 8 lands.
- **Slow cards for a turbo deck:** Swarm Intelligence (7 mana) and Alhammarret's Archive (5) only work in the middle of a storm turn.
- **Graveyard hate** switches off the backup lines: Yawgmoth's Will, Echo, Vohar's recast, delve and threshold. The High Tide line and the infinite combos still work.
