# Hook catalogue

A **hook** is something a commander's (or key card's) text does or rewards.
- **Multipliers** make the hook happen twice or count double.
- **Payoffs** turn it into cards, mana or damage.
- **Enablers** make it happen more often.
- **Anti** lists cards that break it.

Every card here has had its text checked on Scryfall.

| Hook | Multipliers | Payoffs | Enablers | Anti | Colours | Found in |
|---|---|---|---|---|---|---|
| Deals damage to each opponent | Bloodletter of Aclazotz (doubles life loss on your turn) | Curiosity, Ophidian Eye, Tandem Lookout; Keen Sense (G). One draw per opponent damaged | — | The Mindskinner (prevents it; turns it into mill) | U (G for Keen Sense), B for Bloodletter | [Curiosity on Y'shtola](findings/2026-12-11-curiosity-on-yshtola.md) |
| An opponent loses life | Bloodletter of Aclazotz; Archfiend of Despair (end step, mana value 8) | Exquisite Blood, Bloodthirsty Conqueror (gain that much); Mindcrank (mill that many) | — | Tainted Remedy (opponent's): your life gain becomes life loss | B; Mindcrank colourless | [packages/exquisite-blood](../packages/exquisite-blood.md) |
| You gain life | Dr. Beverly Crusher (life-gain triggers twice); Boon Reflection, Rhox Faithmender, The Wind Crystal, Alhammarret's Archive (gain twice) | Sanguine Bond, Vito, Enduring Tenacity (target opponent loses that much); Marauding Blight-Priest (each opponent loses 1) | Y'shtola, Kambal, lifelink | "can't gain life" effects | B | [packages/exquisite-blood](../packages/exquisite-blood.md) |
| Cast a noncreature spell costing 3 or more | Delney, if the commander has power 2 or less; Roaming Throne (choose her type; stacks with Delney) | Jin-Gitaxias (draw) | free spells costing 3+ (Force of Will, Force of Negation, Fierce Guardianship, Snuff Out, Deadly Rollick, Dismember, Flawless Maneuver); spells that refund their mana (Treachery, Rewind, Unwind, Frantic Search); rocks costing 3+ (Thran Dynamo, Relic of Legends, Basalt Monolith) | cheap cantrips don't trigger it; prowess or +1/+1 effects on a Delney commander (Wizard's Staff) | any | Y'shtola notes; [trigger density](findings/2026-12-11-yshtola-trigger-density.md) |
| A creature with power 2 or less triggers | Delney, Streetwise Lookout | — | — | anything raising the power above 2 (Helm of the Ghastlord, Wizard's Staff's prowess) | W | [burn amplifiers](findings/2026-12-11-yshtola-burn-amplifiers.md) |
| Cast any noncreature spell (blink on cast) | Delney doubles Displacer Kitten (power 2) | Displacer Kitten blinks Teferi, Time Raveler: a fresh −3 every cast. Loops with Sol Ring, Mana Vault, Arcane Signet or Basalt Monolith | the rock being re-cast | creature removal on Kitten before the combo turn | U (W for Teferi) | [Kitten–Teferi loop](findings/2026-12-11-yshtola-kitten-teferi-loop.md) |
| Opponents' spells cost more | Lodestone Golem (skips artifacts), Thalia, Vryn Wingmare (symmetric, which the commander offsets), Spelltithe Enforcer | Rhystic Study, Mystic Remora, Smothering Tithe, Esper Sentinel | — | Sphere of Resistance and Thorn of Amethyst tax your own colourless artifacts | W, U | [packages/tax-stax](../packages/tax-stax.md) |
| Cast many spells in a turn | — | Aetherflux Reservoir | Dramatic Scepter loop | Rule of Law, Archon of Emeria, Ethersworn Canonist, Damping Sphere | any | [Scepter under tax](findings/2026-12-11-scepter-under-tax.md) |
| A creature or artifact enters | Panharmonicon | depends | blink | Torpor Orb, Hushbringer | any | v3 strategy |
| Activate a non-mana ability | Rings of Brighthearth | depends | — | Cursed Totem (creatures), Null Rod (artifacts) | any | [packages/power-artifact](../packages/power-artifact.md) |

## Rules notes
- **Delney and auras:** Delney doubles triggered abilities *of creatures*. An ability granted to the creature (Tandem Lookout's) is doubled. An aura's own trigger (Curiosity, Ophidian Eye) is not.
- **Cost increases on free spells:** taxes such as Thalia apply even to spells cast without paying their mana cost, such as copies from Isochron Scepter. A cost reducer of the right colour cancels them.
- **Damage is life loss:** Bloodletter and Exquisite Blood both see damage as life loss.
- **Delney's power check happens at trigger time:** prowess or a +1/+1 aura on the commander turns Delney off for every later trigger while the boost lasts. Check every new card against "power 2 or less" before adopting it.
- **Bloodletter and the end-step draw:** on your turn one Y'shtola trigger already makes each opponent lose 4, which meets her "a player lost 4 or more" draw condition.
- **Teferi, Time Raveler blinked:** he returns as a new object with fresh loyalty and can activate again the same turn. His −3 is at sorcery speed, so the loop runs only while the stack is empty, and his static ability stops opponents casting spells in response.
