# Mechanics and Interaction — Wobble Stack

Owner module: `modules/mechanics-and-interaction.md`. The balance equations, state variables, update order and tuning tables live in `simulation.md`; this file owns the player-facing verbs, rules, objects, controls, tutorial, hints, recovery and mechanic rationale. Reward feedback lives in `reward-map.md`; level sequencing in `levels.md`; story in `narrative.md`; measurable accessibility limits in `accessibility-localization.md`.

All numeric values are `ASM` starting points until prototype/playtest evidence exists (`ASM-008..ASM-012`).

## 1. Core loop and play layers

**Core loop (intention → action → response → feedback → consequence → next decision):**

```text
Read deck + homes + Tilt Dial forecast + next Walker tell
        │
        ▼
Plan: which weight moves where? stack / rope / spring / platform / valve / chime?
        │
        ▼
Act: walk, hop, grab, carry, place, stack, secure, interact, ride platform
        │
        ▼
Deterministic response: torque T, tilt θ, safety band, event countdown, Mood
        │
        ▼
Feedback: needle + forecast ghost, deck lean, snap tick, Walker glance, music layer
        │
        ▼
Consequence: homes steady, goal completes, final 2.0 s still-hold starts
        │
        ▼
Next decision: collect optional Pins, keep safe for 3 stars, ring Beacon / move on
```

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Feel weight and control | Pick up, carry, place, stack, attach rope | Snap tick, Tilt Dial needle moves with cause, deck lean, Walker eye/glance, soft SFX | Competence, autonomy | Immediate cause-and-effect and tactile control support mastery (Heuristic; `references/player-experience-principles.md` §8). |
| Level | 2–4 min | Steady the Walker and complete goals | Read forecast, reposition weight, secure, hold 2 s | Still-hold glow, combo peak, stars, Walker relaxes, village blooms | Competence, relatedness | Peak-end and clear goal closure; a fair "aha" belongs to the player (Heuristic/Limited). |
| Session | 10–20 min | Finish 2–4 levels and a story beat | Pick next level on Walker Trail | Level summary, story beat, next-Walker teaser, autosave | Autonomy, relatedness | Clean session stops and visible progress support player-endorsed play without pressure (Limited). |
| Daily | `N/A — no daily loop, streak, daily puzzle or notification (DEC-006)` | — | — | — | — | Deliberately excluded; the game is a finite story adventure. |
| Long-term | ~2 hours + mastery | Carry the caravan to the Long Step; find all Pins | Complete chapters, earn Bonds, collect Pins, read Walker Log | New Walker/world, restoration details, 3-star mastery, final epilogue variants | Ownership, relatedness, curiosity | Visible world change and character relationships support narrative transportation and ownership (Limited/Heuristic). |

**Second-by-second loop:** read next tell (0.5–1.5 s) → walk/carry to slot (0.6–2.0 s) → place and watch Tilt Dial (0.1–0.5 s) → reassess next tell (0.4–1.0 s).
**Minute-by-minute loop:** read whole deck (10 s) → plan weight/stack/tool sequence (15–30 s) → execute (30–90 s) → collect a Pin or chase 3 stars (15–45 s) → finish goals and hold steady (2 s + reaction).
**Session loop:** map → pre-level brief → 2–4 levels → story beats → level summaries → autosave → return to map or quit. Natural stopping point: every level summary and chapter-ending story beat.

## 2. Controls

Input is mapped to **intents**; the domain never reads device events (`REQ-009`). Touch layout: movement pad bottom-left; Grab/Place large bottom-right; Hop and Interact above it; Hint/Undo/Pause top-right; on-screen targets ≥48×48 dp with ≥8 dp spacing. Keyboard and gamepad bindings are equally complete.

