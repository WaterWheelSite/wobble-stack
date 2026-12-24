# Simulation and Systems — Wobble Stack

Owner module: `modules/simulation-and-systems.md`; balance determinism and turn structure are also governed by `modules/mechanics-and-interaction.md`. Player-facing rules live in `mechanics.md`; data format in `levels.md`; Unity implementation in `technical-plan.md`; tests in `test-notes.md`.

All constants are `ASM` starting values (`ASM-009..ASM-011`) to be calibrated in prototype/vertical-slice playtests.

## 1. System boundary and intended fidelity

The simulation answers one player-facing question at every moment: **"If I put this weight here and the Walker does what it is about to do, will the whole deck stay steady?"**

- In scope: net torque, tilt angle and safety band; stack sway; deterministic Walker events; object pickup/placement/stacking, rope securing, spring damping, movable-platform mass/position, Drowse removal, Waker Chime reach, goals, still-hold, stars, Mood and Bond modifiers, slide and Tip-Out.
- Out of scope: 2D/3D rigidbody collision, ragdolls, destructible buildings, wind fluid dynamics, NPC navigation, economy, networking. The giant's gait, body and expressions are **presentation driven by the model's event/state outputs**, not a separate physics system.
- Fidelity goal: exact, repeatable rules the Tilt Dial can explain; visual drama from animation and deck lean, never from hidden simulation complexity.

## 2. Entities, state variables and units

| Entity / state | Field | Type / unit | Range / invariant | Notes |
|---|---|---|---|---|
| Level definition | `id`, `chapter`, `walker`, `tier`, `type` | strings / enums | `LVL-CC-NN`, valid chapter/walker IDs | Immutable authored data (`wobble-level/1`). |
| Deck | `length_steps`, `pivot_step` | steps (`0.5 m` nominal) | `length_steps` 8–14; `0 < pivot_step < length_steps` | 1D lever along x; pivot is the Walker's keel point. |
| Balance band | `t_safe_st` | st·sp (positive) | 4.0–7.0 (`ASM`) | Per level; defines safe/warning/danger/critical thresholds. |
| Fixed torque | `T_fixed` | centistone-steps (`cst·sp`) | integer, usually ± sum of homes | Homes and fixed structures; exact from data. |
| Object `i` | `kind`, `m_st`, `width_steps`, `x_step`, `stack_height`, `stack_on` | mass st; x steps; height 0–3 | Bounds inside `[0,length]`; height ≤3; no illegal overlap | Movable state: position, carrier, stack parent; fixed tools have x only. |
| Object security | `secured_by_rope_id` | nullable ID | At most one rope per object | If set, no sliding/falling. |
| Spring | `x_step`, `armed_event_id`, `cooldown_ms`, `star_socket_id` | ID / steps / ms | One per socket; cooldown 0–4000 ms | Damping ×0.65 for one event. |
| Platform | `rail_min`, `rail_max`, `x_step`, `mass_st`, `cargo_ids` | steps / st | `x_step ∈ [rail_min, rail_max]`; detents 0.5 | Platform movement 1.5 steps/s while ridden. |
| Stack | derived: top object + count | height 1–3 | Height ≤3; stackable kinds only | Sway penalty `0.50 × (height − 1)` st·sp per stack, signed with `T`. |
| Drowse node | `node_id`, `mass_st`, `state` | ID, st, `present/removed` | mass 3.0–5.0; removed once | Removed by valve or chime; no fall/destroy. |
| Chime | `chime_id`, `rung` | bool | false → true at most once | Ring requires reach height ≥2.0 and radius 0.8. |
| Valve | `valve_id`, `opened` | bool | false → true at most once | Accepts one carried Drowse in radius 0.8. |
| Holding | `held_object_id` | nullable ID | At most one object; not fixed/home/drowse-while-unavailable | UI shows carried glyph. |
| Walker event | `event_id`, `kind`, `at_ms`, `repeat_ms`, `warning_ms`, `impulse_st`, `duration_ms` | ms; st·sp | `at_ms ≥ warning_ms + 1500`; impulse −4.0..+4.0 signed; `repeat_ms=0` one-shot else ≥ `duration_ms + 1500` | Occurrences at `at_ms + k·repeat_ms`, sorted by time then index; deterministic. |
| Event runtime | `state` (`scheduled/telegraphed/active/done`), `fired_at`, `effective_impulse` | enum; ms; cst·sp | Never fires before `threshold_ms = max(at_ms − effective_warning, now + 1000 ms)` | Mood/Bond adjust warning/impulse. |
| Mood | `Calm / Worried / Frightened`; `unsafe_ms`, `safe_ms`, `next_event_modified` | enum; ms; bool | Reset Calm on level entry/retry | Transition table §3.4. |
| Bond | per Walker 0–3 | int | Non-decreasing across save; authored milestones | Presentation + small assist, never required. |
| Goals | `beacon`, `chimes[]`, `valves[]` | bool / IDs | Evaluated from state; never randomly unlock | Win requires all goals true. |
| Hold | `all_goals_complete`, `hold_progress_ms` | bool; ms | 0..2000; resets to 0 on unsafe tick or goal loss | While goals complete, every tick with `|T| ≤ T_safe` increments by 50 ms. |
| Run stats | `peak_abs_t`, `ever_unsafe`, `peak_hold_abs_t`, `centered_at_completion`, `pins_collected[]`, `mood_changes`, `events_survived` | cst·sp / bool / IDs | Stars computed only from `ASM-012`: centered finish and hold peak ≤ T_safe for 3★ | Truthful summary; not persisted as penalty. |
| Level session | `state`, `sim_time_ms`, `acc_ms`, `action_history[≤20]` | enum; ms; snapshots | State machine `SYS-001..SYS-012` | Undo restores last snapshot. |

