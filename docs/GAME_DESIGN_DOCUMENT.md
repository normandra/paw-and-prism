# Paw & Prism — Living Game Design Document (GDD)

> **Status:** Living Design Reference (`v3.1`, Code-Verified + Playtested)  
> **Engine & Renderer:** Godot `4.7.2` (`GL Compatibility`)  
> **Live Web Build:** https://normandra.github.io/paw-and-prism/  
> **Repository:** https://github.com/normandra/paw-and-prism  
> **Related Docs:** [docs/ITEMS_AND_SKILLS.md](https://github.com/normandra/paw-and-prism/blob/main/docs/ITEMS_AND_SKILLS.md) · `.agents/skills/fun-playtester/SKILL.md`  
> **Target Platforms:** Web (Installable standalone HTML5/WASM PWA with Network-First Service Worker `build/pwa_service_worker.js`, stripped via `build/web_custom.py`), Android (`arm64-v8a` Portrait APK), macOS, Windows, Linux

---

## 1. High Concept, Core Pillars & Gameplay Loop

**Pitch:** *Vampire Survivors meets Slay-the-Spire Card Forging & Relic Shops in a compact Brotato-style 3D meadow.* Play as **Mochi the Shiba** (*Acorn Forgemaster*), weave one-handed through 20 minutes of escalating critter swarms inside a tight `56×56m` fenced arena with a live HUD Minimap, collect Gold from slain critters and chests, visit **15 deterministic Brotato-paced Caravan Shops** (Round 1 at `00:45`, then ~`1m–1.5m` rounds) to draft **Template Cards**, **Add-on Cards**, and **Slay-the-Spire Relics**, fuse Add-ons permanently onto active cards with juicy anvil-forging animations, and survive 3 telegraphed bosses.

### Core Design Pillars (`v3.1`)

| Pillar | Implementation Reality | Primary Code Owners |
|---|---|---|
| **1. Streamlined Single Hero** | Focuses 100% of balance and animation polish on `Mochi the Shiba` (`110 HP`, `6.7 m/s` speed, Acorn Wand) | `scripts/data/hero_database.gd`, `scripts/visuals/chibi_mesh_factory.gd`, `scripts/entities/player_controller.gd` |
| **2. Slay-the-Spire Card Forging & Relics** | Equip **Template Cards**, permanently forge consumed **Add-on Cards** onto Templates (displaying full explanation text on cards), and collect **12 passive Relics** | `scripts/data/card_database.gd`, `scripts/data/relic_database.gd`, `scripts/models/card_instance.gd`, `scripts/ui/card_widget.gd` |
| **3. Brotato-Paced Caravan Shops (~1m Rounds)** | Combat drops **Gold** instead of random cards; **15 Caravan Shops** open deterministically (first at `00:45`, then `60s -> 75s -> 90s` rounds, deferred if a Boss is active) with Rerolls, `3` Templates, `4` Add-ons, and `2` Relics | `scripts/systems/shop_manager.gd`, `scripts/ui/shop_panel.gd`, `scripts/systems/loot_manager.gd`, `scripts/systems/wave_director.gd` |
| **4. Compact Arena + Live Minimap** | Tight `56×56m` timber-fenced meadow (`ARENA_HALF_SIZE = 28.0`) + real-time HUD **Minimap** tracking Mochi, Critters, Elites, Bosses, Gold, and Chests | `scripts/visuals/arena_builder.gd`, `scripts/ui/minimap_widget.gd`, `scripts/ui/hud_controller.gd` |
| **5. Anvil Forging & Focus Pruning** | `ForgeAnimationOverlay` animates fusion (`Shockwave + Golden Anvil`) under rarity forge caps (`Common 1..Legendary 4`, `+1` via *Masterwork Anvil*), while the **Deck Focus** curve rewards lean forged decks (`<= 3` cards) | `scripts/ui/forge_animation_overlay.gd`, `scripts/ui/inventory_panel.gd`, `scripts/data/balance_config.gd` |

### Core Moment-to-Moment & Macro Loop

```mermaid
flowchart LR
    M["Move & Kite in 56x56m Arena"] --> G["Collect Gold Coins, Pouches & Chests"]
    G --> S["Brotato-Paced Caravan Shop (~1m Rounds, Templates, Add-ons & Relics)"]
    S --> D["Open Card Deck & Forge [Tab]"]
    D --> F["Forge Add-on -> Animated Anvil Fusion (Consumes Add-on, Explains Effect)"]
    F --> M
    M --> B["Defeat 3 Scripted Bosses (06:30 -> 13:00 -> 19:30)"]
    B --> V["Victory! Meadow Saved!"]
```

---

## 2. Fun Concept, Strategic Fun Pillars & Playtest Audit

### 2.1 Core Fun Fantasy — *"Tactile Anvil Deckbuilder in a Compact Arena"*
Paw & Prism's magic comes from combining four distinct thrills inside a fast, readable 20-minute session:
1. **Slay-the-Spire Synergy Discovery:** Turning a basic starter projectile into a chained, igniting, ricocheting engine by combining compatible Add-ons and Relics (e.g., `Frost Chill` + `Frost Shatter` + `Glacier Compass`, or `Sniper Focus` + `Double Echo` + `Turret Overclock` + `Glass Spark`).
2. **Tactile Anvil Permanence:** Unlike forgettable passive stat ticks, consuming an Add-on plays a full-screen forging animation (`FORGING ...`), illuminates rarity pips on the HUD icon (`ACRN+1`), and visibly reshapes weapon behavior immediately upon unpausing.
3. **Brotato Shop Tension & Deck Focus Pruning:** Every extra active Template past `3` slows the entire deck's cooldowns (`compute_deck_cd_mult(N)`), forcing hard choices between wide multi-skill coverage vs concentrated forged engines.
4. **Compact-Arena Knife-Fight Pacing:** Tight `56×56m` walls keep action dense and boss telegraphs intense without empty cross-map downtime.

### 2.2 The 6 Strategic Fun Pillars (Evaluation Framework)
Evaluated continuously using the reusable **`fun-playtester`** workflow (`.agents/skills/fun-playtester/SKILL.md`):

| Pillar | What Great Looks Like | `v3.1` Playtest Score | Live Finding (`e1b30fa`, `1280×720`) |
| :--- | :--- | :---: | :--- |
| **1. Early-Game Hook & TTFD (`0:00–3:00`)** | Meaningful build or tactical choice within seconds of pressing Play | **2.0 / 10** | **180s decision desert.** Fixed `Mochi` + `Acorn Barrage` + `20G`; zero drops or Shop access before `03:00`; `Deck [Tab]` starts empty (`0` spare Templates/Add-ons). |
| **2. Moment-to-Moment Combat Agency** | Positioning, dodging, aiming, or resource spending beats brain-off circle-kiting | **3.0 / 10** | Movement-only (`WASD`/stick) + nearest auto-aim; no dash, no manual aim toggle, no active skill. Standing still dies in ~3–6s, while wide loops avoid 100% of `0:00–7:00` mobs (`6.7` vs `3.8–5.8` spd). |
| **3. Strategic Buildcraft & Forging Depth** | Scarcity, synergies, tradeoff keystones, and exciting deck pivots | **7.5 / 10** | **Strongest pillar.** Rarity caps (`1/2/3/4`), tag rules, Deck Focus tax, `24` distinctive Add-ons, and `12` Relics create genuine build puzzles once Shops begin. |
| **4. Risk-Reward & Spatial Arena Objectives** | Reasons to break safe kiting loops and contest territory | **2.5 / 10** | Flat `56×56m` meadow (`18` non-colliding shrubs). Worst offender: `_open_shop_ui` calls `collect_all_ground_gold()`, auto-sweeping all uncollected coins for free at `03:00`, removing coin-dive risk. |
| **5. Pacing Curve & Micro-Goal Cadence** | Frequent mini-peaks between Caravan Shops, Elites, Chests, Surges, and Bosses | **3.5 / 10** | Smooth mid/late Shop + Boss cadence, but Minutes `0:00–3:00` drag; ranged foes (`gloom_fox`) wait until `07:00` (`420s`) and exploders (`shroom_toad`) until `10:40` (`640s`). |
| **6. Combat Feel, Feedback & Clarity** | Crisp telegraphs, responsive hits, scannable cards, bug-free delivery | **6.5 / 10** | Strong 3D silhouettes, hit flashes, Minimap, `Fits Equipped Deck` badges, and Forge overlay. Hurt by enemy clumping (`checked > 5` separation cap), Shop scroll fold (`MinSize 605×1089`), squished Deck Focus pill, and stale PWA cache. |

### 2.3 Root Causes Behind Current Early-Game Critique (*"No decision making, just running in circles"*)
1. **Zero Macro Choices Until `180s`:** [hero_database.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/data/hero_database.gd) locks a single starter kit, [wave_director.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/systems/wave_director.gd) delays Shop 1 to `03:00`, and [loot_manager.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/systems/loot_manager.gd) drops only Gold in standard runs.
2. **Free Full-Arena Gold Vacuum:** [main_game.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/main_game.gd) invokes `loot_manager.collect_all_ground_gold()` when Shops open, erasing risk-reward tradeoffs around coin retrieval.
3. **Zero Active Verbs Beyond Walking:** [player_controller.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/entities/player_controller.gd) exposes only planar movement and [skill_executor.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/systems/skill_executor.gd) auto-targets `grid.find_nearest(player_pos, 26.0)`.
4. **Delayed Enemy Role Diversity & Herding Overlap:** Every critter before `07:00` (`420s`) runs straight at Mochi slower than `6.7 m/s`, while [spatial_grid.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/systems/spatial_grid.gd) caps separation checks at `checked > 5`, collapsing swarms into one trailing ball.
5. **Dead Discard Sink & Live Web/UI Delivery Bugs:** Spare cards discard for `0G` ([hero_stats.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/models/hero_stats.gd)), Add-ons start below the desktop scroll fold in [shop_panel.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/ui/shop_panel.gd), the Deck Focus pill compresses in [inventory_panel.gd](https://github.com/normandra/paw-and-prism/blob/main/scripts/ui/inventory_panel.gd), and `progressive_web_app/enabled=true` in [export_presets.cfg](https://github.com/normandra/paw-and-prism/blob/main/export_presets.cfg) keeps returning web browsers pinned to stale cached `v3.0` builds.

### 2.4 Strategic Fun Evolution Roadmap *(Candidate Upgrades — Not Yet Implemented in `v3.1`)*

| Priority | Proposal Concept | Problem Solved | Strategic / Tactical Agency Added | Effort |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Starter Kit Draft (`0:00`) + Field Supply Satchel (`0:45`) + Shop 1 at `02:00`** | Cuts TTFD from `180s` -> `0s` | Choose 1 of 3 starter kits at `0:00`, then draft instant Add-on vs `+35G & +20 HP` vs `+1 Forge Slot` at `0:45` | **`S`** |
| **2** | **Kinetic Paw-Dash (`Space`/`Shift`) + Prism Reflex Graze** | Breaks walk-only perimeter kiting | Burn Dash safely to escape or graze telegraphs/projectiles for `+50%` cast speed + bonus Gold | **`S`** |
| **3** | **Card Salvage (`50%` Gold) + Shop/Deck UI & PWA Cache Fix** | Unlocks shop pivots & fixes stale web delivery | Liquidate spare cards to protect `<=3`-card Deck Focus or afford key Relics/Rerolls | **`S`** |
| **4** | **Manual Aim Toggle (`[Q]`) + Coin-Charged Prism Focus (`[E]`) & Remove Free Gold Vacuum** | Fixes auto-aim passivity & coin apathy | Physically collect coins to fill Overdrive (`[E]`) and toggle cursor aim (`+15%` crit / snipe priority) | **`M`** |
| **5** | **Early Enemy Role Diversity (`0:35–2:00`) & Flanking AI** | Ends 7m melee chaser monotony & clumping | Telegraphed Hedgehog lunges (`0:35`), early Gloom Fox ranged (`01:15`), Shroom-Toad (`02:00`), `checked > 10` separation | **`M`** |
| **6** | **Rotating Prism Shrines (`0:30+`) & 4 Mid-Ring Cover Pillars** | Eliminates edge-hugging safety | Contest timed Minimap Shrine zones (`5s` hold) around cover pillars for free Add-ons / Relic vouchers | **`M`** |

---

## 3. Hero, Controls, Arena & Onboarding

### 3.1 Playable Hero (`hero_database.gd`, `balance_config.gd`)

| Hero | Title | Base HP | Move Speed | HP Regen | Base Crit | Hit Invuln | Contact Radius | Starting Kit |
|---|---|---:|---:|---:|---|---:|---:|---|
| **Mochi the Shiba** | *Acorn Forgemaster* | `110.0` | `6.7 m/s` | `0.25 HP/s` | `8.0%` chance / `165.0%` mult (`x1.052` avg) | `0.30s` | `0.68m` | Uncommon `Acorn Barrage` (`0/2` Forges) + `35 Gold` |

### 3.2 Controls & Platform Input

| Input | Action | Notes |
|---|---|---|
| `WASD` / `Arrow Keys` | 8-directional movement | Clamped to `±26.5m` inside the `56×56m` meadow (`ARENA_HALF_SIZE - 1.5`) |
| **Touch Drag** *(Mobile)* | Floating analog joystick | Drag-anywhere one-handed movement; auto-enabled on touch devices, Android, or `?mobile=1` |
| **Touch Swipe** *(Modals)* | Vertical momentum scroll | `TouchScrollContainer` (`SCROLL_MODE_DISABLED` horizontal) |
| `Tab` / `I` | Toggle Card Deck & Forge | Pauses run (`Active \| Templates \| Add-ons`) or hops between Caravan Shop & Deck |
| `Esc` | Pause / Resume / Back | Closes Shop or Deck cleanly |
| `M` | Toggle audio mute | Procedural `SfxManager` (`15` synthesized WAV samples) |
| `F3` / (`F7`,`F8`,`F9` w/ `?review=1`) | FPS & review debug shortcuts | `F7`: Open Caravan Shop · `F8`: Seed `160G` + `2` Relics + `2` Templates + `4` Add-ons · `F9`: Victory Screen |

### 3.3 Compact Arena, Minimap & 4-Step Guided Tutorial
- **Arena (`arena_builder.gd`):** `56×56m` (`ARENA_HALF_SIZE = 28.0`) bordered by timber fence rails, corner posts, and glowing lanterns, with a central circular stone plaza and `18` visual-only midground shrubs (`8.5–24.5m`). Camera follows smoothly overhead with screen-shake trauma.
- **Live Minimap (`minimap_widget.gd`):** Displays the arena boundary, center plaza, Mochi (cyan), critters/Elites/Bosses (red/purple), dropped Gold, and Gold Chests.
- **Guided Tutorial (`tutorial_director.gd`):** Starts bare-pawed (`0` cards, `0G`) -> loot `Uncommon Acorn Barrage` and equip it in Deck (`Step 1/4`) -> auto-cast clears `3` critters (`Step 2/4`) -> pick up `40G` Pouch to open Tutorial Caravan Shop -> buy `Multi-Shot` (`30G`, `Step 3/4`) -> animate forging onto `Acorn Barrage` -> clear `5`-critter finale wave (`Step 4/4`) -> Tutorial Victory. *(Note: `Honey Slam`, `Starlight Orbs`, `Blazing Burn`, and `Golden Acorn` also appear on Tutorial Shop shelves.)*

---

## 4. Complete Itemization System (`v3.1`)

### 4.1 Core Card, Forging & Compilation Rules (`game_enums.gd`, `hero_stats.gd`, `card_instance.gd`)
- **Card Kinds:** **Template Cards** (`10` active abilities) and **Add-on Cards** (`24` permanent modifiers consumed on forge).
- **Forge Capacity by Template Rarity:**
  - `Common` -> **`1`** slot | `Uncommon` -> **`2`** slots | `Rare` -> **`3`** slots | `Legendary` -> **`4`** slots  
  - Relics (`Masterwork Anvil`) add `+1` maximum Forge Slot to all current and future Templates (`bonus_forge_slots = 1`).
- **Deck & Pouch Caps:** Spare pouch holds up to `36` Templates (`MAX_TEMPLATE_INV`) and `36` Add-ons (`MAX_ADDON_INV`). Equipped active deck size is **unlimited**, governed by the **Deck Focus Cooldown** curve (`BalanceConfig.compute_deck_cd_mult`).
- **Tag Compatibility (`CardDatabase.does_addon_apply`):** An Add-on with `required_tags` applies only if the target Template shares at least one listed `SkillTag`; Add-ons with empty `required_tags` (`Any Template`) fit all 10 Templates.
- **Deterministic Compilation & Stacking (`HeroStats.compile_card_config`):** Forged Add-ons group by ID so forge order never changes math; minimum compiled cooldown floors at **`0.18s`**; multi-projectile or multi-orb hits hitting the same enemy inside one cast (`cast_uid`) scale subsequent hits by **`VOLLEY_REPEAT_MULT = 0.30×`**.
- **Deck-Wide Reactive Utility Stacks (`recompute()`):** Utility/Defense Add-ons (`Glass Spark`, `Ember Corpse`, `Frost Shatter`, `Zoomies Frenzy`, `Bramble Thorns`, `Star Shield`, `Nine-Lives Bell`) aggregate total stacks across all equipped Templates.

### 4.2 All 10 Template Cards (`card_database.gd` & `balance_audit.gd`)

| Card (Short) | Category | Skill Tags | Base DMG | Base CD | Proj / Chain / Pierce / Area / Spd | T0 ST DPS | Role & Behavior |
|---|---|---|---:|---:|---|---:|---|
| **Acorn Barrage** (`ACRN`) | Attack | `Projectile`, `Physical` | `21.0` | `0.70s` | `1` proj, `0` chn, `0` prc, `0.55m` r, `22.0` spd | `31.6` | Aimed woodland acorn bolt at nearest critter (Mochi's Uncommon starter) |
| **Starlight Orbs** (`STAR`) | Spell | `Spell`, `Orbit`, `AoE` | `16.0` | `0.58s` | `2` orbs, `99` prc, `3.4m` orbit r, `3.4` spd | `37.7` | Rotating blades orbiting Mochi that continuously cleave nearby packs |
| **Honey Slam** (`SLAM`) | Attack | `Melee`, `AoE`, `Physical` | `38.0` | `1.40s` | `1` slam, `99` prc, `4.0m` radius | `28.6` | Heavy sticky shockwave around Mochi that chills/slows critters |
| **Whisker Lightning** (`ZAP`) | Spell | `Spell`, `Chain`, `Lightning` | `24.0` | `0.92s` | `1` bolt, `2` chains, `1.0m` r, `30.0` spd | `27.4` | Fast high-velocity static shot that arcs across clusters |
| **Petal Cyclone** (`PETL`) | Attack | `AoE`, `Projectile`, `Physical` | `14.0` | `1.15s` | `6` petals, `1` prc, `0.55m` r, `15.0` spd | `12.8` | Spiral burst of 6 piercing petals for omnidirectional crowd shave |
| **Fireball Berry** (`FIRE`) | Spell | `Projectile`, `Spell`, `AoE`, `Fire` | `30.0` | `1.28s` | `1` bolt, `3.0m` blast r, `18.0` spd | `31.6` | Explosive ember projectile with inherent Fire Burn (`22%` DPS) |
| **Frost Nova** (`FRST`) | Spell | `Spell`, `Projectile`, `AoE`, `Cold` | `19.0` | `1.55s` | `8` icicles, `1` prc, `4.0m` nova r, `15.0` spd | `12.9` | Inner frost nova + 8 outward chilling shards (inherent `26%` slow) |
| **Boomerang Bone** (`BONE`) | Attack | `Projectile`, `Physical` | `22.0` | `1.20s` | `1` bone, `99` prc, `0.75m` r, `18.5` spd | `19.3` | Spinning piercing bone that sweeps through packs and returns to Mochi |
| **Meteor Pinecone** (`PINE`) | Spell | `Spell`, `AoE`, `Fire` | `56.0` | `2.25s` | `1` drop, `99` prc, `4.0m` blast r | `39.1` | High-impact fiery pinecone strike targeting dense packs (`+Fire Burn`) |
| **Spirit Bees** (`BEES`) | Attack | `Minion`, `Projectile`, `Physical` | `17.0` | `1.05s` | `2` bees, `0.55m` r, `16.5` spd | `22.1` | Built-in homing spirit bees that chase down Priority / Boss targets |

*(T0 ST DPS measured at `Common`, `1.0×` Deck CD, baseline expected crit `×1.052`, `2` target hits for `Spirit Bees`, `1` hit otherwise.)*

### 4.3 All 24 Add-on Cards (`card_database.gd`, `balance_config.gd`, `hero_stats.gd`)

#### A. 10 Core Skill Modifiers

| Add-on (Short) | Rarity | Applies To | Exact Mechanical Rules & Stacking (`k` stacks) |
|---|---|---|---|
| **Multi-Shot** (`MULT`) | Uncommon | `Projectile / Orbit` | `+2 * k` Fan Shots (or Orbiters); hit dmg `× 0.78^k` |
| **Chain Bounce** (`CHN`) | Uncommon | `Projectile / Chain` | `+2 * k` bounces; hit dmg `× 0.92^k` |
| **Twin Fork** (`FORK`) | Uncommon | `Projectile` | Splits ×2 on hit (`min(2, k)` fork generations); hit dmg `× 0.90^k` |
| **Deep Pierce** (`PRCE`) | Common | `Projectile` | `+3 * k` enemy pierces with zero damage penalty |
| **Homing Seekers** (`HOME`) | Common | `Projectile` | Enables homing steering; proj speed `× (1 + 0.15k)`; dmg `× 0.95^k` |
| **Double Echo** (`ECHO`) | Rare | `Any Template` | `+1 * k` delayed repeat casts (or `+k` Orbiters); dmg `× 0.74^k` |
| **Giant Blast** (`WIDE`) | Uncommon | `AoE / Orbit` | Increases blast / orbit radius by `× (1 + 0.45k)` |
| **Blazing Burn** (`BURN`) | Common | `Any Template` | Ignites targets (`22%` hit DPS over `3.0s`); `+15%` burn mult per stack above 1 |
| **Frost Chill** (`CHIL`) | Common | `Any Template` | Applies `2.2s` Chill (`0.74×` enemy speed) — enables `Frost Shatter` & `Glacier Compass` |
| **Life Siphon** (`HEAL`) | Uncommon | `Any Template` | Heals `2.2% + 1.2%(k-1)` of hit damage, capped at `2.5 HP / 0.35s` global ICD (`7.14 HP/s` ceiling) |

#### B. 10 Behavioral & Tradeoff Keystones

| Add-on (Short) | Rarity | Category | Applies To | Exact Mechanical Rules & Tradeoffs |
|---|---|---|---|---|
| **Sniper Focus** (`SNIP`) | Rare | Keystone | `Projectile` | Overrides projectile count to **`1`**; `+50%` speed (`1.50×`), `+2 * k` pierce, dmg `× 1.42 × 1.25^(k-1)` |
| **Short Barrage** (`BARG`) | Uncommon | Keystone | `Projectile / Orbit` | `+2 * k` projectiles; lifetime halved `max(0.30, 0.52^k)` |
| **Glass Spark** (`GLSS`) | Rare | Keystone | `Any Template` | Card deals `+52% * k` dmg (`1 + 0.52k`); Hero takes `+35%` incoming dmg per total stack in deck (**capped at `2.40×`**) |
| **Ember Corpse** (`EMBR`) | Uncommon | Spell | `Any Template` | Slain critters erupt for `16 + 6*(k-1)` Fire AoE in `3.0m` radius (`0.25s` kill-proc ICD) |
| **Frost Shatter** (`SHAT`) | Uncommon | Spell | `Any Template` | Chilled kills burst for `16 + 6*(k-1)` Cold AoE in `3.6m` radius (`0.25s` kill-proc ICD) |
| **Gravity Slam** (`GRAV`) | Uncommon | Utility | `AoE` | AoE impacts pull critters inward toward blast center; `+15% * (k-1)` extra radius |
| **Edge Ricochet** (`RICO`) | Uncommon | Utility | `Projectile` | Projectiles rebound off the `56×56m` arena walls; `+12% * (k-1)` projectile speed |
| **Nova Barrage** (`NOVA`) | Legendary | Keystone | `Projectile` | Fires full `360°` ring (`min 6 + 2*(k-1)` shots per volley) |
| **Cadence Burst** (`CADN`) | Rare | Keystone | `Any Template` | Every `4th` cast fires a `24 + 10*(k-1)` damage `4.0m` nova; card cooldown `× 1.20^k` |
| **Turret Overclock** (`TURT`) | Rare | Keystone | `Any Template` | Standing still boosts cast rate `1.65× + 0.25×*(k-1)`; moving slows cast rate to **`0.80×`** |

#### C. 4 Utility & Defense Add-ons *(Applies to: `Any Template`)*

| Add-on (Short) | Rarity | Exact Rules & Scaling (`total` stacks across equipped deck) |
|---|---|---|
| **Zoomies Frenzy** (`ZOOM`) | Common | Kills grant `1.8s` Frenzy: `+18% (+6%/stack)` Move Speed & `+15% (+5%/stack)` Cast Rate |
| **Bramble Thorns** (`THRN`) | Uncommon | Taking damage triggers an `18 + 8*(stack-1)` dmg `3.8m` bramble blast (`2.0s` cooldown) |
| **Star Shield** (`SHLD`) | Rare | Taking damage spawns `3` guard stars orbiting for `3.8s` (`14 + 5*(stack-1)` dmg, `8.5s` cooldown) |
| **Nine-Lives Bell** (`LIFE`) | Legendary | Cheats fatal hit: restores `45%` Max HP + `1.4s` invulnerability (`105s` base CD, `-20s`/extra stack, min `30s`) |

### 4.4 All 12 Slay-the-Spire Relics (`relic_database.gd`, `hero_stats.gd`)

| Relic | Rarity | Base Cost | Short Tag | Exact Passive Effect |
|---|---|---:|---|---|
| **Clover Magnet** | Common | `65G` | `2.4x Mag & +15% Gold` | `2.40×` Gold magnet pull radius & `+15%` Gold value |
| **Golden Acorn** | Uncommon | `70G` | `+30% Gold` | `+30%` Gold gained from all pickups (additive with Clover Magnet) |
| **Swiftwind Feather** | Uncommon | `70G` | `+12% Spd & +50% Mag` | `+12%` Move Speed & `1.50×` Gold magnet pull radius |
| **Merchant's Bell** | Uncommon | `75G` | `20% Discount` | `0.80×` Shop purchase & Reroll prices (minimum `5G`) |
| **Endless Honey Jar** | Uncommon | `75G` | `+25 HP & +15/Shop` | `+25` Max HP and restores `15 HP` on every Caravan Shop entry (non-tutorial) |
| **Bramble Collar** | Uncommon | `75G` | `+30 HP & +0.25s iFrame` | `+30` Max HP and `+0.25s` post-hit invulnerability (`0.55s` total) |
| **Prism Dice** | Rare | `80G` | `+10% Crit` | `+10%` Crit Chance (`18%`) and `+25%` Crit Damage (`190%`) deck-wide |
| **Ember Lantern** | Rare | `85G` | `+40% Burn & +1.5s` | All Burn effects deal `1.40×` DPS and last `+1.5s` (`4.5s` total) |
| **Glacier Compass** | Rare | `85G` | `+18% vs Chilled` | Chilled critters take `1.18×` damage from all hits |
| **Meadow Hourglass** | Rare | `90G` | `-15% Cooldown` | `0.85×` Cooldown on all equipped Template Cards |
| **Masterwork Anvil** | Legendary | `95G` | `+1 Forge Slot` | Expands maximum Forge Slots by `+1` on all current & future Templates (`2..5`) |
| **Prism Mirror** | Legendary | `110G` | `Every 5th Echoes` | Every `5th` Template Card cast triggers an immediate bonus Echo cast |

### 4.5 Caravan Shop & Gold Economy (`shop_manager.gd`, `balance_config.gd`, `loot_manager.gd`)
- **Brotato-Paced Shop Cadence (`15` Shops per 20-Min Run):**
  - **Early (`0:00–06:00`):** `00:45`, `01:45`, `02:45`, `03:45`, `04:45`, `06:00` (*Pre-Boss 1*, ~`45–60s` rounds).
  - **Mid (`06:30–12:30`):** `07:30`, `08:45`, `10:00`, `11:15`, `12:30` (*Pre-Boss 2*, `75s` rounds).
  - **Late (`13:00–19:30`):** `14:15`, `15:45`, `17:15`, `18:45` (*Pre-Boss 3*, `90s` rounds).
  - Shops never interrupt an active Boss fight — if `active_boss` is alive when a Shop timer hits, the Caravan defers (`Shop N after Boss`) and opens cleanly right after defeating the Boss.
- **Shelf Stock per Shop:** `2` unowned **Relics** + `3` **Templates** (Slot 0 guaranteed `>= Uncommon` once `elapsed >= 40s`) + `4` **Add-ons** (Slots 0–1 re-roll up to 8 times to bias compatibility toward already-equipped Template tags).
- **Pricing & Reroll Curve:**
  - Templates: `Common = 45G`, `Uncommon = 65G`, `Rare = 90G`, `Legendary = 125G`.
  - Add-ons: `Common = 35G`, `Uncommon = 50G`, `Rare = 70G`, `Legendary = 100G`.
  - Reroll Cost: `15G + 10G * reroll_count` (discounted by `Merchant's Bell` `0.80×`).
- **Time-Scaled Rarity Probabilities (`0:00 -> 20:00`):**
  - **Template Rarity Weights:** `Common` `50% -> 14%` · `Uncommon` `36% -> 34%` · `Rare` `12% -> 36%` · `Legendary` `2% -> 16%`.
  - **Add-on Rarity Bias:** Weighted by `4 - rarity` copies before `45%` run time (`09:00`), flattening to `2 + (rarity % 2)` afterward.
- **Gold & Healing Income (`balance_config.gd`, `loot_manager.gd`):**
  - Starting Gold: **`35G`** (Est. Round 1 Shop #1 budget `~88G` with `00:28` Chest; `20m` estimated total budget `~2,080G`).
  - Regular critters: `62%` chance to drop `2G` (`+1G` at `38%` probability from `10:00` onward).
  - Elites: **`22G`** + **`12.0 HP`** heal · Bosses: **`65G`** (`22+22+21`) + **`35.0 HP`** heal · Gold Chests: **`28G`** + **`20.0 HP`** heal.
  - Pickup Magnet: `3.2m` base radius (`GOLD_MAGNET_BASE`), scaled by Relics. Opening any Shop triggers `collect_all_ground_gold()`.

---

## 5. Enemies, Wave Progression & 3-Boss Gauntlet

### 5.1 Regular Enemy Roster (`enemy_database.gd`, `enemy_entity.gd`)

| Enemy | ID | Base HP | Base Spd | Base DMG | Radius | AI & Special Behavior | First Wave |
|---|---|---:|---:|---:|---:|---|---|
| **Dewdrop Frog** | `slime_frog` | `42.0` | `3.8` | `11.0` | `0.65m` | Straight-line melee chaser (`10 XP` metadata unused in `v3.1`) | `00:00` |
| **Spiky Hedgehog** | `hedgehog` | `58.0` | `5.2` | `14.0` | `0.65m` | Fast melee runner | `00:00` |
| **Flap Owl-Bat** | `bat_owl` | `50.0` | `5.8` | `15.0` | `0.68m` | Fastest early chaser (pushes Mochi's cornering speed) | `00:50` |
| **Tusk Piglet** | `acorn_boar` | `125.0` | `3.9` | `20.0` | `0.85m` | Tanky melee bruiser + Grizzle 50% enrage minion | `02:00` |
| **Gloom Fox** | `gloom_fox` | `84.0` | `4.6` | `18.0` | `0.72m` | **Ranged (`11.5m` stop, `<24m` range):** fires purple bolts every `1.7–2.3s` (`12.5 m/s`, `1.0×` dmg, `0.36m` rad) | `07:00` |
| **Puff Shroom-Toad** | `shroom_toad` | `105.0` | `3.7` | `19.0` | `0.78m` | **Explodes on death:** `3.2m` telegraph (`0.65s` windup, `1.15×` dmg) | `10:40` |
| **Bandit Raccoon** | `raccoon_bandit` | `150.0` | `5.2` | `23.0` | `0.80m` | Endgame tanky fast brawler (`6.66 m/s` at `19:30`, `99%` of Mochi's base speed) | `10:40` |

### 5.2 Shared Combat, Status & Crowd Mechanics
- **Elites:** Spawn first at **`01:05`** (`_elite_timer = 65s`), then every **`80.0s`**: `3.8×` HP, `1.45×` DMG, `1.16×` Speed, `1.28×` radius/scale.
- **Gold Loot Chests:** Spawn first at **`00:28`** (`_chest_timer = 28s`), then every **`85.0s`** (`10–18m` from Mochi).
- **Swarm Surges (`wave_director.gd`):** Trigger at **`02:15, 05:15, 09:30, 15:30, 18:00`**, bursting `14` extra critters (`12` on Web).
- **Knockback & Crowd Separation:** Knockback velocity scales `0.38×` on regular critters, `0.15×` on Elites, `0×` on Bosses. `SpatialGrid.compute_separation` runs on alternate frames per enemy (stopping after `checked > 5`).
- **Elemental Debuffs:** **Burn** ticks every `0.35s` (`22%` hit dmg DPS over `3.0s`, amplified by `Ember Lantern`); **Chill** slows movement to `0.74×` for `2.2s` (enabling `Frost Shatter` and `Glacier Compass`).

### 5.3 Exact 8-Band Wave Escalation (`EnemyDatabase.get_wave_profile`)

| Window | Phase Name | Active Enemy Pool | Interval | Batch | HP Scale | DMG Scale | Speed Scale | Max Active *(Web `0.72×`)* |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `00:00–00:50` | Sunny Meadow | `slime_frog`, `hedgehog` | `0.78s` | `3` | `1.00×` | `1.00×` | `1.00×` | `50` *(`36`)* |
| `00:50–02:00` | Sunny Meadow | `slime_frog`, `hedgehog`, `bat_owl` | `0.70s` | `3` | `1.12×` | `1.05×` | `1.02×` | `58` *(`41`)* |
| `02:00–04:20` | Sunny Meadow | + `acorn_boar` | `0.64s` | `4` | `1.32×` | `1.12×` | `1.05×` | `72` *(`51`)* |
| `04:20–07:00` | Sunny Meadow | `hedgehog`, `bat_owl`, `acorn_boar`, `slime_frog` | `0.58s` | `4` | `1.60×` | `1.22×` | `1.08×` | `88` *(`63`)* |
| `07:00–10:40` | Golden Sunset | `bat_owl`, `acorn_boar`, `gloom_fox`, `hedgehog` | `0.50s` | `4` | `2.15×` | `1.35×` | `1.12×` | `106` *(`76`)* |
| `10:40–14:00` | Golden Sunset | `acorn_boar`, `gloom_fox`, `raccoon_bandit`, `shroom_toad` | `0.44s` | `5` | `2.80×` | `1.48×` | `1.17×` | `120` *(`86`)* |
| `14:00–17:30` | Twilight Grove | `gloom_fox`, `raccoon_bandit`, `shroom_toad`, `acorn_boar`, `bat_owl` | `0.39s` | `5` | `3.55×` | `1.60×` | `1.22×` | `134` *(`96`)* |
| `17:30–20:00` | Twilight Finale | `raccoon_bandit`, `shroom_toad`, `gloom_fox`, `acorn_boar` | `0.36s` | `6` | `4.30×` | `1.72×` | `1.28×` | `145` *(`104`)* |

### 5.4 The 3-Boss Gauntlet (`enemy_database.gd`, `enemy_entity.gd`)

| Time | Boss | Base Stats | Attack Cycle | 50% HP Enrage Trigger |
|---|---|---|---|---|
| `06:30` | **Sir Grizzle**, *Honey-Armored King* (`boss_grizzle`) | `2,000 HP`, `25` dmg, `4.8` spd, `1.85m` rad | Alternates `5.6m` Honey Slam (`0.90s` windup, `1.50×` dmg) & telegraphed Dash (`0.72s` windup -> `3.4×` speed for `0.62s`, `1.35×` dmg) | `1.32×` attack cadence + summons `4` **Tusk Piglets** (`acorn_boar`) |
| `13:00` | **Lady Whiskers**, *Arcane Owl-Empress* (`boss_whiskers`) | `4,500 HP`, `30` dmg, `5.1` spd, `1.95m` rad | 3-step cycle: `7`-bolt (`9` enraged) Arcane Fan (`13 m/s`, `1.0×`), `5` Sky Strike Zones (`2.6m` rad, `0.92s` windup, `1.40×`), and `12`-bolt Ring Nova (`11 m/s`, `0.95×`) | `1.32×` attack cadence (*Arcane Tempest Unleashed!*) |
| `19:30` | **King Bramblehorn**, *Prism Stag-Dragon* (`boss_bramblehorn`) | `9,500 HP`, `33` dmg, `5.5` spd, `2.25m` rad | 3-step cycle: `12`-bolt (`16` enraged) Twin Spiral (`13 m/s`, `1.05×`), `4` staggered Tracking Zones (`2.9m` rad, `0.88–1.24s` windup, `1.45×`), and Inner Nova (`6.2m`, `1.65×`) + `4` Cross Slams (`3.0m`, `1.50×`, `0.98s` windup) | `1.32×` attack cadence + summons `3` **Gloom Foxes** (`gloom_fox`); defeat triggers Victory |

---

## 6. Balancing Architecture, Formulas & Automated Guardrails

All tuning constants live centrally in `scripts/data/balance_config.gd` and are enforced by `tests/balance_audit.gd`.

### 6.1 Key Mathematical Curves
- **Deck Focus Cooldown Tax (`compute_deck_cd_mult(N)`):**  
  `1 Card -> 1.00×` · `2 Cards -> 1.12×` · `3 Cards -> 1.25×` · `4+ Cards -> 1.25 + 0.35 * (N - 3)` (`4: 1.60×`, `5: 1.95×`, `6: 2.30×`).  
  Enforces the 3-card forged endgame sweet spot without locking deck capacity.
- **Same-Volley Repeat Suppression:** `VOLLEY_REPEAT_MULT = 0.30×` prevents multi-orb or multi-projectile shotguns from trivially melting single bosses without tradeoff Add-ons.
- **Sustain Ceiling (`7.39 HP/s`):** Base regen (`0.25 HP/s`) + capped `Life Siphon` (`max 2.5 HP / 0.35s ICD = 7.14 HP/s`) guarantees late-wave Bandit packs (`39.6` dmg) and Boss telegraphs remain lethal rather than facetanked.
- **Risk/Reward Multipliers:** `Glass Spark` scales card damage linearly (`+52%/stack`) while incoming damage scales `+35%` per deck stack up to `2.40×` (`93.7` Boss 3 Cross Slam 1-shots 1-stack Glass Mochi at `110 HP` and 2-shots standard Mochi).

### 6.2 Automated Balance Audit Benchmarks (`tests/balance_audit.gd`)

| Audit Check | Enforced Invariant | Latest Passing Output |
|---|---|---|
| **T0 Baseline Single-Card DPS** | Every starter/Common card within `[10, 40]` ST DPS | `12.8` (*Petal Cyclone*) to `39.1` (*Meteor Pinecone*) |
| **Forged Quality vs Unforged Bloat** | 3-Card Forged > `2.0×` 6-Card Spam; 3-Card Forged > 3 Forged + 3 Raw | `199.0` Still (`125.3` Move) vs `67.1` Spam and `92.4` Bloated |
| **Boss 1 / 2 / 3 TTK Targets** | B1 `[20s, 55s]`, B2 `[30s, 75s]`, B3 Still `[30s, 65s]` | `33.9s` (`Grizzle`), `51.5s` (`Whiskers`), `47.7s` Still (`75.8s` Move, `Bramblehorn`) |
| **Late Trash Threat & Speed** | `19:30` Bandit TTK `<= 9.0s`, `2–5` hits-to-die, speed `>= 90%` Mochi | `5.1s` TTK, `3` hits (`39.6` dmg), `6.66 m/s` (`99%` of Mochi) |
| **Boss 3 Telegraph Lethality** | Cross Slam `2`-shots Standard Mochi, `1`-shots Glass Mochi | `93.7` dmg (`2` Standard hits / `1` Glass hit) |
| **20-Min Gold Shop Budget** | Shop #1 (`00:45`) `>= 75G`; 20m Gold within `[1300, 2600]` across `15` Shops | `~88G` Shop #1; `~2,080G` total (`35` start + kills + `14` Elites + `3` Bosses + `13` Chests) |

---

## 7. Responsive UI, Technical Architecture & CI Verification

### 7.1 Responsive UI & Overflow Prevention
- **`ResponsiveModal` (`scripts/ui/responsive_modal.gd`):** Base class for `ShopPanel`, `InventoryPanel`, and `EndScreen`, clamping modal size via `MarginContainer` (`ModalBounds`) + clipped `PanelContainer` (`clip_contents = true`) and reacting live to `viewport.size_changed`.
- **`UiLayoutGuard` (`scripts/ui/ui_layout_guard.gd`) & `tests/ui_layout_audit.gd`:** Audits viewport containment, scroll horizontal fit, minimum `24×24px` interactive targets, and explicit HUD sibling overlap (`Minimap`, Relics row, Boss bar, Tutorial pill, Toast feed) across **6 viewports × 11 screen states = 66 checks** (`360×640`, `465×828`, `465×1007`, `656×875`, `1075×496`, `1280×720`).
- **Installable Standalone PWA (`build/finalize_pwa.py`, `build/pwa_service_worker.js`):** Web exports install as a standalone PWA (`192×192`, `512×512`, and Android `maskable` icons) using a Network-First + `skipWaiting()` / `clients.claim()` Service Worker so returning players always get fresh builds online while retaining offline fallback.
- **Known UI/Web Quirk Backlog:** `ShopPanel` shelf stack vertical overflow on `1280×800` desktop (`MinSize 605×1089`) and `InventoryPanel` Focus Pill / Title header shrink polish items tracked for the next gameplay pass.

### 7.2 Web WASM Safety & CI Release Pipeline
- **Stripped WASM Constraint:** `build/web_custom.py` compiles with `deprecated = "no"`; static grep checks ensure **`0` occurrences of `Image.create(`** across `scripts/` and `tests/` (always `Image.create_empty(...)`).
- **CI Gates (`.github/workflows/web-release.yml`, `.github/workflows/android-release.yml`):** Every release workflow runs headless import followed by:
  1. `tests/verify_game.gd` (hero, merged rigs, `10` Templates / `24` Add-ons / `12` Relics, SVG artwork, forge caps, Shop, forge animation, tutorial, 3-Boss Victory, `15` procedural SFX).
  2. `tests/balance_audit.gd` (math/TTK/economy suite above).
  3. `tests/ui_layout_audit.gd` (`66` multi-viewport UI invariant checks).