| Control ID | Action (intent) | Touch input | Mouse / keyboard / gamepad equivalent | Tolerance / hit box | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Move left/right | Left/right drag zones or virtual stick | A/D or ←/→; left stick | 0.25-step dead zone; 48 dp zones | `ANM-CH-001`, `SFX-CH-001`, no haptic | Input ignored while story/pause open; holding into deck edge stops safely. |
| `CTRL-02` | Hop | Hop button | Space/W/↑; gamepad South/A | Tap ≤120 ms buffer; 1.0-step max height | `ANM-CH-002`, `SFX-CH-002` | No double-jump; hop while carrying allowed; landing on unwalkable surface rejected. |
| `CTRL-03` | Grab / Place | Grab button | E or left click at Tumble; gamepad West/X | Pick radius 0.8 step; snap 0.5 step; release 0.25 step | `ANM-CH-003`, `ANM-GP-001`, `SFX-GP-001..003`, `HAP-001` | Occupied/ineligible slot rejects with `SFX-UI-004`; carrying while hopping preserved; no carry count cap. |
| `CTRL-04` | Interact | Interact button | F; gamepad North/Y | Radius 0.8 step; raised chime needs reach height ≥2.0 steps | `ANM-GP-004`, `SFX-GP-010..012`, `HAP-002` | Nothing nearby → no-op; already-rung chime shows check; valve with no Drowse shows hint chip. |
| `CTRL-05` | Ride / push movable platform | Hold Grab while on platform + left/right | Hold E + A/D / ←/→; gamepad West/X + stick | Docked rail limits; 0.5-step detents | `ANM-GP-010`, `SFX-GP-020`, `HAP-003` | Cargo on platform moves with it; leaving platform stops motion; Tumble cannot be crushed (platform gently pushes out). |
| `CTRL-06` | Hint | Top-right Hint icon | H; gamepad View/Select | 300 ms debounce | `ANM-UI-020`, `SFX-UI-006` | Opens `SCR-HINT-01` overlay; hint cannot be requested twice within 300 ms. |
| `CTRL-07` | Undo | Top-right Undo icon | Z or Ctrl+Z; gamepad D-pad Left | 300 ms debounce | `ANM-UI-021`, `SFX-UI-007` | Up to last 20 actions; no-op if history empty; never changes stars. |
| `CTRL-08` | Reset level | Hold Reset icon 0.6 s (in Pause); keyboard R hold 0.6 s | Hold gamepad D-pad Down 0.6 s | Hold 600 ms, cancel on release | `SFX-UI-008` | Confirmation-free because only in-room state resets; no persistent progress lost; disabled during story overlay. |
| `CTRL-09` | Pause | Top-right Pause icon | Esc or P; gamepad Start/Menu | 300 ms debounce | `SFX-UI-002` | Auto-pauses on focus loss/background; never loses in-room entry state (restarts from entry on resume by design). |
| `CTRL-10` | Advance / skip story beat | Tap Story card; Skip button | Enter/Space to advance; Esc to skip; gamepad South/A advance, East/B skip | 300 ms debounce | `ANM-UI-018`, `SFX-UI-011` | Skipping saves beat to Walker Log as seen; never blocks play. |
| `CTRL-11` | UI navigate / confirm / back | Tap; OS back on Android | Tab/←→↑↓ + Enter; Esc; gamepad D-pad/stick + South/A confirm + East/B back | Focus ring ≥3 px; 300 ms debounce | `ANM-UI-001..005`, `SFX-UI-001..005` | Back closes top popup first; in gameplay Back opens Pause; quit from gameplay requires confirmation. |
| `CTRL-12` | Adjust setting (slider/toggle) | Drag slider; tap toggle | ←/→ adjust; Space/Enter toggle; gamepad left/right | Step 10% volume; 48 dp | `ANM-UI-010`, `SFX-UI-010` | Changes apply immediately and save debounced; no setting can make the game unplayable. |

Tolerances are `ASM`; if a target feels imprecise in the prototype, adjust the radius/snap values in data, not the input-intent boundary.

## 3. Rules

### 3.1 Objective, win and fail
- **Level objective (general):** finish the level's `goals` — reach the Beacon at the exit, ring all required Waker Chimes, clear all required Drowse nodes — while all homes stay on the deck, then keep the deck **stable** for `hold_ms = 2000 ms` (`ASM-009`). Goals and schedule are authored in `wobble-level/1` data (`levels.md` §3).
- **Safe band:** `|T| ≤ T_safe`, where `T = T_fixed + Σ m_i·(x_i − p) + T_sway + Σ active event impulses`. Exact fixed-point details are in `simulation.md` §2–§3.
  - **Safe (green):** `|T| ≤ T_safe`.
  - **Warning (amber):** `T_safe < |T| ≤ 1.6·T_safe`.
  - **Danger (rust):** `1.6·T_safe < |T| < 2.5·T_safe`.
  - **Critical (red striped):** `|T| ≥ 2.5·T_safe`.
  - At `|T| ≥ T_safe` the Tilt Dial shows all of: coloured arc, distinct shape/pattern (solid / dashed / cross-hatched / striped), numeric label and needle icon — never colour alone.