**All torque values in the domain are signed integers in centistone-steps (`cst·sp`):** `1.00 st·sp = 100 cst·sp`. Inputs convert masses and steps to centi-units exactly (0.5 st = 50, 0.5 step = 50), so there is no floating-point accumulation in domain outcomes.

## 3. Time model, update order and determinism

### 3.1 Time model
- **Fixed-step, event-driven hybrid:** domain tick `dt = 50 ms` (20 Hz), simulation time `sim_time_ms` increments by 50 only while state = `SYS-006 Playing` or `SYS-008 Completing` (hold). Menu/pause/story states do not advance sim time.
- Presentation interpolates deck lean, objects, particles and animations between ticks. If the app frames drop, the runner accumulates real time and executes at most **4 ticks per frame** (200 ms), then drops excess accumulated time (no spiral). Event clock is sim time, so outcomes do not depend on FPS.
- All authored `at_ms`/`warning_ms`/`duration_ms` are multiples of 50 ms.

### 3.2 Deterministic update order (one tick)

```text
1. Input acceptance: consume queued intents (edge-triggered grab/place/interact; held move; UI intents are out-of-band).
2. Platform movement: if Tumble is riding and holding Grab+left/right, move platform toward detent at 1.5 steps/s; move cargo with it; update platform torque position.
3. Interaction resolution:
   a. Pickup (Grab when empty): nearest eligible object within 0.8 step and height reach; removes from stack top only.
   b. Place/Stack (Grab when carrying): target slot at snap 0.5 step; check within bounds, stacking/height, platform moving; set x, stack height/parent.
   c. Rope placement: carried rope spool within 4.0 steps of an anchor and nearest movable object within 1.0 step → secured; rope consumed/placed.
   d. Spring placement: carried spring within 0.8 step of free socket → armed; cooldown 0; mass counted at socket.
   e. Interact (CTRL-04): Beacon (arm/complete), Chime (reach ≥ 2.0, radius 0.8; ring + dissolve nearest Drowse ≤3.0), Valve (carrying Drowse, radius 0.8; remove node).
   f. Pin auto-collect: Tumble within 0.5 step and height match; first collection in run.
4. Event scheduler & Mood:
   a. Move events whose threshold ≤ sim_time to Telegraphed (warning cue + tick marks).
   b. Fire Telegraphed events at atom_ms (adjusted by Mood) → Active; compute effective impulse with modifiers §3.3; apply spring damping to the next active event per armed spring, then disarm; start 4.0 s cooldown after firing.
   c. Update Mood from current T band using timers and transitions §3.4.
5. Torque:
   T_static_c = T_fixed_c + Σ(objects at x: m_c × (x_c − pivot_c)) + Σ(platform: m_c × (x_c − pivot_c)) + T_sway_c
   T_c = T_static_c + Σ(active events: effective_impulse_c)
   θ = clamp(22 × T_c / (250 × t_safe_c), −22, +22) degrees equivalent
6. Sliding: for each unsecured loose object, if |θ| ≥ slide_threshold(deg) (12°; 14° for Straw Bale/Counterweight), accumulate slide_timer; every 500 ms move 0.5 step away from pivot (clamped to deck); recompute step 5 T and θ after movement. Stop sliding when below threshold and reset timer.
7. Band and fail: classify |T_c| vs t_safe_c: Safe ≤100%; Warning ≤160%; Danger <250%; Critical ≥250%. If Critical, fail_timer += 50; else fail_timer = 0. If fail_timer ≥ 1200 ms and fail_enabled → transition Failed (Tip-Out wins over win).
8. Goals/hold/win: evaluate all goals; if all true and |T| ≤ T_safe at this tick → hold_progress += 50 (reset to 0 if any goal false or unsafe); track peak_hold_abs_t over the current hold window. When hold_progress ≥ 2000, compute stars: 1★ complete; 2★ if pins_collected=3; 3★ if 2★ and |T| ≤ 0.5·T_safe on this completion tick and peak_hold_abs_t ≤ T_safe. Transition Completing/Complete.
9. Record snapshot/stats; append to action history only for user actions (max 20).
```

