# Level and Content Design — Wobble Stack

Owner module: `modules/level-content-design.md`. Player rules live in `mechanics.md`; balance/event model in `simulation.md`; Walker cast and story beats in `narrative.md`; asset IDs in `art-assets.md`; feedback in `reward-map.md`. Machine-readable sample levels live in `data/levels/` (`wobble-level/1`).

## 1. Structure

- **Chapters:** 4 — `CH-01 Grandpa's Last Walk`, `CH-02 The Wandering Giants`, `CH-03 The Great Collapse`, `CH-04 The Last Walker`.
- **Content units:** levels, IDs `LVL-<CC>-<NN>` where `CC` = chapter 01–04 and `NN` = 01–06.
- **Launch content:** **4 chapters × 6 levels = 24 levels** (`ASM-005`, `DEC-004`), **28 story beats** (`STB-001..STB-028`), **72 Hearth Pins** (3 per level, IDs `PIN-LVL-CC-NN-1..3`), **8 fully specified sample levels** with JSON fixtures, 6 characters (Tumble + 5 Walkers). Estimated play time: 24 × ~3.5 min + story ≈ **95–120 min** (`ASM-006`), plus optional Pin/3-star mastery.

### Content types (exact counts)
| Type | Definition | Count | Levels |
|---|---|---|---|
| `Tutorial` | Safe first encounter with a core verb in a new context; coach prompts active; one concept at a time. | 2 | LVL-01-01, LVL-04-01 |
| `Story` | Chapter-closing level where a main story reveal lands after the puzzle payoff; combines the chapter's ideas. | 4 | LVL-01-06, LVL-02-06, LVL-03-06, LVL-04-06 |
| `Spectacle` | Unique set-piece (two Walkers joined by a bridge) with a new visual/physical situation; still deterministic. | 1 | LVL-03-05 |
| `Standard` | Practises/combines known mechanics, introduces one tool or twist, includes optional Pins. | 17 | all remaining levels |
| `Relax` | No fail state at all; a whole calm mode. | 0 | `N/A — no separate Relax mode; every level has free Retry/Undo/Gentle Assist and tutoring levels have no fail` |
| `Bonus/Spectacle beyond above` | Cosmetic-only bonus levels. | 0 | `N/A — not in launch scope` |
| `Daily puzzle` / `Endless` / `Sandbox` | Daily or endless modes. | 0 | `N/A — finite story adventure, no live/daily loop (DEC-006)` |

**Relief levels (pacing role, not a separate type):** `LVL-01-05`, `LVL-02-04`, `LVL-03-03`, `LVL-04-04` follow the hardest ramp of each chapter. They introduce no new rule or tool; they lower event pressure, widen `T_safe` or raise the warning window, and give a calmer story beat. They still have a Tip-Out only if the player stays critical; they are simply gentler.

**New-mechanic/twist cadence:** one new idea every 1–2 levels within the first 10 (≤ 5–10 required):
- Ch1: move/carry/place + Tilt Dial (01-01) → counterweight/leverage (01-02) → stacking & height-2 Pin (01-03) → 2.0 s hold + multi-home (01-04) → forecast reading/stumble (01-05) → combine (01-06).
- Ch2: Sneeze + Rope (02-01) → Spring damping (02-02) → Roll + Movable Platform (02-03) → Mood recovery (02-04) → Run/wind (02-05) → Bank + combined tools + first grey dust (02-06).
- Ch3: Drowse Node + Release Valve (03-01) → Waker Chime + stack reach (03-02) → Drowse/homes/rope combo (03-03) → two-node/two-chime engine (03-04) → twin-Walker bridge spectacle (03-05) → storm finale + truth (03-06).
- Ch4: Elder long-step tutorial (04-01) → spring + valve + stack (04-02) → multi-home carrying (04-03) → relief all-tools (04-04) → pre-finale expert (04-05) → 3-phase finale (04-06).

### Launch map (all 24 levels)