- **Win condition:** `all_goals_complete == true` **and** the simulation has sampled `|T| ≤ T_safe` at every tick for the previous 2000 ms (`hold_progress_ms ≥ 2000`). The Walker keeps stepping during the hold; any tick outside safe band resets `hold_progress_ms` to 0. Completion fires on the first tick where both hold for 2.0 s and no Critical/fail state is active. The dial marks an inner **gold centered zone** at `|T| ≤ 0.5·T_safe` used for the third star.
- **Lose condition (Tip-Out):** `|T| ≥ 2.5·T_safe` continuously for `fail_hold_ms = 1200 ms`. On trigger: state → `SYS-010 Failed`, controls lock, a 250 ms gentle freeze/desaturate plays, then `SCR-FAIL-01` opens. The level's re-entry state is the authored entry state; Mood → Calm; Retry restores it in under 1 second. No stars, Pins, Bond or story progress are lost because only completed levels are saved (`REQ-005`).
- **No-fail cases:** Tumble leaving the deck is caught by the Walker after 0.4 s and returned to the last grounded position (0.2 s flicker, no fail). Tutorial LVL-01-01 has `fail_enabled=false`; `|T|` is clamped visually at danger and Critical can never trigger. No timer-based fail exists in any level.
- **Simultaneous resolution order:** per simulation tick: (1) apply accepted inputs/platform motion; (2) resolve object pickup/placement/stack/rope/spring/interact; (3) evaluate goal triggers; (4) apply active event impulses and Mood modifiers; (5) compute `T`, `θ`, sliding; (6) evaluate Tip-Out; (7) evaluate hold/win. If Tip-Out and hold completion both appear true on one tick, **Tip-Out wins** (it cannot normally co-occur with safe, but the order is explicit and tested).
- **Partial success:** there is no partial level completion; optional Hearth Pins and star rating are the partial-success layer. Collecting 1–2 Pins leaves them marked until Retry or completion; Pins only count in the completing run.

### 3.2 Stars (`ASM-012`, `DEC-017`)

| Stars | Exact condition | Boundary examples |
|---|---|---|
| ★ | Level completed. | Complete + safe hold 2.0 s, 2 Pins → 1★. |
| ★★ | Completed **and** all 3 level Pins collected in this run. | 3 Pins, warning during the hold or outside the centered zone at completion → 2★. |
| ★★★ | ★★ **and** a **centered finish**: `|T| ≤ 0.5·T_safe` on the completing tick, **and** `|T| ≤ T_safe` at every tick of the final 2.0 s hold. | Completion at exactly `0.5·T_safe` with hold peak exactly `T_safe` → 3★. `0.5·T_safe + 0.01` at completion → 2★ (if 3 Pins). Hold peak `T_safe + 0.01` → 2★. 1.999 s hold → not yet complete. |

Stars never gate unlocks or story. Hints, Undo, Reset and Gentle Assist do not reduce stars. Retry starts star tracking fresh. Warning earlier in the run does not by itself lose the third star; only the centered completion and final hold determine it. Run stats (`peak_hold_abs_t`, `centered_at_completion`) are shown honestly in the summary and are not saved as a permanent penalty.

### 3.3 Moves, time and resources
- Move/time limits: **none**; unlimited time and placements. Optional Pin count max 3 per level (72 launch total).
- Carry count: none. Carrying only affects walk speed: 2.4 steps/s for objects <6 st, 1.8 steps/s for objects ≥6 st; light 0.5 st does not slow Tumble.
- Stack limit: max height 3; stackable kinds are Straw Bale, Light Crate, Standard Crate, Counterweight Block, Spring Pad (when placed on stackable only at height 1? Spring needs socket, so not stackable; rope spool not stackable; Drowse node stackable? No, too unstable). Stackable kinds = `straw_bale`, `light_crate`, `standard_crate`, `counterweight_block`. Placement on any occupied stackable at height <3 is allowed; placing on non-stackable surface is allowed only at height 1.
- Movement/event pace is authored in level data; no random gameplay events occur.

### 3.4 Edge cases
| Situation | Rule |
|---|---|
| Zero actions / idle | Tilt Dial idle needle; no fail unless an authored event drives Critical; hold timer counts only while goals complete. |
| Invalid input | Rejected without moving object/state; gentle `SFX-UI-004` + toast; no torque change. |
| Rapid taps / double Grab | 300 ms input debounce on UI/Interact; Grab/Place edge-triggered once per press; second press while carrying places once. |
| Pause / background / call | State → `SYS-007 Paused`; simulation clock stops; audio ducks; save settings/progress on background; resume returns to entry state of the current level (in-room state is not persisted by design; Pause screen states this clearly). |
| App killed mid-level | Completed levels/settings/Pins from past completed runs remain; current unfinished level restarts from entry on next launch. No save corruption or partial claim. |
| Undo during hold | Allowed; resets hold progress to 0 if the undo changes `T` or goals, or simply to entry snapshot; state deterministic. |
| Place while platform moving | Placement target is the platform's current snapped slot; if the slot moves away mid-carry, placement is rejected, object stays carried. |
| Rope on already secured object | No-op; rope spool remains carried; no double effect. |
| Spring on occupied/invalid socket | Rejected with hint chip "Spring sockets only"; spring remains carried. |
| Drowse at valve with empty carry | Shows hint "Carry a grey Drowse node here"; no-op. |
| Chime already rung | Shows check glyph; no double goal/score; interacts without error sound. |
| Goal complete then leave safe band | Hold resets to 0; warning cue, not fail; goals stay complete for the run. |
| Critical during tutorial | `fail_enabled=false`: band is clamped visually to danger, no Tip-Out, coach card explains "Let's rebalance together." |
| Tumble falls off deck | Auto-caught and returned to last grounded position (0.4 s); no fail, no lost object. |
| 0 Pins / all Pins / 150% text / sound off | All supported; guidance is visual/icon + SFX substitutes; no requirement depends on audio or colour. |