`T_sway_c`: for each stack with height `h ≥ 2`, add `50 × (h − 1) cst·sp` with the sign of `T_static_c + active impulses` (using positive if zero). Because sway depends on the sign of `T`, it is computed once during step 5 using the pre-sway sign; the resulting `T_c` is not re-signed in the same tick (stable, documented rule; tested). This makes tall stacks lean farther in the direction they already lean.

### 3.3 Event modifiers (exact)
Let `G = 1` unless Gentle Assist is active (`0.75`), and `B3 = 0.75` if this Walker's Bond is 3 and this is the first event of the attempt (otherwise `1`). Let `bond_or_aid = min(G, B3)` (do **not** multiply two 0.75s; use the smaller factor). Let `spring = 0.65` if an armed spring damps this event, else `1`. Let `mood = 1.10` for Worried or `1.20` for Frightened when that mood's next-event effect is active, else `1`.

```
effective_impulse_c = round_half_away(impulse_c × spring × bond_or_aid × mood)
effective_warning_ms = clamp(warning_ms + (Bond≥2 ? +500 : 0) + (Mood ≠ Calm && next_event_modified ? −500 : 0), 1000, 4000)
trigger_time_ms = max(at_ms − (authored_warning_ms − effective_warning_ms), sim_time_at_modifier + 1000)
```

- Authored `at_ms` is the moment the impulse becomes active. A longer effective warning makes the cue appear earlier; a shorter one appears later but never less than 1000 ms before firing. If the cue is already on screen, updating its countdown is deterministic.
- Mood modifies only the next un-fired event, then clears `next_event_modified`.
- Spring damping applies to the next active event after the spring is armed; two springs never stack on one event (the earliest armed spring applies; the second stays armed for the following event). Cooldown 4.0 s starts at firing.
- Gentle Assist, Bond 3 and springs can combine; effective impulse is clamped to `[−4000, +4000]` cst·sp after rounding.