| Level ID | Name | Walker | Type | Tier | Relief | New element / twist | Target first-try (`ASM`) | Avg time (`ASM`) | Sample? |
|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | One Wobbly Step | Grandpa | Tutorial | Tutorial | No | Move, grab/place, Tilt Dial, Beacon; slow steps; no Tip-Out | 96% | 90 s | **Yes — JSON** |
| `LVL-01-02` | A Little to the Left | Grandpa | Standard | Easy | No | Counterweight Block; weight × distance | 94% | 120 s | No |
| `LVL-01-03` | Step by Step | Grandpa | Standard | Easy | No | Stacking (height 2) to reach a high Pin; stack sway | 92% | 150 s | **Yes — JSON** |
| `LVL-01-04` | Market Day | Grandpa | Standard | Medium | No | Two homes; first full 2.0 s still-hold; Pin routing | 90% | 180 s | No |
| `LVL-01-05` | The Long Tilt | Grandpa | Standard | Medium | **Yes** | No new tool; read forecast through a stumble cycle | 92% | 150 s | No |
| `LVL-01-06` | Grandpa's Promise | Grandpa | Story | Medium | No | Combine counterweight + stack to wake the heart-latch; Ch1 cliffhanger | 88% | 210 s | No |
| `LVL-02-01` | Hay-Fever Hamlet | Huff | Standard | Medium | No | Sneeze event; Rope Spool + Anchor | 90% | 180 s | **Yes — JSON** |
| `LVL-02-02` | The Long Sneeze | Huff | Standard | Medium | No | Spring Pad damping (×0.65, 4 s re-arm) | 86% | 180 s | No |
| `LVL-02-03` | Rolling Over | Rumble | Standard | Medium | No | Roll event (strong opposite tilt); Movable Platform | 84% | 180 s | No |
| `LVL-02-04` | Lullaby for an Elephant | Rumble | Standard | Medium | **Yes** | Mood lesson (Calm/Worried/Frightened recovery); multi-Pin | 88% | 170 s | No |
| `LVL-02-05` | Don't Look Down, Skitter | Skitter | Standard | Hard | No | Run (faster repeated steps) + wind; platform + spring | 72% | 210 s | No |
| `LVL-02-06` | The Feathered Compass | Skitter | Story | Hard | No | Bank event; rope + spring + counterweight; first grey Drowse dust clue | 68% | 240 s | **Yes — JSON** |
| `LVL-03-01` | The Grey Drift | Huff | Standard | Medium | No | Drowse Node (heavy, fixed) + Release Valve | 74% | 180 s | No |
| `LVL-03-02` | Sleepy Gears | Rumble | Standard | Hard | No | Waker Chime: reach height 2.0, ring to dissolve nearby Drowse | 68% | 210 s | **Yes — JSON** |
| `LVL-03-03` | The Sinking Market | Grandpa | Standard | Hard | **Yes** | Drowse + homes + rope combo; calmer roll cycle | 72% | 210 s | No |
| `LVL-03-04` | The Quiet Engine | Skitter | Standard | Hard | No | Two Drowse nodes + two chimes; grounded storm cycle | 64% | 240 s | No |
| `LVL-03-05` | The Bridge of Backs | Grandpa + Rumble | Spectacle | Hard | No | Twin-Walker bridge: chime + valve + movable platform mass + alternating sways | 60% | 270 s | **Yes — JSON** |
| `LVL-03-06` | The Lullaby Storm | Skitter | Story | Hard | No | All Ch3 tools; storm shelter still-hold; truth about the Unmade Land revealed | 58% | 270 s | No |
| `LVL-04-01` | The Oldest Back | Elder | Tutorial | Tutorial | No | Elder long_step (slow, heavy, 2.0 s warning) on a 14-step deck | 82% | 180 s | No |
| `LVL-04-02` | The Memory Orchard | Elder | Standard | Medium | No | Spring before long step + Drowse valve + stack Pins | 72% | 210 s | **Yes — JSON** |
| `LVL-04-03` | Carrying Everyone | Elder | Standard | Hard | No | Multi-home carrying with platform + chime + counterweights | 64% | 240 s | No |
| `LVL-04-04` | The Weight of the World | Elder | Standard | Hard | **Yes** | All tools, slower calm cycle, story breather before finale | 70% | 210 s | No |
| `LVL-04-05` | The Long Step | Elder | Standard | Expert | No | Pre-finale: all tools, 3 events, no new rule | 55% | 270 s | No |
| `LVL-04-06` | The City That Never Stood Still | Elder + herd | Story | Expert | No | 3-phase finale: both chimes + both Drowse cleared, platform weight, centered Long Step hold with the herd | 50% | 300 s | **Yes — JSON** |

## 2. Difficulty curve

Sawtooth target (`ASM`): ramp ~3 levels → relief → new idea → ramp; first 10 levels average ≈ **90% first-try success** (92, 94, 92, 90, 92, 88, 90, 86, 84, 88 = 89.6%), mid-game 50–74%, final expert 50–55%. These are starting values to validate in playtest/telemetry; adjust level data, never punish or upsell.

