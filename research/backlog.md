# Research backlog

## Back-tests (check the process before trusting it)
- [x] **Y'shtola blind back-test:** run the skill on Y'shtola v1.2 without the reviewer's notes. Does it find the Curiosity package and Bloodletter? Yes, both, in the first two hook queries. Rocks and streamlining were partial, and control vs turbo was missed. See [the back-test](findings/2026-12-11-yshtola-backtest.md).

## Open questions
- [ ] **Grand Arbiter:** first full discovery pass, before the reviewer sees the deck.
- [ ] **Y'shtola and mill:** Mindcrank turns her 2 damage to each opponent into mill. Is a drain-and-mill line competitive with the Exquisite Blood finish?
- [ ] **Y'shtola and Approach of the Second Sun:** mana value 7 triggers her and gains 7 life. Does it fit control, and how does it compare with the Exquisite Blood finish?
- [ ] **Grand Arbiter and Approach:** it costs 5 under his discount. Is it a second angle that bypasses combo hate?
- [ ] **Commander Spellbook:** pull every combo for WUB and WU, and classify the unplayed ones. (Partly done: `find-my-combos` on Y'shtola v1.2, 87 near-misses classified in the back-test. Its `variants?q=card:` search didn't filter.)
- [ ] **Y'shtola and Papalymo Totolymo:** power 1, so Delney doubles it. It triggers on *every* noncreature spell (1 to each opponent, gain 1), which starts the Blood loop. It was generated in the back-test but not compared.
- [ ] **Kitten–Teferi loop, decking:** how many draws does lethal cost with each rock (Sol Ring, Mana Vault, Basalt) and amplifier? Needs the assembly simulation.
- [ ] **Tandem Lookout with Delney:** up to 12 mandatory draws per spell. In long games, is decking a real risk?
- [ ] **Treachery and Rewind over Counterspell and Dovin's Veto** (trigger density, v1.3 question 4): measure triggers per game.
- [ ] **New sets:** scan the last 12 months of cards for each studied hook.

## Skill improvements
- [x] **2026-12-11, from the Y'shtola back-test:**
  - **Scope and budget step:** focused, full pass or reopen, with default limits on requests, candidates and comparisons, and a ranking before comparing.
  - **Stopping rules:** answered, budget, diminishing returns or saturation, and the report names which one fired.
  - **Anti-synergy check:** each candidate against the deck's own hooks and constraints, written down before generating.
  - **Archetype check:** after the route map, raised as a question for the user.
  - **Mana and structure pass:** against the staples fast-mana list and the simulator; flag only.
  - **New "worse for this deck" class.**
  - **Comparison template:** the skill now points to `research/findings/TEMPLATE.md`, which blind runs may read.
  - **Commander Spellbook:** use find-my-combos with the whole list.
  - **Recording:** step 5 now covers `win-routes.md`.
  - **Commander status table:** added to the README.
  - **Back-test procedure:** written out.
- [ ] **Re-calibrate the default budgets** after the next 2–3 sessions. The full-pass defaults rest on a single run.
- [ ] **Second back-test with the improved skill:** does it now raise control or turbo, and find Mox Amber and the land count? Use a different case to avoid overfitting, for example Grand Arbiter v1.1 after it's reviewed.

## Tooling to build
- [ ] `scripts/hook_search.py`: Scryfall search for each hook, within a colour identity, least popular first (Scryfall's `edhrec_rank`).
- [ ] `scripts/combo_graph.py`: tag each card with the events it causes and triggers on, from its rules text; find loops (combos) and chains (engines); check against Commander Spellbook.
- [ ] **Package assembly simulation:** now the general goldfish simulator, `scripts/goldfish.py` (plan and status in `scripts/goldfish_lib/README.md`). Phase 3's `assembled` goal makes step 4's comparisons numerical.
