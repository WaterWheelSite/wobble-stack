# Module Activation Report — Wobble Stack

- Preset: **Standard** (`ASM-001`; no preset named by user; default rule in `references/classification-and-module-routing.md` §2; one-go mode `DEC-001`).
- Classification summary: puzzle + adventure/narrative · level sessions grouped by chapter · 4 chapters × 6 handcrafted levels (24) · **2.5D** side-view · 3D-rendered sprites on layered 2D sets · character-led linear narrative · layered complexity · Android/iOS landscape first + Windows desktop · premium one-time purchase (`ASM-002`, `ASM-003`).
- Experience Hypothesis: see `profile.md` §Experience Hypothesis.
- Active module count: **20** / NOT APPLICABLE: **3** / BLOCKED: **0**.

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`. Every catalog module is considered; no module is silently omitted.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core. Gate 1 profile, separate classification axes and falsifiable Experience Hypothesis. | User brief; org/workspace inspection | `profile.md` | Gate 1 pass; review |
| Mechanics and interaction | ACTIVE | Core. Carry/place/stack, torque rules, Tilt Dial, Walker events, tools, tutorial, hints, undo, fail/retry, Mood and Bond. | `profile.md`, `ASM-008..012` | `mechanics.md` | Module criteria + Gate 3 + prototype Gate 4 |
| UI and screens | ACTIVE | Core. Title/menu, Walker Trail map, pre-level brief, HUD, pause, win, fail, hint, Walker Log, settings, consent, credits, story replay, tutorial coach, errors, quit. | `mechanics.md`, `art-assets.md`, `animation-audio.md` | `screens-and-ui.md` | Module criteria; layout/back/debounce tested in build |
| Player experience | ACTIVE | Always-loaded reference. Needs served, player promise, loop layers and Psych Rationale per mechanic. | User brief | Profile needs section; rationale in `mechanics.md` and modules | Review |
| Prototype and validation | ACTIVE | Always-loaded reference. Gates 1–6, 5-player prototype pass test, P0/P1 definitions. | `test-notes.md` | Gate outcomes in `PROGRESS.md`, `test-notes.md` | Gate 4 HOLD until tested |
| Reuse audit | ACTIVE | Always-loaded reference. Inspect project/org for components; all runtime systems and art have no reusable evidence. | Org + workspace inspection 2026-12-24 | `reuse-register.csv` | Gate 2 pass |
| Technical architecture | ACTIVE | Core. Unity 6000.3 LTS + URP 2D, deterministic balance simulation, data-driven levels, save/load, budgets, builds. | `mechanics.md`, `simulation.md`, `references/unity-production-standards.md` | `technical-plan.md` | Module criteria; build/budgets HOLD |
| Art and asset pipeline | ACTIVE | Core. 2.5D look, 3D-rendered sprite pipeline, four world kits with 4 layers, character/object/UI/VFX inventory, asset register. | `profile.md`, `ASM-007`, `DEC-005` | `art-assets.md`, `data/asset-register.csv` | Module criteria; art review HOLD |
| QA and playtesting | ACTIVE | Core. Test cases for simulation, controls, levels, UI, save, accessibility, analytics, performance; prototype protocol. | `registers/requirements.md` | `test-notes.md` | Coverage per Standard; runs HOLD |
| Accessibility and localization | ACTIVE | Core / ethics rule 13. Colourblind-safe Tilt Dial, sound-off play, reduced motion, 150% text, keyboard/focus, 48 dp targets, English launch workflow. | `references/ethics.md` rule 13 | `accessibility-localization.md` | Measurable criteria; device tests HOLD |
| Ethics | ACTIVE | Always-loaded. Standard preset requires full `EQ-01..EQ-21` audit and Thank You Test. | All design files | `ethics-audit.md` | All rows PASS at design; re-audit on feature/copy change |
| Game feel and reward | ACTIVE | Always-loaded. Feedback ladder, 5-step colour/pitch combo, reward map for actions, insight, steady-hold, milestone and retry comfort. | `mechanics.md` | `reward-map.md` | Every key moment has a `DM` row + reduced-motion version |
| Level and content design | ACTIVE | Handcrafted levels across 4 chapters; difficulty curve; 8 full sample levels; `wobble-level/1` schema; 24-level launch map. | `mechanics.md`, `ASM-005` | `levels.md`, `data/levels/*.json` | Standard sample count 5–10 → 8; solver checks HOLD |
| Narrative and world | ACTIVE | Story-driven brief: Tumble, Grandpa, Walkers, 4 chapters, mystery, Long Step ending. | User brief, `DEC-011`, `DEC-012` | `narrative.md` | Module criteria |
| Progression and economy | ACTIVE (progression only) | Linear chapter unlocks, Bond 0–3, 72 Hearth Pins, Walker Log; **no currency, shop, upgrades, ads or economy sink**. | `levels.md`, `narrative.md` | `economy.md` | Unlock and balance tables; no simulator required (no economy) |
| Simulation and systems | ACTIVE | Core balance, stack sway, scheduled Walker events, Mood response, tool effects and deterministic update order. | `mechanics.md`, `ASM-009..011` | `simulation.md` | Module criteria; scenario expected ranges |
| AI and procedural systems | NOT APPLICABLE | All 24 levels are handcrafted, Walker events are authored schedules (not AI), and there is no procedural generation or adaptive opponent. | — | `ai-procedural.md` — N/A | — |
| Animation and audio | ACTIVE | Character, Walker, object, UI state, ambient layer, tutorial, combo, win/fail motion; SFX, adaptive music, mix, haptics, sound-off substitutes. | `mechanics.md`, `art-assets.md` | `animation-audio.md` | Module criteria; sheets/audio checked in build |
| Monetization and live ops | NOT APPLICABLE | Assumed premium one-time purchase (`ASM-003`, `DEC-006`): no ads, IAP, subscriptions, events or live ops. Activate only if business model changes (`OQ-001`). | `OQ-001` | `monetization.md` — N/A | — |
| Retention | NOT APPLICABLE | Premium story-puzzle with a clean ending; no daily loop, streaks, events or notifications requested or designed (`DEC-006`). Level/chapter closure is owned by `game-feel-and-reward.md` and `mechanics.md`. | — | `retention.md` — N/A | — |
| Analytics and privacy | ACTIVE | Standard preset with optional, opt-in, privacy-minimal funnel analytics gated by consent; default off; no PII; reject = accept. | `REQ-029`, ethics rule 14 | `analytics-privacy.md` | Module criteria; recorder-adapter tests HOLD |
| Release and legal | ACTIVE | Standard checklist: policy register, store copy/assets, age rating, privacy, licence register, IP check, production plan, risks, post-launch plan. | All modules | `release-legal.md` | Module criteria; legal/IP sign-off HOLD |
| Asset prompts | ACTIVE | Core, mandatory for every preset: every generated visual, animation, SFX variant, music layer and store asset gets its own standalone prompt; fonts are source-only. | `art-assets.md`, `animation-audio.md`, `screens-and-ui.md` | `asset-engine.md` | Coverage audit: zero missing prompts |

Notes:
- Multiplayer / networking / social competition: not requested; no network module exists in this skill; no networking is designed.
- `BLOCKED`: none at Gate 1/3. Prototype test (`OQ-011`), device budgets (`OQ-012`) and legal/IP review (`OQ-010`) are evidence holds, not design blockers.
- If platform or business model changes, re-run routing: ads/IAP/live ops would activate Monetization (`modules/monetization-and-live-ops.md`); daily return design would activate Retention; iOS/Android-specific policy remains active under Release and legal.
- `NOT APPLICABLE` reasons above are repeated in `deliverable-manifest.md` and `GAME-DESIGN.md`.