| Level range | Tier | New element / pacing | Target first-try | Avg time | Time/move limit | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| 01-01 | Tutorial | Carry/place + Tilt Dial, no fail | 96% | 90 s | None | Confidence, safety | One safe path; 2 objects; all Pins reachable via tutorial stack. |
| 01-02 | Easy | Counterweight, leverage | 94% | 120 s | None | "I see why distance matters" | Heavy block, big lever. |
| 01-03 | Easy | Stacking + high Pin | 92% | 150 s | None | Tactile building, "aha" | Sample; stack height 2; sway live on dial. |
| 01-04 | Medium | Hold + 2 homes | 90% | 180 s | None | Anticipation, closure | First full 2.0 s still-hold. |
| 01-05 | Relief (Medium) | Forecast through stumble | 92% | 150 s | None | Calm after ramp | Wider band; lower event impulse. |
| 01-06 | Story (Medium) | Combine + latch | 88% | 210 s | None | Pride, chapter closure | Ch1 cliffhanger; heart-latch chime. |
| 02-01 | Medium | Sneeze + Rope | 90% | 180 s | None | Planning under known event | Sample; two events. |
| 02-02 | Medium | Spring damping | 86% | 180 s | None | Timing relief | Damping visible on pad. |
| 02-03 | Medium | Roll + platform | 84% | 180 s | None | Spatial insight | Roll reverses expected lean. |
| 02-04 | Relief (Medium) | Mood recovery | 88% | 170 s | None | Safety in amber | First explicit mood prompt; calmer cycle. |
| 02-05 | Hard | Run + wind | 72% | 210 s | None | Focus under faster beat | Quick steps but telegraphed. |
| 02-06 | Story (Hard) | Bank + combined tools | 68% | 240 s | None | Synthesis, cliffhanger | Sample; first grey dust clue. |
| 03-01 | Medium | Drowse + valve | 74% | 180 s | None | Obstacle-as-weight insight | Drowse is a puzzle piece, not an enemy. |
| 03-02 | Hard | Chime + stack reach | 68% | 210 s | None | Vertical "aha" | Sample; chime dissolves Drowse. |
| 03-03 | Relief (Hard) | Drowse + homes + rope | 72% | 210 s | None | Calm under new tool | No new tool; wide band. |
| 03-04 | Hard | Two nodes, two chimes | 64% | 240 s | None | Sequencing | Grounded storm; no new rule. |
| 03-05 | Spectacle (Hard) | Twin-Walker bridge | 60% | 270 s | None | Awe, shared balance | Sample; 16-step deck, two Walkers. |
| 03-06 | Story (Hard) | Storm + all Ch3 tools | 58% | 270 s | None | Mastery, revelation | Midpoint truth; story beat 019–020. |
| 04-01 | Tutorial (Tutorial) | Elder long steps | 82% | 180 s | None | New rhythm confidence | 2.0 s warning; wide deck; no new tool. |
| 04-02 | Medium | Spring before long step + valve | 72% | 210 s | None | Planning ahead | Sample; tighter T_safe 4.0. |
| 04-03 | Hard | Multi-home carrying | 64% | 240 s | None | Ownership, care | Platform + chime + counterweights. |
| 04-04 | Relief (Hard) | All tools, calm cycle | 70% | 210 s | None | Calm before finale | Story breather; no new rule. |
| 04-05 | Expert | Pre-finale, all mechanics | 55% | 270 s | None | Proving mastery | No new rule; 3 events. |
| 04-06 | Story (Expert) | 3-phase finale | 50% | 300 s | None | Climax, closure, pride | Sample; finale mechanics + canon epilogue. |

## 3. Content unit specification and data format

Schema version: **`wobble-level/1`**. Each sample level is one JSON file at `data/levels/LVL-<CC>-<NN>.json`; production levels use the same format and import into `LevelDefinition` ScriptableObjects. Validation rules are implemented in the design-package validator for sample fixtures and repeated in the Unity content validator (`technical-plan.md` §2).

