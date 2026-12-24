# GAME-DESIGN.md — Wobble Stack: The City That Never Stood Still

**Complete master design and implementation plan — Standard preset · one-go run**

> **Status at a glance:** Gates 1, 2, 3 and 5 are **complete at design level**. **Gate 4 = HOLD — awaiting prototype test results** (no Unity greybox or playtest has been run; `OQ-011`). **Gate 6 = HOLD — verification pending** (no build, device run, legal/trademark review, age rating or store submission exists). `asset-engine.md` coverage result: **PASS — zero missing prompts** (539 generated outputs). Nothing in this document claims a playable build, generated asset, passing engine test or release approval.

## 1. Document control

| Field | Value |
|---|---|
| Game | **Wobble Stack — The City That Never Stood Still** |
| Genre / view | 2.5D side-scrolling story-driven puzzle adventure (weight, leverage, stacking, living environments) |
| Package version | 1.0 — Gate 1–3/5 design baseline + Gate 4/6 HOLD records |
| Date | 2026-12-24 |
| Repository | `https://github.com/WaterWheelSite/wobble-stack` (private; created 2026-12-24, `DEC-002`) |
| Output root | `C:\Work\Game-dev\wobble-stack\.docs\gameplan\` |
| Preset / mode | **Standard** (`ASM-001`) · **one-go mode** (`DEC-001`) — Checkpoints 1–3 delivered in one run, no `"continue"` pauses |
| Package author | Design/production owner: AI design agent (Claude) acting under the user's explicit one-go instruction; human approvals remain HOLD |
| Source brief | User brief "Wobble Stack — The City That Never Stood Still" (`FACT-USER`, 2026-12-24); no other source material supplied |
| Existing package safety | Laser Escape package at `C:\Work\Game-dev\.docs\gameplan\` was not modified; Wobble Stack has its own repository/package (`DEC-002`) |
| Master-document rule | This file is rebuilt from the section files + registers; where a detail conflicts, the owning file wins (see Source-of-truth table) and the conflict is logged in `registers/decision-log.md` |

**Source-of-truth map (single-owner rule):**

| Area | Owning file | Other files reference it, never restate rules |
|---|---|---|
| Gates, pass criteria, P0–P3, release gate | `references/quality-gates-and-validation.md` (skill) | `test-notes.md`, `PROGRESS.md` |
| Ethics rules + `EQ-01..21` | `references/ethics.md` (skill) | `ethics-audit.md`, all modules |
| Feedback ladder, colour-combo framework, arc | `references/game-feel-and-reward.md` (skill) | `reward-map.md` (concrete values) |
| Profile, hypothesis, classification, risks | `profile.md` | `GAME-DESIGN.md` §2 |
| Module statuses | `module-activation.md` | `GAME-DESIGN.md` §3 |
| Reuse decisions | `reuse-register.csv` | `technical-plan.md`, `art-assets.md` |
| Player verbs, controls, rules, objects, tutorial, hints, fail/recovery, MECH list | `mechanics.md` | `simulation.md`, `levels.md`, `screens-and-ui.md` |
| Torque model, update order, Mood machine, tuning, validation scenarios | `simulation.md` | `mechanics.md`, `technical-plan.md` |
| Level map, schema, samples, content pipeline | `levels.md` + `data/levels/*.json` | `economy.md`, `narrative.md`, `GAME-DESIGN.md` §6 |
| Story, cast, beats, exact story copy, mystery boxes, epilogues | `narrative.md` | `levels.md`, `screens-and-ui.md` |
| Progression resources, Bond milestones, unlocks, balance | `economy.md` | `levels.md`, `narrative.md` |
| Screen map, layouts, tokens, typography, components, prefab plan | `screens-and-ui.md` | `art-assets.md`, `animation-audio.md`, `accessibility-localization.md` |
| Art direction, 2.5D look, asset contract/inventory | `art-assets.md` + `data/asset-register.csv` | every prompt in `asset-engine.md` |
| Animation/audio/haptic specs, mix, sound-off, reduced-motion tables | `animation-audio.md` | `asset-engine.md`, `reward-map.md` |
| Concrete reward rows, colour combo values | `reward-map.md` | `screens-and-ui.md`, `animation-audio.md` |
| Unity baseline, systems, save, budgets, build/CI, debug strip | `technical-plan.md` | `test-notes.md`, `release-legal.md` |
| Measurable accessibility/localization rules | `accessibility-localization.md` | `screens-and-ui.md`, `animation-audio.md` |
| Analytics events, consent, KPIs, decision rules | `analytics-privacy.md` | `screens-and-ui.md`, `release-legal.md` |
| Tests, device matrix, prototype protocol, gate evidence | `test-notes.md` | `PROGRESS.md`, `registers/requirements.md` |
| Policy, store, legal, production plan, licences, IP, incident process | `release-legal.md` + `registers/policy-register.md` | `GAME-DESIGN.md` §17 |
| Requirements/assumptions/decisions/OQs/risks/policies/IDs/traceability | `registers/*` | every file uses the same IDs |
| Asset generation prompts | `asset-engine.md` | generated from `tools/spec_assets.py`, `spec_anim.py`, `spec_audio.py` |

**Evidence labels (single set):** `FACT-USER`, `FACT-PROJECT` (verified in workspace/org/GitHub), `MEASURED` (real test/telemetry — **none exists yet**), `ASM` (assumption/starting value), `PROPOSAL` (unapproved option), `DEC` (recorded decision), `OQ` (open question), `RSK` (risk). Psychology claims carry **Research / Limited / Heuristic** strength.

**Conflict order:** safety/law/platform/ethics → user facts & measured evidence → approved/recorded decisions → stricter rule or more conservative number. Every conflict is recorded in `registers/decision-log.md`.

**How to rebuild/validate:**
```powershell
cd C:\Work\Game-dev\wobble-stack
python tools/sample_levels.py
python tools/build_assets.py
python tools/build_tests.py
python tools/build_registers.py
python tools/validate_package.py
```
The design validator checks files, counts, registers, cross-references, sample-level torque/stars, prompt coverage and traceability; it does **not** test a Unity build.

## 2. Game profile

- **One-line concept:** A 2.5D side-scrolling story-driven puzzle adventure in which Tumble, a tiny caretaker living on the back of an ancient mechanical Walker named Grandpa, carries, stacks and counterbalances objects to keep living villages steady while the Walkers slowly fall asleep.
- **Player fantasy:** You are Tumble, a pocket-sized creature who can feel weight-lines — the one who keeps a whole moving city from sliding off the back of a giant, and the one who notices the giants are falling asleep.
- **Player promise:** *"Every object weighs something. Every step changes everything. Keep the giant — and everyone on it — standing."*
- **Core action:** Walk, hop, carry, place, stack, secure and trigger objects on a living Walker's deck while reading the Tilt Dial and the Walker's telegraphed movements and mood.
- **Core rule:** `T = T_fixed + Σ m_i·(x_i − p) + T_sway` in **stone-steps (st·sp)**; `|T| ≤ T_safe` is safe; tilt `θ = 22°·clamp(T/(2.5·T_safe), −1, 1)`; Tip-Out when `|T| ≥ 2.5·T_safe` continuously for 1.2 s (`ASM-009`).
- **Core loop:** **Read** deck/homes/dial/next Walker event → **Plan** weight, stack, tool, route → **Act** (carry/place/stack/rope/spring/ride/interact) → **System responds** deterministically (torque, band, tilt, event, mood) → **Feedback** (dial needle, forecast, deck lean, Walker tell, sound/pattern) → **Consequence** (goals complete, 2.0 s still-hold, Pins/stars) → **Next decision** (Pins/3★ or move on).
- **Win:** all level goals complete + `|T| ≤ T_safe` continuously for 2.0 s while the Walker keeps moving. **Stars (`ASM-012`, `DEC-017`):** 1★ complete; 2★ + all 3 Pins; 3★ 2★ + **centered finish** (`|T| ≤ 0.5·T_safe` on completing tick) and no warning during the final hold. Stars never gate content.
- **Fail:** Tip-Out only (`|T| ≥ 2.5·T_safe` continuously for 1.2 s); Tutorial `LVL-01-01` cannot fail; Tumble falling off-deck is auto-rescued in 0.4 s without failing. Retry <1 s, Mood resets Calm, no persistent loss (`DEC-008`).
- **Stopping point:** every level summary and chapter-ending story beat; autosave; no timers, daily loop, streak, notification or purchase prompt.
- **Target audience:** curious puzzle-adventure players aged **12+**; warm, family-friendly, no death/gore/horror (`ASM-023`).
- **Platform / input (assumed):** Android + iOS landscape first, Windows desktop secondary; touch, mouse+keyboard, gamepad; English launch; offline (`ASM-002`, `ASM-013`, `ASM-019`).
- **Business model (assumed):** premium one-time purchase; no ads, IAP, subscriptions, live ops or notifications (`ASM-003`, `DEC-006`).
- **Team / time / budget (assumed):** 4–6 people, ~9 months, $120k–$220k equivalent, excluding paid UA (`ASM-004`, `ASM-014`).
- **Experience Hypothesis:** *"For curious puzzle-adventure players aged 12+ who enjoy tactile physics and warm stories, Wobble Stack delivers the feeling of being a tiny caretaker keeping a living city steady on a giant's back, through carrying, stacking and counterbalancing objects while reading a living Walker's telegraphed moves and moods, and succeeds if, in a 5-target-player prototype playtest of LVL-01-01, LVL-01-03 and LVL-02-01, at least 4 of 5 understand the balance goal unaided, at least 4 of 5 can predict a telegraphed Walker event using the Tilt Dial forecast, at least 4 of 5 want to play the next level, median enjoyment is at least 4/5, median fairness is at least 4/5, and there are zero crashes or P0 blockers."*
- **One thing that must be fun:** feeling a giant's next movement through the Tilt Dial and turning a small object move into a big "the whole world just settled" release. **Largest design risk:** balance reads as a maths lesson or Mood feels punitive (`RSK-001`, `RSK-002`). **Largest technical risk:** layered 2.5D moving giants + deterministic sim at 60 fps on low-end mobile (`RSK-006`, `RSK-007`). **Smallest prototype:** 3 greybox levels (`LVL-01-01/03`, `LVL-02-01`) in Unity with `TEMP-ASSET-*`, testing carry/stack/rope, Tilt Dial forecast, one event, hold/fail/retry (`DEC-016`).

### Classification (separate axes)

| Axis | Choice |
|---|---|
| Experience / genre | puzzle (primary), adventure/narrative (secondary) |
| Session model | level session (2–4 min levels grouped by chapter; 10–20 min sessions) |
| Content structure | 4 chapters × 6 handcrafted levels = 24 levels + 28 story beats + 72 optional Pins |
| Dimension | **2.5D** — 3D-rendered sprites on layered 2D sets (`DEC-005`) |
| Camera | side-scrolling side view, orthographic-equivalent |
| Art style / representation | toy-storybook clockwork; 3D-rendered sprites, layered painted environments, faux depth |
| Interaction | direct movement, carry/place/stack, contextual interact, rope/spring/platform tools |
| Narrative | character-led linear, single canon ending with 3 Bond-variant epilogue lines |
| Complexity | layered (weight + leverage + stacking + living-Walker timing) |
| Platform & input | Android/iOS landscape + Windows desktop; touch, mouse+keyboard, gamepad (`ASM-002`) |
| Business model | premium one-time purchase; no ads/IAP/live ops (`ASM-003`, `DEC-006`) |
| Production scale | small (Standard preset, 4–6 person team `ASM-004`) |

### Player Needs and play layers
- **Primary needs:** competence (fair deterministic weight/leverage "aha"), relatedness/care (Walkers respond to steady play; Bond grows), curiosity/awe (why Walkers sleep; giant living environments). Secondary: autonomy (hints/Undo/assist/route choice), ownership (Pins/3★).
- **Not targeted:** social comparison, competitive urgency, daily streaks, FOMO, paid status, gambling-style rewards, speed pressure.
- **Micro (0.1–3 s):** pick/carry/place/stack with immediate dial, lean and Walker glance feedback. **Level (2–4 min):** read forecast, shift weight, finish goals, hold 2 s, stars and Walker relief. **Session (10–20 min):** 2–4 levels + story beat, clean save/stop. **Daily:** `N/A — no daily loop`. **Long-term (~2 h + mastery):** four chapters, 72 Pins, Bond bells, Walker Log, canon ending and epilogue variants.

## 3. Module activation

Preset **Standard** (`ASM-001`); **20 ACTIVE / 3 NOT APPLICABLE / 0 BLOCKED**. Every catalog module has a status and reason in `module-activation.md`; no silent omissions.

| Module | Status | Reason | Deliverable |
|---|---|---|---|
| Game understanding and profile | ACTIVE | Core Gate 1 profile, axes, hypothesis | `profile.md` |
| Mechanics and interaction | ACTIVE | Core carry/place/stack, torque rule, Tilt Dial, events, tools, tutorial, hints, fail/retry, Mood/Bond | `mechanics.md` |
| UI and screens | ACTIVE | Core 17 screens/overlays, navigation, tokens, components, prefab plan | `screens-and-ui.md` |
| Player experience | ACTIVE | Always-loaded; needs, promise, layers, Psych Rationale | `profile.md`, module sections |
| Prototype and validation | ACTIVE | Always-loaded; Gates 1–6, 5-player pass test | `test-notes.md`, `PROGRESS.md` |
| Reuse audit | ACTIVE | Always-loaded; workspace/org inspection found no runtime/art library | `reuse-register.csv` |
| Technical architecture | ACTIVE | Core Unity 6000.3 LTS + URP 2D, deterministic sim, save, budgets, CI | `technical-plan.md` |
| Art and asset pipeline | ACTIVE | Core 2.5D look, 5 world kits, character/object/UI/VFX inventory, register | `art-assets.md`, `data/asset-register.csv` |
| QA and playtesting | ACTIVE | Core 130 tests, device matrix, prototype protocol, HOLD gates | `test-notes.md` |
| Accessibility and localization | ACTIVE | Core/ethics rule 13; multi-signal dial, sound-off, reduced motion, 150% text, English/key workflow | `accessibility-localization.md` |
| Ethics | ACTIVE | Always-loaded; Standard full `EQ-01..EQ-21` audit + Thank You Test | `ethics-audit.md` |
| Game feel and reward | ACTIVE | Always-loaded; 5-step combo ladder + `DM-001..022` | `reward-map.md` |
| Level and content design | ACTIVE | 4 chapters × 6 levels, 8 full samples, `wobble-level/1`, pipeline | `levels.md`, `data/levels/*.json` |
| Narrative and world | ACTIVE | Character-led story, cast, 28 beats, 4 mysteries, Long Step ending | `narrative.md` |
| Progression and economy | ACTIVE (progression only) | Linear unlocks, Bond 0–3, 72 Pins, Walker Log; **no currency/shop/upgrades** | `economy.md` |
| Simulation and systems | ACTIVE | Core deterministic torque, events, Mood, tools, validation scenarios | `simulation.md` |
| AI and procedural systems | **NOT APPLICABLE** | All 24 levels handcrafted; Walker events are authored deterministic schedules, not AI; no procedural generation or adaptive opponent | `ai-procedural.md` — N/A |
| Animation and audio | ACTIVE | 140 ANM sheets, 210 SFX variants, 24 music stems, haptics, sound-off/RM | `animation-audio.md` |
| Monetization and live ops | **NOT APPLICABLE** | Premium one-time purchase; no ads, IAP, subscriptions, events or live ops (`ASM-003`, `DEC-006`) | `monetization.md` — N/A |
| Retention | **NOT APPLICABLE** | Finite premium story-puzzle; no daily loop, streaks, notifications or FOMO (`DEC-006`) | `retention.md` — N/A |
| Analytics and privacy | ACTIVE | Optional default-off consent-gated anonymous analytics (`ANL-001..025`) | `analytics-privacy.md` |
| Release and legal | ACTIVE | Standard checklist: policy, store, age rating, privacy, licences, IP, production plan, risks, 90-day plan | `release-legal.md` |
| Asset prompts | ACTIVE | Mandatory for every preset; 539 generated prompts + source-only fonts/captures | `asset-engine.md` |

**Notes:** Multiplayer/networking/social is not requested; no network module exists and none is designed. If platform/business model changes, re-run routing and the ethics audit before build (`OQ-001`). `NOT APPLICABLE` reasons are repeated in `deliverable-manifest.md` and `PROGRESS.md`.

## 4. Core mechanics

Full detail: `mechanics.md`; numerical model/tuning: `simulation.md`. All numeric constants are `ASM-008..012` until prototype/playtest evidence exists.

### 4.1 Controls (intents; touch / keyboard / gamepad parity)

| ID | Action | Touch | Keyboard / mouse | Gamepad | Key tolerance / feedback |
|---|---|---|---|---|---|
| `CTRL-01` | Move left/right | Left/right drag zones or stick | A/D or ←/→ | Left stick | 0.25-step dead zone; walk 3.2 steps/s, carry 2.4 (heavy 1.8); `ANM-CH-001`, `SFX-CH-001` |
| `CTRL-02` | Hop | Hop button | Space/W/↑ | South/A | 120 ms buffer, 1.0-step max height; `ANM-CH-002`, `SFX-CH-002` |
| `CTRL-03` | Grab / Place | Grab button | E / left click at Tumble | West/X | Pick 0.8 step; snap 0.5 step; occupied/wrong slot rejects softly |
| `CTRL-04` | Interact | Interact button | F | North/Y | Radius 0.8 step; chime requires feet at ≥2.0 steps; valve with empty hands no-op hint |
| `CTRL-05` | Ride/push platform | Hold Grab on platform + direction | Hold E + A/D | West/X + stick | Rails clamp; 0.5-step detents at 1.5 steps/s; no crush |
| `CTRL-06` | Hint | HUD Hint icon | H | View/Select | 300 ms debounce; opens `SCR-HINT-01` |
| `CTRL-07` | Undo | HUD Undo icon | Z / Ctrl+Z | D-pad Left | Last 20 actions; never affects stars |
| `CTRL-08` | Reset level | Hold Reset icon 0.6 s (Pause) | Hold R 0.6 s | Hold D-pad Down 0.6 s | Alternate "Tap twice" in Settings → Input; resets attempt only |
| `CTRL-09` | Pause | HUD Pause icon | Esc / P | Start/Menu | Auto-pause on background/focus loss |
| `CTRL-10` | Advance/skip story | Tap card / Skip button | Enter/Space, Esc skip | South advance, East/B skip | 300 ms debounce; skip recorded seen; replay in Walker Log |
| `CTRL-11` | UI navigate/confirm/back | Tap / Android back | Tab/arrows + Enter, Esc | D-pad/stick + A/B | Focus ring `ANM-UI-026`; popup closes first; Pause never loses progress |
| `CTRL-12` | Adjust setting | Drag/tap | ←/→, Space/Enter | Left/right | Immediate apply, debounced save; unsupported haptics toggle disabled with note |

### 4.2 Rules, stars and resolution order
- **Safe/Warning/Danger/Critical/Centered bands:** `|T| ≤ T_safe` safe; >`T_safe` to ≤`1.6·T_safe` warning; >`1.6·T_safe` to <`2.5·T_safe` danger; ≥`2.5·T_safe` critical; inner `|T| ≤ 0.5·T_safe` centered gold zone. Every band has colour + pattern + glyph + text (`solid/check/Safe`, `dashed/triangle/Warning`, `cross-hatch/double-bar/Danger`, `stripes/cross/Tipping!`, `inner arc/star/Centered`).
- **Hold/win:** goals complete + every 50 ms tick safe for 2.0 s; unsafe tick resets hold to 0; Tip-Out wins over win check if both appear on one tick; no timers/move limits.
- **Tip-Out:** ≥2.5×`T_safe` for 1.2 s → gentle cushion transition (250 ms) → `SCR-FAIL-01`, Retry primary/focused, under 1 s to playable, entry state restored, Mood Calm, no star/Pin/Bond/story loss. Tutorial cannot Tip-Out. Off-deck fall auto-rescued (0.4 s) at last grounded spot.
- **Stars:** 1★ complete; 2★ complete + 3 Pins; 3★ 2★ + `|T| ≤ 0.5·T_safe` at completion + hold peak ≤ `T_safe`; boundary fixtures in `TC-GP-008`. Hints/Undo/Reset/Gentle Assist never reduce stars; stars never gate unlocks.
- **Stacking:** height 1–3; only bale/crates/counterweight; +0.5 st·sp sway per tier above 1 signed with `T` (height 2 = +0.5, height 3 = +1.0); 2-high stack raises feet 2.0 steps for Waker Chime/high Pins; 4th rejected.
- **Unaffected by time:** no speed stars, no countdown fail, no daily reset; Pause/waiting does not change progress.

### 4.3 Objects and tools

| Object ID | Name | First level | Mass / key values (`ASM-011`) | Behaviour / counter-play | ANM / SFX |
|---|---|---|---|---|---|
| `OBJ-001` | Straw Bale | LVL-01-01 | 0.5 st, 1.0 step, stackable, slight grip (slide 14°) | Fine-tune needle without overshoot | `ANM-GP-001/002`, `SFX-GP-001/004` |
| `OBJ-002` | Light Crate | LVL-01-02 | 1.0 st, 1.0 step, stackable | Simple weight unit | `ANM-GP-001/002`, `SFX-GP-001/004` |
| `OBJ-003` | Standard Crate | LVL-01-01 | 2.0 st, 1.0 step, stackable | Primary puzzle weight | `ANM-GP-001/002`, `SFX-GP-002/004` |
| `OBJ-004` | Counterweight Block | LVL-01-02 | 4.0 st, 1.5 steps, stackable, heavy carry 1.8 steps/s, slide 14° | Big lever commitment; plan route/ramp/platform | `ANM-GP-003`, `SFX-GP-003/005` |
| `OBJ-005` | Hearth Home | LVL-01-01 | Fixed torque from level data; 1.5–2.5 steps wide; not carryable | Stakes are people/homes; cushioned Tip-Out, never destroyed | `ANM-GP-011`, `SFX-GP-030` |
| `OBJ-006` | Hearth Pin | LVL-01-01 | Massless; collect radius 0.5 step; 3 per level (72 total) | Optional mastery; 2★/3★; resets on Retry, saved from completing run | `ANM-GP-012`, `SFX-GP-022` |
| `OBJ-007` | Rope Spool & Anchor | LVL-02-01 | 1.0 st spool; anchor fixed; reach 4.0 steps; secures nearest movable object within 1.0 step | Stops sliding/falling during Sneeze; object can still be picked up (rope releases) | `ANM-GP-005`, `SFX-GP-006` |
| `OBJ-008` | Spring Pad | LVL-02-02 | 1.0 st on socket; damps next event ×0.65 (35%); 4.0 s cooldown; two springs do not stack on one event | Predict big event; reuse every cycle | `ANM-GP-006`, `SFX-GP-007/026` |
| `OBJ-009` | Movable Platform | LVL-02-03 | 2.0 st; 1.5 steps/s; 0.5-step detents; rail limits from level | Ride to high Pins/chimes; movable counterweight; carries cargo | `ANM-GP-010`, `SFX-GP-020` |
| `OBJ-010` | Drowse Node | LVL-03-01 | 3.0–5.0 st dead weight; not stackable; carry heavy; removed by valve or chime | Obstacle-as-weight; no enemy/damage | `ANM-GP-007/016`, `SFX-GP-008/011` |
| `OBJ-011` | Release Valve | LVL-03-01 | Fixed; radius 0.8 step; one carried Drowse per valve | Drain Drowse instead of counterbalancing | `ANM-GP-008`, `SFX-GP-009` |
| `OBJ-012` | Waker Chime | LVL-03-02 | Fixed; Interact radius 0.8; feet ≥2.0 steps; dissolves nearest Drowse ≤3.0 steps | Stack/platform vertical "aha"; goal + clears weight | `ANM-GP-004/009`, `SFX-GP-010/012` |
| `OBJ-013` | Beacon Bell | LVL-01-01 | Fixed exit at 0.8-step interact; arms when other goals complete | Starts/completes 2.0 s hold; shows missing goals truthfully | `ANM-GP-013`, `SFX-GP-013` |

No combat, enemies, power-ups, boosters, lives, coins, timers or shop exist.

### 4.4 Mechanic list, mastery arc and rationale

| ID | Mechanic | Introduced | Mastery arc (learn → practise → expert) | Psych rationale |
|---|---|---|---|---|
| `MECH-001` | Living-deck read (Tilt Dial/forecast) | LVL-01-01 | Read bands → predict event peak → anticipate two-event sequence | Competence; immediate feedback (Heuristic) |
| `MECH-002` | Carry & place weight | LVL-01-01 | One crate → weight/distance choice → efficient routes with heavy loads | Competence/autonomy (Heuristic) |
| `MECH-003` | Stack & reach | LVL-01-03 | 2-high → 3-high → stack as weight + traversal simultaneously | Competence, ownership (Heuristic) |
| `MECH-004` | Counterbalance | LVL-01-02 | Heavy to far side → light trims → home fixed torque accounting | Competence, insight (Heuristic) |
| `MECH-005` | Meet the Walker's moves | LVL-01-01/01-04 | One event → two event types → layered events during hold | Competence/relatedness (Limited/Heuristic) |
| `MECH-006` | Rope securing | LVL-02-01 | Rope one loose crate → rope the heavy hold → rope + Pin-holder | Planning under known event (Heuristic) |
| `MECH-007` | Spring damping | LVL-02-02 | Damp one sneeze → time between cycles → spring + forecast | Timing relief (Heuristic) |
| `MECH-008` | Movable platform | LVL-02-03 | Ride to Pin → use mass as weight → move Drowse/counterweight across gap | Autonomy, spatial insight (Heuristic) |
| `MECH-009` | Drowse & release valves | LVL-03-01 | One node to valve → valve vs chime choice → sequence with event timing | Competence, curiosity (Heuristic) |
| `MECH-010` | Waker Chimes | LVL-03-02 | Stack to reach one → position Drowse in radius → chain chime+valve+hold | Competence, wonder (Heuristic) |
| `MECH-011` | Mood & Bond | LVL-01-01/02-04 | Notice faces → recover from Worried → earn Bond brace | Relatedness, care (Limited) |
| `MECH-012` | Hints, Undo, Reset, Gentle Assist | LVL-01-01 | Learn with hints/undo → experiment freely → master unaided | Autonomy, competence (Research: self-determination) |

### 4.5 Tutorial, hints, assist and failure recovery
- **Tutorial first 10 levels (exact copy in `mechanics.md` §6):** 01-01 move/grab/place/Tilt Dial/Beacon (no fail); 01-02 heavy block/distance; 01-03 stack/reach/sway; 01-04 homes + 2.0 s hold; 01-05 forecast before step; 01-06 combine weight+stack+latch; 02-01 sneeze + rope; 02-02 spring; 02-03 roll + platform; 02-04 amber is a pause/mood recovery; 02-05 faster run + center weight. Coach is skippable/replayable, non-blocking, no timer, no fail, with sound-off/reduced-motion/150% variants.
- **Hints:** 3 free unlimited tiers — **Read** (principle/highlight), **Next** (exact next action from canonical/solver), **Show me** (ghost 1–2 steps, never alters state); bounded deterministic search ≤200k states; no solution → principle + suggest Reset; no paid hints/currency/ads.
- **Undo:** last 20 accepted actions, restores domain snapshot including held object/goals/Pins/cooldown; free; no star cost; disabled during story. **Reset:** hold 0.6 s (or tap-twice alt), restores entry, clears attempt state, Mood Calm.
- **Auto-assist:** after 3 failed attempts on the same level in one session, one quiet optional row on Fail screen offers Gentle Assist (not in tutorial, not repeated if declined in session). Gentle Assist = all event impulses ×0.75; no star/story/Bond penalty; available from Pre-Level and Settings; leaf icon on HUD.
- **Bond benefits (small, deterministic, never required):** Bond 2 adds +0.5 s to warnings in that Walker's levels; Bond 3 reduces first event each attempt ×0.75 (min with Gentle Assist, not multiplicative). No Bond decrease, no permanent Mood penalty.

**Mechanics checklist:** core loop/rules/controls/objects/tutorial/hints/recovery documented; every mechanic has Psych Rationale and edge cases; prototype acceptance **HOLD** (no build/playtest; `OQ-011`).

## 5. Simulation and balance

Full model: `simulation.md`.

- **Boundary:** live deck balance, stack sway, scheduled events, Mood, tools, goals/hold/stars; excludes rigidbody physics, destructible structures, wind fluid, NPC navigation, economy, networking. Walker gait/expressions are presentation driven by domain outputs.
- **Units:** 1 step = 0.5 m nominal; 1 stone = 10 kg nominal; all torque stored as signed integer **centistone-steps** (1.00 st·sp = 100). Fixed tick **50 ms (20 Hz)**; rendering interpolates; at most 4 catch-up ticks per frame, excess dropped; event clock uses sim time, not FPS.
- **Tick order:** (1) accept input intents; (2) move platform/riding cargo; (3) pickup/place/stack/rope/spring/interact/Pin; (4) event scheduler + Mood modifiers; (5) compute `T_static` and `T` (with `T_sway` signed with pre-sway torque), tilt; (6) deterministic sliding; (7) band/fail (Tip-Out ≥2.5×`T_safe` for 1200 ms); (8) goals/hold 2000 ms/stars; (9) snapshot/stats/action history.
- **Event occurrences:** each authored event `(kind, at_ms, warning_ms, impulse_st, duration_ms, repeat_ms)` fires at `at_ms + k·repeat_ms`; default warning 1500 ms (sneeze 1800, roll/long_step 2000); repeat ≥ duration+1500; no RNG; forecast shows next two occurrences.
- **Effective impulse:** `round_half_away(impulse × spring(0.65 if armed) × min(GentleAssist 0.75, Bond3 0.75) × mood(1.10 Worried / 1.20 Frightened))`, clamped ±4000 cst·sp; warnings `+0.5 s` Bond 2, `−0.5 s` mood (floor 1000 ms); spring cooldown 4.0 s; two springs never stack on one event.
- **Mood:** Calm → Worried after 1.5 s continuously unsafe; Worried → Frightened after 1.5 s continuously >1.6×`T_safe`; Calm after 3.0 s continuously safe; next un-fired event modified once; slide threshold 12° (14° bale/counterweight) normally, 10° while Frightened; Retry resets Calm. Mood is telegraphed/bounded and never changes schedule or gates progress (`DEC-009`).
- **Tuning (`ASM-009..011`):** `T_safe` 4.0–7.0 st·sp per level; tilt scale 22° at 2.5×`T_safe`; slide 12°/14°/10°; fail 1200 ms; hold 2000 ms; stack sway +0.5 per tier; events 0.8–4.0 st·sp, 300–900 ms; rope 4.0 steps; spring ×0.65/4 s; platform 2 st/1.5 steps/s/0.5 detent; chime 2.0 height/0.8 radius/3.0 removal; Drowse 3–5 st.
- **Invariants:** integer outcomes; no Unity physics/RNG in domain; cosmetic seed separate; forecast equals applied values; no permanent loss (in-room state not persisted by design); all inputs/outputs observable; Reset always available; no hidden state affects solvability.
- **Validation scenarios:** S1 static balance; S2 event peak; S3 Mood recovery; S4 Tip-Out timing; S5 Drowse removal; S6 stack sway/reach; S7 determinism replay (8 samples ×100 runs ×2 devices). All **HOLD** for engine execution (`TC-SIM-*`).

## 6. Levels and content

Full map/samples/schema/pipeline: `levels.md`; JSON: `data/levels/LVL-*.json`.

- **Launch content:** 4 chapters × 6 levels = **24 handcrafted levels**; **28 story beats**; **72 Hearth Pins** (3/level); 8 fully specified sample levels with machine-readable JSON; estimated **95–120 min** with story + optional Pin/3★ mastery (`ASM-005/006`).
- **Types:** Tutorial 2 (`LVL-01-01`, `LVL-04-01`), Story 4 (`01-06`, `02-06`, `03-06`, `04-06`), Spectacle 1 (`03-05` Bridge of Backs), Standard 17 (includes 4 Relief levels: `01-05`, `02-04`, `03-03`, `04-04`). No Relax/Bonus/Daily/Endless/Sandbox types (`N/A` reasons in `levels.md` §1).
- **Difficulty:** sawtooth ramps ~3 levels → relief → new idea; first 10 average ≈90% first-try; mid 58–74%; expert 50–55% (`ASM`); new idea every 1–2 levels early and every 1–3 later.

### 6.1 Launch map (24)

| Level | Name | Walker | Type | Tier | Relief | New / twist | Sample |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | One Wobbly Step | Grandpa | Tutorial | Tutorial | No | Move/carry/place/Tilt Dial/Beacon; no Tip-Out | **JSON** |
| `LVL-01-02` | A Little to the Left | Grandpa | Standard | Easy | No | Counterweight/leverage | No |
| `LVL-01-03` | Step by Step | Grandpa | Standard | Easy | No | Stack height 2 + high Pin; sway | **JSON** |
| `LVL-01-04` | Market Day | Grandpa | Standard | Medium | No | 2 homes + first 2.0 s hold | No |
| `LVL-01-05` | The Long Tilt | Grandpa | Standard | Medium | **Yes** | Forecast through stumble; no new tool | No |
| `LVL-01-06` | Grandpa's Promise | Grandpa | Story | Medium | No | Combine weight+stack to wake heart-latch; Ch1 cliffhanger | No |
| `LVL-02-01` | Hay-Fever Hamlet | Huff | Standard | Medium | No | Sneeze + Rope | **JSON** |
| `LVL-02-02` | The Long Sneeze | Huff | Standard | Medium | No | Spring damping ×0.65 | No |
| `LVL-02-03` | Rolling Over | Rumble | Standard | Medium | No | Roll event + Movable Platform | No |
| `LVL-02-04` | Lullaby for an Elephant | Rumble | Standard | Medium | **Yes** | Mood lesson/recovery; multi-Pin | No |
| `LVL-02-05` | Don't Look Down, Skitter | Skitter | Standard | Hard | No | Run/fast steps + wind; platform+spring | No |
| `LVL-02-06` | The Feathered Compass | Skitter | Story | Hard | No | Bank + rope/spring/counterweight; first grey dust | **JSON** |
| `LVL-03-01` | The Grey Drift | Huff | Standard | Medium | No | Drowse Node + Release Valve | No |
| `LVL-03-02` | Sleepy Gears | Rumble | Standard | Hard | No | Waker Chime stack reach + Drowse dissolve | **JSON** |
| `LVL-03-03` | The Sinking Market | Grandpa | Standard | Hard | **Yes** | Drowse + homes + rope; calmer cycle | No |
| `LVL-03-04` | The Quiet Engine | Skitter | Standard | Hard | No | Two Drowse + two chimes; grounded storm | No |
| `LVL-03-05` | The Bridge of Backs | Grandpa + Rumble | Spectacle | Hard | No | Twin-Walker bridge: chime + valve + platform mass + alternating sways | **JSON** |
| `LVL-03-06` | The Lullaby Storm | Skitter | Story | Hard | No | All Ch3 tools; storm hold; truth reveal | No |
| `LVL-04-01` | The Oldest Back | Elder | Tutorial | Tutorial | No | Elder long_step (slow, heavy, 2.0 s warning); 14-step deck | No |
| `LVL-04-02` | The Memory Orchard | Elder | Standard | Medium | No | Spring before long step + valve + stack Pins | **JSON** |
| `LVL-04-03` | Carrying Everyone | Elder | Standard | Hard | No | Multi-home carrying + platform + chime | No |
| `LVL-04-04` | The Weight of the World | Elder | Standard | Hard | **Yes** | All tools, calm cycle, breather | No |
| `LVL-04-05` | The Long Step | Elder | Standard | Expert | No | Pre-finale all mechanics | No |
| `LVL-04-06` | The City That Never Stood Still | Elder + herd | Story | Expert | No | 3-phase finale: both chimes, both Drowse, platform weight, centered Long Step hold | **JSON** |

### 6.2 Verified sample levels (`wobble-level/1`; all 3★, centered, peak ≤ `T_safe`)

| Sample | File | Walker / type | Deck: L / pivot / T_safe | Canonical final T | Worst event peak | Expected stars | Key taught |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | `data/levels/LVL-01-01.json` | Grandpa / Tutorial | 10 / 5 / 5.0; fail off | **−0.25 st·sp** | **1.25** | ★★★ | Move, carry/place, dial, Beacon, no fail |
| `LVL-01-03` | `data/levels/LVL-01-03.json` | Grandpa / Standard | 12 / 6 / 5.0 | **−1.75** | **2.95** | ★★★ | Stack 2 high to reach Pin; sway; center weights |
| `LVL-02-01` | `data/levels/LVL-02-01.json` | Huff / Standard | 12 / 6 / 5.0 | **−1.00** | **2.20** | ★★★ | Rope loose crate before Sneeze; counterweight |
| `LVL-02-06` | `data/levels/LVL-02-06.json` | Skitter / Story | 12 / 6 / 4.5 | **+1.00** | **3.60** | ★★★ | Spring damp first bank; rope; center load |
| `LVL-03-02` | `data/levels/LVL-03-02.json` | Rumble / Standard | 12 / 6 / 5.0 | **+0.25** | **3.85** | ★★★ | Stack to Chime; dissolve Drowse; center remaining |
| `LVL-03-05` | `data/levels/LVL-03-05.json` | Grandpa + Rumble / Spectacle | 16 / 8 / 6.0 | **−0.25** | **4.25** | ★★★ | Twin-Walker bridge; chime+valve+platform mass |
| `LVL-04-02` | `data/levels/LVL-04-02.json` | Elder / Standard | 12 / 6 / 4.0 | **+1.00** | **3.60** | ★★★ | Spring before heavy long_step; valve; stack Pins |
| `LVL-04-06` | `data/levels/LVL-04-06.json` | Elder + herd / Story | 14 / 7 / 5.0 | **+1.75** | **4.35** | ★★★ | Finale: two chimes, two Drowse, platform, Long Step hold |

All 8 pass the package validator (`TC-DAT-001/002`); the 16 non-sample levels still require Unity authoring + validation (`HOLD`). Schema validation covers IDs, enums, bounds, events, goals, Pins, placements, Drowse removal, spring/rope tools and recomputed torque/peak/stars. Production pipeline: authoring tool → validator/canonical replay → hint check → human play → traceability; rate 2 levels/week (`ASM`). Post-launch U1–U3 optional roadmap in `levels.md` §6 (no FOMO/currency).

**Content acceptance:** Standard sample count 5–10 → 8 delivered; all hint solutions derive from level data/solver; no paid hint; no Relax type; playtest duration and 24-level engine validation **HOLD**.

## 7. Narrative

Full world rules, cast table, delivery table with exact 2-line copy, mystery boxes, world-change milestones and localization state: `narrative.md`.

- **Premise:** Wobbleton is a caravan of colossal living Walkers — part animal, part machine, part village — walking a slow ring around the last green land. Tumble, a pocket-sized Tumblebug on Grandpa (ancient mechanical tortoise), feels weight-lines and learns to shift/stack/counterbalance to keep each Walker's deck steady. The Walkers are falling asleep because **Drowse**, grey sleep-sand seeping from the **Unmade Land**, clogs their Waker Hearts. Elder, the oldest Walker, carries the **First Hearth**; the Walkers walk the **Long Ring** to keep the Unmade from swallowing the last habitable ground. Tumble and the herd steady Elder and share the balancing; the canon ending is **The Long Step**.
- **Tone:** warm, playful, tactile, hopeful; gentle peril, no death/gore/cruelty/shame; giants are kind and a little ridiculous. No real-world religion/brands.
- **World rules:** Walkers carry civilisation and have moods; Waker Hearts turn motion into warmth/path-tamping; the Long Ring holds back the Unmade; Drowse is sleep/forgetting, not a villain; balance is shared; Waker Chimes wake motion/dissolve Drowse; Release Valves drain Drowse Nodes; nobody falls for good (cushions/auto-rescue); the Long Step is shared, not lonely.

### Cast (`CH-01..06`)

| ID | Name | Role | Want / flaw / change | Signature / visual anchor |
|---|---|---|---|---|
| `CH-01` | Tumble | Protagonist, tiny Tumblebug caretaker | Wants to keep Grandpa/others steady; flaw: thinks they're too small and tries alone; change: learns small steady acts matter and the herd shares the load | Russet-cream round fuzzbug, big cream ears with brass rings, leaf-green satchel, brass weight-line lens; pats objects twice before lifting; "tk-tk" chirp |
| `CH-02` | Grandpa | Ancient mechanical tortoise Walker; lantern village | Wants to carry everyone safely; flaw: hides slowing and carries worry alone; change: lets Tumble and herd help | Brass-and-oak tortoise, mossy lantern-village shell, porthole eyes, steam-whistle chimney heart; double-blink + kettle hum |
| `CH-03` | Huff | Giant garden turtle; hay-fever sufferer | Wants to tend garden in peace; flaw: embarrassed, holds in sneezes until they burst; change: lets friends brace things and stops apologizing | Sage-green turtle, herb pots/mint on shell, brass gardening goggles, pollen halo; covers snout, rises "hhh—", bell "choo!" |
| `CH-04` | Rumble | Sleepy mechanical elephant; market district | Wants one long nap; flaw: ignores tiredness and rolls over unchecked; change: trusts Tumble's counterweights and rests easier | Slate-blue furnace elephant, brass fan ears, lantern eyes, glowing coal belly, market awnings; one eye opens then rolls sideways; deep yawn |
| `CH-05` | Skitter | Nervous clockwork crane/bird; nest village (combines user's nervous runner + flying bird, `DEC-011`) | Wants to never wobble/make a mistake; flaw: panic makes her bolt or bank off course; change: pauses, reads dial, lets Tumble balance | Tall teal crane/bird, spring legs, brass compass crest, ribbon tail feathers, wing gears, woven nest village; foot-tap×3 → wings open; wind-up chitter + wing whoosh |
| `CH-06` | Elder | Oldest mountain tortoise Walker; First Hearth | Wants to finish the Long March without burdening others; flaw: won't ask for help and stands still when tired; change: accepts herd's shared balance and takes the Long Step | Mountain-sized grey-gold tortoise, orchard + First Hearth cottage on shell, mossy gears, ember eyes, ivy stone-brass feet; long slow blink + warm low bell |

### Story arc and mysteries
- **28 beats (`STB-001..028`):** 001 opening; 002–003 LVL-01-01; 004 LVL-01-03; 005 LVL-01-04; 006–007 Ch1 finale + grey sand cliffhanger; 008 Huff intro; 009 Huff exit; 010 Rumble intro; 011 Rumble exit; 012 Skitter intro; 013–014 Ch2 finale + grey dust from beyond ridge; 015 Drowse intro; 016 chime exit; 017 Grandpa slowing; 018 bridge intro; 019 storm/Elder's hill; 020 truth of the Long Ring reveal; 021 meet Elder; 022 orchard memory; 023 everyone onto Elder; 024 share the balancing; 025 Grandpa's last step?; 026 Long Step setup; 027 herd leans in/climax; 028 epilogue. Exact 2-line copy (each line ≤72 chars), skip/replay and level/screen mapping are in `narrative.md` §4; validator checks 28 rows × 2 lines ≤72 chars.
- **Mystery boxes:** CH-01 why Grandpa tilts (planted 01-01/005, recalled 01-04, answered 01-06: Drowse in heart-latch, others wobble); CH-02 are others sick/frightened (02-01/008 → 02-03/010 → 02-06/014: same dust from beyond ridge); CH-03 what drains energy (03-01/015 → 03-04/05/018 → 03-06/020: Unmade sleep-sand, Long Ring, Elder carries First Hearth); CH-04 can Walkers keep going / what does Long Step ask (04-01/021 → 04-03/023 → 04-06/027-028: shared balancing, herd steps, city stays standing by moving together).
- **Ending:** one canon ending **The Long Step**; all players see it, no gate by stars/Pins/Bond/hints/payment/chance. Total Bond (0–15) selects warm closing line: `EPI-001` 0–6 "New Friends", `EPI-002` 7–11 "Trusted Hands", `EPI-003` 12–15 "Kin of the Caravan". No bad ending.
- **Delivery/state:** keys `story.<beat>.l1/l2`, speaker keys; no baked text; max 2 short lines; 35% expansion; state saved `beats_seen[]`, `bond{}`, `epilogue_variant`, `epilogue_seen`, `finale_complete`; no branching dialogue; skips recorded seen; Walker Log replay doesn't re-award. World changes at level/chapter/Bond/orchard/finale milestones (`narrative.md` §5).
- **Acceptance:** want/flaw/change for all; beats short/skippable/replayable; mysteries answered; keys not baked; characters in animation/audio tables; no guilt/shame; build playback/overflow checks **HOLD** (`TC-STO-*`).

## 8. Progression

Full detail: `economy.md`. This is **progression only — no economy/currency/shop/upgrades** (`DEC-007`).

- **Resources (non-currency):** `PROG-01` level completion (24); `PROG-02` stars (72 max); `PROG-03` Hearth Pins (3/level, 72); `PROG-04` Bond bells (15 = 5 Walkers × 3); `PROG-05` story beats (28 + 1 EPI shown). All caps/time-independent; no source/sink market.
- **Unlocks:** sequential by **completion only** (any star count); Chapter 2 unlocks on `LVL-01-06` completion, Ch3 on `02-06`, Ch4 on `03-06`, ending on `04-06`; stars/Pins/Bond/hints/assist/time never gate. Next node preview shown; no timers.
- **Bond milestones (`BOND-01..15`):** Grandpa 01-02, 01-04, 01-06; Huff 02-01, 02-02, 03-01; Rumble 02-03, 02-04, 03-02; Skitter 02-05, 02-06, 03-06; Elder 04-01, 04-02, 04-03. First completion only; no decrease; Bond 2 +0.5 s warnings, Bond 3 first-event ×0.75; Log bells and warmer reactions; epilogue variant thresholds.
- **Balance snapshot:** CH1 = 6 levels / 18 Pins / 18★ / 3 Bond / 6 beats; CH2 +18/+36/6 Bond/7 beats (9 cumulative); CH3 +18/+54/3 Bond/6 beats (12 cumulative); CH4 +18/+72/3 Bond/8 beats (15 Bond, 28 beats); full play ~80–105 min core, 95–120 with story, extra for mastery. Free (single-purchase) completion of everything verified by design; no paid shortcut/timer/randomness.
- **Day 1 / 7 / 30 (natural pacing, no daily gate):** Day 1 likely LVL-01-01..04 + first beats; Day 7 likely end Ch2/early Ch3 with 12–30 Pins; Day 30 complete game, replay for missing Pins/3★ and epilogue; waiting costs nothing.
- **Anti-exploit:** no clock rules; completion keyed by level ID idempotent; stars/Pins take max; Bond granted once; atomic save; interrupted claim recovered by replay; bounded ints clamped; offline single-player tamper affects only own copy; no economy simulator required (`N/A`). Tests `TC-PRG-001..005`.

## 9. Screens and UI

Full per-screen specs, tokens, components, prefab plan: `screens-and-ui.md`.

### 9.1 Screen map (17 present; 12 N/A categories)

| Screen ID | Name | Purpose / primary actions |
|---|---|---|
| `SCR-BOOT-01` | Splash/Loading | Brand, boot services, load save/config; first launch → STB-001 → Menu |
| `SCR-MENU-01` | Main Menu | Continue/Start (primary), Walker Log, Credits, Settings; Back → quit confirm; progress ribbon |
| `SCR-MAP-01` | Walker Trail Map | 4 chapters × 6 nodes; select/play; node states lock/available/completed/all_pins/current; Log |
| `SCR-PRE-01` | Pre-Level Brief | Goal chips, star criteria, next event, Walker portrait, Gentle Assist toggle, Let's go/Back |
| `SCR-PLAY-01` | Gameplay + HUD | World + Tilt Dial/forecast/hold ring, goals, Pin counter, HUD controls, touch controls, captions |
| `SCR-TUT-01` | Tutorial Coach | Non-blocking prompt card + pointer/highlight; Skip tips; step dots; nudge |
| `SCR-STORY-01` | Story Beat overlay | 2-line story card, speaker, Skip/Continue, replay mode; sim paused |
| `SCR-PAUSE-01` | Pause | Resume (primary), Hint, Reset hold, Settings, Replay Tips, Leave; restart notice |
| `SCR-HINT-01` | Hint popup | Read / Next / Show me tabs, free/unlimited, Close |
| `SCR-WIN-01` | Level Complete | Stars/Pins/centered/Bond, Walker celebrate, Next/Continue/Replay/Map; saved before animation ends |
| `SCR-FAIL-01` | Tip-Out/Retry | Kind copy, Retry primary/focused, Back to Map, optional Gentle Assist offer after 3 fails |
| `SCR-LOG-01` | Walker Log | Story (28 beats replay), Walkers (Bond 0–3 + benefits), Pins (n/72) |
| `SCR-SET-01` | Settings | Audio, Haptics, Reduce motion, High contrast, Palette, Weight View, Captions, Text 100/150%, Gentle Assist, Replay tips, Input hold alt, Privacy, Language read-only, About |
| `SCR-CONSENT-01` | Privacy/Analytics Consent | Opt-in equal choices (default off), details, withdraw; reopen from Settings |
| `SCR-CRED-01` | Credits & Licences | Credits, epilogue line/Replay ending, font/audio/art licences, AI/commission note |
| `SCR-ERR-01` | Error/Save recovery | Plain-language recoverable/backup/blocking dialogs, retry/continue, sanitized details |
| `SCR-QUIT-01` | Leave/Quit confirm | Stay (default) / Leave (attempt only) or Quit (saves) or Start fresh hold 0.8 s |

**N/A screens:** Shop/Purchase/Restore, Ad offers, Daily Reward/Puzzle, Notification Settings (no monetization/live-ops/notifications); Rate prompt (not in launch scope; rules if later); separate Language screen (English-only; read-only row); Parent Gate (no purchases/external links/UGC; add before enabling); leaderboards/social (`N/A`).

### 9.2 Design system summary
- **2.5D look applied consistently:** outlined/shaded storybook panels/cards/buttons with bevels 8/10/12 px and elevation ELEV-0..3; soft drop shadows +6/+8→+10/+14; top-left 45° light; no flat unshaded final rectangles; tokens in `art-assets.md` §3 and `screens-and-ui.md` §4–§5.
- **Colour tokens:** primary brass `#C9953E` / highlight `#F0C76E` / deep `#7A5524`; secondary teal `#2F6F73` / deep `#1E4A4D` / light `#7FC8BE`; accent coral `#CC6B49`; background morning sky `#9CCBD3→#F6D9A8` + parchment `#F3E3C2`; surfaces cream `#F4E7CC` / `#EAD6AE`; text ink `#1E2430` (12.70:1 on cream), secondary `#4E5A66` (5.76:1); success `#5C8A5A`/`#4F7D4C`, warning `#D98A2B`/`#C07A1E`, danger `#C25B3A`, critical/error `#B5483C` (small cream text on error fails 4.5:1 → ink on cream badge + large bold text only), disabled `#A7A199`/label `#6B675F`, focus double ring cream+teal, selected `#FFD15C`, pressed `#1E4A4D` overlay; reward steps gold→amber→coral→rose-copper→sunrise gold (`reward-map.md` §1). Gameplay bands always add pattern+glyph+text; colour-safe palette modes exist (standard/deuteranopia-friendly/tritanopia-friendly) with patterns always on.
- **Typography:** Fredoka (display, SIL OFL 1.1) Title 56/64, Heading 40/48, Subheading 30/38; Atkinson Hyperlegible (body, SIL OFL 1.1) Body 26/36, Button 28/34, Caption 22/30, Number 32/38, Overline 20/26; 150% scaling; 35% expansion; no baked text except logo; fallbacks declared.
- **Layout:** 1920×1080 landscape reference; safe-area root; supports 16:9–20:9 phones and 16:10/21:9 desktop clamped; 7-size layout matrix (1280×720, 1920×1080, 2340×1080, 2400×1080, 2560×1600, 3440×1440 clamped, 1024×768 clamped); ≥48 dp targets; primary bottom-left/right thumb reach.
- **Components with full states:** primary/secondary/icon buttons, toggle, slider, tab, card, popup/panel, toast, hold ring, star rating, pin counter chip (no currency chip), badge/stamp, tooltip, list item, map node, spinner, scroll view, confirmation dialog, consent toggle; parent gate/currency chip N/A. Every component has ANM/SFX IDs (`screens-and-ui.md` §8).
- **Unity plan:** scenes `Boot → MainMenu → Map → Gameplay → Credits`; overlay/modal/toast/fade canvases; sorting layers BackgroundFar −1000 … HUD 1000, Story 1100, Popups 1200, Toasts 1300; prefab IDs; folder structure; Addressables groups (UI_Core always; World_C01..C05, Characters, Audio, Levels by chapter loaded/unloaded); layouts/back/debounce/focus tests **HOLD**.

## 10. Art and assets

Full art direction, world looks, 2.5D rules, inventory, budgets, pipeline: `art-assets.md`; machine register: `data/asset-register.csv`; prompts: `asset-engine.md`.

- **Direction:** warm, toy-like, handcrafted, windblown, hopeful; toy-storybook clockwork; tiny Tumble vs enormous expressive Walkers and miniature villages; calm base palette with brightest colours reserved for reward hits; readable wobble through silhouette, dial, lean and Walker tells. 6 in-word reference images, 5 world looks and content-to-avoid list in `art-assets.md` §1 (no gore/death/horror/brands/existing IP/gambling imagery; gentle peril only).
- **Dimension/representation:** 2.5D = **3D-rendered sprites on layered 2D sets** (`DEC-005`), no runtime 3D meshes/rigs/LOD/colliders; orthographic-equivalent side view; 5 world kits × (far/mid/near/foreground + deck); depth scale 0.65/0.82/0.95/1.10, parallax 0.15/0.40/0.75/1.20; foreground ≤22% opacity over deck and never covers Tumble/dial/stack tops/chime reach.
- **2.5D look tokens:** fixed top-left 45° light; 4 px `#1E2430` outline (2–3 px small icons); 2–4 layers; 2–3 stop gradients; soft shadow +6/+8, 12 px blur, 35% `#16202A` (ELEV-1), ELEV-2 +8/+10 blur14 38%, ELEV-3 +10/+14 blur20 42%; bevels 8/10/12 px; pressed travels exact bevel, springs back 160–220 ms; 9-slice borders 48/64/40/80 px; every prompt repeats tokens.
- **Worlds:** Grandpa's Lantern Village (morning moss/lanterns), Huff's Herbal Terrace (sage/mint/terracotta), Rumble's Sleepy Market (dusk/furnace/lamps), Skitter's Nest Village (airy teal/coral/ribbon), Elder's First Hearth (dawn/stone/orchard/embers). Each has a visible restoration animation (`ANM-WORLD-001..006`).
- **Assets:** 51 base `AST-*` assets → **157 visual outputs**: Brand 5, World 5×5 variants, Characters 6×4 expressions, Gameplay objects 14 bases/27 outputs, VFX 8, UI 12 bases/46 outputs, Icon glyph set 22 icons. 2 source-only fonts (`AST-FONT-001/002`). All in `data/asset-register.csv` with dimension, representation, format, size, pivot, import, variants, licence, source, acceptance; 3D fields N/A reason.
- **Naming/atlas/import:** lowercase `ast_<area>_<nnn>_<variant>.png`; UI/HUD atlases max 2048 padding 8, BC7/ASTC; world backgrounds standalone 2560×1440 source, max 2048, mipmaps; characters/VFX atlases; sRGB 8-bit alpha on, PPU 100, bilinear; source in `ArtSource/` via Git LFS; prototype uses `TEMP-ASSET-*` mapped in `test-notes.md` §6, none in final pack/release.
- **Batches:** art spike (Tumble+Grandpa+Grandpa world+HUD+primary button) before M2; Visual Batch 1 (brand/UI/icons/HUD); Batch 2 (worlds/characters/objects/VFX); Animation Batch (140 sheets); Audio Batch (SFX/MUS); Store Batch (8 + real captures). Final visual review/perf **HOLD** (no assets generated).

## 11. Animation and audio

Full spec tables, coverage map, reduced-motion table and mix rules: `animation-audio.md`; prompts: `asset-engine.md` Batch 2–4.

- **Animation:** **140 `ANM-*` sheets** — UI (41: transitions, button idle/hover/focus/press/release/disabled, toggles/sliders/tabs/cards/toasts/hints/undo/focus/loading/log/chapter/dial/hold/fail/stars/count-up/bond/pin trio/map avatar and skip-pill pulse), map (6), gameplay objects (16: pickup/place/stack/rope/spring/Drowse/valve/chime/platform/home/Pin/Beacon/invalid), characters (42 = 6 × 7: Tumble walk/hop/grab/celebrate/worried/hint/signature; Walkers idle/move-tell/worried-relax/happy/celebrate/hint/signature), ambient layers (20 = 5 worlds × 4), tutorial (4), combo VFX (5 = colour steps 1–5), world restoration (6). Every row has trigger, duration, easing, loop, layers, interrupt rule, reduced-motion alternative, sound/haptic, priority, frames/grid, used-in.
- **2.5D animation rules:** bevel travel 12/8/6 px, release 160–220 ms with 4/3 px overshoot; baked top-left lighting only; squash 0.88–1.18×; camera micro-shake ≤2 px only in Burst and none in Payoff; no Level 4–6 stacked back-to-back; 200 ms quiet dip before payoffs; performance caps (8 particle systems/120 particles low-end; pools; pause hidden layers).
- **Reduced motion:** independent Settings toggle + first-launch OS default read; removes shake/slow-mo/zoom/parallax/ambient loops/particle bursts/bounce/roll visuals; replaces with static cards, outline, icon/text, numeric bars, static arrows; exact table in `accessibility-localization.md` §3 and per-ANM in `animation-audio.md` §2. Photosensitivity: ≤3 flashes/s, no full-screen white flash.
- **Audio:** **91 SFX definitions → 210 variants** (Tumble 6, Walkers 25, GP 37, UI 15, win 3, milestone 4, story 1) + **8 music cues → 24 stems** (`MUS-001` menu/map, `002` Grandpa, `003` Huff, `004` Rumble, `005` Skitter, `006` Ch3 mystery, `007` Elder, `008` Long Step/finale) + **7 haptics (`HAP-001..007`)**.
- **Sound direction:** warm storybook chamber palette (felt piano, marimba/glockenspiel, celesta, harp-like plucks, soft strings-like pads, wooden flutes/reeds, muted brass, toy bells, gentle steam/gear textures); no vocals/lyrics; each Walker signature timbre; 3–5 SFX variants ±2–4% pitch; major-pentatonic ladder C5→D5→E5→G5→A5→C6 resetting after chain; 200 ms quiet dip; payoff chord fullest.
- **Mix/tech:** groups Master 0, Music −5, SFX −3, Characters −4, UI −6 dB; target −16 LUFS integrated / peaks <−1 dBTP (`ASM`); ducking −6 dB under tells for 350 ms, −8 dB story/fail; 16 voices priority P1>P2>P3, identical within 60 ms collapse; 48 kHz source; Ogg Vorbis music q5; focus loss pauses/ducks/restores; full sound-off substitutes column for every SFX; captions toggle; haptics optional toggle never sole feedback.

## 12. Reward map

Full rows/fields: `reward-map.md`; framework/psychology: `references/game-feel-and-reward.md`.

### 12.1 Colour-combo ladder (5 steps; calm base → hottest payoff)

| Step | Trigger | Base / glow hex | Particle / impulse | Duration (ms) | Pitch | Haptic | Rows | Non-colour backup | Reduced-motion |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tick — action/gently confirm | `#F3C969` / `#FFE8A3` | 4-point sparkle 2–3 motes; 1.04× squash, no shake | 50–150 (120) | C5 | `HAP-001` light tap | `DM-001/002/013` | Diamond tick + closed ring + caption | Static gold outline + shape icon 160 ms, no sparkle/haptic |
| 2 | Pop — Pin/tool/small success | `#F2A84B` / `#FFD27A` | 6-star pop, soft ring, one petal; 1.08× bounce | 150–300 (220) | D5 | `HAP-003` light double | `DM-004/005/006/011/021` | Star-in-circle + chevron ring + count/label | Static amber outline + icon badge + text; no bounce |
| 3 | Burst — chain/tool save/insight | `#E8794F` / `#FFB36B` | 10–14 petals, double ring, short trail; 1.12×, ≤2 px micro-shake | 300–600 (360) | E5 | `HAP-004` medium double | `DM-007/008/009/010/012/018` | Double ring + up-chevron ribbon + caption | Static coral ring + numeric badge; no shake/trail |
| 4 | Payoff — level complete | `#E25E7A` / `#FFD0DC` | 24 petals, 3 star bursts, full warm ring; optional 0.5× slow-mo 400 ms; no full-screen flash | 900–2500 (900 reveal + 600 count-up + 500 afterglow) | G5 (+C6 3★) | `HAP-005` strong thump | `DM-014/015/016` | Big filled stars + rays + count-up + 1/2/3★ border | Static result card, stars fill instantly, totals, same chord |
| 5 | Milestone — chapter/Bond/ending/all Pins | `#FFD15C` / `#FFF1C2` | Sunrise ribbon, Walker motif, 36 slow motes; 1.20×; 3–6 s | 3000–6000 | A5→C6 | `HAP-006` long warm | `DM-017/020/022` | Sunburst emblem + Walker/chapter icon + title | Static sunrise card + emblem/title/line, no motes/zoom |

**Quiet dip 150–300 ms (200 nominal) before Level 4–5 hits; no back-to-back Level 4–6; chapter milestone followed by quiet story beat; reward colours reset to calm base after moment.**

### 12.2 Reward moments (`DM-001..022`)

| ID | Moment | Level (1–6) | Step | Timing (ms) | Key psych / need |
|---|---|---|---|---|---|
| `DM-001` | Tumble hop/landing tick | 1 | 1 | 120 | Competence; immediate feedback (Heuristic) |
| `DM-002` | Pick up weight | 1 | 1 | 140 | Competence; tactile control (Heuristic) |
| `DM-003` | Place/stack snap | 1 | 1 | 160 | Competence; causal feedback (Heuristic) |
| `DM-004` | Dial enters safe band | 2 | 2 | ≤50 after change; 220 | Competence; goal clarity (Heuristic) |
| `DM-005` | Hearth Pin collected | 2 | 2 | 260 (third Pin 520) | Ownership/competence (Limited/Heuristic) |
| `DM-006` | Rope tied / spring armed | 2 | 2 | 240 | Competence, planning (Heuristic) |
| `DM-007` | Rope saves object in sneeze | 3 | 3 | +0–120; 420 | Competence, relief (Limited/Heuristic) |
| `DM-008` | Spring damps event | 3 | 3 | 360 | Competence, planning (Heuristic) |
| `DM-009` | Waker Chime rings | 3 | 3 | 520 | Competence, wonder (Heuristic) |
| `DM-010` | Drowse dissolves | 3 | 3 | 480 | Curious relief; obstacle-as-puzzle (Heuristic) |
| `DM-011` | Release valve opened | 2 | 2 | 300 | Competence, clarity (Heuristic) |
| `DM-012` | Mood returns to Calm | 3 | 3 | 450 after threshold | Relatedness, relief (Limited) |
| `DM-013` | Still-hold progress tick | 1 | 1 | ticks 0.5/1.0/1.5/2.0 s; 120 each | Competence, anticipation (Heuristic) |
| `DM-014` | Level complete 1★ | 4 | 4 | 200 dip → 900 → 600 → 500 | Competence, closure (Heuristic) |
| `DM-015` | Level complete 2★ | 4 | 4 | stars 0/300/600; same | Competence, ownership (Heuristic) |
| `DM-016` | Level complete 3★ centered | 4 | 4 | reveal 0–900; stars 0/300/600; count 900–1500 | Competence, mastery, relatedness (Heuristic/Limited) |
| `DM-017` | Chapter milestone/new Walker | 5 | 5 | 300 dip; 3–4 s card | Curiosity, relatedness, closure (Limited/Heuristic) |
| `DM-018` | Story discovery/reveal | 3 | 3 | +150; 3000; text until advance | Curiosity, awe, closure (Limited) |
| `DM-019` | Fail comfort/Retry | 1 | N/A | 250 transition; Retry <1 s | Autonomy, competence; kind recovery (Research) |
| `DM-020` | Canon ending The Long Step | 6 | 5 | 250 dip; 4–6 s card; credits | Closure, relatedness, awe; Thank You Test (Limited/Heuristic) |
| `DM-021` | Bond bell earned | 2 | 2 | +250 after summary; 500 | Relatedness, ownership (Limited) |
| `DM-022` | All 72 Pins collected | 6 | 5 | 250 dip; 3 s card | Ownership, completion, closure (Limited/Heuristic) |

All rows have reduced-motion versions, non-colour backups, caps and no payment/chance reward. Playtest validates timings/comprehension (`HOLD`).

## 13. Technical plan

Full detail: `technical-plan.md`.

- **Baseline:** Unity **6000.3 LTS** (pin exact patch; org tooling references 6000.3.30f1), URP 2D Renderer + 2D Lights/post, IL2CPP mobile, Android 8.0/API 26+ target current Play requirement (`POL-002`), iOS 15+ (verify `POL-003`), Windows 10 64-bit; Input System 1.x, TextMeshPro, Addressables 2.x, Unity Test Framework; JSON `wobble-level/1` + ScriptableObjects; keyed English strings; Git + LFS; org `unity-publishing-pipeline` configured later (fallback CLI).
- **Architecture:** layers `Game.Domain` (pure C# torque/events/Mood/tools/goals/stars/snapshots), `Game.Application` (LevelSession, HintService, Progress/Bond, Tutorial, Consent, Story), `Game.Infrastructure` (Save, Analytics adapter, Localization, Lifecycle, repositories, diagnostics), `Game.Presentation` (views, HUD, VFX, camera, audio, UI), `Game.Content` (configs/strings/catalog), `Game.Tests`; asmdefs enforce inward dependencies. 17 active systems with responsibilities/interfaces/failure/test hooks in table; absent Ads/IAP/notifications/accounts/economy have no interfaces.
- **Save v1:** `SaveData` stores version, tutorial flags, `levels_completed` (`stars`, `pins`, `data_version`, best center), chapters, bond map, beats seen, epilogue, finale flag, settings, consent, local counters. Unfinished room state NOT persisted (disclosed on Pause). Saved immediately on completion/change/pause; debounce 300 ms settings. Atomic temp→replace with `.bak`, 64 KB cap; corruption fallback main→backup→safe dialog; migration chain and unknown-newer refusal; storage-full keeps prior save; no clock rules/cloud; reinstall fresh; tests `TC-SAV-001..007`.
- **Determinism:** integer fixed 50 ms sim, no Unity physics/RNG in outcomes; cosmetic seed separate; 100 repeats × 8 samples + 8 edge fixtures on Windows + low-end Android; multi-FPS cadence (10/30/60/144) identical outcomes; `TC-SIM-009/010`, `TC-PRF-004`.
- **Performance budgets (`ASM`):** 60 FPS target, never below 30 (avg ≥55, p95 ≥30); low-end Android ≤120 world +40 UI draw calls, ≤1.2 GB RAM (mid 1.6, high 2.0, Windows 2.5), build ≤250 MB mobile / ≤800 MB desktop, cold start ≤5 s low-end (4 mid/3 high+desktop), level load ≤1.5/1.0/0.8 s, Retry <1 s, GC ≤1 KB/frame, texture/audio memory limits, 30-min soak no leak/crash, low-end battery ≤12%/30 min; low-memory trim; no web target.
- **Platforms:** Android + iOS landscape first + Windows desktop secondary (see platform matrix in technical plan); orientation lock, safe areas, back rules, background pause/save/audio focus, low-memory, offline, policy rows `POL-001..010` re-checked at build. Desktop storefront `OQ-013`.
- **Build/CI/release:** semantic version + build number; artifact naming; profiles dev/qa/release; reproducible steps (validator → EditMode → PlayMode smoke → build → size/contamination audit → artifact); CI on commits/tags; staged rollout/rollback (halt rollout/unpublish, previous build, forward-compatible save v1 with newer-version refusal); local feature flags only; debug/cheat menu (unlock levels, grant Bond/Pins, force band/event, force fail/win, teleport, timescale, seed overlay, skip story, analytics overlay) compiled out of release with strip proof; coding standards/logging/hygiene.
- **Acceptance:** design complete; **no Unity project/build/CI/device budgets exist — HOLD** (`OQ-011/012`, `TC-TEC-001`, `TC-BLD-001`, `TC-PRF-*`).

## 14. Accessibility and localization

Full measurable rules/tests: `accessibility-localization.md`.

- **Requirements:** contrast normal text ≥4.5:1 / large+UI ≥3:1 (token pairs calculated, e.g., ink/cream 12.70:1, secondary/cream 5.76:1, cream/teal 4.71:1, ink/brass 5.82:1; avoid small cream text on error/success fills); colourblind palette modes + always-on patterns/glyphs/text; sound-off full playthrough (every SFX has visual/text substitute); reduced motion toggle (exact replacement table §3 of file; every ANM row has RM alternative); 150% text without clipping/losing actions; screen reader/semantics (labels/roles, live announcements for band/event/goal/fail/win; honest limitation: visual targeting for object manipulation, `OQ-014`); keyboard/gamepad parity with visible focus; ≥48×48 dp targets + one-hand reach; haptics toggle; high contrast; photosensitivity ≤3 flashes/s, no full-screen white flash; captions/default-on cue strip; accessible tutorial; pause/exit safe.
- **Gameplay-specific:** Tilt Dial four-signal design (colour+pattern+glyph+text+number); forecast always icon+label+countdown; Walker tells never audio/colour only; no fail/timer/rapid-tap requirement; "Tap twice" alternative for hold actions; Gentle Assist free/no penalty; accessibility choices never affect stars/story/Bond.
- **Localization:** English launch only (`ASM-013`, `OQ-006`); keys `ui.*`, `story.*`, `level.*`, `hint.*`, `a11y.*`, `consent.*`, `credits.*`; no baked text except `AST-LOGO-001`; fonts Fredoka + Atkinson Hyperlegible (SIL OFL 1.1) with Latin Extended/fallbacks; 35% expansion reserve (40% story via wrap/scroll); number/plural formatting; no RTL at launch (mirror-ready); workflow extract→pseudo-localize→translate later→in-context QA; content tone check.
- **Status:** design complete; contrast tool/colourblind sim, sound-off/reduced-motion/keyboard/gamepad runs, frame-by-frame flash review, screen-reader device pass, 150%+35% layout tests **HOLD** (no build).

## 15. Analytics and privacy

Full event table/KPIs/decision rules: `analytics-privacy.md`.

- **Principles:** optional analytics **default off**, consent-gated; no events queued/sent before opt-in; decline stored locally only, equal to accept; withdrawal clears queue; offline queue cap 200 drop-oldest/dedupe/backoff; no PII/location/contacts/camera/ad ID/free text; random UUID `install_id`/`session_id` only; no sale/advertising; child/minor minimal data; warning signs fix design, never add pressure/ads; no guaranteed retention/revenue claims.
- **Events (`ANL-001..025`, v1, snake_case):** `app_open`, `first_open`, `tutorial_step`, `tutorial_complete`, `level_start`, `level_win`, `level_fail`, `level_quit`, `hint_used`, `undo_used`, `reset_used`, `walker_event`, `pin_collected`, `mood_changed`, `gentle_assist_changed`, `story_beat_seen`, `story_skipped`, `chapter_complete`, `bond_earned`, `setting_changed`, `consent_changed` (only after opt-in), `session_start`, `session_end`, `error_logged`, `save_failure`. Each row has when/params/consent category/offline/dedupe/purpose; ad/purchase/notification/daily events do not exist.
- **Funnels/KPIs (`ASM` internal bands, not forecasts):** onboarding completion (tutorial_complete ÷ first_open ≥85%), first-win conversion ≥90%, early first-try 88–96% / mid 50–74% / expert 45–60%, hint usage 10–35% early/≤60% expert, assist take-up 5–20% early, fail-streak abandon <15% overall / <25% per level, Frightened share ≤15–25%, story skip ≤30% overall/≤45% beat, session median 10–20 min, clean stops ≥80%, crash-free ≥99.5%, save failure <0.5%, perf <30 FPS share <5%, Thank You Test ≥80%. Decision table links warning → likely cause → design fix → owner → cadence.
- **Technical health/sanitization:** sanitized error codes/enums only; no paths/tokens/PII; local rolling log ≤200; recorder adapters for tests; provider abstract/unselected (`OQ-009`).
- **Experiments:** local flags only; any A/B must state hypothesis, primary/guardrail metrics, sample, ethical guardrails, rollback; allowed presentation/tutorial/hint/pacing wording; forbidden manipulative/pressure/pay-to-win tests; no experiments run yet.
- **Status:** design complete; recorder/consent/withdrawal/queue tests and legal/privacy review **HOLD** (`TC-ANL-*`, `OQ-009`).

## 16. QA and playtesting

Full 130 test cases, coverage, device matrix, smoke list, protocol, evidence: `test-notes.md`.

- **Suite:** **130 unique test cases** — P0 45, P1 73, P2 12; automated 29, manual 21, both 80 Areas: GP 17, UI 16, AUD 12, SIM 10, A11Y 10, ANI 8, SAV 7, DAT 6, ANL 6, PRG 5, PRF 5, TUT 5, INP 4, PLT 4, STO 3, REL 3, ART 3, ETH 2, LVL 1, TEC 1, BLD 1, ERR 1. Every REQ has tests; tests link back to REQ IDs; every family traced (`traceability.csv`).
- **Design-stage validation runs (2026-12-24):** `sample_levels.py` 8/8 OK; `build_assets.py` 51 base/157 visual/140 ANM/91→210 SFX/8→24 MUS/8 STORE = 539 prompts; `build_tests.py` 130 tests; `build_registers.py` 766 IDs/657 trace rows; `validate_package.py` **PASS**. These are documentation/data checks only.
- **Prototype (Gate 4) scope:** 3 greybox levels (`LVL-01-01/03`, `LVL-02-01`) with `TEMP-ASSET-*`; torque model, dial/forecast, stack/rope, event warnings, hold/fail/retry, hint/undo, tutorial, pause. Round 1 protocol: 5 target players (≥2 accessibility/low-skill), think-aloud 30–40 min, T1–T6 tasks, measures (unaided goal understanding, event prediction, first-try, hints, fails, enjoyment/fairness 1–5, want-more, Thank You Test, stopping). Pass thresholds: ≥4/5 understand goal unaided; ≥4/5 want more; median enjoyment ≥4; median fairness ≥4; plus ≥4/5 predict first Sneeze after one prompt-free forecast glance; zero crashes/P0. Failure → `REVISE`, retest ≥3 new/returning testers.
- **Gate 4 outcome:** **HOLD — awaiting prototype test results** (`OQ-011`). No build/playtest run.
- **Round 2 (vertical slice):** 8 target players across 2 segments, Ch1+Ch2 near-final, first-10 tutorial, all modes, 3★/Pin/Bond comprehension, pacing/session, no P0/P1; **HOLD**.
- **Device matrix:** low/mid/high Android, iPhone, Windows min/high; 7-size layout matrix; no web.
- **Smoke list (20 P0/P1)** every build; release Gate 6 checklist in `test-notes.md` §8 — **HOLD — verification pending** (no build, devices, accessibility pass, privacy/legal, store evidence).

## 17. Release, legal and production

Full detail, store copy, storyboard, privacy/licence registers, sign-off: `release-legal.md`; policies: `registers/policy-register.md`.

- **Policy summary:** `POL-001..010` recorded 2026-12-24 (URLs checked) for Google Play, Apple App Store, IARC, ESRB, PEGI; conservative values + owner + next review 2027-03-24 + "verify current platform policy"; no ads/IAP/personal data; optional analytics only; desktop direct download assumed, add rows for chosen storefront (`OQ-013`).
- **MVP scope & cut list:** 24 levels/4 chapters/5 Walker behaviours + Tumble; 17 screens; all 72 Pins/28 beats/epilogues; 5 world kits; accessibility; English offline premium mobile+desktop; optional default-off analytics. Cuts if needed in order (via DEC): visual variants/ambient extras → marketing extras → non-essential polish → only then 20-level restructure; never cut save/consent/accessibility/ethics/validation. Post-launch optional U1 "Hearthside Stories" (3 levels+3 beats+9 Pins, M+2–3), U2 "Pin Trials" (6 variants+2 vignettes, M+4–5), U3 gallery (M+6–7) — free updates, no live ops/FOMO/currency.
- **Roles:** Producer/product owner, game/level designer, narrative designer, 2 Unity developers/lead, technical artist/3D-to-sprite, UI/2D artist, contract audio, QA/accessibility, legal/privacy, marketing/community; RACI table in release-legal §2.3. Human named owners **HOLD** (package authored by AI under user one-go instruction).
- **Milestones (`ASM`):** M0 design baseline sign-off 1 wk; M1 bootstrap + 2-day greybox prototype 1 wk + 2 days → Gate 4 Round 1; M2 vertical slice 4 wks → Round 2/art spike/perf; M3 content production 12 wks → 24 levels all assets; M4 beta/playtest/hardening 4 wks → Gate 6; M5 soft launch 2–4 wks → Proceed/Tune/Fix/Stop; M6 launch 2 wks; M7 90-day post-launch. Total ~9 months.
- **Budget (`ASM`):** ≈ $120k–$220k equivalent: design/production $35–60k, 2 devs $60–110k, art $20–40k, audio $4–10k, fonts/tools $0–3k, devices/QA $2–6k, store/support $0.2–1k, legal/privacy/IP $3–10k, contingency/marketing $5–20k; verify with vendors.
- **Store/launch:** 8 generated store assets + 6 real captures + 1 video (source-only); copy short "Keep a living city steady on the back of a giant Walker." + long description + bullets + What's New template + keywords; no guaranteed claims/awards/fake UI; 15–30 s trailer storyboard (hook 0–3 s → stack/hold → Huff/rope/chime → Rumble/bridge → orchard/herd → logo/out now); 6 real screenshot plan; English metadata only; trademark search **HOLD** (`OQ-010`), AI/commission disclosure wording **HOLD**.
- **Soft launch:** 2–4 weeks, 500–1,000 consented installs or 2 weeks whichever later (`ASM`), English-speaking markets, directional metrics, gates Proceed/Tune/Fix/Stop; no paid UA assumed. **90-day plan:** wks 1–2 monitor/hotfix P0 24–48 h, respond reviews ≤3 business days; wks 3–4 tune from evidence; wks 5–8 optional U1; wks 9–12 optional U2 + satisfaction review; rollback via unpublish/halt rollout/previous build; no remote server.
- **Legal/privacy:** age 12+/Teen-equivalent pending IARC (`ASM-023`); no violence/blood/scary/ads/IAP/UGC/links; privacy policy outline + data inventory (local save, consent, UUIDs, interaction events ≤13 months, diagnostics, store purchase handled by store, optional support email); consent equal-prominence opt-in; GDPR/CCPA/COPPA legal review **HOLD** (`OQ-009`); no ads/IAP disclosures; licence register: Fredoka + Atkinson Hyperlegible SIL OFL 1.1 (proofs HOLD), Unity packages/terms (verify tier), org pipeline, Python stdlib, all generated/commissioned art/audio original (proofs HOLD), AI disclosure HOLD; IP/trademark search HOLD; support/incident process defined.
- **Risk register:** 15 active risks in `registers/risk-register.md` (fun/math-lesson, punitive mood, art production, unsolvable levels, tutorial overload, mobile perf, sim drift, scope, story pacing, accessibility, save, policy, privacy, premium commercial, IP/licence).
- **Sign-off table:** AI design agent completed package 2026-12-24; producer/lead programmer/art/QA/legal human sign-offs **HOLD — not yet assigned/engaged** (`release-legal.md` §2.7).

## 18. Ethics audit

Full audit table (`ETH-001..034`), Thank You Test: `ethics-audit.md`.

- **Result:** all 34 audit rows **PASS at design level**; zero open FIX. Every `EQ-01..EQ-21` covered; absent features (ads, IAP, rewarded continue, notifications, daily loop/streak, currency) explicitly PASS/N/A with evidence they do not exist. Build/copy re-audit and store/legal sign-off **HOLD**.
- **Key findings by area:** rewards from skill/play/discovery only (`EQ-01`), no gambling/paid-randomness/coin-slot visuals (`EQ-02`), event timers truthful deterministic gameplay only (`EQ-03`), fair difficulty with free hints/Undo/Gentle Assist and no pay-to-win (`EQ-04`), single-purchase player can finish 100% with no further purchase (`EQ-05`), warm/no-guilt copy (`EQ-06`), no daily/streak/notification penalty (`EQ-07` absent), clear level/chapter stopping points + autosave (`EQ-08`), truthful near-miss computed from rules (`EQ-09`), no purchase prompts anywhere (`EQ-10`), no ads (`EQ-11/12` absent/exists no ads), fail screen Retry primary no interstitial/purchase (`EQ-13`), no rewarded continue/paid hints (`EQ-14/15` absent/free), mechanics/Bond/collection serve competence/autonomy/relatedness (`EQ-16`), no notifications (`EQ-17` absent), no child spending/data pressure (`EQ-18`), accessibility modes specified (`EQ-19`), consent default-off equal reject/accept (`EQ-20`), Thank You Test positive with Limited/Heuristic evidence pending playtest (`EQ-21`).
- **Thank You Test answer:** *Yes, by design:* a complete ~1.5–2 h handmade story-puzzle, 24 levels, 72 optional Pins, warm cast, full offline, no ads or in-app purchases, fair deterministic puzzles, free hints/assist, clean ending and replayable 3★ mastery; nothing manipulates spending, schedules or shame. Evidence strength Limited/Heuristic until Round 1/2 playtests record real answers (`OQ-011`).
- **Re-audit triggers:** any feature/screen/copy/price/economy/ad/retention change; before store submission; after playtests; after privacy change.

## 19. Asset prompt pack

`asset-engine.md` is the mandatory final asset deliverable (every preset), generated from structured specs (`tools/spec_assets.py`, `spec_anim.py`, `spec_audio.py`) and validated by `tools/validate_package.py`.

| Metric | Count |
|---|---|
| Total generated outputs with one standalone prompt each | **539** |
| Visual assets (`AST-*` base/state outputs) | 157 (from 51 base assets) |
| Animation sheets (`ANM-*`) | 140 |
| Audio SFX variants (`SFX-*`) | 210 (from 91 definitions) |
| Music tracks/stems (`MUS-*`) | 24 (from 8 cues) |
| Store/launch generated assets (`STORE-*`) | 8 |
| Source-only (no generation prompt): fonts | 2 (`AST-FONT-001/002`) |
| Source-only captured: screenshots + preview video | 7 (`SHOT-001..006`, `VIDEO-001`) |
| Missing assets | **0** |
| Prompt check failures | **0** |

- **Coverage result:** **PASS — zero missing prompts** (validated: each generated output ID appears exactly once; each source-only ID present in Batch 6; counts match `art-assets.md`, `animation-audio.md`, `data/asset-register.csv`, `screens-and-ui.md`, `release-legal.md`).
- **Batches:** Batch 1 Visual (157 rows: brand, 5 world kits × 5, 6 characters × 4, objects/tools/pips, VFX, 12 UI bases × states, 22 icon glyphs); Batch 2 Animation (140 rows: UI/map/gameplay/characters/ambient/tutorial/combo/world restoration); Batch 3 SFX (210 variant rows); Batch 4 Music (24 stem rows); Batch 5 Store (8 rows); Batch 6 Source-only (2 fonts + 6 captures + 1 video).
- **Prompt quality:** every visual/animation prompt repeats the full 2.5D style anchor (top-left 45°, 4 px `#1E2430` outline, layered depth, +6/+8 12 px 35% soft shadow, palette, composition, output spec, negative prompt, acceptance check); every animation includes exact grid/frame count/timing/loop/interrupt/reduced-motion; audio includes moment/emotion/timbre/length/pitch/variants/loudness/mix/avoid; music includes BPM/key/length/loop/fader/stems. No `TEMP-ASSET` remains; no prompt requests existing IP, watermarks, misleading gameplay, gambling imagery or baked text (except `AST-LOGO-001` exact wordmark; `STORE-007` is a decorative frame only; screenshots/video must be real captures).
- **Batch/source details:** see `asset-engine.md` top summary + coverage table; `data/asset-register.csv` for contracts; `art-assets.md` §6 for production order/review gates.

## 20. Register snapshots

Snapshots below are generated from the owning register files; counts/IDs remain authoritative there.

### 20.1 Requirements (`registers/requirements.md`)

| REQ ID | Statement | Area | Priority | Source | Acceptance criterion | Verification method | Test IDs | Status |
|---|---|---|---|---|---|---|---|---|
| `REQ-001` | Tumble must pick up, carry and place eligible objects on 0.5-step deck slots, with torque and presentation updating within 100 ms of release. | Gameplay | P0 | User brief (weight distribution); `ASM-008` | Given a movable object and free slot, one Grab/Place cycle moves it; `T` updates deterministically and Tilt Dial reflects it within 100 ms; invalid/occupied slots reject without state change. | Automated EditMode/PlayMode + manual feel | `TC-GP-001`, `TC-INP-001` | Specified |
| `REQ-002` | Net torque `T = T_fixed + Σ m_i(x_i − p) + T_sway` must be computed deterministically and shown as safe/warning/danger/critical on the Tilt Dial with a next-event forecast. | Simulation | P0 | `ASM-009`, `ASM-010` | The Tilt Dial displays numeric band, tilt angle, and forecast for the next authored event; `T` matches formula to 0.01 st·sp; identical inputs yield identical snapshots on repeat. | Automated unit/determinism + manual UI | `TC-SIM-001`, `TC-SIM-002`, `TC-SIM-003` | Specified |
| `REQ-003` | Tumble must be able to stack objects up to 3 high; stacks must add `+0.5 st·sp` sway penalty per tier above 1 in the direction of `T`, and permit reaching raised Pins, ledges and Waker Chimes. | Gameplay | P0 | User brief (stacking); `ASM-009`, `ASM-011` | A 2-high stack applies +0.5 and a 3-high stack +1.0 sway penalty; fourth-high placement is rejected; a 2-high stack reaches a 2-step chime; stack behaviour is identical via keyboard, touch and gamepad. | Automated rules + manual traversal | `TC-GP-003`, `TC-SIM-004` | Specified |
| `REQ-004` | Every Walker event must be scheduled, deterministic and telegraphed by icon, label and countdown; no event may start without its full warning unless a Mood rule explicitly shortens it to at least 1.0 s. | Simulation | P0 | User brief (moving environments); `ASM-010` | First event warning is ≥ `warning_ms` (default 1500 ms); event impulse and duration match level data; Gentle Assist reduces impulse 25%; forecast shows sign/magnitude; no random outcome affects torque. | Automated schedule + manual audio/visual | `TC-SIM-005`, `TC-SIM-006`, `TC-A11Y-003` | Specified |
| `REQ-005` | A Tip-Out (`|T| ≥ 2.5·T_safe` continuously for 1.2 s) must open a gentle Retry screen within 250 ms; Retry must be primary and playable in under 1 second; Tumble falling off-deck auto-respawns without failing the level. | Gameplay / recovery | P0 | `DEC-008`, `ASM-009` | Forced critical-tilt fixture opens fail screen; Retry restores entry state and Mood=Calm in <1 s; off-deck fall respawns in 0.4 s at last grounded spot; no persistent progress/Bond is lost; tutorial LVL-01-01 never fails. | Automated timing + manual | `TC-GP-005`, `TC-GP-006` | Specified |
| `REQ-006` | Level completion requires all goals plus `|T| ≤ T_safe` continuously for `hold_ms=2000 ms` while Walker events keep running; 3★ requires all 3 Pins plus a centered finish (`|T| ≤ 0.5·T_safe` at completion) and no warning during the final hold (`ASM-012`, `DEC-017`); stars never gate progression. | Gameplay | P0 | `ASM-012` | Hold timer resets when leaving safe band; completion fires only after 2.0 s; 1/2/3-star boundary fixtures (Pins 0/2/3, centered 0.5× vs 0.5×+0.01, hold peak T_safe vs +0.01) award correct stars; chapter unlock works with 1-star completions. | Automated rules + manual | `TC-GP-007`, `TC-GP-008`, `TC-PRG-002` | Specified |
| `REQ-007` | Rope, spring, movable platform, release valve and Waker Chime tools must follow `mechanics.md` §4 and `simulation.md` §4 exactly and be available on the levels listed in `levels.md`. | Gameplay | P1 | User brief (ropes, springs, platforms, counterweights); `ASM-011` | Rope secures an object within 4.0 steps; spring damps the next event by 35% with 4 s cooldown; platform carries Tumble/cargo between rail limits; valve removes one carried Drowse node; chime rings only within 0.8 steps and at ≥2-step reach height. | Automated rules + manual | `TC-GP-009`, `TC-GP-010`, `TC-SIM-007` | Specified |
| `REQ-008` | Walker Mood (Calm/Worried/Frightened) must alter only telegraphed event timing/impulse and slide threshold; restoration to safe band for 3.0 s returns to Calm; Bond 2/3 bonuses and Gentle Assist must match `mechanics.md` §6–§7. | Simulation / UX | P1 | User brief (Walker reacts emotionally); `ASM-021`, `ASM-020` | Mood enters/exits per thresholds; Worried impulse +10% and warning −0.5 s (floor 1.0 s); Frightened +20% and slide threshold 10°; 3.0 s safe restores Calm; retry resets Mood; Bond/Aid modifiers apply once per level correctly. | Automated state tests + manual | `TC-GP-011`, `TC-GP-012`, `TC-SIM-008` | Specified |
| `REQ-009` | All gameplay actions must be reachable through touch, mouse+keyboard and gamepad via an input-intent layer; interactive targets must be at least 48×48 dp with no device-specific logic in the domain. | Controls / accessibility | P0 | `ASM-002`, `REQ-028` | Every control `CTRL-01..CTRL-12` maps on all three input modes; keyboard-only and gamepad-only runs complete LVL-01-01; measured touch target bounds ≥48 dp; domain tests use fake intents only. | Automated mapping + manual device | `TC-INP-001`, `TC-INP-002`, `TC-INP-003`, `TC-INP-004` | Specified |
| `REQ-010` | Tutorial must teach one idea at a time in a safe setting, be skippable and replayable, cover the first 10 levels per `mechanics.md` §8, and have sound-off/reduced-motion/150% alternatives. | Onboarding | P0 | Module criteria | Each first-10 level prompt matches the tutorial table; Skip and Replay work; tutorial flag persists; wrong input gives a nudge, no fail; each prompt has visual + sound-off + reduced-motion variant. | Manual scripted pass + automation | `TC-TUT-001`, `TC-TUT-002`, `TC-TUT-003`, `TC-TUT-004`, `TC-TUT-005` | Specified |
| `REQ-011` | Hints must be free, unlimited and derived from the validated canonical solution in three tiers; Undo must revert the last 20 actions and Reset must restore entry state at no star cost. | Assistance | P1 | User brief + ethics rules 4–5 | Tier 1/2/3 hints match solution steps; hint at any valid state never contradicts validator; Undo ×20 works then stops; Reset restores entry; stars unchanged by hint/undo/reset. | Automated replay + manual | `TC-GP-013`, `TC-GP-014`, `TC-GP-015` | Specified |
| `REQ-012` | Launch content must be 4 chapters × 6 levels = 24 handcrafted levels in the launch map, validated against `wobble-level/1`, with all 8 sample levels supplied as JSON and every level solvable. | Content | P0 | `ASM-005`; module criteria | 24 unique `LVL-CC-NN` IDs; each level passes schema/bounds/goal/event checks; 8 sample JSON files validate and canonical solutions satisfy torque/objective checks; no unsolvable or soft-locking level on release. | Automated validator + manual play | `TC-DAT-001`, `TC-DAT-002`, `TC-DAT-003`, `TC-DAT-004`, `TC-DAT-005`, `TC-LVL-001` | Specified |
| `REQ-013` | Each level must contain 3 optional Hearth Pins (72 total); collecting all 3 in a run awards the second star and a centered finish (`|T| ≤ 0.5·T_safe`, safe hold) awards the third; Pins never gate progress. | Content / progression | P1 | `ASM-012`, `DEC-017` | 72 Pin IDs across the launch map; collecting a Pin triggers once per run; 2-star/3-star fixtures pass; level with 0 Pins still completes with 1 star and unlocks next level. | Automated + manual | `TC-PRG-003`, `TC-GP-016` | Specified |
| `REQ-014` | Narrative must deliver 28 skippable/replayable story beats (`STB-001..STB-028`), max two short lines each, warm/no-shame tone, one canon ending with Bond-variant epilogue lines and a Walker Log replay path. | Narrative | P1 | User brief; `DEC-012` | All 28 beats exist in `narrative.md` with level/screen mapping and exact text; each is skippable and replayable from `SCR-LOG-01`; no beat exceeds two quoted lines or 72 characters per line; no guilt/shame/panic copy; credits show canon ending. | Content audit + manual | `TC-STO-001`, `TC-STO-002`, `TC-STO-003` | Specified |
| `REQ-015` | Progression must be linear by completion with no currency or shop: 4 chapters, 24 levels, Bond 0–3 per Walker at authored milestones, Walker Log entries and no daily/live-service mechanics. | Progression | P1 | `DEC-007`, `ASM-003` | Fresh save unlocks LVL-01-01 only; completing a level unlocks the next; chapter gates follow completion; Bond milestones match `levels.md`; no currency/shop/IAP UI or state exists; Walker Log lists earned entries. | Automated progress tests + manual | `TC-PRG-001`, `TC-PRG-004`, `TC-PRG-005` | Specified |
| `REQ-016` | Each of the five Walkers (Grandpa, Huff, Rumble, Skitter, Elder) must have a distinct authored movement/event set and personality presentation, with all solutions deterministic and all events telegraphed. | Content / character | P0 | User brief; `DEC-011` | Every level's Walker matches the launch map; each Walker has at least one signature event (`step/stumble`, `sneeze`, `roll`, `run/bank`, `long_step`); no Walker-specific event uses RNG; signature event animations/sounds trigger. | Automated data + manual review | `TC-ANI-006`, `TC-GP-017` | Specified |
| `REQ-017` | All 17 screens/overlays (`SCR-*`) must exist with defined layout, states, transitions, back behaviour, 300 ms debounce, safe-area handling, pause on focus loss and no lost progress on quit/back. | UI / navigation | P0 | Module criteria | Each screen opens from specified path; Back closes top popup then parent; gameplay Back pauses; rapid double taps act once; backgrounding pauses and autosaves; every screen has empty/loading/locked/completed states where relevant. | PlayMode UI tests + manual matrix | `TC-UI-001`, `TC-UI-002`, `TC-UI-003`, `TC-UI-004`, `TC-UI-005`, `TC-UI-006`, `TC-UI-007`, `TC-UI-008`, `TC-UI-009`, `TC-UI-010`, `TC-UI-011`, `TC-UI-012` | Specified |
| `REQ-018` | UI must use the shared 2.5D design system: defined colour tokens, two font families, spacing/elevation tokens, and press/focus/disabled/selected states for every component. | UI / art | P1 | `DEC-005` | Every component in `screens-and-ui.md` §6 has specified dimensions, states and ANM/SFX IDs; no final flat unshaded rectangles; token pairs meet contrast; depth/elevation consistent across screens. | Design audit + manual build | `TC-UI-013`, `TC-UI-014`, `TC-UI-015`, `TC-UI-016` | Specified |
| `REQ-019` | All player-facing text must use localization keys, support 150% text scaling and 35% expansion without clipping/overlap or losing actions, with English launch and RTL-ready layout rules. | Localization / UI | P1 | `ASM-013`; accessibility module | String table checked; no text baked into images except approved logo; 150% and pseudo-long text pass on 5-aspect matrix; missing key falls back visibly in dev and English in release. | Automated key audit + manual layout | `TC-A11Y-007`, `TC-A11Y-008`, `TC-A11Y-009`, `TC-A11Y-010` | Specified |
| `REQ-020` | Art must follow the 2.5D look system and include 4 layers per world (far/mid/near/foreground), complete character/object/UI/VFX assets, a full asset register and generation prompts for every output. | Art / assets | P0 | User brief (2.5D colour, miniatures); `DEC-005` | Every world has 4 background layers; every asset has full contract fields and acceptance check; every AST/ANM/SFX/MUS/store output has a prompt; zero `TEMP-ASSET` in final pack; prompts repeat style tokens. | Automated coverage audit + art review | `TC-ART-001`, `TC-ART-002`, `TC-ART-003`, `TC-DAT-006` | Specified |
| `REQ-021` | Animation must cover all applicable categories: screen transitions, button state sets, map nodes, gameplay objects, 6 characters, feedback combo, win/fail timelines, tutorial overlays, ambient layers, with reduced-motion alternatives and no stuck states. | Animation | P1 | Module criteria | Every ANM ID exists in `animation-audio.md` with trigger/duration/priority/reduced-motion; buttons have idle/focus/press/release/disabled/locked states; all ambient layers loop; every colour-combo step has animation; interrupt rules end in deterministic state. | Automated ID check + manual review | `TC-ANI-001`, `TC-ANI-002`, `TC-ANI-003`, `TC-ANI-004`, `TC-ANI-005`, `TC-ANI-007`, `TC-ANI-008` | Specified |
| `REQ-022` | Audio must include SFX variants, character/Walker sounds, adaptive music stems, mixer/ducking/quiet-dip rules, loudness target and complete sound-off substitutes; haptics must be optional. | Audio | P1 | Module criteria | Every SFX has 1–4 variants and sound-off substitute; every music cue has stems and loop metadata; quiet dip precedes payoff; -16 LUFS / -1 dBTP verification; haptics toggle off removes all haptics with non-haptic fallback. | Audio analysis + manual | `TC-AUD-001`, `TC-AUD-002`, `TC-AUD-003`, `TC-AUD-004`, `TC-AUD-005`, `TC-AUD-006`, `TC-AUD-007`, `TC-AUD-008`, `TC-AUD-009`, `TC-AUD-010`, `TC-AUD-011`, `TC-AUD-012` | Specified |
| `REQ-023` | Unity project must use the documented baseline (Unity 6000.3 LTS, URP 2D, Input System, TextMeshPro, UTF, IL2CPP mobile) with an assembly/folder structure and reproducible build steps. | Technical | P1 | `ASM-007`; unity standards | Project opens in pinned Unity version; packages/config match table; build script produces Android development and Windows builds from clean checkout; CI logs artifact; debug menu absent from release. | Build/CI verification | `TC-TEC-001`, `TC-BLD-001` | Specified |
| `REQ-024` | All balance and Walker-event outcomes must use a deterministic custom simulation, not Unity physics; cosmetic randomness uses a logged seed and cannot affect rules; repeatability must be proven. | Simulation / technical | P0 | `DEC-003`, `ASM-009` | 100 repeats of 8 sample states at fixed dt produce identical snapshot hashes; 100 repeats on low-end Android and Windows match; cosmetic seed does not alter torque/objectives; no Rigidbody/Collider outcome path exists. | Automated determinism + device test | `TC-SIM-009`, `TC-SIM-010`, `TC-PRF-004` | Specified |
| `REQ-025` | Save/load must be versioned, atomic with backup and corruption fallback, saving progress/settings/consent/Bond/Pins; in-room state restarts from entry; no readable save is deleted before a new save succeeds. | Persistence | P0 | Module criteria | Atomic write path temp+replace with `.bak`; simulated crash leaves valid main or backup; corrupt-both shows safe reset dialog; v1→v2 fixture migrates; settings/consent/progress/Bond/Pins round-trip; rapid saves debounce. | Automated fault injection + manual | `TC-SAV-001`, `TC-SAV-002`, `TC-SAV-003`, `TC-SAV-004`, `TC-SAV-005`, `TC-SAV-006`, `TC-SAV-007` | Specified |
| `REQ-026` | Performance budgets must target 60 FPS (never below 30), with defined memory, load, restart, build-size and GC limits and a 30-minute soak pass on low-end mobile and Windows. | Performance | P1 | `ASM-017` | Budgets in `technical-plan.md` §5 met on representative devices: p95 ≥30 FPS, average ≥55; memory within limit; level load ≤1.0 s; retry ≤1.0 s; 30-min soak no leak/crash; GC ≤1 KB/frame during play. | Profiler + device soak | `TC-PRF-001`, `TC-PRF-002`, `TC-PRF-003`, `TC-PRF-005` | Specified |
| `REQ-027` | Target platforms must support Android/iOS landscape and Windows desktop with lifecycle handling (background, low memory, orientation lock), offline play and documented policy compliance. | Platform | P1 | `ASM-002`; `POL-001..POL-010` | Builds install/run on 3 device classes + Windows; backgrounding auto-pauses and saves; low-memory warning trims pools; landscape lock holds; full game is playable offline; policy register re-checked at build. | Device matrix + build verification | `TC-PLT-001`, `TC-PLT-002`, `TC-PLT-003`, `TC-PLT-004` | Specified |
| `REQ-028` | Accessibility must include 4.5:1 text / 3:1 large/UI contrast, colourblind-safe Tilt Dial signals, full sound-off playthrough, reduced-motion mode, 150% text, keyboard/focus support, high-contrast mode, ≤3 flashes/s and 48 dp targets. | Accessibility | P0 | Ethics rule 13 | Contrast checks pass; protanopia/deuteranopia/tritanopia simulation preserves all gameplay signals; full game completable muted, reduced-motion and keyboard-only; flash review passes; targets measured ≥48 dp; focus visible/order logical. | Automated contrast/flash audit + manual full pass | `TC-A11Y-001`, `TC-A11Y-002`, `TC-A11Y-004`, `TC-A11Y-005`, `TC-A11Y-006` | Specified |
| `REQ-029` | Analytics must be optional, default off, consent-gated, no PII, snake_case versioned events with queue cap 200, dedupe and withdrawal; rejecting consent leaves the game fully playable and external identical. | Privacy | P1 | Ethics rule 14; module criteria | No analytics event reaches an adapter before consent; Reject and Accept have identical play; withdrawal clears queue; offline cap drops oldest; no event includes PII; recording adapter tests cover all `ANL` events. | Automated recorder tests + privacy review | `TC-ANL-001`, `TC-ANL-002`, `TC-ANL-003`, `TC-ANL-004`, `TC-ANL-005`, `TC-ANL-006` | Specified |
| `REQ-030` | The game must pass the full `EQ-01..EQ-21` ethics audit: no paid randomness, no ads/IAP prompts, no pay-to-win, no guilt/shame, truthful feedback, clear stopping points and Thank You Test. | Ethics | P0 | `references/ethics.md` | All `ETH` rows PASS at design and re-audit on build; no open FIX; no ads/IAP/shop/paid hint exists; failure/win copy passes tone review; Thank You Test answered honestly. | Ethics audit + copy/code review | `TC-ETH-001`, `TC-ETH-002` | Specified |
| `REQ-031` | Release package must include policy register with source/date, store/launch checklist and copy, age rating preparation, privacy inventory/consent, licence register, IP/trademark check, production plan, risk register and post-launch plan. | Release / legal | P1 | Module criteria | Every platform limit has a POL row; store copy/assets planned; age questionnaire prepped; privacy inventory covers every data item; every third-party item in licence register; IP check owner/date recorded; >=10 active risks; 90-day plan with rollback. | Document audit + legal review sign-off | `TC-REL-001`, `TC-REL-002`, `TC-REL-003` | Specified |
| `REQ-032` | `asset-engine.md` must cover every generated output one by one with a standalone prompt, negative prompt and acceptance check; fonts are source-only; coverage audit must show zero missing prompts. | Asset prompts | P0 | Module criteria | Counts match `art-assets.md`, `animation-audio.md`, store list and `data/asset-register.csv`; every ID appears once per output; prompts contain 2.5D/style/audio requirements; coverage result PASS with missing 0. | Automated validator + content audit | `TC-DAT-006`, `TC-ART-001` | Specified |

### 20.2 Assumptions (`registers/assumptions.md`)

| ASM ID | Assumption / value | Why assumed | Impact if wrong | Validation plan | Status |
|---|---|---|---|---|---|
| `ASM-001` | Preset = **Standard** (full active-module design, 5–10 sample levels, full ethics audit, core traceability, checklist release). | User did not name a preset; routing default says otherwise use Standard. | Extra/missing documents; sample count mismatch; release depth changes. | Confirm with producer at first review; if Full, expand sample to 15 and complete sign-off; if Prototype, reduce package. | Open — default applied |
| `ASM-002` | Launch platforms = **Android + iOS landscape first, Windows desktop (direct download) secondary**; input = touch, mouse+keyboard, gamepad. | Matches organization's prior mobile+desktop packages; user gave no platform. | Build budgets, UI layout, policy rows and store plan change. | Confirm with producer (`OQ-001`); bootstrap Unity device matrix; re-run policy register. | Open |
| `ASM-003` | Business model = **premium one-time purchase**; no ads, IAP, subscriptions, live ops or notifications. | Story-driven indie puzzler with no monetisation signals in user brief; minimizes ethical risk. | Monetization/Retention modules would activate; UI/store/consent/analytics and economy scope would change. | Confirm with producer (`OQ-001`); if model changes, re-run routing and ethics audit before build. | Open — default applied |
| `ASM-004` | Team = 4–6 people (designer/producer, 2 Unity devs, technical artist/3D-to-sprite, UI/2D artist shared, contract audio, shared QA); ~9 months to launch. | Small-team Standard scope; no team facts supplied. | Timeline, budget, asset production rate and risk profile. | Confirm at planning (`OQ-002`); re-baseline milestones if team differs. | Open |
| `ASM-005` | Launch content = **4 chapters × 6 levels = 24 levels**, **28 story beats**, **72 Hearth Pins** (3 per level), 6 characters (Tumble + 5 Walkers). | Fits Standard sample rule (8 full samples), chapter arc and 2-hour play-through; no level count supplied. | Content scope, asset count, level design effort, playtime. | Confirm scope (`OQ-003`); validate level duration in prototype and vertical slice. | Open |
| `ASM-006` | Pacing: level 2–4 min, session 10–20 min (2–4 levels + beat), full play-through 95–120 min; first-try success targets 95%→50% sawtooth. | Genre starting points; no measured data exists. | Pacing/difficulty tuning, hint/assist thresholds, level count. | Prototype/vertical-slice playtests; telemetry after consent; adjust level data, not feel goals. | Open — starting values |
| `ASM-007` | 2.5D representation = **3D-rendered sprites on layered 2D sets** (no runtime 3D meshes), Unity 6000.3 LTS + URP 2D + 2D lights; 4 background layers per world. | User asks 2.5D side-scroller with 3D-looking creatures; org baseline is Unity 6 LTS URP 2D. | Art pipeline, performance, prefab/camera implementation and asset contract. | Confirm visual target (`OQ-005`); build a 1-world art spike; compare real-3D alternative if rejected. | Open |
| `ASM-008` | Movement/carry: walk 3.2 steps/s; carry 2.4 steps/s (≥6 st objects 1.8 steps/s); hop 1.0 step; auto-respawn at last grounded point after 0.4 s; no carry count limit; placement snap 0.5 step. | Makes reading/predicting the deck manageable for a tiny protagonist. | Controls feel slow/fiddly; puzzle solutions invalid. | Prototype feel tests with 5 target players; tune constants before content lock. | Open — starting values |
| `ASM-009` | Balance: 1 step = 0.5 m nominal; masses in stones (1 st = 10 kg nominal); `T_safe` per level 4.0–7.0 st·sp; tilt = `22°·clamp(T/(2.5·T_safe),−1,1)`; slide at 12°; fail at 22° for 1.2 s; stack sway +0.5 st·sp per tier above 1; hold = 2.0 s. | Provides a simple, readable, deterministic lever model that maps to visible tilt. | Puzzle difficulty, threshold fairness, level solutions and star rules. | Implement pure model; run sample replay tests; playtest comprehension; calibrate per-level `T_safe` in data. | Open — starting values |
| `ASM-010` | Walker events are authored schedules: impulse 0.8–4.0 st·sp (signed), duration 300–900 ms, warning 1500 ms default (1800 sneeze, 2000 roll/long step); no random torque; event period 5–9 s. | Needed for fair telegraphing and deterministic puzzles. | Fairness and readability; puzzle solvability; mood effects. | Prototype tests for event prediction; canonical solution replay for each level; user feedback. | Open — starting values |
| `ASM-011` | Tool constants: rope max length 4.0 steps; spring damping 35% of next event impulse, 4 s cooldown, one active spring per socket; movable platform mass 2 st, detent 0.5 step, speed 1.5 steps/s; chime reach height 2.0 steps, interact radius 0.8 steps, Drowse removal radius 3.0 steps; Drowse valve accepts one node; Drowse nodes mass 3–5 st. | Gives each tool a clear readable effect that is testable in the deterministic model. | Tool puzzles balance and level solutions. | Pure-model tests + prototype/vertical-slice playtests; tune in data. | Open — starting values |
| `ASM-012` | Stars: 1 = complete; 2 = complete + all 3 Hearth Pins; 3 = 2 stars + centered finish (`|T| ≤ 0.5·T_safe` at completion) with no warning during the final 2.0 s hold (`DEC-017`); no time-based stars; stars never gate unlocks. | Mastery feedback without speed pressure or pay/win pressure; achievable without requiring a flawless full run. | Reward meaning and perceived fairness. | Playtest comprehension of star criteria; telemetry on 2/3-star distribution after consent; adjust wording only if needed. | Open — starting values |
| `ASM-013` | Launch language = **English only**, localization-ready keys; fonts = Fredoka (display) + Atkinson Hyperlegible (body), both SIL OFL 1.1; 35% expansion reserve; 150% text option. | Small-team launch; open fonts fit playful, legible tone. | Font licences, UI layout, localization scope. | Licence proof check; glyph/size layout tests; confirm launch languages (`OQ-006`). | Open |
| `ASM-014` | Budget band ≈ **$120k–$220k equivalent**, excluding store fees, external legal review and paid user acquisition; art/audio largely generated or contract. | Rough small-team 9-month production; no financial facts. | Production plan viability and cut list. | Confirm with producer (`OQ-002`); update milestones/cut list before production. | Open |
| `ASM-015` | Asset production volume: see `art-assets.md` and `asset-engine.md` counts (base `AST-*` assets, animation sheets, SFX variants, music stems, store assets). | Derived from the designed content and module coverage rules. | Production cost/timeline; coverage audit counts. | Regenerate counts from specs; audit every output; trim only via Decision Log if timeline slips. | Open — derived |
| `ASM-016` | Optional analytics provider chosen at implementation behind an abstract adapter; default off; opt-in consent; queue cap 200; no PII; no cloud save/account. | Standard preset allows minimal funnel analytics; provider not named by policy. | Privacy disclosure, consent flow, QA. | Consent/recorder tests; privacy/legal review (`OQ-009`); confirm no provider needed for offline-only build. | Open |
| `ASM-017` | Performance targets: low-end Android 4 GB RAM / mid / high; Windows 10 64-bit minimum; 60 FPS target, 30 FPS floor; initial mobile build ≤ 250 MB, desktop ≤ 800 MB; cold start ≤ 5 s; level load ≤ 1.0 s; working memory ≤ 1.5 GB Android / ≤ 2.5 GB Windows; gameplay GC ≤ 1 KB/frame. | Standard mobile+desktop assumptions; no device measurements yet. | Feasibility, asset compression and art layer counts. | Measure on representative devices (`OQ-012`); update budgets/technical plan with evidence. | Open — starting values |
| `ASM-018` | No reusable runtime code or art library exists; org build tooling and Balance Beam's documentation-builder pattern are adaptable only at tooling level. | Workspace/org inspection 2026-12-24; no Unity project exists yet. | Reuse choices, build bootstrap effort. | Build a 1-day Unity greybox spike; verify org pipeline availability before M2. | Open |
| `ASM-019` | Fully offline single-player; no accounts, cloud save, multiplayer or social features. | User brief is single-player story-puzzle; avoids network/trust design not present in skill. | Save/restore and device migration behaviour. | Confirm scope (`OQ-003`); document in store copy; test reinstall = fresh profile. | Open |
| `ASM-020` | Gentle Assist (after 3 fails on a level, or manually in Settings) reduces event impulses by 25% and does not disable stars or change story. | Ethics: accessibility help must not stigmatise or block mastery; avoids pay-to-win pattern. | Difficulty, star distribution and Mood tuning. | Playtest with low-skill/accessibility testers; check fairness/enjoyment; confirm policy (`OQ-007`). | Open |
| `ASM-021` | In-level Mood resets to Calm on Retry and starts Calm each level; Bond never decreases and only unlocks telegraph/Trust benefits tied to authored level milestones. | Avoids punishment spiral and protects players from permanent setbacks. | Emotional feedback strength, puzzle difficulty. | Mood transition tests; playtest reactions; tune modifiers if Frightened feels punitive. | Open |
| `ASM-022` | 3D-rendered sprite source pipeline: character and object models authored/rendered in Blender (or equivalent) to transparent PNG sequences at 100 PPU; layered backgrounds painted in raster/vector. | Matches 2.5D representation and small-team art plan. | Asset quality, consistency, cost, file sizes. | Art spike of Tumble + Grandpa + one tile set in actual camera; reject if silhouette/readability fails. | Open |
| `ASM-023` | Age band = **12+ / Teen-equivalent**; family-friendly, no gore/death, gentle peril; age rating questionnaire expects no violence, no ads, no IAP, no UGC, minimal optional analytics. | User brief is warm/whimsical; no violence or mature themes. | Store listing, copy, rating, marketing. | Confirm audience (`OQ-008`); pre-fill IARC questionnaire and obtain actual rating before launch. | Open |
| `ASM-024` | Launch scope is Standard only: English UI, no voice-over, no post-launch content promised in launch build; credits/story text in keyed tables. | Keeps 9-month scope realistic; module files require launch-language and release scope. | Voice/localization/story production; DLC plan. | Confirm at design review; add post-launch plan only if producer funds it. | Open |

### 20.3 Decision log (`registers/decision-log.md`)

| DEC ID | Date | Decision | Alternatives considered | Evidence | Conflict resolved | Affected IDs | Owner |
|---|---|---|---|---|---|---|---|
| `DEC-001` | 2026-12-24 | Run the gameplay skill in **one-go mode** with Standard preset; do not pause at Checkpoints 1 or 2; record prototype/release gates honestly as HOLD when evidence is absent. | Checkpoint-by-checkpoint run; Prototype preset. | User: "complete it in one go"; skill one-go rule; no preset named → Standard default. | One-go instruction overrides checkpoint pauses; Standard default retained. | `ASM-001`, `PROGRESS.md` | Design/production owner |
| `DEC-002` | 2026-12-24 | Put Wobble Stack in its own repository folder `wobble-stack/` with output root `wobble-stack/.docs/gameplan/`; publish to a new private `WaterWheelSite/wobble-stack` repository; leave the existing Laser Escape package untouched. | Nested under `.docs/gameplan/wobble-stack/` in the Laser Escape repo; overwrite existing package. | User asks to create a repo under the waterwheel organization; existing `.docs/gameplan/` holds another game; workspace has sibling per-game repo folders; repo 404 on org API before creation. | Different-game package rule → nest in a dedicated repo rather than overwrite; user's repo request defines the location. | `FACT-PROJECT`, all deliverables | Design/production owner |
| `DEC-003` | 2026-12-24 | Model balance as a **deterministic 1D torque/lever system** with authored telegraphed events; no Unity physics for outcomes; cosmetic randomness seeded and unable to affect rules. | Unity 2D/3D rigidbody physics; pure animation puzzle; random events. | User brief needs weight distribution, stacking, balance and living movement; physics determinism risk; ethics fairness. | Fairness/telegraph requirement outweighs emergent physics novelty; deterministic rules chosen. | `REQ-002`, `REQ-004`, `REQ-024`, `simulation.md` | Game designer + lead programmer |
| `DEC-004` | 2026-12-24 | Launch scope: **4 chapters × 6 levels = 24 levels**, **28 story beats**, **72 Pins** (3 per level), **8 full sample levels** and 8 sample JSON files. | 20 levels; 4×5=20; 4×8=32; Prototype 3 levels. | Standard sample range 5–10 → 8; chapter arc needs 6 beats per chapter; 2-hour target. | Scope balanced against team/time assumptions; Standard satisfied. | `REQ-012`, `REQ-013`, `REQ-014`, `levels.md` | Design/production owner |
| `DEC-005` | 2026-12-24 | Visual direction is **2.5D = 3D-rendered sprites on layered 2D sets**, orthographic-equivalent side view, 4 background layers per world (far/mid/near/foreground), URP 2D + 2D lights; no runtime 3D gameplay meshes. | Full 3D characters in 3D world; flat 2D vector art; hybrid 2D/3D. | User brief "2.5D side-scrolling", "3D-looking expressive", "enormous walking animals and miniatures"; org baseline; mobile performance. | 2.5D axis kept separate from camera/art style; sprites chosen for mobile scope and painterly control. | `REQ-020`, `ASM-007`, `ASM-022`, `art-assets.md` | Art director + lead programmer |
| `DEC-006` | 2026-12-24 | Business model: **premium one-time purchase**; no ads, IAP, subscriptions, live ops, notifications or daily-return systems. | Ad-supported with rewarded hints; IAP cosmetics; undecided. | No monetization specified; ethics hard rules; story-puzzle audience. | Undecided vs premium: premium is conservative and avoids unnecessary modules; recorded ASM until confirmed (`OQ-001`). | `ASM-003`, `REQ-015`, `REQ-030` | Producer |
| `DEC-007` | 2026-12-24 | Progression has **no currency or shop**: linear completion unlocks, 3-tier Bond milestones per Walker, 72 optional Hearth Pins, 3-star mastery and Walker Log; stars never gate content. | Coins/upgrades/shop; star-gated chapters. | User brief focuses on story/stabilization, not economy; ethics rule 5; no paywalls. | Economy module narrowed to progression only; no simulator needed. | `REQ-013`, `REQ-015`, `economy.md` | Game designer |
| `DEC-008` | 2026-12-24 | Level failure is a **Tip-Out** only (`|T| ≥ 2.5·T_safe` for 1.2 s); Tumble falling off the deck is auto-rescued in 0.4 s. Tutorial has no failure. Level types are Tutorial, Standard, Spectacle, Story/Finale; no Relax/Bonus/Daily/Endless. | Fail on any fall; fail on any warning; no fail state at all. | User asks emergency balancing; warm family-friendly tone; avoid punishing platforming; module criteria. | Stakes kept in balance, not traversal; gentle per-level recovery. | `REQ-005`, `REQ-006`, `mechanics.md`, `levels.md` | Game designer |
| `DEC-009` | 2026-12-24 | Walker Mood is **telegraphed and bounded**: Calm → Worried (+10% next impulse, warning −0.5 s floor 1.0 s) → Frightened (+20% next impulse, slide 10°); 3.0 s in safe band restores Calm; Retry resets Calm. Bond benefits are minor (+0.5 s telegraph at Bond 2; first-event 25% brace at Bond 3). | Permanent mood loss; random mistakes; strong physics punishment. | User wants emotional reaction; ethics fairness/kindness; prototype risk. | Emotional responsiveness balanced against fair deterministic rules; no permanent penalty. | `REQ-008`, `ASM-010`, `ASM-021`, `simulation.md` | Game designer |
| `DEC-010` | 2026-12-24 | Platform/input: Android + iOS landscape first, Windows desktop secondary; touch, mouse+keyboard, gamepad; English launch; fonts Fredoka + Atkinson Hyperlegible (SIL OFL 1.1). | Windows-only; web; mobile-only; multi-language launch. | Org mobile+desktop pattern; small-team scope; user gave no platform. | Assumed defaults recorded ASM-002/013; re-route if changed. | `ASM-002`, `ASM-013`, `screens-and-ui.md` | Producer |
| `DEC-011` | 2026-12-24 | Cast: **Tumble, Grandpa, Huff (sneezy turtle), Rumble (sleepy mechanical elephant), Skitter (nervous runner + flying bird), Elder (oldest Walker)**. Skitter combines the user's "nervous Walker runs" and "giant bird changes flight direction" examples. | Separate nervous walker and bird characters (7+ cast); fewer Walkers. | User examples list turtle, elephant, nervous runner and bird; 6-level chapter needs concise cast. | Cast size vs coverage: merged Skitter keeps all four behaviours and keeps main cast at six characters. | `REQ-016`, `DEC-012`, `narrative.md` | Narrative designer |
| `DEC-012` | 2026-12-24 | Narrative: **28 skippable story beats**, single canon ending ("The Long Step") with three short Bond-variant epilogue lines; no branching endings and no guilt/shame. | Two major endings; full branching; no ending variants. | Module rules: short/skippable, closure per level, cliffhanger chapter ends, no forced branching. | Single canon ending keeps scope and fits "the Walkers carried civilization" reveal; Bond variants reward care without gating. | `REQ-014`, `narrative.md` | Narrative designer |
| `DEC-013` | 2026-12-24 | Asset/document pipeline: structured Python specs generate `asset-engine.md`, `data/asset-register.csv`, animation/audio tables and `id-registry.md`; `tools/validate_package.py` checks counts, IDs, sample-level torque and traceability. Pattern adapted from org sibling Balance Beam tools; all Wobble Stack content new. | Hand-write all tables; reuse Balance Beam content. | Sibling tools exist; 20+ documents need consistency; no shared runtime/art. | Reuse-first: `EXTEND` tooling pattern, `NEW` content; no game-specific reuse. | `REQ-020`, `REQ-032`, `reuse-register.csv` | Tools/QA owner |
| `DEC-014` | 2026-12-24 | Policy register uses conservative values from reachable official policy pages, checked 2026-12-18 in the sibling package and re-checked 2026-12-24 before recording; all rows say "verify current platform policy" at build; desktop distribution assumed direct download. | No policy rows until submission; copy sibling rows unchanged. | Policy URLs reachable; module says policy changes; existing org policy register. | Date/source requirement vs uncertain current limits: conservative values + owner/review date. | `POL-001..POL-010`, `release-legal.md` | Producer/legal reviewer |
| `DEC-015` | 2026-12-24 | Gate outcomes recorded honestly: Gate 1/2/3/5 pass at design level; **Gate 4 = HOLD — awaiting prototype test results**; **Gate 6 = HOLD — verification pending**; no build, test, legal/trademark or device evidence is claimed. | Mark gates PASS because documents exist. | `references/quality-gates-and-validation.md`; no Unity project or playtest run exists. | No-fabrication rule overrides optimistic status. | `PROGRESS.md`, `test-notes.md`, `GAME-DESIGN.md` | QA owner |
| `DEC-016` | 2026-12-24 | Build a **5-player, 3-level greybox prototype** first: LVL-01-01, LVL-01-03, LVL-02-01, using `TEMP-ASSET-*` shapes, to test reading weight/leverage, stacking and telegraphed event prediction before art production. | Build all tools first; build final-art vertical slice. | Gate 4 smallest useful prototype; largest design/tech risks. | Scope vs validation: tests the core fun before content scale. | `TC-PROTO`, `test-notes.md`, `PROGRESS.md` | Producer + QA |
| `DEC-017` | 2026-12-24 | Third star requires all 3 Pins plus a **centered finish** (`|T| ≤ 0.5·T_safe` on the completing tick) and no warning during the final 2.0 s hold. Warning earlier in the run is allowed. | "Never exceed T_safe all run" (too brittle with intermediate carries); time-based star (adds pressure); no 3rd star. | User cares about balance mastery; early draft star rule conflicted with free experimentation; playtest-friendly fairness. | Fairness vs flawless-run difficulty: centered finish keeps mastery meaningful without forcing a single brittle route. | `ASM-012`, `REQ-006`, `REQ-013`, `mechanics.md`, `simulation.md` | Designer |

### 20.4 Open questions (`registers/open-questions.md`)

| OQ ID | Question | Why it blocks | Options | Owner | Needed by | Status |
|---|---|---|---|---|---|---|
| `OQ-001` | Confirm launch platforms and business model: Android/iOS landscape + Windows desktop, premium one-time purchase with no ads/IAP? | Platform changes budgets, UI, policy, store assets and release checklist; business model changes Monetization/Retention activation. | (A) mobile+desktop premium [default]; (B) Windows-only premium; (C) mobile free with optional ads; (D) other. | Producer | Before M2 vertical slice | Open |
| `OQ-002` | Confirm team size, roles, timeline and budget band (`ASM-004`, `ASM-014`). | Drives milestone dates, cut list and asset production rate. | (A) 4–6 people / ~9 months / $120k–$220k [default]; (B) 2–3 people / longer; (C) larger team / faster. | Producer | Before M1 sign-off | Open |
| `OQ-003` | Confirm scope: 24 levels, 4 chapters, 28 story beats, 72 Pins, ~95–120 min, fully offline single-player. | Content count drives asset list, production time and test coverage. | (A) 24 levels [default]; (B) 20 levels; (C) 30 levels; add cloud/social only as separate project. | Producer + designer | Before M2 | Open |
| `OQ-004` | Validate physics constants (`ASM-009`, `ASM-010`, `ASM-011`): T_safe range, tilt/fail, stack sway, event timings, rope/spring/chime values. | Unvalidated constants could make puzzles feel opaque, too easy, or unfair. | Tune from prototype/vertical-slice evidence; keep deterministic model and telegraphs. | Designer + programmer | Prototype Gate 4 | Open |
| `OQ-005` | Confirm visual pipeline: 3D-rendered sprites on layered 2D sets (4 layers/world, URP 2D) vs runtime 3D models. | Costly to change after art production starts; affects performance and prompts. | (A) 3D-rendered sprites [default]; (B) real-time 3D characters/worlds; (C) painted 2D. | Art director + technical artist | Art spike before M2 | Open |
| `OQ-006` | Confirm English-only launch and font licences Fredoka + Atkinson Hyperlegible; decide later launch languages (if any). | Text layout, font atlases, store metadata and localization budget. | (A) English only [default]; (B) add additional languages such as Spanish or German after launch; verify licences. | Producer + UI artist | M2 | Open |
| `OQ-007` | Confirm Gentle Assist (25% impulse reduction, no star penalty) and Bond benefits (`ASM-020`, `ASM-021`). | Affects fairness, accessibility and star distribution; needs clarity in settings copy. | (A) assist does not disable stars [default]; (B) mark assisted runs separately; (C) assist only on retry. | Designer + accessibility reviewer | Prototype playtest | Open |
| `OQ-008` | Confirm audience age band 12+ / Teen-equivalent and target rating descriptors. | Store listing, privacy/child rules, copy and rating questionnaire. | (A) 12+/Teen [default]; (B) 7+/Everyone 10+ with simplified copy; (C) older. | Producer + legal reviewer | Before store submission | Open |
| `OQ-009` | Choose optional analytics provider (if any) and finalize privacy policy/consent copy; legal review of GDPR/CCPA/COPPA applicability. | Required for store data-safety forms and consent flow; provider must sit behind abstract adapter. | (A) opt-in minimal analytics [default]; (B) zero analytics at launch (local-only stats); provider selected at implementation. | Producer + legal/privacy reviewer | Before beta | Open |
| `OQ-010` | Perform trademark and similarity search for "Wobble Stack", "Wobbleton", Tumble, Grandpa, Huff, Rumble, Skitter, Elder; confirm commissioned-work ownership and AI-content disclosure. | Launch name/characters and store listing could face IP or disclosure issues. | Search and record results; rename if conflict; document licences and disclosures. | Producer + legal reviewer | Before store page | Open |
| `OQ-011` | Run Gate 4 prototype test (5 target players, 3 greybox levels) and record results; current outcome is HOLD. | No prototype exists; cannot claim core fun or pass Gate 4 without evidence. | Build 2-day greybox `TC-PROTO`; test; PASS/REVISE/HOLD/CANCEL. | QA + designer | Before M2 | Open — **blocks Gate 4** |
| `OQ-012` | Validate performance budgets on representative low/mid/high Android, an iOS device and Windows PC (`ASM-017`). | Layered art + 3D-rendered sprites could exceed memory/FPS budgets; budgets currently guesses. | Profile after first vertical slice; adjust resolution, layers, pooling or budgets via DEC. | Lead programmer + QA | Vertical slice / beta | Open — **blocks Gate 6** |
| `OQ-013` | Decide Windows desktop distribution: direct download, Steam, itch.io or other. | Store asset requirements, policy rows, build packaging and marketing. | Direct download [default]; add POL rows before choosing a storefront. | Producer | Before beta | Open |
| `OQ-014` | Define screen-reader scope on mobile (OS screen reader vs in-game accessibility overlay) and verify hit-target measurements on physical devices. | Accessibility acceptance and test plan on devices. | Test with platform screen readers for menus; define gameplay narration; measure with UI Automation tooling. | Accessibility reviewer + programmer | Beta | Open |
| `OQ-015` | Plan launch trailer, screenshot capture setup and store creative budget. | Needed for store pages; store screenshots must be real gameplay. | Capture from beta build; storyboard provided in `release-legal.md`; budget per `ASM-014`. | Producer + marketing | Before store submission | Open |

### 20.5 Risk register (`registers/risk-register.md`)

| RSK ID | Risk | Category | Likelihood | Impact | Early warning | Mitigation / response | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| `RSK-001` | Balance feels like a maths lesson rather than a living-world rescue; players cannot read why the deck tilts. | Design / fun | 4 | 5 | Prototype players ask "what am I supposed to do?"; cannot predict event; rely on guessing. | Tilt Dial with forecast ghost; concrete weight/leverage wording, not formulas in play; test LVL-01-01/03 first; iterate visual cues before content scale. | Game designer | Active |
| `RSK-002` | Walker Mood/Frightened feels like random punishment, making experimentation scary. | Design / fairness | 3 | 4 | Players stop experimenting after warning; describe Walker as "mean"/"unfair"; retries spike. | No permanent loss; deterministic telegraphed modifiers only; 3.0 s safe recovery; retry resets Calm; Gentle Assist; playtest low-skill testers. | Designer | Active |
| `RSK-003` | 3D-rendered sprite production is slow or inconsistent across 5 Walkers, 4 worlds and 6 pose sets. | Art / production | 4 | 4 | Art spike misses >20% of planned poses; silhouettes drift; per-asset rework >2 passes. | Shared character sheet/rig template; 1-world + 2-character art spike before M2; batch prompts in `asset-engine.md`; strict 5-adjective style anchor. | Art director | Active |
| `RSK-004` | 24 levels are unsolvable, ambiguous or too slow; difficulty spikes. | Content / QA | 3 | 4 | Validator rejection rate >20%; first-try success outside target; average level time >4.5 min. | `wobble-level/1` schema + canonical solution replay; 8 sample-level validation; relief levels after ramps; playtest before scaling; adjust level data. | Level designer + QA | Active |
| `RSK-005` | Tutorial and Tilt Dial overload new players; first-10 dropout. | Onboarding | 3 | 4 | <4/5 understand goal unaided in prototype; skip rate high; session ends in LVL-01-01. | One idea per level; safe tutorial without failure; visual + audio + sound-off coaching; optional replay; test with 5. | Designer + UX | Active |
| `RSK-006` | Layered 2.5D giants plus VFX miss 30 FPS / memory budgets on low-end mobile. | Technical / performance | 4 | 4 | Prototype/vertical slice below 30 FPS on low-end Android; memory warning; long load/retry. | 4-layer cap; sprite atlasing/compression; pooling; VFX particle caps; profile early (`OQ-012`); reduce background layers/VFX before cutting gameplay. | Lead programmer | Active |
| `RSK-007` | Deterministic balance, animations, undo, events and mood drift out of sync; soft locks or contradictory hints. | Technical / QA | 3 | 4 | Repeat-run hash mismatch; hint step disagrees with validator; undo leaves event/mood state wrong. | Single domain snapshot as source of truth; fixed-step logic; canonical solution replay; 100-run determinism tests; animation always settles to domain state. | Lead programmer | Active |
| `RSK-008` | Scope too large for 4–6 person team (24 levels × 5 Walkers × tools × story × accessibility). | Production | 4 | 4 | Vertical slice slips >3 weeks; content throughput <2 levels/week; asset backlog grows. | MVP cut list and priority order; 3-level prototype first; reuse tooling/prompts; level templates and kit-bashing; trim levels via Decision Log if needed. | Producer | Active |
| `RSK-009` | Story beats interrupt play or feel heavy/preachy. | Narrative / pacing | 2 | 3 | Players skip most beats; playtest says story is "in the way". | Max 2 short lines; skippable + replay in Walker Log; place key beats after payoff; keep level closure warm; test pacing in Round 2. | Narrative designer | Active |
| `RSK-010` | Accessibility gaps: small targets, colour-only signals, motion sickness or sound-only cues. | Accessibility / ethics | 3 | 4 | Contrast/target audit fails; muted/reduced-motion/keyboard run blocked; testers report discomfort. | 3-signal Tilt Dial; reduced-motion table for every ANM; sound-off substitute for every SFX; 150% text; 48 dp targets; full-mode passes in QA. | Accessibility reviewer | Active |
| `RSK-011` | Save corruption or data loss (progress, Pins, Bond, consent/settings) after crash/OS kill. | Technical / persistence | 2 | 5 | Load falls back to backup; write failure logs; migration error. | Atomic temp+replace, backup, schema version, migration tests, debounce; in-room state not persisted; fail dialog never deletes readable save. | Lead programmer | Active |
| `RSK-012` | Store rejection, age-rating issue or policy change (data safety, premium disclosure, AI-content disclosure). | Legal / platform | 2 | 4 | Policy page changes; rating questionnaire flags; privacy form mismatch. | Conservative policy register with owner/review dates; re-check before submission; accurate store copy; privacy inventory; complete licence/AI disclosure. | Producer / legal | Active |
| `RSK-013` | Analytics/consent privacy defect: event fires before consent, PII leaks, or withdrawal fails. | Privacy / ethics | 2 | 5 | Recorder test fails; queue not cleared; logs contain paths/identifiers. | Default off; no-op adapter before consent; snake_case anonymous events only; queue cap 200; withdrawal clears queue; no PII in logs; test every path. | Privacy owner | Active |
| `RSK-014` | Premium story-puzzle underperforms commercially; marketing assets insufficient. | Business | 3 | 4 | Wishlist/trailer interest low; store page CTR low; soft-launch feedback weak. | Differentiated "living giant" hook in first screenshot/trailer; real gameplay capture; clear platform pricing; no fake claims; budget/timing reviewed before launch (`OQ-015`). | Producer | Active |
| `RSK-015` | Asset/licence/IP problem from generated art, fonts or audio; "Wobble Stack" conflicts with existing marks. | Legal / IP | 2 | 4 | Similarity search hit; font licence unclear; audio sounds close to existing work. | Open-licence fonts only (SIL OFL); original briefs/prompts; record source/licence/AI disclosure; trademark search before store page; ownership assignment for contractors. | Producer / legal | Active |

### 20.6 Policy register (`registers/policy-register.md`)

| POL ID | Platform | Rule | Source URL | Date checked | Conservative value used | Owner | Next review date |
|---|---|---|---|---|---|---|---|
| `POL-001` | Google Play | Developer Program Policies (content, privacy, deceptive behaviour, families) | https://play.google/developer-content-policy/ | 2026-12-24 | No ads, no IAP, no personal data; 12+ audience; truthful store listing; verify current platform policy | Producer / legal reviewer | 2027-03-24 and on submission day |
| `POL-002` | Google Play | Target API level requirement for new apps and updates | https://developer.android.com/google/play/requirements/target-sdk | 2026-12-24 | Target the API level currently required by Google Play at build time; minSdk 26 (Android 8.0); verify current platform policy | Unity developer | 2027-03-24 |
| `POL-003` | Apple App Store | App Review Guidelines (safety, performance, business, design, legal/privacy) | https://developer.apple.com/app-store/review/guidelines/ | 2026-12-24 | Complete age rating and app privacy details; no tracking; no ads/IAP; verify current platform policy | Producer / legal reviewer | 2027-03-24 |
| `POL-004` | Google Play + App Store | Age rating questionnaire via IARC | https://www.iarc.cc/ | 2026-12-24 | Answer truthfully (gentle cartoon peril, no violence, no ads, no IAP, no UGC, no data sharing/tracking); expect Teen/12+ equivalent; verify rating outcome | Producer | 2027-03-24 |
| `POL-005` | Google Play | Data safety section requirements | https://support.google.com/googleplay/android-developer/answer/10787469 | 2026-12-24 | Declare optional analytics only (app activity: level progress / hint usage; not linked to user; not shared; encrypted in transit; deletable); no data collected if user declines; verify current platform policy | Producer / legal reviewer | 2027-03-24 |
| `POL-006` | Apple App Store | App privacy details (privacy nutrition label) | https://developer.apple.com/app-store/app-privacy-details/ | 2026-12-24 | "Data Not Linked to You": Usage Data (product interaction) optional, not used for tracking; no ATT prompt; verify current platform policy | Producer / legal reviewer | 2027-03-24 |
| `POL-007` | Google Play | Store listing requirements (assets and metadata) | https://support.google.com/googleplay/android-developer/answer/9866151 | 2026-12-24 | Provide icon 512×512, feature graphic 1024×500, ≥2 phone screenshots (plan: 6), short/long description within current limits; verify current platform policy | Producer / artist | 2027-03-24 and on submission day |
| `POL-008` | Apple App Store | Product page asset requirements (screenshots, icon, previews) | https://developer.apple.com/app-store/product-page/ | 2026-12-24 | Provide screenshots for currently required device sizes (captured from release build), 1024×1024 icon, optional app preview; verify current platform policy | Producer / artist | 2027-03-24 and on submission day |
| `POL-009` | ESRB | Rating categories and content descriptors | https://www.esrb.org/ratings-guide/ | 2026-12-24 | Use IARC questionnaire for digital storefronts; family-safe content descriptors (no violence, no gambling, no ads, no IAP); verify | Producer | 2027-03-24 |
| `POL-010` | PEGI | Age rating categories | https://pegi.info/ | 2026-12-24 | IARC PEGI questionnaire; expect PEGI 7/12 (ASM); verify outcome | Producer | 2027-03-24 |

### 20.7 Other registers (counts; files authoritative)
- `registers/id-registry.md` — **766 unique IDs** across registers, story, screens, levels, characters, objects/mechanics/controls, bonds, analytics, haptics, assets, animations, SFX, music, store, tests.
- `registers/traceability.csv` — **657 rows** linking REQ/test and entity families to design/system/component/asset/test/status/evidence.
- `ethics-audit.md` — `ETH-001..034`; `reward-map.md` — `DM-001..022`; `analytics-privacy.md` — `ANL-001..025`; `levels.md`/JSON — 24 levels (8 samples); `narrative.md` — `STB-001..028` + `EPI-001..003`.

## 21. Traceability summary

`registers/traceability.csv` columns: `entity_type, entity_id, requirement_id, design_id, system_id, component_id, asset_or_data_id, test_id, status, evidence`.

- **Depth:** Standard — every requirement and test plus entity families traced; all 32 REQ, 130 TC and families resolve in the validator.
- **Coverage:** 657 rows = 172 test–requirement link rows (from 130 tests; some tests link multiple requirements) + 28 story beats + 3 epilogues + 17 screens + 24 levels + 15 bonds + 25 analytics events + 10 policies + 22 reward rows + 34 ethics rows + 7 haptics + 51 assets + 2 fonts + 140 animations + 91 SFX + 8 music cues + 8 store assets. Every row has non-empty design/system/component/asset-or-data IDs and a valid test ID.
- **Status vocabulary:** `Specified — not run` for tests; `Specified`/`Specified — sample fixture`/`Specified — production authoring` for content; `Specified — not produced` for assets; `Recorded — verify at build` for policies; `PASS at design — build re-audit HOLD` for ethics; `Source only — licence proof HOLD` for fonts.
- **Sample row (illustrative):** `test, TC-GP-008, REQ-006, mechanics.md §3.1-3.2; levels.md §3, GAME-BALANCE-01 / GAME-PROGRESS-01, GoalEvaluator, StarEvaluator, SCR-WIN-01, AST-UI-010; ANM-UI-040/041, TC-GP-008, Specified — not run, test-notes.md §2`.
- **Validation:** `python tools/validate_package.py` fails on any unknown test/requirement reference, missing link field, untraced REQ/TC/family or invalid sample level; current run **PASS**.

## 22. Final self-check

### 22.1 Gate check
- **Gate 1 — Understand:** PASS at design — profile, classification axes, falsifiable hypothesis, must-be-fun, design/tech risks, smallest prototype, module statuses, assumptions/questions visible.
- **Gate 2 — Reuse audit:** PASS — workspace/org inspected 2026-12-24; 19 candidates with decisions/evidence/limitations/tests; no invented component; NEW/EXTEND rationale.
- **Gate 3 — Design:** PASS at design — only active modules specified; every mechanic has rules/states/feedback/edge cases/Psych Rationale; requirements atomic/measurable/testable; active module acceptance satisfied at design; no ethics violation.
- **Gate 4 — Prototype:** **HOLD — awaiting prototype test results** — scope/protocol/tasks/measures/placeholders defined; no build/playtest exists; `OQ-011`.
- **Gate 5 — Production plan/traceability:** PASS at design — implementation plan, milestones, traceability, entity IDs resolve, missing links fixed before Checkpoint 2.
- **Gate 6 — Release:** **HOLD — verification pending** — no build/device/accessibility/legal/IP/store evidence; design package complete, no release claim.

### 22.2 Deliverable & consistency checklist
- [x] Output root `wobble-stack/.docs/gameplan/` recorded in `PROGRESS.md`; no save-location question asked; existing Laser Escape package untouched; dedicated private repo `WaterWheelSite/wobble-stack` created 2026-12-24.
- [x] One-go mode: Checkpoints 1–3 completed in one run, no `"continue"` pause; prototype/release recorded honestly as HOLD.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`; no empty placeholder files.
- [x] All 23 skill catalog modules considered (20 ACTIVE, 3 N/A with reason, 0 blocked).
- [x] Active module files exist with acceptance checklists and compliance notes; skill references exist per the skill map; no rule/number duplicated across owners without reference.
- [x] Registers current: REQ 32, ASM 24, DEC 17, OQ 15, RSK 15, POL 10, ETH 34 (0 open FIX), DM 22, TC 130, ID 766, trace 657.
- [x] Traceability meets Standard level; every REQ and TC and entity family resolves; sample JSON torque/stars validated.
- [x] `GAME-DESIGN.md` is complete master doc (22 sections, snapshots, self-check); `asset-engine.md` exists with **539 prompts, zero missing, PASS — zero missing prompts**; 2 fonts + 7 captures source-only.
- [x] 3-tier/5-step reward ladder, sound-off substitutes, reduced-motion alternatives and non-colour backups present.
- [x] No paid randomness, gambling look-alike, paywall, ads/IAP, guilt/shame copy, fake urgency, notifications, daily loop or currency invented; free hints/assist; clear stopping points.
- [x] Design validator `python tools/validate_package.py` passes (2026-12-24).
- [ ] Unity project/build, EditMode/PlayMode tests, 24-level engine validation, asset generation, device/performance/soak, accessibility device passes, playtests, legal/privacy/trademark sign-off, age rating, store submission, human milestone sign-offs — **HOLD / not done** (`OQ-005/009/010/011/012/013/014/015`).

### 22.3 Open counts at handoff

| Register | Open count | Blocking notes |
|---|---|---|
| `ASM` | 24 default assumptions | Confirm/validate via `OQ-001..008/012`; all have owners by role |
| `DEC` | 17 recorded | `DEC-001..017`; no conflicting decisions open |
| `OQ` | 15 open | `OQ-011` blocks Gate 4; `OQ-012` blocks Gate 6; `OQ-009` blocks privacy/beta; `OQ-010` blocks store page |
| `POL` | 10 recorded, verify at build | Next review 2027-03-24 + submission day |
| `RSK` | 15 active | Owners by role; early-warning/mitigation set |
| `ETH` | 0 open FIX; 34 PASS at design | Build/copy re-audit HOLD |

### 22.4 Exact next actions with owners
1. **Producer + design lead (M0):** review/confirm `ASM-001..024` and `OQ-001..008`, assign human owners in `release-legal.md` §2.7, sign build-start gate.
2. **Lead programmer + designer (M1, next 2 days effort):** bootstrap Unity 6000.3 LTS project from `technical-plan.md`, build 3-level greybox prototype with `TEMP-ASSET-*` and pure torque/event/Mood domain, run EditMode checks and package validator.
3. **QA + designer (Round 1 immediately after):** recruit 5 consented target players (≥2 accessibility/low-skill), run `test-notes.md` §6 T1–T6, record measures/notes without personal data, set Gate 4 to PASS/REVISE/CANCEL; fix and retest if thresholds fail (`OQ-011`).
4. **Art director + technical artist (parallel with M1):** 1-day art spike Tumble/Grandpa/Grandpa world/HUD/primary button in actual camera; validate pipeline/scale/performance before full asset production (`OQ-005`).
5. **Producer + legal (parallel):** engage legal/privacy (`OQ-009`), trademark/similarity search (`OQ-010`), font/generator/AI/commission proof collection; confirm platform/business/team/budget (`OQ-001/002/003`).
6. **Lead programmer + QA (M2/beta):** validate performance budgets on real device matrix (`OQ-012`), accessibility/flash/screen-reader/150% passes, save fault injection, consent recorder tests, final 24-level validation, store real captures; then clear Gate 6 checklist before any release claim.

### 22.5 Final handoff statement
This repository contains a **complete Standard-preset design and implementation plan** for Wobble Stack: 22 package files + 8 registers + asset register + 8 sample JSON + reproducible Python generators/validator, with **539 standalone generation prompts** and **130 concrete test cases**. It is **not** a Unity project, playable build, generated asset pack, or approved release. Gate 4 remains **HOLD — awaiting prototype test results**; Gate 6 remains **HOLD — verification pending**. Human review and measured evidence are required before production or launch.