### 3.5 Restart, quit and save rules
- **Retry** (`SCR-FAIL-01`, primary): restore entry snapshot in <1 s; action history cleared; Mood → Calm; Pins, goals and hold reset.
- **Reset** (`Pause` or hold): same as Retry without fail text; no confirmation because only the current attempt is reset; a 600 ms hold prevents accidents.
- **Quit to map from gameplay:** pause → "Leave this level? Your place here will reset." (Leave / Stay); leaving retains previously completed levels and Pins, discards this unfinished attempt.
- **Save cadence:** after level completion, chapter completion, settings/consent change and app pause/background; see `technical-plan.md` §3.

## 4. Objects, tools and obstacles

Object values are `ASM-011`. Physics values use the custom model: mass `m` (st), slot coordinate `x` (steps), noUnity collider outcomes. `T_sway` per stack is +0.5 st·sp for height 2 and +1.0 st·sp for height 3, signed with `T` (see `simulation.md` §2).

| Object ID | Name | Category | First level | Behaviour and states | Physics values | Counter-play | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Straw Bale | Movable light weight | LVL-01-01 | Carry, place, stack (max 3); no slide at 12° threshold until 14° (slightly grippy). | `m=0.5 st`, width 1.0 step, friction band +2° slide | Fine-tune needle without overshooting | Free in level; reusable; unlimited moves | Low-stakes fine control builds competence (Heuristic) | `ANM-GP-001`, `ANM-GP-002`, `SFX-GP-001` |
| `OBJ-002` | Light Crate | Movable weight | LVL-01-02 | Carry, place, stack; slides at 12°. | `m=1.0 st`, width 1.0 step | Move in pairs or toward center | Free; reusable | Clear unit of weight (Heuristic) | `ANM-GP-001`, `ANM-GP-002`, `SFX-GP-002` |
| `OBJ-003` | Standard Crate | Movable weight | LVL-01-01 | Carry, place, stack; slides at 12°; primary puzzle unit. | `m=2.0 st`, width 1.0 step | Counterbalance with distance | Free; reusable | Medium-weight decisions (Heuristic) | `ANM-GP-001..002`, `SFX-GP-002` |
| `OBJ-004` | Counterweight Block | Heavy movable weight | LVL-01-02 | Carry slowly (1.8 steps/s), place/stack at height 1–2; never slides at ≤14°; cannot be placed on platform while it is moving. | `m=4.0 st`, width 1.5 steps, slide 14° | Plan route and stack ramp first; use platform/rail to shorten carry | Free; reusable | Big lever, big commitment; ownership of plan (Heuristic) | `ANM-GP-003`, `SFX-GP-003` |
| `OBJ-005` | Hearth Home | Fixed structure / stakes | LVL-01-01 | Fixed mass; cannot be carried or stacked; visually leans with deck; slides/wobbles at warning/danger and is cradled by safety cushions on Tip-Out; never destroyed. | Fixed torque contribution in level data; width 1.5–2.0 steps | Keep `T` in safe band, especially during hold/event | Part of level; all homes must be steady at completion | Relatedness: the village is the reason to balance (Limited/Heuristic) | `ANM-GP-011`, `SFX-GP-030` |
| `OBJ-006` | Hearth Pin | Optional collectible | LVL-01-01 | Auto-collected when Tumble is within 0.5 step; 3 per level; remains collected for the current run only (resets on Reset/Retry); glows on map node when all 3 collected. | No mass/torque effect | Reach via hop, stack, platform or careful traversal | Optional; 3 per level, 72 total; 2★/3★ only | Mastery/autonomy; no gating | `ANM-GP-012`, `SFX-GP-022` |
| `OBJ-007` | Rope Spool | Tool | LVL-02-01 | Carried/placed within 4.0 steps of a Rope Anchor; secures the nearest movable object within 1.0 step so it cannot slide or fall; object can still be picked up (rope releases). Anchor cannot be moved. One rope per anchor. | `m=1.0 st`; rope reach 4.0 steps; no direct torque modifier beyond mass/position | Rope loose crate before sneeze; still balance its mass | One spool per level unless data says more; reusable after release | Planning under a known event (Heuristic) | `ANM-GP-005`, `SFX-GP-006` |
| `OBJ-008` | Spring Pad | Tool | LVL-02-02 | Carried to a Spring Socket; arms automatically; the next active Walker event impulse is ×0.65 (35% damping); one event per arm; re-arms after 4.0 s cooldown; stays on socket and cannot be stacked. | `m=1.0 st`; damping ×0.65; cooldown 4.0 s | Place before the big event; covers one peak | One or two pads per level as data specifies; reusable | Predictive timing and relief (Heuristic) | `ANM-GP-006`, `SFX-GP-007` |
| `OBJ-009` | Movable Platform | Tool / traversal | LVL-02-03 | Rail-bound 2.0-step platform; Tumble stands on it and holds Grab + left/right to slide between rail limits (1.5 steps/s, 0.5-step detents); carries Tumble and any cargo placed on it; bridges gaps or shifts its own 2.0 st mass. | `m=2.0 st`; rail limits from level data | Use its mass as a movable counterweight or ride to high Pins | One platform per level where present; no cost | Spatial/leverage insight (Heuristic) | `ANM-GP-010`, `SFX-GP-020` |
| `OBJ-010` | Drowse Node | Obstacle / heavy dead weight | LVL-03-01 | Grey sleepy sand-clump, fixed to deck; cannot be stacked or destroyed by force; adds mass at its slot; can be picked up (carry speed 1.8 steps/s) and delivered to a Release Valve, or dissolved when a Waker Chime rings within 3.0 steps. | `m=3.0–5.0 st`, authored per instance; width 1.0 step | Carry to valve, ring nearby chime, or counterbalance | One per instance; removal counts toward goals when required | Curiosity/competence: obstacle is a weight puzzle, not a hazard (Heuristic) | `ANM-GP-007`, `SFX-GP-008` |
| `OBJ-011` | Release Valve | Fixed objective | LVL-03-01 | Interact within 0.8 step while carrying a Drowse Node removes that node from play and increments `valves_opened`; one node per valve; valve emits a soft rain-chime and green check shape. | No mass | Plan which Drowse goes to valve vs chime | Fixed per level; once per valve | Clear causal chain; no hidden state | `ANM-GP-008`, `SFX-GP-009` |
| `OBJ-012` | Waker Chime | Fixed objective / tool | LVL-03-02 | Tall chime post; Interact within 0.8 step when Tumble's feet are at ≥2.0 steps above deck (standing on a 2-high stack or raised platform); rings once, marks goal, dissolves the nearest Drowse Node within 3.0 steps (if any), and adds a warm pulse to the Walker. Requires a stack/platform to reach. | No mass; reach height 2.0 steps; removal radius 3.0 steps | Build a stack to reach it; position Drowse within radius | Once per level instance; re-ring is a no-op with check glyph | Combines stacking + weight placement; "aha" insight | `ANM-GP-004`, `ANM-GP-009`, `SFX-GP-010..012` |
| `OBJ-013` | Beacon Bell | Exit objective | LVL-01-01 | Fixed bell near the exit; Interact or walk into its 0.8-step radius; becomes armed when all other goals are complete. Once armed, starts/continues the 2.0 s still-hold; a ring at `hold_progress_ms ≥ 2000` completes the level. If other goals are incomplete, Beacon shows an incomplete-chain glyph and lists remaining goals in a chip (e.g., "Chimes 1/2"). | No mass | Finish goals first, then hold steady at the Beacon | Fixed per level | Clear next step; truthful progress (Heuristic) | `ANM-GP-013`, `SFX-GP-013` |