| Field | Rule |
|---|---|
| `schema_version` | Must be `"wobble-level/1"`. |
| `id` | `LVL-<CC>-<NN>` unique, matches file name, chapter matches `CC`. |
| `chapter` | `CH-01`..`CH-04`. |
| `walker` / optional `walker_secondary` | Existing `WALKER-*` IDs; walker matches launch map; secondary only where authored (03-05, 04-06). |
| `name`, `type`, `tier`, `relief` | Name 1–40 chars; type enum `Tutorial/Standard/Spectacle/Story`; tier enum `Tutorial/Easy/Medium/Hard/Expert`; relief bool. |
| `teaching` | One sentence naming the idea taught; non-empty. |
| `story_beats` | Existing `STB-*` IDs mapped in `narrative.md`; may be empty for Standard levels. |
| `music` | Existing `MUS-*` ID. |
| `estimated_time_s` | Positive int, 60–420 (`ASM` until measured). |
| `deck` | `{length_steps: 8–16, pivot_step: within length, t_safe_st: 4.0–7.0, fail_enabled: bool}`; tutorial 01-01 must be `fail_enabled=false`; all others true. |
| `fixed_torque_st` | Number −20..+20; includes all homes/fixed structures (not added twice from `homes`). |
| `homes` | 1–3 entries with unique `HOME-*` IDs, `name`, `x_step` within deck, `width_steps` 1.0–3.0. |
| `objects` | 2–10 entries; unique `OBJ-*` IDs; allowed kinds: `straw_bale`, `light_crate`, `standard_crate`, `counterweight_block`, `drowse_node`, `rope_spool`, `spring_pad`; `mass_st` per kind (0.5/1/2/4/3–5/1/1); `start_x_step` within deck; `start_stack_height`=1; `stackable` true for bale/crate/counterweight, false for drowse/tools; `movable` true; no duplicate start positions. |
| `tools` | `ropes[]` `{id, object_id, anchor_x_steps}` where object kind is rope_spool; `springs[]` `{id, object_id, socket_x_steps}` where object kind is spring_pad; `platform` null or `{id, start_x_step, rail_min_step, rail_max_step, mass_st:2.0}`; `valves[]` `{id, x_step, required}`; `chimes[]` `{id, x_step, reach_height_step:2.0, required, drowse_remove_radius_steps:3.0}`; `beacon {x_step}`; constants `rope_length_steps:4.0`, `spring_cooldown_ms:4000`, `chime_reach_step:2.0`. |
| `pins` | Exactly 3 entries `PIN-<levelID>-1..3`; `x_step` within deck; `height_step` 0.0 or 2.0 (2.0 requires a reachable 2-high stack at that x); no duplicate Pin IDs; all reachable in canonical replay. |
| `events` | 1–4 entries; unique `EVT-*`; kind enum `step/stumble/sneeze/roll/run/bank/gust/long_step`; `at_ms` multiple of 50 and ≥ `warning_ms + 1500`; `repeat_ms` 0 (one-shot) or ≥ `duration_ms + 1500`; `warning_ms` 1500–2000; `impulse_st` −4.0..+4.0 nonzero; `duration_ms` 300–900 multiple of 50; `label` non-empty. |
| `goals` | `beacon` bool; `chimes` array of existing chime IDs; `valves` array of existing valve IDs; `clear_all_drowse` bool. At least one goal must be true. |
| `solution` | Non-empty `steps[]`; `placements[]` covers every non-removed object exactly once; `removed_object_ids[]` subset of Drowse objects (and only if removed via valve/chime in `steps`); `platform_x_step` within rail when platform exists; `pins_collected`=3 for all samples; `expected_torque_st`, `expected_peak_torque_st`, `expected_stars` matching validator; `spring_damps_all_events` bool. |

**Validation required:** unique IDs; allowed enums; in-bounds x/rail; no duplicate non-stack positions; exactly 3 Pins; goals reference existing tools; events meet warning/repeat rules; Pins/Chimes reachable by height/stack/platform; canonical placements cover all objects; torque and star checks pass; if `clear_all_drowse=true`, every Drowse is removed in solution; if a chime/valve goal exists, solution includes it. A level that fails any check is rejected before build/import.

**Example JSON (abbreviated, `data/levels/LVL-01-01.json`):**
```json
{
  "schema_version": "wobble-level/1",
  "id": "LVL-01-01",
  "chapter": "CH-01",
  "walker": "WALKER-GRANDPA",
  "name": "One Wobbly Step",
  "type": "Tutorial",
  "tier": "Tutorial",
  "relief": false,
  "deck": {"length_steps": 10.0, "pivot_step": 5.0, "t_safe_st": 5.0, "fail_enabled": false},
  "fixed_torque_st": 1.5,
  "events": [
    {"id": "EVT-L0101-STEP-A", "kind": "step", "at_ms": 6000, "repeat_ms": 6000,
     "warning_ms": 1500, "impulse_st": 1.0, "duration_ms": 500, "label": "Grandpa's gentle step"}
  ],
  "solution": {
    "placements": [
      {"object_id": "OBJ-L0101-BALE1", "x_step": 7.5},
      {"object_id": "OBJ-L0101-CRATE1", "x_step": 3.5}
    ],
    "pins_collected": 3,
    "expected_torque_st": -0.25,
    "expected_peak_torque_st": 1.25,
    "expected_stars": 3
  }
}
```
The full file contains both homes, all objects, tools and all three Pins; unused keys above are abbreviated only for this printed example and must not be omitted in production data.

## 4. Example content — 8 fully specified samples

All eight samples satisfy the 3-star rule (`DEC-017`): 3 Pins collected, `|T_final| ≤ 0.5·T_safe`, and all-event peak ≤ `T_safe`. Torque is computed in the same unit as the simulation (`st·sp`); spring damping ×0.65 is included where `spring_damps_all_events=true`. Full JSON is linked.

### S1 — `LVL-01-01` One Wobbly Step — Tutorial, Ch1, Grandpa
- **File:** [`data/levels/LVL-01-01.json`](data/levels/LVL-01-01.json). **Teaching:** move, grab/place, read Tilt Dial, ring Beacon; safe, no Tip-Out. **Goal:** ring Beacon at x=9.0 and hold safe 2.0 s. **Time:** ~90 s.
- **Layout:** deck 10.0 steps, pivot 5.0, `T_safe=5.0`, `T_fail` disabled; fixed torque +1.5; home at 4.5.
- **Objects:** Straw Bale 0.5 st at 1.0; Standard Crate 2.0 st at 2.0. **Pins:** x=7.5 (h0), x=8.5 (h0), x=3.0 (h2 via stack).
- **Events:** `step` +1.0 at 6.0 s repeating 6.0 s (warn 1.5 s, 500 ms); `step` −1.0 at 9.0 s repeating 6.0 s. **Limits:** no fail, no timer, unlimited moves.
- **Intended solution:** bale to 3.0; crate on bale at 3.0 (height 2); collect Pin 3; crate to 3.5; bale to 7.5; collect Pins 1–2; Beacon at 9.0; hold 2.0 s. **Stars:** final `T=−0.25`, all-event peak `1.25 ≤ 5.0`, 3 Pins → **3★**.
- **Psych rationale:** first success is guaranteed and legible; small weight changes move the needle visibly → competence and safety (Heuristic). **Expected difficulty:** Tutorial, first-try 96%.