### 3.4 Mood state machine

| Current | Event / condition | Next | Effect / notes |
|---|---|---|---|
| Calm | Level entry / Retry | Calm | `unsafe_ms=0`, `safe_ms=0`. |
| Calm | `|T| > T_safe` continuously for 1500 ms | Worried | Sets `next_event_modified=true` for next un-fired event; Walker visual "Worried" + icon/text. |
| Worried | `|T| > T_safe` continuously for 1500 ms | Worried (timer continues) | No extra stacking effect; still one modified event. |
| Worried | `|T| > 1.6·T_safe` continuously for 1500 ms | Frightened | Sets `next_event_modified=true` for next un-fired event; slide threshold drops to 10°. Walker visual "Frightened" + icon/text; no fail by itself. |
| Worried / Frightened | `|T| ≤ T_safe` continuously for 3000 ms | Calm | `unsafe_ms=0`, `safe_ms=0`, `next_event_modified=false`; Walker settles; "Calm" label returns. |
| Any | Tip-Out → Retry | Calm | Full reset; failed attempts never persist Mood. |
| Any | Next un-fired event fires while modified | Same mood | Consume `next_event_modified=false`; mood remains until 3.0 s safe restores Calm or danger escalates Worried→Frightened. |

Mood never changes torque magnitudes continuously, never alters the event schedule (only the cue timing/one impulse), never reduces stars or blocks progress. Slide threshold change (12°→10° while Frightened) affects only unsecured loose objects; it is displayed as a small chipped-ice glyph on the deck edge.

### 3.5 Determinism and repeatability
- Domain state is a pure function of `(levelDefinition, inputIntentLog, tickIndex)`. Snapshots serialize to a canonical JSON string and hash (SHA-256) for tests.
- No Unity physics, no system time, no `UnityEngine.Random` in domain. Cosmetic RNG has its own seed and cannot feed domain values.
- `round_half_away` is implemented once and tested on positive/negative halves. Domain tests use the same function for replay and game.
- 100 repeated runs on the same input log must produce identical snapshot hashes and identical outcome (stars, Tip-Out, hold) on at least 2 device classes (`TC-SIM-009`, `TC-PRF-004`).
- Replay bot: the authored `solution.steps` for each sample level is executed through the same domain API; expected final torque is stored in level JSON and compared exactly (within 0.01 st·sp format tolerance; domain compares integer).

## 4. Inputs, outputs, constraints and invariants

| Kind | Item | Rule |
|---|---|---|
| Input | Player intents (`CTRL-01..05`, `CTRL-07/08`) | Only accepted while Playing; input edges queued once; UI intents handled by UI manager. |
| Input | Level definition | Validated before load: IDs, bounds, masses, stackability, goals, events, solution snapshot; invalid → error dialog, previous state safe. |
| Input | Settings | `gentle_assist`, `reduced_motion`, `sound/music/haptics`, `text_scale`, `colour_mode`, `high_contrast`; only `gentle_assist` affects domain. |
| Input | Bond snapshot | Bond 0–3 from save for the level's Walker; read once at level entry. |
| Output | `BalanceSnapshot` | `T_c`, `theta_deg`, `band`, `hold_progress_ms`, `mood`, `forecast` (next 2 events), `goal_flags`, `pins`, `carrying`, `tips`. |
| Output | Events | `OnBalanceChanged`, `OnBandChanged`, `OnWalkerEventTelegraph(kind, ms)`, `OnWalkerEventFire(kind, impulse)`, `OnMoodChanged`, `OnPinCollected`, `OnChimeRung`, `OnDrowseRemoved`, `OnHoldProgress`, `OnLevelComplete`, `OnTipOut`. |
| Output | Telemetry (consent-gated) | `level_start/win/fail/hint/undo/reset/event_encountered/mood_changed` with non-PII parameters (`analytics-privacy.md`). |
| Constraint | Torque | `T_c` computed only from formula; no UI override; event impulses clamped ±4000 cst·sp. |
| Constraint | Stack | Height 1–3; only stackable kinds; stacking on a moving platform uses platform's current x. |
| Constraint | Positions | All x within deck bounds; placement snaps to 0.5 steps; fixed objects cannot be carried. |
| Invariant | Outcomes independent of frame rate | Fixed dt, capped catch-up, sim-time event clock. |
| Invariant | No permanent loss | Save only on completion/settings/consent; Retry/Reset affect current attempt only; Mood resets Calm. |
| Invariant | No random gameplay outcomes | No RNG in domain; cosmetic seed only. |
| Invariant | Honest feedback | Tilt Dial forecast must use the same `effective_impulse_c` and `effective_warning_ms` that will be applied; no hidden state. |