**Not present:** combat, enemies, power-ups, boosters, lives, coins, timers, shops, paid items. `N/A — none in design`.

**Stack rules:** stackable objects snap on top of the topmost stackable object at the same `x`; height is 1–3. Moving a lower object in a stack is disallowed until objects above it are removed. Stacks of height 2 add +0.5 st·sp sway; height 3 adds +1.0 st·sp, signed with `T` (transparent in the Tilt Dial forecast). A 2-high stack raises Tumble's feet by 2.0 steps, allowing Waker Chime reach; a 3-high stack is needed for some Pins.

## 5. Physics and determinism

- **Representation:** 2.5D — 3D-rendered sprites on a 2D gameplay plane; the Walker deck is a 1D lever along the x-axis; no Unity `Rigidbody`/`Collider` physics decides outcomes.
- **Fixed step:** domain tick **50 ms (20 Hz)**; rendering interpolates deck tilt/animations between ticks. Input is sampled at tick boundaries; a press edge is queued once.
- **Units:** step = 0.5 m nominal; stone = 10 kg nominal; torque stored as signed integer **centistone-steps** (1/100 st·sp) so all solution checks are exact integers; public display converts to 0.1 st·sp precision. Tilt in degrees = `22 × T_c / (250 × T_safe_c)` clamped to ±22°, where `_c` is centi-units.
- **No randomness in rules:** Walker events, sliding, stack outcomes, pins, chimes and stars are deterministic. Cosmetic particles/pitch variations use a separate per-session seed; the seed is logged for replays and cannot change the domain hash.
- **Settling / stuck / out-of-bounds:** there is no solver-dependent stuck state because Reset is always available. Sliding objects move 0.5 step per 500 ms away from pivot while `|θ| ≥ 12°` (14° for Straw Bale/Counterweight) and unsecured; arriving at deck limits is clamped to the edge and emits a "caught" animation. Any object found outside deck bounds by validation is clamped to nearest valid slot and logged as `ERR-SIM-001` (defect in content).
- **Low FPS / resume:** simulator accumulates real time, runs at most 4 catch-up ticks per frame (200 ms), then drops excess accumulated time rather than spiral; event clock uses simulation time. On app pause/background, simulation clock stops; on resume the level restores its authored entry state (in-room state is not persisted).
- **Maximum active bodies:** up to 24 dynamic objects + 3 homes + fixed tools per level (ASM); object visuals pooled per level. Objects are never destroyed during play except Drowse removed at valve/chime; pool returns on level exit.