### S2 — `LVL-01-03` Step by Step — Standard, Easy, Ch1, Grandpa
- **File:** [`data/levels/LVL-01-03.json`](data/levels/LVL-01-03.json). **Teaching:** stack height 2 to reach a high Pin; tall stacks sway. **Goal:** Beacon at 11.0 + hold safe 2.0 s. **Time:** ~150 s.
- **Layout:** deck 12.0, pivot 6.0, `T_safe=5.0`; fixed −1.0; home at 9.5.
- **Objects (start x):** Straw Bale A 0.5 at 9.0; Crate A 2.0 at 10.0; Crate B 2.0 at 2.0; Straw Bale B 0.5 at 1.0. **Pins:** x=8.5 (h0), x=9.5 (h2), x=2.5 (h0).
- **Events:** step +1.2 at 8.0 s repeating 7.0 s; step −1.2 at 11.5 s repeating 7.0 s; stumble +2.0 at 16.0 s repeating 14.0 s (warn 1.8 s).
- **Intended solution:** stack Bale B + Crate A at 9.5 (height 2), collect Pin 2; collect Pins 3 & 1; Crate B → 4.0; Crate A → 7.5; Bale B → 6.5; Bale A → 6.0; Beacon; hold.
- **Stars:** final `T=−1.75`, peak `2.95 ≤ 5.0`, 3 Pins → **3★** (centered zone ≤2.5; −1.75 inside).
- **Psych rationale:** vertical building + leverage payoff → competence and ownership (Heuristic). **Expected difficulty:** Easy, 92%.

### S3 — `LVL-02-01` Hay-Fever Hamlet — Standard, Medium, Ch2, Huff
- **File:** [`data/levels/LVL-02-01.json`](data/levels/LVL-02-01.json). **Teaching:** rope a loose crate before a sneeze; counterweight the swing. **Goal:** Beacon at 11.0 + hold 2.0 s. **Time:** ~180 s.
- **Layout:** deck 12.0, pivot 6.0, `T_safe=5.0`; fixed +1.5; home at 8.0.
- **Objects (start x):** Loose Crate 2.0 at 8.0; Counterweight 4.0 at 3.0; Garden Crate 2.0 at 10.0; Rope Spool 1.0 at 2.0. **Tool:** Rope Anchor at 8.5. **Pins:** x=9.5 (h0), x=5.5 (h2), x=1.5 (h0).
- **Events:** sneeze +3.2 at 9.0 s repeating 13.0 s (warn 1.8 s, 700 ms); step −0.8 at 15.0 s repeating 13.0 s.
- **Intended solution:** Rope Spool → anchor 8.5 (secures Loose Crate at 8.0); collect Pins 1 & 3; Counterweight → 5.5; Garden Crate → 5.5 stacked on Counterweight, collect Pin 2, then Garden Crate → 2.5; Beacon; hold.
- **Stars:** final `T=−1.0`; `T+3.2=+2.2`, `T−0.8=−1.8`; peak `2.2 ≤ 5.0`; 3 Pins → **3★**.
- **Psych rationale:** known future event → planning instead of reflex; rope visibly protects a home (Limited/Heuristic). **Expected difficulty:** Medium, 90%.

### S4 — `LVL-02-06` The Feathered Compass — Story, Hard, Ch2, Skitter
- **File:** [`data/levels/LVL-02-06.json`](data/levels/LVL-02-06.json). **Teaching:** spring-damp the first +4.0 bank, rope the loose crate, center the load. **Goal:** Beacon at 11.0 + hold through the bank/gust/bank cycle. **Time:** ~240 s. **Story:** `STB-013`, `STB-014`.
- **Layout:** deck 12.0, pivot 6.0, `T_safe=4.5`; fixed −2.0; home at 9.0.
- **Objects (start x):** Loose Crate 2.0 at 8.0; Counterweight 4.0 at 10.0; Straw Bale 0.5 at 2.0; Spring Pad 1.0 at 1.0; Rope Spool 1.0 at 3.0. **Tools:** rope anchor 8.0; spring socket 7.0. **Pins:** x=2.5 (h0), x=5.0 (h2), x=4.0 (h0).
- **Events:** bank +4.0 at 8.0 s repeating 23.0 s (warn 2.0 s, 900 ms); gust −2.0 at 15.0 s repeating 23.0 s; bank +3.0 at 23.0 s repeating 23.0 s.
- **Intended solution:** Spring Pad → socket 7.0 first (damps +4.0 bank to +2.6); collect Pin 1; Rope Spool → 8.0 (secures crate); Counterweight → 5.0; Straw Bale → 5.0 stacked, collect Pin 2, then Bale → 6.0 and collect Pin 3 at 4.0; Beacon; hold.
- **Stars:** final `T=+1.0`; damped peaks: +3.6, −0.3, +2.95; peak `3.6 ≤ 4.5`; without spring first bank would be +5.0 (warning), so spring matters for 3★; 3 Pins → **3★**.
- **Psych rationale:** anticipation of a change of direction → mastery; ending Ch2 with grey dust plants curiosity (Limited). **Expected difficulty:** Hard, 68%.