## 5. Resource flows, bottlenecks and feedback loops

There is no economy, production chain or persistent resource. The in-level flows are:

- **Weight flow:** objects move from carry/stack/platform to slots; total mass is conserved during normal play except Drowse nodes removed by valve/chime (intentional sink) and Pins (massless, collection goal). Mass is never created.
- **Event pressure:** each authored event injects a temporary signed torque impulse, then returns to 0 at the end of `duration_ms` (active window; visual ease 120 ms rise / 180 ms fall). An event with `repeat_ms > 0` produces deterministic occurrences at `at_ms + k·repeat_ms` for the whole attempt so the living deck stays alive during long solves and the final hold; `repeat_ms = 0` means once. No occurrence is random and none can overlap itself because `repeat_ms ≥ duration_ms + 1500`. The schedule stops when sim stops at completion/fail/pause.
- **Mood feedback loop:** unsafe time → Worried/Frightened → slightly worse next event → more unsafe time. This is **bounded** by one modified event at a time and by the 3.0 s safe-band recovery; it cannot become an endless spiral because Retry resets and Safe time always reduces timers. A player can always undo/place weight to reach green.
- **Hold loop:** goals complete → each safe tick builds hold; unsafe tick resets hold to 0; this is the final tension loop and always visible as a ring/progress label.
- **Bottleneck:** carry speed for Counterweight (1.8 steps/s) and Drowse (1.8 steps/s) creates planning pressure without a timer; levels keep decks 8–14 steps so a carry is 4–8 s.

Dead states: none allowed. If Tumble is on a platform that moved, platform contact uses parent transform; if a stack is disassembled, upper objects drop to the stack below or nearest free slot below (deterministic order bottom-up). If a carried object cannot be placed when requested, it stays carried. Reset always returns entry.

## 6. Agent decision rules and failure behaviour

No autonomous agents or AI opponents exist (`ai-procedural.md` is N/A). The only "agent" is the **Walker event schedule**, which is authored, not generative:

- Event occurrences (`at_ms + k·repeat_ms`) fire in ascending time; ties resolve by index in level data (first listed fires first, next tick if one event per tick is needed; authored occurrences are spaced ≥100 ms unless deliberately combined, in which case both activate in the same tick and their impulses sum). Each occurrence has its own telegraph state; the Tilt Dial forecast shows the next two occurrences.
- If the level data has an event whose cue cannot satisfy the 1000 ms floor at level entry, validator rejects the level (`E-EVT-001`).
- If a Walker's Mood changes while an event is already telegraphed, only cue countdown updates; impulse modification applies at firing based on the effective mood at firing (documented in UI forecast). The forecast ghost always previews the currently effective value.
- Failure behaviour: invalid event/level data → load rejected (`ERR-LEVEL-001`), show `SCR-ERR-01`, keep last safe state (none reached). Runtime impossible state (e.g., NaN/overflow) cannot occur with integers; if invariant check fails, log `ERR-SIM-002` (sanitized) and Reset to entry.

## 7. Player controls and observability

Player controls are owned by `mechanics.md` §2. Observability rules:

- Tilt Dial shows current `T` (1 decimal st·sp), band label + colour + shape + pattern, tilt angle (small numeric, optional), safe arc, current peak marker, **and forecast ghost(s)** for the next 1–2 events including cue countdown and effective impulse after all modifiers.
- Weight View toggle (Settings or hold on dial; not required): overlays each object's mass glyph and distance ticks from pivot so players can see leverage without arithmetic (`MECH-004`).
- Walker tells: pre-event animation, icon, label, sound, and haptic; Mood icon + text; hold ring numeric; pinned goals checklist; Pin counter `n/3`.
- No hidden state affects solution: cooldowns, rope reach, spring socket and reach heights are displayed on focus/hover/touch-select.

## 8. Balancing parameters and calibration method

| Parameter | Starting value | Data source | Calibration / validation |
|---|---|---|---|
| Tick length | 50 ms | fixed rule | Unit test timing; performance profile. |
| Tilt scale / max tilt | `θ = 22°·T/(2.5·T_safe)` | `ASM-009` | Playtest readability; keep visual tilt ≤22°; adjust only via DEC. |
| Safe band `T_safe` | 4.0–7.0 st·sp per level | level data | Prototype/vertical slice; per-level first-try success and perceived fairness. |
| Warning boundary | `1.6×T_safe` | fixed rule | Same as above. |
| Slide thresholds | 12° loose; 14° Straw/Counterweight; 10° Frightened | `ASM-009` | Observe whether slides feel supportive or punishing; adjust via DEC + tests. |
| Fail hold | 1200 ms at ≥2.5×T_safe | `ASM-009` | Prototype; confirm no accidental Tip-Outs; keep ≥1000 ms. |
| Hold | 2000 ms | `ASM-009` | Prototype; confirm tension without tedium. |
| Stack sway | +0.5 st·sp per tier above 1 | `ASM-009` | Prototype with LVL-01-03; compare 2-high and 3-high star runs. |
| Event impulse | 0.8–4.0 st·sp signed; warning 1500/1800/2000 ms; duration 300–900 ms | `ASM-010` | Canonical solution peaks; event prediction task in prototype. |
| Rope / spring / platform / chime | 4.0 steps; ×0.65 / 4.0 s; 2 st / 1.5 steps/s / 0.5 detent; 2.0 height / 0.8 radius / 3.0 removal | `ASM-011` | Tool-specific playtest tasks; ensure readable feedback. |
| Mood modifiers | +10% / +20% impulse; −0.5 s warning; 1.5 s enter; 3.0 s recover | `DEC-009` | Playtest whether Worried/Frightened is understood and not punitive; adjust via DEC. |
| Stars | `ASM-012`, `DEC-017`: 1★ complete; 2★ +3 Pins; 3★ centered finish + hold peak ≤ `T_safe` | fixed rule | Boundary tests + playtest comprehension of criteria. |
| Gentle Assist / Bond 2 / Bond 3 | ×0.75; +0.5 s; first-event ×0.75 | `ASM-020` | Accessibility playtest; verify no star penalty and no confusion. |

Calibration loop: (1) prototype telemetry (with consent) + observed playtest notes; (2) change data values in level JSON, not formulas; (3) rerun canonical replay/validator and affected tests; (4) record the DEC if a rule changes; (5) retest with ≥3 new/returning testers if a Gate 4 threshold failed.

## 9. Save/load and simulation continuation

- Unfinished in-room simulation state is **not** persisted. Leaving, backgrounding, killing or restarting the app ends the current attempt; next entry starts from authored entry state (`levels.md`), while all completed-level progress, Pins from completed runs, Bond, story beats, settings and consent are saved (`technical-plan.md` §3).
- Save writes are atomic (temp → replace, `.bak` kept), debounced 300 ms for settings/consent, immediate for completion/chapter/pause. Save size cap 64 KB (`ASM`).
- On load, simulation version is tied to `wobble-level/1`; save stores level data version per completed level only for summary/telemetry, not for replay of unfinished attempts. A level data update that changes solutions invalidates only the in-memory hint cache and requires validator rerun; already earned stars/Pins remain (no retroactive loss).
- App background: state → Paused, sim clock stops, save debounce flush; resume returns to Pause screen → Resume restarts level entry (the Pause UI states "This level will restart from the beginning" on Resume after app resume, or resumes from entry snapshot in memory; either way outcomes are identical because entry snapshot is deterministic).
- Offline/all platforms: all logic local; no clock-based rules, so device clock changes do not affect simulation or saves.