## 6. Tutorial and onboarding

Tutorial coach (`SCR-TUT-01`) is an overlay card with an icon, one short line and optional 3 s ghost pointer. It can be skipped at any time (skip all remaining prompts for this profile); returning players with `tutorial_complete=true` are never auto-prompted. Replay from Settings → "Replay tips". Tutorial prompts never show ads, purchase prompts or timers. Wrong inputs show a gentle nudge icon, not a fail.

| Level | One idea taught | Prompt sequence (exact copy) | Safe practice / exit condition | Accessibility variants |
|---|---|---|---|---|
| LVL-01-01 | Move, grab/place, read Tilt Dial, ring Beacon | 1. "Move Tumble with the arrows. Let's find your footing." 2. "Grab the bale, carry it to the glowing slot, and place it." 3. "See the Tilt Dial? Keep the needle in the green arc." 4. "Ring the Beacon Bell to finish." | No Tip-Out possible; bale/crate are light; one fixed path; exit after Beacon hold. | Text scale 150% card; hand icon bobs (static arrow in reduced motion); SFX cue has caption + shape cue. |
| LVL-01-02 | Heavier weights pull harder; distance matters | 1. "Heavy blocks pull the needle harder." 2. "Move the counterweight to the far side and watch the needle." | Two crates + one Counterweight; no fail pressure beyond slow step; exit on complete. | Same card/ghost rules; counterweight icon carries weight glyph. |
| LVL-01-03 | Stack to reach high places; tall stacks wobble | 1. "Stack a bale, then a crate, to reach high places." 2. "Taller stacks wobble more. Place the stack close to the middle." | First Hearth Pin on a high ledge; unlimited retries; exit on pin or completion. | Ghost stack preview static in reduced motion; size/number icons. |
| LVL-01-04 | Homes need a steady hold | 1. "Homes stay safe when the needle rests in green." 2. "When the goals are done, keep the needle green for two seconds." | First Stumble event; clear forecast; exit after hold. | Hold ring shows numeric 0–2.0 s and icon; sound-off tick marks. |
| LVL-01-05 | Read the forecast before the Walker moves | 1. "Grandpa's next step is on the dial." 2. "Finish your plan before the countdown ends." | Relief level; generous T_safe; exit on complete. | Forecast shows text label + countdown + shape. |
| LVL-01-06 | Combine weight + stack for the heart-latch | 1. "The latch needs the deck steady." 2. "Stack up, place the counterweight, then hold." | Chapter finale; hint available; exit on story beat. | All prompt variants; no fail copy shame. |
| LVL-02-01 | Rope stops a loose crate sliding in a Sneeze | 1. "Huff is about to sneeze." 2. "A rope keeps a loose crate from sliding. Tie it within four steps of the anchor." | Sneeze telegraphed 1.8 s; rope demo; exit on complete. | Rope line shows dashed pattern + distance ticks; captions. |
| LVL-02-02 | Spring dampens the next big event | 1. "A spring pad softens the next big shake." 2. "Place it on the socket before the chevron reaches zero." | Sneeze + spring socket; exit on complete. | Chevron + numeric countdown; sparkle substitute in reduced motion. |
| LVL-02-03 | Roll-over reverses the tilt; leave room to swing | 1. "Rumble is rolling over—the deck will tip the other way." 2. "Place the platform weight so both sides of the swing stay calm." | Roll event 2.0 s warning; generous band; exit on complete. | Opposite-direction arrows preview; text label "Roll". |
| LVL-02-04 | Mood recovery: amber is a pause, not a punishment | 1. "When the dial turns amber, pause and rebalance." 2. "Stay in green for three seconds and Rumble settles again." | Repeated roll; first mood recovery lesson; exit on complete. | Mood icon + text ("Worried"/"Calm"); no colour-only. |
| LVL-02-05 | Faster steps need weight near the middle | 1. "Skitter runs fast when nervous: the steps come quicker." 2. "Use the platform to keep heavy weight near the middle." | Run event schedule; platform; exit on complete. | Timeline shows ticks; reduce-motion removes shake but keeps beat pulses. |

Levels LVL-02-06 onward use short reminder chips only on first encounter with a new tool (`Drowse Node`, `Release Valve`, `Waker Chime`, `Elder's long step`), following the same skippable/replayable/reduced-motion rules.

## 7. Hints, undo and assist