### S5 — `LVL-03-02` Sleepy Gears — Standard, Hard, Ch3, Rumble
- **File:** [`data/levels/LVL-03-02.json`](data/levels/LVL-03-02.json). **Teaching:** stack to reach the Waker Chime; ring it to dissolve Drowse; center remaining weights. **Goal:** ring CHIME-L0302-1, clear all Drowse, Beacon at 11.0 + hold. **Time:** ~210 s. **Story:** `STB-016`.
- **Layout:** deck 12.0, pivot 6.0, `T_safe=5.0`; fixed +2.0; home at 8.0.
- **Objects (start x):** Drowse Node 4.0 at 9.0; Standard Crate 2.0 at 10.0; Counterweight 4.0 at 2.0; Straw Bale 1 at 1.0; Straw Bale 2 at 3.0. **Tools:** Chime at 8.0 (reach height 2.0, removes Drowse within 3.0). **Pins:** x=1.5 (h0), x=8.0 (h2), x=4.5 (h0).
- **Events:** roll +3.6 at 12.0 s repeating 19.0 s (warn 2.0 s, 900 ms); step −1.0 at 17.0 s repeating 19.0 s; roll +3.0 at 22.0 s repeating 19.0 s.
- **Intended solution:** Crate → 8.0; Bale 1 → stack on crate at 8.0; hop up, collect Pin 2, ring Chime (dissolves Drowse at 9.0); Bale 1 → 5.5; Crate → 5.0; Counterweight → 6.0; Bale 2 → 7.0; Pins 1 & 3; Beacon; hold.
- **Stars:** final `T=+0.25`; peaks +3.85, −0.75, +3.25; peak `3.85 ≤ 5.0`; 3 Pins → **3★**.
- **Psych rationale:** the obstacle becomes a liftable weight; ringing the chime is a vertical "aha" → competence and wonder (Heuristic). **Expected difficulty:** Hard, 68%.

### S6 — `LVL-03-05` The Bridge of Backs — Spectacle, Hard, Ch3, Grandpa + Rumble
- **File:** [`data/levels/LVL-03-05.json`](data/levels/LVL-03-05.json). **Teaching:** balance a bridge shared by two Walkers: ring chime, empty valve, move platform mass, center. **Goal:** ring CHIME-L0305-1, open VALVE-L0305-1, clear both Drowse, Beacon at 15.0 + hold. **Time:** ~270 s. **Story:** `STB-018`.
- **Layout:** deck 16.0, pivot 8.0, `T_safe=6.0`; fixed 0.0; home at 8.0; platform rail 8.0–10.0, start 10.0 → final 8.0 (mass 2.0).
- **Objects (start x):** Drowse Right 4.0 at 12.0; Drowse Left 3.0 at 3.0; Crate 2.0 at 14.0; Counterweight 4.0 at 1.0; Bale 0.5 at 15.0. **Tools:** Valve at 13.0; Chime at 5.0 (reach 2.0; removes Drowse within 3.0).
- **Events:** bridge sway +4.0 at 10.0 s repeating 17.0 s (warn 2.0 s); −4.0 at 17.0 s repeating 17.0 s; +3.0 at 24.0 s repeating 17.0 s.
- **Intended solution:** Counterweight → 5.0; Bale → stack on counter at 5.0; hop up, ring Chime (dissolves Drowse Left at 3.0); Bale off; Crate → 11.0, Bale stacked at 11.0, collect Pin 2, then Bale → 7.5; Counterweight → 6.5; Drowse Right → Valve 13.0, open; ride platform 10.0 → 8.0; Pins 1 & 3; Beacon; hold.
- **Stars:** final `T=−0.25` (counter −6.0, bale −0.25, crate +6.0, platform 0); peaks +3.75, −4.25, +2.75; peak `4.25 ≤ 6.0`; 3 Pins → **3★**.
- **Psych rationale:** awe of two giants sharing one balance; synthesis of Ch3 tools → competence and relatedness (Limited/Heuristic). **Expected difficulty:** Hard, 60%.

