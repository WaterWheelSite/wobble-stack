# Game Profile — Wobble Stack: The City That Never Stood Still

Schema: `schemas/game-profile.schema.json` · Profile version: 1.0 (Gate 1) · Date: 2026-12-24
Status: design baseline complete; assumptions await confirmation (`ASM-001..ASM-024`) and prototype evidence (`OQ-011`).

## Identity
- Working title: **Wobble Stack — The City That Never Stood Still**
- Repository: `WaterWheelSite/wobble-stack` (private, created 2026-12-24; `DEC-002`). No prior `wobble-stack` repo existed in the organization (checked 2026-12-24, `FACT-PROJECT`).
- Output root: `C:\Work\Game-dev\wobble-stack\.docs\gameplan\` (`DEC-002`).
- Source material: user brief "Wobble Stack — The City That Never Stood Still" (`FACT-USER`, 2026-12-24). No other source material supplied.
- One-line concept: A 2.5D side-scrolling story-driven puzzle adventure in which Tumble, a tiny caretaker living on the back of an ancient mechanical Walker named Grandpa, carries, stacks and counterbalances objects to keep living villages steady while the Walkers slowly fall asleep.

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)
- Primary player types: **mastery seeker** (reading weight, leverage and a living Walker's next move to find the steady arrangement) and **explorer** (discovering why the Walkers are falling asleep and what each giant carries).
- Secondary player types: **builder** (stacking crates, platforms and counterweights into a working structure), **relaxer** (tactile, untimed-by-default puzzles with gentle failure recovery) and **narrative-immersed player** (relationship with Tumble and the Walkers).
- Top three needs served:
  1. **Competence** — fair, deterministic weight-and-leverage puzzles whose "aha" belongs to the player (Research: self-determination; Heuristic: flow/sawtooth difficulty).
  2. **Relatedness / care** — Walkers visibly respond to how Tumble treats their world; steady play earns cooperation and warmer reactions (Limited/Heuristic: narrative transportation, ownership).
  3. **Curiosity / awe** — giant living environments, miniature villages and a four-chapter mystery about the Walkers' long march (Limited/Heuristic: curiosity gap).
- Needs intentionally not targeted: social comparison, competitive urgency, daily streaks, FOMO, paid status, gambling-style reward, speed pressure.
- Why this player chooses this game: it is not another block stacker. The structure being balanced is **alive** — it steps, sneezes, rolls and banks, telegraphs its mood, and reacts to whether the player steadies it. The same object move does puzzle work and relationship work.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because each puzzle gave them a fair, readable 'aha', the giant they helped felt like a character rather than a hazard, and they could stop after any level with nothing lost and no pressure to spend or hurry."* (Re-checked in `ethics-audit.md`.)

### Core experience
- Player fantasy: You are Tumble, a pocket-sized creature who can feel weight-lines. You are the one who keeps a whole moving city from sliding off the back of a giant — and the one who notices the giants are going to sleep.
- Player promise: *"Every object weighs something. Every step changes everything. Keep the giant — and everyone on it — standing."*
- Core action: Walk, hop, carry, place, stack, secure and trigger objects on the deck of a living Walker while reading the Tilt Dial and the Walker's telegraphed moves.
- Core rule (`ASM-009`; full rules in `mechanics.md`): Net torque is `T = T_fixed + Σ m_i·(x_i − p) + T_sway`, measured in **stone-steps (st·sp)**. `|T| ≤ T_safe` is safe. Tilt is `θ = 22°·clamp(T / (2.5·T_safe), −1, 1)`; a Tip-Out occurs when `|T| ≥ 2.5·T_safe` continuously for 1.2 s.
- Core loop: **Read** the deck, homes, Tilt Dial and the Walker's next telegraphed event → **Plan** which weight must move where (and whether to stack, rope, damp or ride) → **Act** — carry/place/stack/secure/trigger/ring → **System responds** — torque, stability band, Walker motion and mood update deterministically → **Feedback** — Tilt Dial, deck lean, object slide, Walker expression, sound → **Consequence** — homes steady, goals complete, final 2.0 s still-hold begins → **Next decision** — collect optional Hearth Pins, steady for three stars, or ride the completed level to its story beat and map.
- Win condition: All level goals are complete (reach the Beacon, ring required Waker Chimes, clear required Drowse nodes) and `|T| ≤ T_safe` holds continuously for `hold_ms = 2000 ms` while the Walker keeps moving. Stars: 1 = complete; 2 = complete + all 3 Hearth Pins; 3 = 2 stars + a **centered finish** (`|T| ≤ 0.5·T_safe` at completion) with no warning during the 2.0 s hold (`ASM-012`, `DEC-017`). Stars never gate story progress.
- Fail condition: A **Tip-Out** — `|T| ≥ 2.5·T_safe` continuously for 1.2 s. Tumble leaving the deck is not a fail: the Walker catches Tumble after 0.4 s and returns them to the last grounded spot. Tutorial LVL-01-01 disables Tip-Out. Failure resets the level entry state and Mood to Calm; no persistent progress or Bond is lost. (`DEC-008`)
- Session length (target): 10–20 minutes = 2–4 levels plus one story beat (`ASM-006`); single level 2–4 minutes; full play-through 24 levels + story ≈ 95–120 minutes (`ASM-006`).
- Intended emotional experience: gentle curiosity → tactile focus → mild tension as the Walker winds up → the "aha" of the right counterweight → pride and warmth as the village steadies and the Walker relaxes → quiet anticipation for the next giant.
- Natural stopping point: after every level's Walker-complete beat and summary, and after every chapter's closing story beat. Save happens on completion; no timers or daily obligations exist.

### Play layers
| Layer | Timescale | Player goal | Core action | Feedback / reward | Psych rationale |
|---|---|---|---|---|---|
| Micro | 0.1–3 s | Feel weight and control | Pick up, carry, place, stack, secure | Snap tick, Tilt Dial needle shift, deck lean, Walker glance | Competence; immediate causal feedback (Heuristic) |
| Level | 2–4 min | Steady the Walker and finish goals | Read forecast, shift weight, hold steady 2 s | Goal chime, colour-combo peak, stars, Walker relief | Competence + relatedness; peak-end (Heuristic) |
| Session | 10–20 min | Finish 2–4 levels and a story beat | Choose next level on the Walker Trail | Story journal entry, next Walker preview, clean summary | Autonomy + closure (Limited) |
| Daily | Not applicable | `N/A — no daily loop, streak, daily puzzle or notification` | — | — | Deliberately excluded (`DEC-006`) |
| Long-term | ~2 h + mastery | Carry the caravan to the Long Step; collect all Pins | Complete chapters, collect Hearth Pins, raise Bonds | New Walker, world restoration, Walker Log, final epilogue variants | Ownership + relatedness (Limited/Heuristic) |

## Classification (separate axes)

| Axis | Choice |
|---|---|
| Experience / genre | puzzle (primary), adventure and narrative (secondary) |
| Session model | level session (2–4 min levels, grouped into chapters) |
| Content structure | 4 chapters × 6 handcrafted levels = 24 levels, plus story beats and optional Pins (`ASM-005`) |
| Dimension | 2.5D — 3D-rendered sprites on layered 2D gameplay sets (`DEC-005`) |
| Camera | side-scrolling side view with orthographic-equivalent framing and gentle cinematic moves |
| Art style / representation | stylised toy-storybook clockwork; 3D-rendered sprites, layered painted backgrounds, faux depth |
| Interaction | direct character movement, carry/place/stack, contextual interact, rope/spring/platform tools |
| Narrative | character-led, linear with a single canon ending and Bond-variant epilogue lines |
| Complexity | layered (weight + leverage + stack + living-Walker timing) |
| Platform and input | Android/iOS landscape first + Windows desktop secondary; touch, mouse + keyboard, gamepad (`ASM-002`) |
| Business model | premium one-time purchase; no ads, IAP, subscription, live ops or notifications (`ASM-003`, `DEC-006`) |
| Production scale | small (Standard preset, 4–6 person team assumption `ASM-004`) |
| Audience | curious puzzle-adventure players aged 12+; family-friendly visuals and copy (`ASM-023`) |

## Audience and constraints
- Intended audience / age band: 12+ / Teen-equivalent (`ASM-023`); accessible to younger puzzle players with guardian co-play; no gore, no death, no scary imagery, no shame copy.
- Age / safety considerations: gentle peril only (a tilting village, caught objects); Walkers never die; fail copy is reassuring; no external links, ads, purchases or UGC; data collection is opt-in and minimal (`DEC-006`, `REQ-029`).
- Accessibility needs: full touch/keyboard/gamepad play; colourblind-safe 3-signal Tilt Dial; sound-off playthrough; reduced-motion mode; 150% text; ≥48 dp targets; captions for story and event cues; Gentle Assist (`REQ-028`, `ASM-020`).
- Team / skills (assumed `ASM-004`): 1 designer/producer, 2 Unity developers, 1 technical artist/3D-to-sprite artist, 1 UI/2D artist (shared), 1 audio designer (contract), QA shared; 4–6 people.
- Time / budget constraints (assumed `ASM-004`, `ASM-014`): ~9 months to launch; prototype in 2 days of effort; budget band $120k–$220k equivalent excluding store fees and external legal review; verify with vendors.
- Technical constraints: Unity 6000.3 LTS, URP 2D Renderer, deterministic custom balance system (no Unity physics for outcomes), offline-first local saves, landscape mobile, no server or account (`ASM-007`, `ASM-019`, `DEC-003`).
- Reuse opportunities: no runtime code or art library exists in the organization or workspace (`FACT-PROJECT`). Organization build/release tooling and Balance Beam documentation-validator patterns are reusable/adaptable; all gameplay, content and art are `NEW` (`reuse-register.csv`).

## Experience Hypothesis
"For curious puzzle-adventure players aged 12+ who enjoy tactile physics and warm stories, **Wobble Stack** delivers the feeling of being a tiny caretaker keeping a living city steady on a giant's back, through carrying, stacking and counterbalancing objects while reading a living Walker's telegraphed moves and moods, and **succeeds if**, in a 5-target-player prototype playtest of LVL-01-01, LVL-01-03 and LVL-02-01, at least 4 of 5 understand the balance goal unaided, at least 4 of 5 can predict a telegraphed Walker event using the Tilt Dial forecast, at least 4 of 5 want to play the next level, median enjoyment is at least 4/5, median fairness is at least 4/5, and there are zero crashes or P0 blockers." (`ASM` thresholds owned by `references/quality-gates-and-validation.md`.)

## Risks and unknowns
- The one thing that must be fun: **feeling a giant's next movement through the Tilt Dial and turning a small object move into a big "the whole world just settled" release** (`ASM`). Tested first in LVL-01-03 and LVL-02-01.
- Largest design risk: the balance model reads as a maths lesson rather than a living-world rescue, or the Walker's mood makes the player feel punished for experimenting (`RSK-001`, `RSK-002`).
- Largest technical risk: presentation of layered 2.5D moving giants with deterministic balance, at 60 fps on low-end mobile, while keeping event timing, undo and save state coherent (`RSK-006`, `RSK-007`).
- Assumptions (`ASM-001..ASM-024`): Standard preset; mobile + desktop; premium; 12+; 24 levels; 6-character cast; 3D-rendered sprite pipeline; physics constants; English-only; asset counts. See `registers/assumptions.md`.
- Open questions (`OQ-001..OQ-015`): confirmation of platform/business/team/scope; prototype validation of constants; visual pipeline; analytics provider/legal review; trademark; prototype result. See `registers/open-questions.md`.

## Smallest prototype
- Smallest prototype that tests the fun and the two risks: **3 greybox levels in Unity** (LVL-01-01 "One Wobbly Step", LVL-01-03 "Step by Step", LVL-02-01 "Hay-Fever Hamlet") with Tumble movement, carry/place/stack, rope, Tilt Dial with forecast, one Walker event per level, fail/retry, hint, and `TEMP-ASSET-*` shapes. It tests weight reading, leverage, stacking, telegraph readability and mood feedback; it does not test later tools or final art.
- Success criteria (`references/quality-gates-and-validation.md` Gate 4, `ASM`): 5 target players; ≥4/5 understand the goal unaided; ≥4/5 want to play more; median enjoyment ≥4/5; median fairness ≥4/5; zero crashes/P0 blockers; plus task checks for predicting an event and explaining why the deck settled.
- Test method: 5 target players matching the Player Needs Profile (at least 2 accessibility or low-skill testers); think-aloud observed sessions; tasks, measures and consent per `test-notes.md` §6; notes stored without personal data. If thresholds fail, record `REVISE`, fix and retest with at least 3 new/returning testers.