- **Hint button:** top-right HUD icon (`CTRL-06`) and Pause menu entry; opens `SCR-HINT-01` overlay with three tabs, all **free and unlimited**. No hints are sold or ad-gated (`DEC-006`).
  - **Tier 1 — Read:** highlights the relevant region/object or shares the puzzle principle (e.g., "The gray Drowse weighs heavy. Which side has room for it?"), derived from the canonical solution's next phase.
  - **Tier 2 — Next:** shows the exact next action from the deterministic solver (object → target slot / rope anchor / spring socket / chime / valve), with a ghost pointer.
  - **Tier 3 — Show me:** animates the next 1–2 solution steps as a ghost; it never auto-completes and never alters state.
  - **Truthfulness:** hints come from a bounded deterministic search over the same pure rules, seeded with the authored `solution.steps`; a hint is refused (with "Try Reset, then I'll show the way") if the current state has no solution within the 200,000-state budget. Hint content is tested against the canonical replay; hints never contradict level data (`REQ-011`).
- **Undo:** free, unlimited use but history stores the last **20** accepted actions; each Undo restores the previous domain snapshot (including held object, stack, rope, spring cooldown state, pin, goal), recalculates Tilt Dial, and does not affect stars or Mood (Mood follows the restored tick snapshot, not a separate counter). Undo is disabled during story overlays and network-free loading; no purchase/boost is needed.
- **Reset:** hold 0.6 s or Pause → Reset; restores authored entry state (`ASM`); clears Pins/goals/hold for the attempt; Mood → Calm; stars unaffected.
- **Auto-assist:** after **3 failed attempts** on the same level in one session, the Fail screen quietly shows one optional coach row: "Want a gentler walk? Gentle Assist softens the Walker's wobbles." Buttons: **Turn on Gentle Assist** / **Not now**. Never shown in tutorial, never blocks Retry, never shown again in that session if declined. Gentle Assist is also always available in Settings and in the Pre-level brief. It multiplies all event impulses by 0.75, does not alter stars, story, Bond or achievements, and is labelled with a small leaf icon on the HUD when active. Player choice is saved only as the setting value (`ASM-020`).
- **Bond benefits:** Bond 2 on a Walker adds +0.5 s to every warning in that Walker's levels; Bond 3 reduces the first event impulse of each attempt to ×0.75 (not stacking multiplicatively with Gentle Assist; use the smaller factor). These are small, telegraphed assists, never required to solve a level; no Walker is permanently hostile.

## 8. Failure and recovery