### S7 — `LVL-04-02` The Memory Orchard — Standard, Medium, Ch4, Elder
- **File:** [`data/levels/LVL-04-02.json`](data/levels/LVL-04-02.json). **Teaching:** Elder's long step is slow but heavy — arm the spring first; empty the valve; center the orchard. **Goal:** open VALVE-L0402-1, clear Drowse, Beacon at 11.0 + hold. **Time:** ~210 s. **Story:** `STB-022`.
- **Layout:** deck 12.0, pivot 6.0, `T_safe=4.0`; fixed −1.5; home at 8.5. **Tools:** spring socket 8.0; valve 10.0.
- **Objects (start x):** Drowse 4.0 at 9.0; Counterweight 4.0 at 2.0; Crate 2.0 at 10.0; Bale 0.5 at 1.0; Spring Pad 1.0 at 3.0. **Pins:** x=1.5 (h0), x=5.5 (h2), x=3.5 (h0).
- **Events:** long_step +4.0 at 11.0 s repeating 21.0 s (warn 2.0 s, 900 ms); long_step −3.2 at 18.0 s repeating 21.0 s; gust −2.0 at 25.0 s repeating 21.0 s.
- **Intended solution:** Spring Pad → socket 8.0 first (damps all events; armed before each because 9 s gaps vs 4 s cooldown); Pins 1 & 3; Counterweight → 5.5; Bale stacked on counter at 5.5, collect Pin 2, then Bale → 5.0; Crate → 7.5; Drowse → Valve 10.0; Beacon; hold.
- **Stars:** final `T=+1.0` (spring +2.0, counter −2.0, crate +3.0, bale −0.5, fixed −1.5); damped peaks +3.6, −2.08 (≈−2.2 listed), −1.3; validator reports peak `3.6 ≤ 4.0`; without spring first event +5.0 > 4.0 (warning), so spring matters for 3★; 3 Pins → **3★**.
- **Psych rationale:** slower, heavier rhythm changes planning; orchard history rewards curiosity (Limited). **Expected difficulty:** Medium, 72%.

### S8 — `LVL-04-06` The City That Never Stood Still — Story, Expert, Ch4, Elder + herd
- **File:** [`data/levels/LVL-04-06.json`](data/levels/LVL-04-06.json). **Teaching:** finale — wake both sides with stack-reached chimes, clear both Drowse, move platform weight, center Elder for the Long Step. **Goal:** ring both chimes, clear all Drowse, Beacon at 13.0 + centered safe hold 2.0 s. **Time:** ~300 s. **Story:** `STB-026..028`.
- **Layout:** deck 14.0, pivot 7.0, `T_safe=5.0`; fixed 0.0; home at 7.0; platform rail 4.0–7.0, start 6.0 → final 7.0 (mass 2.0).
- **Objects (start x):** Drowse Right 4.0 at 11.0; Drowse Left 3.0 at 2.0; Counterweight Left 4.0 at 1.0; Counterweight Right 4.0 at 13.0; Crate 2.0 at 12.0; Bale 0.5 at 3.0; Spring Pad 1.0 at 4.0. **Tools:** spring socket 8.0; Chime 1 at 9.0 (removes Drowse within 3.0); Chime 2 at 3.0; Beacon 13.0.
- **Events:** long_step +4.0 at 12.0 s repeating 27.0 s (warn 2.0 s); long_step −4.0 at 21.0 s repeating 27.0 s; bank +3.0 at 30.0 s repeating 27.0 s.
- **Intended solution:** Spring Pad → socket 8.0 first; collect Pin 1; stage Bale at 9.0; move Counterweight Left to 3.0; stack Bale at 3.0, ring Chime 2 (dissolves Drowse Left at 2.0), take Bale off; Crate → 9.0, Bale stacked at 9.0, collect Pin 2, ring Chime 1 (dissolves Drowse Right at 11.0), take Bale off; Counterweight Left → 7.5; Bale → 6.5; Crate → 8.5; Counterweight Right → 6.0; ride platform 6.0 → 7.0; collect Pin 3 at 13.5; Beacon at 13.0; hold centered 2.0 s through the Long Step cycle.
- **Stars:** final `T=+1.75` (platform 0, spring +1.0, crate +3.0, counter-left +2.0, counter-right −4.0, bale −0.25); damped peaks +4.35, −0.85, +3.70; peak `4.35 ≤ 5.0`; without spring first event +5.75 (warning), so spring matters for 3★; 3 Pins → **3★**.
- **Psych rationale:** every mechanic returns in one shared act of care; climax + afterglow → competence, relatedness, closure (Limited/Heuristic). **Expected difficulty:** Expert, 50%.

**Sample coverage check:** Tutorial (S1), Easy (S2), Medium (S3, S7), Hard (S4, S5, S6), Expert (S8), Story (S4, S8), Spectacle (S6). Relax/Bonus types do not exist in launch scope (`N/A`), so no sample is required for them.

## 5. Content pipeline