## 10. Validation scenarios and expected ranges

| Scenario | Setup | Expected result (range) | Failure signal |
|---|---|---|---|
| S1 — Static balance | LVL-01-02 with counterweight on opposite side at solution slot | `|T_center| ≤ 0.5·T_safe` at completion; band Safe; hold completes at 2000 ms with all event peaks ≤ `T_safe`; 3★ awarded | Tilt outside centered zone/safe; hold not advancing; star mismatch. |
| S2 — Event peak | LVL-02-01, loose crate secured, solution arrangement | Static `|T| ≤ T_safe`; peak with Sneeze `|T| ≤ 1.6·T_safe` (warning allowed for 1★/2★; 3★ requires peak ≤ T_safe in the solution chosen) | Event fires without ≥1.5 s warning; peak differs from forecast; object slides despite rope. |
| S3 — Mood recovery | Force `|T| = 1.2·T_safe` for 1.5 s, then return Safe | Mood Worried; next event impulse ×1.1 and cue shortened 0.5 s (floor 1.0 s); after 3.0 s safe → Calm; Retry → Calm | Mood sticks; permanent penalty; recovery requires unsafe play. |
| S4 — Tip-Out timing | Force `|T| ≥ 2.5·T_safe` for 1.15 s then back to safe | No Tip-Out before 1.2 s; timer resets on safe tick; at 1.2 s Tip-Out triggers and Retry restores entry | Tip-Out early/late; hold still completes during Critical; lost progress. |
| S5 — Drowse removal | LVL-03-02: stack to 2-high, ring chime near Drowse; or carry Drowse to valve | Chime removes nearest Drowse ≤3.0 steps; valve removes carried Drowse; mass and torque drop exactly by its contribution; goal increments once | Double removal; Drowse destroyed by fall; torque not updated. |
| S6 — Stack sway and reach | LVL-01-03: 2-high then 3-high stack | Height 2 adds +0.50 st·sp sway; height 3 adds +1.00; fourth rejected; chime reachable at 2.0 steps | Sway sign wrong; 4th stack accepted; chime unreachable. |
| S7 — Determinism replay | 8 sample levels × 100 runs on low-end Android + Windows | Identical final snapshot hash and outcome across all 100 runs and both platforms | Any hash/outcome difference. |

Simulators: **N/A for economy/ads** (no economy, no ads; routing rule requires simulators only if economy/ads exist). The deterministic replay checker and its run counts are owned by QA (`TC-PROTO`, `TC-SIM-009`).

## Acceptance criteria
- [x] System boundary, entities, state and units are defined (§1–§2).
- [x] Time model and update order are explicit; determinism needs are stated (§3).
- [x] Every input, output, constraint and invariant is recorded (§4).
- [x] Failure behaviour (agent, system, overflow, deadlock) is specified (§6; Reset guarantees escape).
- [x] Tuning parameters have starting values and calibration plans (§8).
- [x] Save/load and continuation across interruption are specified (§9).
- [x] Validation scenarios exist with expected ranges (§10); no economy/ad simulator required (no economy/ads).
- [ ] Engine implementation, device determinism proof and calibration are `HOLD` — no Unity build exists (`OQ-011`, `OQ-012`).

**Compliance note:** Follows `modules/simulation-and-systems.md` and the physics-determinism section of `modules/mechanics-and-interaction.md`. Only player-relevant state is simulated; presentation never feeds hidden outcomes.