- Fail state is only the Tip-Out; `SCR-FAIL-01` opens ≤250 ms after the 1.2 s critical timer completes. Primary action **Retry** is both focused and largest; secondary actions: **Back to Map** (confirm only if story/unsaved? no unsaved progress in a failed attempt) and the optional Gentle Assist row after 3 fails.
- Copy on fail: "The deck tipped too far — but everyone is safe. Let's steady it together." No blame, no "you failed", no countdown, no purchase prompt, no interstitial. Near-miss copy (only when true, from simulation): "So close — the needle was 0.3 from green." shown only when `min_distance_to_goal` is computed truthfully by the hint engine, never repeated on a tuned-unfair level.
- Retry target: **under 1 second** from tap to interactive play (measured on low-end Android and Windows). Restart resets hold, goals, Pins, actions, Mood, event schedule, springs, platform and Tumble to entry.
- Tumble off-deck recovery (no fail): 0.4 s catch animation + last grounded position restore; if last grounded position no longer exists (platform moved), entry spawn.
- Tutorial wrong inputs: nudge hand, no fail, no timer; Beacon/goal blocked shows what is missing; Soft-lock impossible because Reset is always available; validator rejects unsolvable levels.
- No rewarded continue, no ad, no purchase, no lives, no timer.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced level | Mastery arc (learn → practise → expert) | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Living-deck read | Read Tilt Dial, safety bands, next-event forecast and deck lean before moving. | LVL-01-01 | Read colour/shape/needle → predict event peak → anticipate two-event sequences. | Competence; immediate feedback (Heuristic). | Dial looks like a gauge lesson → use plain words ("safe", "close to tipping"), forecast ghost and Walker body language. |
| `MECH-002` | Carry & place weight | Pick up any eligible object, carry at kind-specific speed, place/stack on 0.5-step slots. | LVL-01-01 | Move one crate → choose among weights/distances → combine weight and route efficiency. | Competence, autonomy; tangible cause/effect (Heuristic). | Imprecise controls → generous snap/radius, undo, no carry count cap. |
| `MECH-003` | Stack & reach | Stack up to 3 high to reach Pins/Chimes or make a high anchor; sway penalty applies. | LVL-01-03 | 2-high stack → 3-high tower → stack as counterweight + traversal at once. | Competence; build/ownership (Heuristic). | Top-heavy confusion → sway shown live in forecast; reject 4th high clearly. |
| `MECH-004` | Counterbalance | Choose heavy vs light objects and distance from pivot to bring `T` into safe band. | LVL-01-02 | Heavy to far side → light trims → move fixed homes' effect by counter-lever. | Competence; insight "aha" (Heuristic). | Maths anxiety → no arithmetic required on HUD; weight glyphs and distance ticks, optional "Weight View" overlay. |
| `MECH-005` | Meet the Walker's moves | Read telegraphed step/stumble/sneeze/roll/run/bank events and finish goals + 2 s still-hold while schedule continues. | LVL-01-01 (step, no fail) / LVL-01-04 (hold) | Single event → two event types → layered events during hold. | Competence + relatedness; predictable tension (Limited/Heuristic). | Unfair surprises → every event has warning ≥1.0–2.0 s, label, countdown; no random. |
| `MECH-006` | Rope securing | Place/carry rope spool to anchor; secures loose object within reach from sliding/falling. | LVL-02-01 | Rope one crate → rope the heavy crate before sneeze → use rope to keep a Pin-holder in reach. | Competence; planning under known event (Heuristic). | Rope seems to freeze physics → rope shows taut line, object still balances and can be picked up. |
| `MECH-007` | Spring damping | Place spring pad on socket; damps next active event impulse ×0.65, re-arms after 4 s. | LVL-02-02 | Damp one sneeze → time between two events → spring + mood/forecast synergy. | Competence; timing relief (Heuristic). | Mis-tap cooldown confusion → ring gauge on pad + audio ready cue. |
| `MECH-008` | Movable platform | Ride/push rail platform with Grab + direction; carries cargo; its mass shifts torque. | LVL-02-03 | Ride to Pin → use platform mass as weight → transfer Drowse/counterweight across gap. | Autonomy, competence; spatial insight (Heuristic). | Platform/Carry collision → Tumble stays attached, snap slots move with platform, no crush. |
| `MECH-009` | Drowse nodes & release valves | Heavy grey nodes add dead weight; carry to valve or dissolve by chime. | LVL-03-01 | Carry one Drowse to valve → choose valve vs chime → sequence multiple nodes with event timing. | Competence, curiosity; obstacle-as-puzzle (Heuristic). | Reads as enemy → sleepy face, soft sand puffs, no damage; removal rewards bloom. |
| `MECH-010` | Waker Chimes | Reach high chime with stack/platform and interact; counts goal, dissolves nearby Drowse. | LVL-03-02 | Stack to reach one → position Drowse within radius → chain chime + valve + hold. | Competence, wonder; vertical "aha" (Heuristic). | Hard to see reach requirement → height glyph + ghost stack silhouette when near. |
| `MECH-011` | Mood & Bond | Walker mood responds to steady/careless play; Bond grows at authored milestones; benefits are telegraphed and small. | LVL-01-01 (expression) / LVL-02-04 (mood lesson) | Notice Walker expressions → recover from Worried → earn Bond brace. | Relatedness; ownership; care (Limited). | Feels punitive → recovery in 3 s, no permanent loss, retry resets, clear icon/text labels. |
| `MECH-012` | Hints, Undo, Reset, Gentle Assist | Free hints from validated solver, last-20 Undo, hold Reset, optional 25% impulse reduction. | LVL-01-01 | Use hints to learn → undo fearlessly → master without needing either. | Autonomy, competence; ethical assistance (Research: self-determination). | Assist stigma → neutral leaf icon, available from start in Settings, no star penalty; no ad/purchase. |

Mastery arc overall: **learn** each idea in a safe single-concept level → **practise** it combined with one known idea → **expert** it in multi-tool, multi-event, Pin + 3-star runs and the Chapter 4 finale. No secondary mechanic is added before the core loop is validated in the prototype (`DEC-016`).

## 10. Prototype acceptance criteria

- [x] Core mechanic can be explained simply and played in the prototype: carry/place + Tilt Dial + one telegraphed event + 2 s hold in 3 greybox levels (`test-notes.md` §6).
- [x] Player goal, rules, feedback and consequence are clear in `mechanics.md` §1–§3 and prototype brief.
- [x] Win/fail/retry/pause/exit paths work in the specification and are mapped to `TC-GP-005..008`, `TC-UI-*`; in-engine verification is `HOLD` until a build exists.
- [x] The one thing that must be fun — reading a living Walker's next move and feeling the deck settle — is tested first (LVL-01-03 and LVL-02-01).
- [x] Every mechanic has a Psych Rationale and edge cases recorded in §3.4 and §9.
- [x] No unsupported feature is included only because it is common in the genre: no combat, ads, shop, boosters, lives, timers, daily loop or multiplayer.
- [ ] Prototype gate passes per `references/quality-gates-and-validation.md` — **HOLD**: no prototype build or playtest has been run (`OQ-011`; `test-notes.md` §6).

**Compliance note:** This file follows `modules/mechanics-and-interaction.md`. It states player-facing rules once; exact formulas, fixed-point rules and update order are owned by `simulation.md`. No payment, randomness-for-outcome, or shaming mechanic exists.