- **Authoring tool:** Unity Editor window `LevelAuthoringTool` (to build in M1) with deck grid (0.5-step snap), object palette, pivot/T_safe fields, event timeline with waveform/impulse preview, automatic torque readout, Pin/height checker, solution recorder (captures `solution.steps`/placements and validates final torque), and "Validate + Replay" button. Source files saved as JSON under `Assets/Game/Content/Levels/` and exported to `data/levels/`; no hand-edited binary data.
- **Automated validation:** every level runs (1) schema/field validator; (2) reachability checks (Pins, Chimes, Beacon, valves, platform rail); (3) canonical replay through the real domain at fixed 50 ms ticks from entry state; (4) star boundary check; (5) hint consistency check (Tier 2 next step matches canonical step or solver search); (6) event warning/repeat constraints. Levels failing any check never enter a build.
- **Human play check:** designer plays on touch and keyboard, then 2 testers (one familiar, one new) confirm: intended solution is discoverable without hints, no soft-lock, no accidental fail at entry, average time within ±40% of estimate (`ASM`), 3-star run achievable by a skilled tester.
- **Rejection criteria:** unsolvable/ambiguous, soft-lock or unreachable goal, hint mismatch, Tip-Out on entry before player action, 3-star unreachable, estimated/actual time > 420 s, solution requires a paid/absent element, duplicated idea without a new twist, unreadable at 150% text/mobile, any event without full warning, or a level whose only challenge is waiting.
- **Production rate estimate:** 2 finished levels/week including validator, hint and play check (`ASM`, `ASM-014`); 24 levels ≈ 12–14 weeks of level-design work across M3–M4; revise after first 4 levels with measured velocity.
- **Versioning:** level files carry `schema_version`; content version `LVL-<CC>-<NN>@<n>` stored with completion summary only for reporting; rollback restores previous JSON from git and reruns validator. Save progress keys by level ID, not content version, so a rebalanced level never removes earned stars/Pins; a "replay for improved stars" affordance appears on the map if a level's data version changed.
- **Quality bar for release:** 24/24 levels pass validator and canonical replay; 0 hint mismatches; 0 unreachable Pins; all 8 samples match JSON and docs; each level's measured average time within ±40% of target; all levels pass reduced-motion, sound-off and 150% text smoke; all Pins/3-star achievable without Gentle Assist or hints (a skilled tester run).

## 6. Post-launch content (optional roadmap; no live-service pressure)

The launch game is complete and has no daily/event/ads loop (`DEC-006`). If the premium launch meets the producer's business gate (defined in `release-legal.md`), plan at most these content updates; every update follows the same validator and ethics rules, has no time-limited FOMO and no new currency:

| Update | Window (`ASM`) | New content | New mechanic/object | Target / go-no-go |
|---|---|---|---|---|
| U1 — "Hearthside Stories" | Month 2–3 after launch | 3 side-story levels + 3 story beats on existing Walkers; 9 Pins | None; new layouts/twist combinations | Player feedback and store rating reviewed; Go only if crash-free ≥99.5% and positive feedback on core; no new monetisation. |
| U2 — "Pin Trials" | Month 4–5 | 6 remixed challenge variants of existing levels with 3 Pins each; 2 story vignettes | None; expert layouts only | Go only if U1 receipt is positive and production capacity exists; no new mechanics unless validated separately. |
| U3 — "The Long Step Gallery" | Month 6–7 | Art/story gallery + 2 epilogue vignettes, 6 Pins-style collectibles in 2 gentle levels | None | Optional closure content; free for owners; no paid DLC in current business model. |

If post-launch live ops is ever activated, Retention and Monetization modules must be re-run first; none of these updates may introduce fake urgency, paid random rewards or pay-to-win.

## 7. Level acceptance criteria
- [x] Every level has an ID, tier, type, intended solution and star thresholds (launch map + 8 detailed samples; remaining 16 authored to the same schema in production).
- [x] Every sample level passes the design-package validator and canonical torque replay (`tools/validate_package.py`); the 16 non-sample levels require the same validator pass during production (`HOLD` at package stage — content not authored yet).
- [x] The 8 Standard sample levels are specified in full in §4 with JSON fixtures.
- [x] Every hint solution matches level data by construction from `solution.steps`/solver; hint tests planned (`TC-GP-013`).
- [x] Difficulty curve shows sawtooth ramps and relief levels (§2).
- [x] No level requires a paid hint or purchase; hints are unlimited and free.
- [x] Relax levels are not present (`N/A` — no separate Relax type; tutorials have no fail).
- [ ] Every level's target duration and first-try rate are validated in playtest within tolerance — **HOLD** (`OQ-011`; no playtest yet).
- [ ] All 24 launch levels pass automated validation and play checks in the Unity project — **HOLD** (only 8 design JSON fixtures exist; no Unity build).

**Compliance note:** Follows `modules/level-content-design.md`. Level data is deterministic, hints come from the same solution data, no level sells assistance, and story beats are referenced by ID rather than duplicated here.
