# Release, Legal and Production — Wobble Stack

Owner module: `modules/release-and-legal.md` (Standard preset: checklist-level release, production and legal package). Platform policy rows live in `registers/policy-register.md`; ethics in `ethics-audit.md`; risks in `registers/risk-register.md`; asset specs in `asset-engine.md`; tests in `test-notes.md`. Everything in this file is a **design/plan baseline**; legal, trademark, rating, licence-proof and store sign-offs are **HOLD** until performed by the responsible humans (`OQ-009`, `OQ-010`, `OQ-015`).

## 1. Policy register summary

Owned by `registers/policy-register.md`; all URLs were reachability-checked 2026-12-24 and limits are conservative ("verify current platform policy" at build). Summary for release planning:

| POL ID | Platform | Rule | Conservative value used | Owner | Next review |
|---|---|---|---|---|---|
| `POL-001` | Google Play | Developer Program Policies | No ads/IAP/personal data; 12+; truthful listing; verify current | Producer / legal | 2027-03-24 + submission day |
| `POL-002` | Google Play | Target API level | Target current required API; minSdk 26; verify current | Unity developer | 2027-03-24 |
| `POL-003` | Apple App Store | App Review Guidelines | Complete age rating/privacy; no tracking/ads/IAP; verify current | Producer / legal | 2027-03-24 |
| `POL-004` | Google Play + App Store | Age rating via IARC | Truthful gentle-peril questionnaire; expect Teen/12+ equivalent; verify outcome | Producer | 2027-03-24 |
| `POL-005` | Google Play | Data safety | Optional analytics only (app activity, not linked, not shared, encrypted, deletable); none if declined; verify current | Producer / legal | 2027-03-24 |
| `POL-006` | Apple App Store | App privacy details | "Data Not Linked to You": optional Usage Data; no tracking/ATT; verify current | Producer / legal | 2027-03-24 |
| `POL-007` | Google Play | Store listing assets | Icon 512×512, feature 1024×500, ≥2 screenshots (plan 6); verify current limits | Producer / artist | 2027-03-24 + submission day |
| `POL-008` | Apple App Store | Product page assets | Required device screenshots from release build, 1024×1024 icon, optional preview; verify current | Producer / artist | 2027-03-24 + submission day |
| `POL-009` | ESRB | Rating categories/descriptors | Use IARC questionnaire; family-safe, no violence/gambling/ads/IAP; verify | Producer | 2027-03-24 |
| `POL-010` | PEGI | Age rating categories | IARC PEGI questionnaire; expect PEGI 7/12; verify outcome | Producer | 2027-03-24 |

**Desktop distribution:** at launch assumed direct download (`ASM-002`, `OQ-013`); if Steam/itch.io/other storefront is chosen, add its policy rows before submission (store asset requirements, privacy, review, age rating, AI disclosure). No web build is scoped (`N/A`).

## 2. Production plan and scope

### 2.1 MVP scope (launch)

| Area | MVP scope | Out of MVP / cut list |
|---|---|---|
| Core play | 24 levels, 4 chapters, 5 Walker behaviours + Tumble; carry/place/stack, torque model, Tilt Dial + forecast, Rope, Spring, Movable Platform, Drowse Node/Release Valve, Waker Chime, Mood/Bond, still-hold, 1–3 stars, Pins | New tools after launch; endless/sandbox; daily puzzle; multiplayer; combat; procedural levels |
| Content | 28 story beats + 3 Bond-variant epilogue lines; 72 Hearth Pins; 5 world kits × 4 layers + deck; 6 characters | Voice-over; animated cutscenes beyond 2D story cards/milestone cards; extra Walkers (Huff/Rumble/Skitter/Elder cover all brief examples) |
| Screens | 17 screens/overlays (`SCR-*`) including consent, error, save recovery, Walker Log | Shop, IAP, ads, notifications, daily rewards, parent gate, language screen, rate prompt |
| Accessibility | Colour+pattern+glyph dial, sound-off playthrough, reduced motion, 150% text, high contrast, colour-safe palettes, keyboard/gamepad/touch, haptics toggle, tap-twice hold alternative, free Gentle Assist | Full non-visual gameplay via screen reader (menus/story/HUD status supported; visual targeting limitation recorded `OQ-014`); additional languages; web keyboard focus |
| Platform/business | Android/iOS landscape + Windows desktop; premium one-time purchase; English; offline | Web, consoles, Mac (optional later), subscriptions, paid DLC, cross-save/cloud, accounts |
| Analytics | Optional, default-off, consent-gated, anonymous `ANL-001..025`; local sanitized diagnostics | Ad attribution, crash vendor lock-in, behavioural profiling, A/B service, location/device IDs |
| Launch marketing | Store icon/feature/capsule/trailer thumbnails/social/banner, 6 real screenshots, 15–30 s preview, copy | Large paid UA campaign, influencer contracts, physical merchandise (later if funded) |

**Cut list order if schedule slips (via Decision Log, never silently):** (1) reduce visual variants/ambient layers (keep gameplay/accessibility); (2) trim launch marketing extras (STORE-005/006); (3) reduce non-essential polish animations; (4) only if still over: reduce level count to 20 with 4×5 structure — requires rewriting `levels.md`/`narrative.md`/tests rather than shipping broken levels. **Never cut:** save integrity, consent, accessibility, ethics, 24-level coherence or the 8 sample-level validation.

### 2.2 Definition of done

| Item | Definition of done |
|---|---|
| Feature | Meets its `REQ-*` acceptance criteria; code reviewed; automated tests exist/pass (or documented manual where human judgment); offline/failure behaviour verified; accessibility & sound-off paths checked; no P0/P1 defects; traceability updated. |
| Level | Passes `wobble-level/1` validator + canonical replay; human play with/without hints; all 3 Pins reachable; 3★ achievable without assist; target time within ±40%; no soft lock; tutorial/reminder chips correct; JSON committed; tested on touch + keyboard. |
| Screen | Matches `screens-and-ui.md` §2; all states; back/focus/debounce/safe-area/150% text; all ANM/SFX/ANL IDs exist; passes layout matrix; no clipped 35%-expansion strings; reviewed against 2.5D look tokens. |
| Asset | Matches `data/asset-register.csv` contract + acceptance check; imported with correct settings; reviewed in camera/contact sheet; source/licence/AI/commission proof recorded; prompt row exists; no `TEMP-ASSET`. |
| Build | Clean tagged commit; Unity pinned version; docs validator + level validator + EditMode + PlayMode smoke pass; 3 classes + desktop smoke pass; sizes/perf within budgets or documented exception; debug menu stripped; store/privacy/licence checklists current; release notes. |

### 2.3 Roles and responsibilities (RACI-style; small team `ASM-004`)

| Role | Responsibilities / deliverables | Approval authority | RACI note |
|---|---|---|---|
| Producer / product owner | Scope, schedule, budget, store/marketing, policy/submission, risk register, decision log, final release sign-off | Final go/no-go, scope cuts, store submission, budget | Accountable for delivery; consults designer/legal on feature/legal risk. |
| Game designer / level designer | Core rules, levels, tutorial, hints, difficulty curve, playtests, analytics decision rules, narrative beats (with narrative designer), balance data | Design baseline, level acceptance, difficulty/assist rules | Responsible for design docs/content; consulted on all features; informed on store/legal. |
| Narrative designer (can be same person/contract) | Story beats, cast voice, localization-ready copy, Walker Log/credits text, epilogue variants | Story/copy sign-off | Responsible for narrative file; consulted on marketing copy. |
| Lead programmer / Unity developer (2) | Architecture, deterministic simulation, input, UI, save, analytics/consent, tooling, builds/CI, performance | Technical baseline, code review, build readiness | Responsible for code/build; accountable for technical risk; consulted on policy/technical store requirements. |
| Technical artist / 3D-to-sprite artist | Blender renders/rigs-to-sheets, world layer composition, VFX, import/atlas budgets, visual consistency | Art asset acceptance for characters/worlds/objects | Responsible for visual production; consulted on performance. |
| UI / 2D artist (shared) | UI sprites/icons/HUD, background paint, store art, layout polish | UI art acceptance | Responsible for UI/world visual assets; consulted on accessibility contrast. |
| Audio designer (contract) | SFX/music composition, mix/loudness, adaptive stems, haptics map validation | Audio acceptance | Responsible for audio pack; consulted on performance/memory. |
| QA / accessibility reviewer (shared) | Test plan, automation/smoke, device matrix, accessibility audit, playtest moderation, evidence storage | QA pass, playtest report, accessibility sign-off | Responsible for test evidence; consulted throughout; informed on store claims. |
| Legal / privacy reviewer (external/contract) | Policy/age-rating/privacy review, licence/AI/commission proof check, IP/trademark assessment, support/incident terms | Legal/privacy sign-off | Consulted at M0/M2/beta/submission; accountable for legal opinion. |
| Marketing / community owner (producer or contract) | Store copy, screenshots/trailer, press kit, review responses, 90-day updates | Store copy/creative approval with producer | Responsible for store creative; consulted on ethics/no-guarantee claims. |

### 2.4 Milestones, deliverables and exit criteria (durations `ASM`; calendar starts after M0 sign-off)

| Milestone | Duration (`ASM`) | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| **M0 — Design baseline sign-off** | 1 week | This package, register review, confirm `ASM-001..024`/`OQ-001..008`, assign human owners, legal/IP kickoff | Producer confirms or updates assumptions; design/technical baseline accepted; no open P0/P1 design gap; build-start gate signed | User/producer review; design owner |
| **M1 — Bootstrap + 2-day greybox prototype** | 1 week bootstrap + 2 days prototype effort | Unity 6000.3 LTS project, packages, placeholder 3 levels (`TEMP-ASSET-*`), torque model, Tilt Dial, 3 events, rope, hint/undo, save stub, test harness | **Gate 4 Round 1:** 5 target players meet pass thresholds (≥4/5 understand, ≥4/5 want more, median enjoy/fair ≥4, select 4/5 event prediction, 0 crashes/P0) or documented `REVISE`+retest; deterministic replay tests pass | M0 sign-off; Unity installed; testers recruited/consented |
| **M2 — Vertical slice** | 4 weeks | Ch1 + Ch2 (12 levels) in near-final 2.5D art/audio; all core tools; tutorial first 10; UI 17 screens; save v1; analytics/consent; accessibility modes; 5 world kits + characters in progress; hint solver; art/audio batches 1–2 | Round 2 playtest pass (§`test-notes.md` §7); performance budgets met on low-end Android + Windows; accessibility core passes; Ch1+Ch2 content validated; traceability updated; Go/No-Go for full production | M1 prototype pass; asset pipeline spike; device matrix available |
| **M3 — Content production** | 12 weeks | Ch3 + Ch4 levels (13–24), all 6 characters animation, full SFX/music, remaining UI/VFX, all 5 worlds, 28 beats, 72 Pins; weekly playable builds; bug burn-down | 24/24 levels validate + human check; all 539 generated asset outputs produced/reviewed or accepted; all active tests implemented; no open P0; P1 burn-down ≥90%; content lock candidate | M2 vertical slice; stable asset/audio pipeline; level production rate ≥2/week |
| **M4 — Beta, playtest and hardening** | 4 weeks | Feature/content lock; device matrix run (low/mid/high Android, iOS, Windows); 30-min soak; accessibility/flash/screen-reader/150% passes; save fault injection; privacy/consent verification; final Round 2/final playtest; store assets/captures; legal/IP/licence review | Zero open P0/P1; performance budgets met; accessibility passes; ethics re-audit all PASS; legal/privacy sign-off; store listing assets ready; Gate 6 checklist complete; go/no-go for soft launch | M3 content lock; devices; legal review; tester cohort |
| **M5 — Soft launch** | 2–4 weeks (`ASM`) | Mobile staged soft launch in English-speaking markets (e.g., Canada, Australia, New Zealand, Singapore/Philippines — confirm store availability and budget); live build monitoring; consented analytics review; support/response process | Decision gate: **Proceed** / **Tune** / **Fix** / **Stop** per §4 criteria; no P0/P1; store rating/funnel within healthy bands or tuning plan recorded | M4 beta exit; store approval; support owner |
| **M6 — Launch** | 2 weeks | Store submissions (Android/iOS), Windows build hosted/chosen storefront, launch copy/trailer/screenshots, press kit, launch checklist, final smoke on store builds | All store approvals; final smoke pass; Day-0 checklist complete; rollback plan live; 90-day monitoring ready | M5 Proceed; final assets; legal sign-off |
| **M7 — Post-launch 90 days** | 90 days | Weeks 1–2 monitor/hotfix; 3–4 tune difficulty from evidence; 5–8 optional U1; 9–12 optional U2 + satisfaction review | P0 hotfixes within 24–48 h; no regression; update each passes smoke; stop/kill switch ready; review responses within 3 business days (`ASM`) | Launch; support capacity; U1/U2 scope only if funded |

Total to launch ≈ **9 months** (`ASM-004`); budget band `ASM-014` ($120k–$220k equivalent excluding store fees/external legal/paid UA).

### 2.5 Work breakdown, pipelines and communication

- **Content pipeline:** design level in `LevelAuthoringTool` → JSON `wobble-level/1` → validator + canonical replay → hint check → human play → test traceability update → commit. Target throughput 2 levels/week per designer (`ASM`); measure after first 4 levels and re-forecast M3.
- **Asset pipeline:** brief from `asset-engine.md` batch → generate/commission → contact sheet review → import camera/phone crop/greyscale review → fix → export/atlas/LFS → licence/AI proof → mark asset register. Batches in `art-assets.md` §6; asset count 539 generated outputs, 2 fonts, 7 captures.
- **Audio pipeline:** brief from `asset-engine.md` batch 3–4 → compose/generate → duration/loudness/loop check → import/mixer → in-engine sound-off/reduced-motion check → licence proof. Contract audio designer weekly review.
- **QA cycle:** daily smoke on latest build; weekly full regression of P0/P1; playtest round at M1/M2/M4; evidence in `qa-runs/`; bug triage P0-P3 daily during production; fixed bugs get a test.
- **Localization:** English keyed table only at launch; string validation on every build; pseudo-localization/150% checks in M2/M4; future languages require translator + in-context QA budget.
- **Communication cadence:** daily async stand-up (15 min), weekly build/review (60 min), bi-weekly milestone risk review (producer + leads), monthly producer budget/scope check, decision log updated when scope/rules change; post-launch weekly metrics + review response.
- **Document change control:** `GAME-DESIGN.md` rebuilt after gate/batch changes; `PROGRESS.md` open counts current; changed IDs/numbers update every occurrence + tests + traceability; new features require Decision Log + ethics/traceability review before implementation.

### 2.6 Budget / cost assumptions (`ASM`, verify with vendors; not quotes)

| Category | Assumption | Band (`ASM`) | Notes |
|---|---|---|---|
| Design / production | Producer-designer 9 months (part-time/full-time blend) | $35k–$60k equivalent | Includes levels, narrative, playtests, production management. |
| Engineering | 2 Unity developers × 9 months | $60k–$110k equivalent | Could be founders' time; reduce if team is owner-operated. |
| Art | Technical artist/3D-to-sprite + UI/2D artist (shared/contract) across M2–M4 | $20k–$40k equivalent | 539 generated outputs; generation/tooling may lower cost; art spike de-risks. |
| Audio | Contract composer/SFX for SFX/music/mix | $4k–$10k equivalent | Original generated/commissioned; no licence fees assumed. |
| Fonts/tools | Fredoka + Atkinson Hyperlegible SIL OFL (free); Unity tier per revenue (verify current terms); Python/Git free | $0–$3k | Verify Unity licensing eligibility; org pipeline internal. |
| Devices / QA | 4–6 test devices/browser-free matrix (low/mid/high Android, iPhone, Windows PC) or cloud device hours; testers/playtest incentives | $2k–$6k | Reuse team devices where possible; no web devices needed. |
| Store fees / services | Google Play registration, Apple Developer annual, desktop hosting, email/support | $0.2k–$1k/yr | Verify current fees `POL`; direct-download hosting + signing certificates. |
| Legal / privacy / IP | Policy/privacy review, trademark search, contractor agreements, AI/commission disclosure review | $3k–$10k | External; `OQ-009`, `OQ-010`; scope to be quoted. |
| Contingency / marketing | 10–15% contingency; optional modest store/launch creative budget | $5k–$20k | No paid UA assumed until organic/trailer response known. |
| **Total band** | | **≈ $120k–$220k equivalent** | Excludes store fees already listed separately? Included small; excludes paid UA and full-time salaries above band; review with producer. |

### 2.7 Build-start gate and sign-off table

Build-start gate: design baseline accepted, `ASM-001..024` reviewed, prototype pass criteria agreed, owners assigned, no open P0/P1 design gap. Any scope change after sign-off goes to Decision Log and re-runs affected requirements/tests.

| Role | Name | Decision | Date | Exceptions (owner) |
|---|---|---|---|---|
| Design/production owner (package author) | AI design agent (Claude) under user one-go instruction | Design package complete; Gates 1–3/5 pass at design; Gates 4/6 HOLD | 2026-12-24 | Prototype/release evidence pending; human review needed. |
| Producer / product owner | Human owner not yet assigned — **HOLD** | Pending review of `ASM-001..024`, budget, scope | — | Assign before M0 exit. |
| Lead programmer | Human owner not yet assigned — **HOLD** | Pending technical review | — | Assign before M1. |
| Art/audio lead | Human owner not yet assigned — **HOLD** | Pending art/audio pipeline review | — | Assign before M2. |
| QA/accessibility | Human owner not yet assigned — **HOLD** | Pending test plan/device matrix review | — | Assign before M1/M2. |
| Legal/privacy reviewer | External reviewer not yet engaged — **HOLD** | Pending policy/privacy/IP/licence review (`OQ-009`, `OQ-010`) | — | Engage before beta. |

## 3. Store and launch assets

### 3.1 Platform store checklist

| Platform | App icon | Feature/cover | Screenshots | Video | Description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Google Play | `STORE-001` 512×512 PNG (verify current `POL-007`) | `STORE-002` 1024×500 PNG | 6 real gameplay captures `SHOT-001..006`, phone landscape, 16:9 + 20:9 safe captures | Optional preview `VIDEO-001` (YouTube-hosted, 15–30 s) | Short + long copy below; English | Puzzle / Adventure; keywords below | IARC questionnaire (expected Teen/12+; verify) | AAB, data safety form (optional analytics), privacy policy URL, content rating, target API per `POL-002`; no ads/IAP declarations; verify current. |
| Apple App Store | `STORE-001` source 1024×1024 PNG (verify `POL-008`) | Uses app icon + screenshots; optional promotional art | 6 real captures for currently required iPhone/iPad sizes (verify) | Optional app preview `VIDEO-001` 15–30 s | Subtitle + description below; English | Puzzle / Adventure | IARC/Apple age rating questionnaire | App privacy label: optional Usage Data not linked, no tracking; no ATT; IAP none; verify current. |
| Windows desktop (direct download; storefront `OQ-013`) | Reuse `AST-ICON-001` `.ico` | `STORE-003` cover 1920×1080, `STORE-006` banner 2560×1200 | 6 real captures 1920×1080 + 2560×1440 options | `VIDEO-001` trailer | Short/long copy + system requirements | Puzzle / Adventure | If storefront chosen, add its `POL` rows first | Build zip/installer ≤800 MB, save path note, privacy/licence page, no storefront-specific claims until chosen; verify. |
| All platforms | Same core creative; no fake awards/reviews/ratings | Real gameplay only in screenshots/trailer | Captions truthful/feature-proving | 15–30 s, hook in first 3 s | No guaranteed retention/revenue/addiction claims; no "best"/"#1" unverified claims | No competitor trademarks in keywords | Content descriptors: gentle cartoon peril/wobble, no violence/blood/language/ads/IAP/UGC | Localized metadata: English only at launch; legal review before submission. |

### 3.2 Complete store/launch asset list

| Asset ID | File name | Dimensions / format | Size limit / notes | Locale variants | Owner |
|---|---|---|---|---|---|
| `STORE-001` | `store_001_icon_512.png` | 512×512 PNG, sRGB, opaque | Verify current store limit; Tumble + wobbling stack readable at 96 px; no text | en (global) | UI artist |
| `STORE-002` | `store_002_feature_1024x500.png` | 1024×500 PNG, sRGB, opaque | Verify `POL-007`; left third calm for store-added text; no baked claims | en | UI artist |
| `STORE-003` | `store_003_cover_1920x1080.png` | 1920×1080 PNG, sRGB, opaque | Desktop/cover/press; title-safe top-center; no text | en | UI artist |
| `STORE-004` | `store_004_trailer_thumb_1280x720.png` | 1280×720 PNG, sRGB, opaque | Preview thumbnail; real feature (Tilt Dial + tilt) depicted, no fake UI | en | UI artist |
| `STORE-005` | `store_005_social_1200x630.png` | 1200×630 PNG, sRGB, opaque | Social/press share card; no text | en | UI artist |
| `STORE-006` | `store_006_banner_2560x1200.png` | 2560×1200 PNG, sRGB, opaque | Store/portal/press hero; all 5 Walkers; no text | en | UI artist |
| `STORE-007` | `store_007_mobile_frame_ch1.png` | 1920×1080 PNG, sRGB | Decorative frame only for real screenshot capture; transparent/empty center; no generated gameplay | en | UI artist |
| `STORE-008` | `store_008_trailer_storyboard.png` | 1920×1080 PNG, sRGB | Internal storyboard (not shipped as screenshot) | en | Producer/artist |
| `SHOT-001..006` | `shot_001_grandpa_dial.png` … `shot_006_elder_long_step.png` | 1920×1080 PNG + required platform sizes/20:9 captures | Captured from release build; no AI/fake gameplay; real UI and real levels | en | QA/artist |
| `VIDEO-001` | `wobble_stack_preview_15-30s.mp4` | 1920×1080 H.264, 24–30 fps, 15–30 s | Captured from release build; edited per storyboard; optional audio/captions; verify current platform length/spec | en | Producer |
| Store text | `store_copy_en.md`, `whats_new_template.md` | Markdown/plain text | Short/long description, bullets, keywords, captions, legal/privacy URLs | en | Producer |

All generated store artwork prompts are in `asset-engine.md` Batch 5; captured screenshots/video are source-only/captured, never AI-generated.

### 3.3 Store copy and metadata (draft; verify limits at submission)

- **Title:** Wobble Stack — The City That Never Stood Still (short title: Wobble Stack)
- **Short description (Google Play, ≤80 chars; verify current limit):** "Keep a living city steady on the back of a giant Walker." (57 characters)
- **Subtitle (App Store, ≤30 chars; verify):** "A city on a giant's back" (24 characters)
- **Long description (English, no guaranteed claims):**
  > Wobbleton isn't built on solid ground. It's built on the backs of giant living Walkers — tortoises, a sleepy mechanical elephant, a nervous clockwork crane, and the ancient Elder — each carrying a tiny village across a slowly fading world.
  >
  > You are Tumble, a pocket-sized caretaker who can feel where weight wants to go. Carry crates, stack bales, brace loose homes and ride platforms to keep each Walker's deck steady as it steps, sneezes, rolls and banks. Read the Tilt Dial, watch the Walker's tell, and find the quiet balance that lets everyone breathe again.
  >
  > Each Walker is a different living puzzle. The world moves under you, the giant reacts to how you treat it, and every solved level reveals a little more of why the Walkers are falling asleep — and what they have been carrying all along.
  >
  > A complete premium story-puzzle: 4 chapters, 24 handcrafted levels, 5 living Walkers, no ads, no in-app purchases, no timers, and unlimited free hints. Play offline, at your own pace, and stop whenever you like. Sometimes even giants need someone to keep them standing.
- **Feature bullets:**
  - 24 handcrafted puzzle levels across 4 story chapters — every puzzle rides on a living Walker.
  - Weight, leverage, stacking, ropes, springs, platforms and chimes that all obey one readable balance rule.
  - Five giant characters with their own movement, moods and tells — from a hay-fever sneeze to a sleepy roll.
  - Gentle, generous play: unlimited free hints, unlimited Undo, instant Retry, optional Gentle Assist and no timers.
  - A warm 2.5D storybook world with 28 short, skippable story beats and a complete ending.
  - Premium and offline: no ads, no in-app purchases, no accounts, no notifications; optional anonymous analytics default off.
- **What's New template:** "Small fixes for a steadier walk: [1–3 truthful bullet points, e.g., 'Tuned the Tilt Dial forecast on LVL-02-06', 'Fixed a save issue when closing during a story beat']. Thank you for keeping the giants standing." No fake urgency; no "huge update" exaggeration.
- **Keywords/category:** Category: Puzzle (primary), Adventure (secondary). Store keywords/phrases: cozy puzzle, balance puzzle, physics puzzle, story adventure, giant creature, living world, handheld, offline premium, no ads, relaxing puzzle. Do **not** use competitor names/trademarks or misleading "brain training"/"kids only" terms.
- **Competitor differentiation (internal):** Unlike static block stackers, the structure being balanced is a living character with authored movement and mood; puzzles combine weight/leverage with stacking/tools and a story about a walking civilisation; premium complete game with no ads/IAP, unlimited free hints/Gentle Assist, and accessible multi-signal Tilt Dial. No claim that it is "the first" or "unique" in marketing; describe features only.
- **Trademark/similarity summary:** `HOLD — not yet searched.` Plan before store page: search "Wobble Stack", "Wobbleton", Tumble, Grandpa, Huff, Rumble, Skitter, Elder in relevant game/entertainment classes, app stores and web; check name/similar-game/visual similarity; record results and changes in Decision Log (`OQ-010`). No existing IP, copied art/music or competitor assets are used by design; all assets are original per `asset-engine.md`, fonts are SIL OFL 1.1, and generator/commission proofs must be retained.
- **AI-generated/assisted content disclosure:** `HOLD — disclosure wording to be finalized with legal/policy review (OQ-010)`; keep generator prompts, outputs, human edits, commission agreements and licence proofs. Store listing and credits will disclose as required by current platform policy; no claim of "hand-made only" if generation is used.

### 3.4 Preview video storyboard (15–30 s, hook in first 3 s; `VIDEO-001`)

| Time | Visual (real gameplay except end card) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0–3 s | Grandpa's huge lantern village tilts; Tumble hops onto a wobbling stack of crates; Tilt Dial needle swings toward warning. | "Keep a giant steady." | Warm pluck + wood creak + `MUS-002` hook; Tumble "tk-tk!" | Hook: living giant + tiny caretaker in 3 s. |
| 3–8 s | LVL-01-03: stack bale+crate to reach high Pin; dial returns green; hold ring fills; centered finish. | "Stack. Balance. Hold." | `SFX-GP-014`, `SFX-GP-022`, `SFX-GP-015..033`; quiet dip then `SFX-WIN-002`. | Show core loop and payoff honestly. |
| 8–14 s | LVL-02-01: Huff inhales, forecast counts down, Tumble ropes loose crate; Sneeze hits and crate holds; chime dissolves Drowse (LVL-03-02). | "Every giant has its own moves." | `SFX-CH-013` inhale, `SFX-GP-024` sneeze, `SFX-GP-010` chime; `MUS-003` → `MUS-004`. | Variety of Walker personalities + tools. |
| 14–20 s | Rumble rolls; platform shifts; Bridge of Backs sways with two Walkers; day turns to grey storm then dawn. | "A world that never stands still." | `SFX-GP-019/025`, bridge creak, `MUS-006` tension → `MUS-007`. | Escalate scale and mystery. |
| 20–26 s | Elder's orchard blossoms; Elder takes the Long Step; the herd walks a bright green ring at dawn; Tumble sits beside Grandpa. | "Sometimes even giants need someone." | `MUS-008` swell; bells/chimes; no lyrics. | Emotional payoff and promise. |
| 26–30 s | End card: logo `AST-LOGO-001` on dawn background; "Out now on [platforms]" — only once actually released/available for preorder per store rules; no fake awards/ratings. | "Wobble Stack — Out now" + platform names (only real ones) | Final warm chord; `SFX-MILE-002` tail. | Clear call to action, truthful availability. |

### 3.5 Screenshot plan (6 real gameplay captures, `SHOT-001..006`)

| Order | File / ID | Level / moment | Caption (key) | Feature proved | Orientation / crop |
|---|---|---|---|---|---|
| 1 | `SHOT-001` | LVL-01-03/01-04: Tumble on a stack, Tilt Dial + forecast visible, Grandpa + lantern village. | `store.shot1`: "Every decision leans the whole world." | Living Walker + Tilt Dial + stacking + miniatures. | Landscape 16:9; safe 20:9 crop; no fake UI. |
| 2 | `SHOT-002` | LVL-01-03: 2-high stack reaching a high Hearth Pin. | `store.shot2`: "Stack high. Keep the wobble in mind." | Core stacking + Pins. | Landscape 16:9. |
| 3 | `SHOT-003` | LVL-02-01: Huff's sneeze warning + rope-secured crate + forecast. | `store.shot3`: "Read the tell. Brace for the sneeze." | Telegraphed event + Rope + Huff. | Landscape 16:9. |
| 4 | `SHOT-004` | LVL-02-03/04: Rumble rolls with market tilting and movable platform visible. | `store.shot4`: "Every giant moves in its own way." | Roll event + platform + Rumble. | Landscape 16:9. |
| 5 | `SHOT-005` | LVL-03-02: Waker Chime ringing, Drowse dissolving into petals, goal chips checking. | `store.shot5`: "Ring a chime. Wake the sleep-sand away." | Chime/Drowse/goals + Chapter 3 look. | Landscape 16:9. |
| 6 | `SHOT-006` | LVL-04-06 / LVL-04-02: Elder's orchard, chimes/Stack holding, Dawn herd or First Hearth. | `store.shot6`: "A two-hour story about keeping each other standing." | Scale, story destination, final Walker. | Landscape 16:9; also 2560×1440 desktop. |

Screenshots must be captured from release-candidate builds, use real UI/localization, show no debug overlays/cheats/TEMP assets, and match store copy; no mockups presented as gameplay (the only frame asset `STORE-007` is a decorative border, not fake gameplay).

## 4. Soft launch, launch and post-launch

### 4.1 Soft launch (Standard checklist; 2–4 weeks `ASM`)

- **Markets:** English-speaking Google Play/App Store markets appropriate to budget (e.g., Canada, Australia, New Zealand, Singapore/Philippines; confirm store availability, pricing, and any tax/ratings needs).
- **Duration/sample:** 2–4 weeks, target a minimum of **500–1,000 consented installs or 2 weeks (whichever is later)** `ASM`; treat as directional only — small samples cannot prove statistical confidence.
- **Metrics monitored:** crash-free sessions, ANR, tutorial completion, first-win conversion, first-try success by level, fail-streak abandon, hint/assist usage, mood escalation, session length, store rating/reviews, refund/support themes, privacy/consent integrity. No ads/IAP metrics exist.
- **Decision gates (`ASM`):**
  - **Proceed:** crash-free ≥99.5%, no P0/P1, tutorial completion ≥80%, first-win ≥85%, no severe fairness/greed/shame review theme, ethics/legal checks clean.
  - **Tune:** onboarding <75% or early-level first-try outside target or hint/assist usage high → tune levels/copy/tutorial, rebuild, re-run limited soft launch.
  - **Fix:** crash-free <99%, save/consent/privacy failure, accessibility blocker or unfair-level cluster → block launch, fix, retest.
  - **Stop:** legal/policy/IP blocker, fundamental fun/Thank You Test failure, or inability to meet ethics/accessibility bars → do not launch; return to design.
- **Support readiness:** support contact live, FAQ/known issues, review response owner, incident process ready; response target within 3 business days (`ASM`).

### 4.2 Launch/update checklist

- [ ] Store assets in all required formats/sizes/locales (English) from release build; `SHOT-001..006`, `VIDEO-001` approved.
- [ ] Privacy policy URL, terms/EULA if required, consent flow, data safety/privacy label, age rating complete; licence register proofs, IP/trademark review, AI/commission disclosures complete.
- [ ] Store copy accurate, no guaranteed retention/revenue/addiction claims; price/sale truthful; "Out now" only when actually available.
- [ ] Soft-launch gates passed or documented decision; final smoke pass on store builds; rollback plan and build archive ready.
- [ ] Update process: version bump, What's New, regression smoke, store review notes, review response assignment, kill switch/unpublish procedure.
- [ ] Post-launch monitoring dashboard/owner set; support inbox monitored; 90-day plan staffed.

### 4.3 90-day post-launch plan (rollback/kill switches; no pressure)

| Window | Focus | Activities | Rollback / kill switch | Review cadence |
|---|---|---|---|---|
| Weeks 1–2 | Stability & support | Monitor crashes/save/consent/reviews; hotfix P0 within 24–48 h; answer reviews within 3 business days (`ASM`); track Thank You Test signals. | Unpublish/halt staged rollout, revert to previous build/version; disable optional analytics default/flag locally via build config; no remote server assumed. | Daily during launch week, then weekly |
| Weeks 3–4 | Evidence-based tuning | Tune difficulty/tutorial/hint copy from consented telemetry and playtest; small patch (v1.0.x); no monetisation changes. | Keep prior build available; any tuning change re-runs validator/tests; revert via store version rollout controls. | Weekly |
| Weeks 5–8 | Optional U1 "Hearthside Stories" | If funded and healthy: 3 side-story levels + 3 beats + 9 Pins on existing Walkers, same validator/ethics/accessibility; free update for owners. | Build flagged off store until smoke passes; roll back update if P0/P1 or regression; no new currency/ads/IAP. | Bi-weekly |
| Weeks 9–12 | Optional U2 "Pin Trials" + satisfaction review | 6 remixed expert variants + 2 vignettes if U1 healthy; review satisfaction/Thank You Test/store sentiment; plan U3 or stop. | Same; no FOMO/limited-time; if metrics poor or team capacity low, defer U2 rather than rush. | End-of-90-day review with Decision Log entry |

No seasonal events, streaks, daily rewards, notifications, ads or limited offers are planned; if retention/monetization ever changes, re-run module activation/ethics/policy before implementing.

## 5. Legal, privacy and compliance

### 5.1 Ethics, policy and age rating
- **Ethics status:** `ethics-audit.md` has all `EQ-01..EQ-21` covered with PASS at design, zero open FIX; absence of ads/IAP/paid randomness/notifications confirmed. Re-audit required on final build/copy before launch. Compliance sign-off owner: Producer + legal/privacy reviewer (**HOLD — humans not yet assigned**, `OQ-009`).
- **Age rating prep:** target **12+ / Teen-equivalent** in IARC (`ASM-023`); expect PEGI 7/12 and ESRB Teen/Everyone 10+ pending actual questionnaire. Content: gentle cartoon wobble/tilting, no violence, no blood, no death, no scary imagery, no profanity, no gambling, no ads, no IAP, no UGC, no social features. Optional analytics default off/not linked/no ads. Answer IARC truthfully; record actual rating before submission.
- **Child-directed status:** not primarily directed to children under 13 (`ASM-023`); if store/legal determines child-directed or mixed-audience, apply family policy, keep analytics minimal/off, no advertising ID, no external links/purchases anyway. Verify COPPA/GDPR-K with legal review.
- **Parent gate:** `N/A` at launch (no purchases, external links, UGC or social); add before enabling any.

### 5.2 Privacy policy outline and data inventory
Privacy policy sections (to be drafted by legal/producer; placeholders are not public copy): what is collected (optional anonymous analytics only), why (improve clarity/fairness/health), legal basis/consent, what is not collected, retention/deletion, sharing (analytics processor only if opt-in; no sale/advertising), children, user rights (access/deletion/withdrawal), international transfers, contact, changes. In-app: `SCR-CONSENT-01` explains in plain language; Settings allows withdrawal; local data cleared by uninstall/clear app data.

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save (progress, stars, Pins, Bond, beats, settings, consent choice) | Resume play; remember accessibility/settings | Yes for play | Contract/legitimate play function | Player actions on device | Not shared; stays local | Until app data cleared/reinstall | In-app Start fresh (hold) or OS clear data | None (local necessary) | Same; no personal data. |
| Consent choice (`analytics`, `decided`) | Respect player choice offline | Yes when chosen | Consent/legal compliance | Player choice in app | Not shared; local | Until changed/cleared | Withdrawal in Settings; clear data | Consent (local) | Default off; no pressure. |
| Pseudonymous `install_id`, `session_id` (random UUIDs) | Group sessions/events without personal identifiers | Optional | Consent | Generated on device after opt-in | Analytics processor only | Session ID ephemeral; install ID until clear | Clear data/reinstall; support deletion request | Analytics | Not linked to child/advertising ID. |
| Product interaction events (`ANL-001..025`: level, stars, fails, hints, settings buckets, beats, errors) | Improve clarity/fairness/technical health | Optional | Consent | Gameplay after opt-in | Analytics processor only (selected at implementation, `OQ-009`) | Raw events ≤13 months (`ASM`), then aggregated; verify with provider | Withdrawal clears queue; deletion request; clear data | Analytics | Minimum data; default off; no ads/personalisation. |
| Anonymous diagnostics (`error_logged`, `save_failure`, bucketed performance) | Fix crashes/save/performance defects | Optional (subset sent via analytics; local log kept with consent not required for on-device troubleshooting) | Consent for transmission; legitimate interest for local debug | Game runtime | Analytics processor only if opted in | Raw ≤13 months; local rolling ≤200 lines | Clear data; overwrite local log | Analytics | Sanitized codes only. |
| Store purchase (handled by storefront) | Payment/entitlement of premium app | Yes to purchase | Storefront terms | Store platform | Storefront only; game does not receive card/payment data | Per storefront policy | Per storefront | N/A (store) | No in-app purchases; premium price set in store. |
| Support email (if player contacts) | Answer support request | Optional | Consent/legitimate interest | Player email client | Support mailbox | ≤12 months after resolved (`ASM`) or legal requirement | Delete on request | N/A (off-game) | No collection from children in-app. |

**Consent flow summary:** first launch after Boot/Menu opens `SCR-CONSENT-01` once; default off/undecided; "Don't share" and "Share anonymous data" are equal size/prominence; declining/Back stores local choice, no network, game fully playable; choice can be changed/withdrawn in Settings; withdrawal clears queue immediately. No ads/AdMob/ad-personalisation consent needed (no ads). No analytics vendor named here; selection/Data Processing Agreement/privacy URL review is `OQ-009`.

**Regional requirements to verify with legal:** GDPR (EU/UK) lawful basis/consent/DPA/transfers/retention/rights; CCPA/CPRA (California) sale/share (none) and rights; COPPA/GDPR-K (children) and platform families policy; other regions as sold. No legal conclusion is claimed; legal review **HOLD**.

### 5.3 Ad and IAP disclosures
- **No ads** of any kind; no ad SDKs, no ATT/GAID use, no rewarded/interstitial flows, no ad personalisation. Store listings state "No ads".
- **No in-app purchases**; premium one-time purchase price set by storefront; no subscriptions, loot boxes, gacha, paid hints, boosters, currency or DLC at launch. Store listing states "No in-app purchases"; optional free U1–U3 updates (if delivered) are included for owners, not paid IAP.
- **Refunds/support:** handled through the storefront's standard process plus support contact for game issues; no purchases inside the app.

### 5.4 Licence register (Standard checklist; proofs to be attached before release)

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `AST-FONT-001` | Fredoka | Open-source font source (Google Fonts / upstream repo; verify) | Font | SIL Open Font License 1.1 | Yes | No (OFL notice retained) | Yes (embedding permitted) | License file to be stored in `licences/` — **HOLD proof** | Pending before beta |
| `AST-FONT-002` | Atkinson Hyperlegible | Braille Institute / open-source distribution (verify upstream) | Font | SIL Open Font License 1.1 | Yes | No (OFL notice retained) | Yes | License file in `licences/` — **HOLD proof** | Pending before beta |
| `UNITY-ENGINE` | Unity 6000.3 LTS + URP, Input System, TextMeshPro, Addressables, Test Framework | Unity Technologies | Engine/packages | Unity Terms of Service / Companion Licence / package licences | Yes subject to eligible Unity subscription tier (verify current terms) | Per Unity terms | Per Unity terms | Unity licence terms + invoice/tier proof — **HOLD** | Pending before release |
| `ORG-PIPE-01` | `WaterWheelSite/unity-publishing-pipeline` | Organization | Build tooling | Org-owned internal | Yes (org) | N/A | Yes | Internal repo (org-owned) | Not needed for launch but verify access |
| `PY-STDLIB` | Python 3.11+ standard library (design/validation tools only) | PSF | Tooling | PSF License 2.0 | Yes | N/A | N/A | Python licence included with tooling | At build |
| `GENERATED-VISUAL-AUDIO` | All Wobble Stack art, animation, SFX, music and prompts (`AST-*`, `ANM-*`, `SFX-*`, `MUS-*`, `STORE-*`) | Generated/commissioned to Wobble Stack brief (original) | Art/audio | Project-owned; generator/commission terms to be confirmed | Yes subject to contract | Per contracts/credits | Contractor agreements required | Prompts in `asset-engine.md`, generator logs/commission invoices — **HOLD proofs** | Before beta/submission |
| `AI-DISCLOSURE` | AI-assisted content disclosure | Producer/legal | Disclosure | Platform policy | N/A | N/A | N/A | Store disclosure wording/records — **HOLD** | Before submission |
| Third-party audio/art | None assumed | — | — | — | — | — | — | No sourced third-party assets are planned; if any are added, add a row with licence proof before use | Continuously |

No purchased/copyrighted music, fonts, textures, icons, sound libraries or existing IP are assumed. Any addition requires a licence row, proof and legal review before merge.

### 5.5 IP clearance and similarity
- `HOLD — not yet completed` (`OQ-010`): search "Wobble Stack", "Wobbleton", Tumble, Grandpa, Huff, Rumble, Skitter, Elder across trademarks (relevant classes), app stores, game databases and web; check name, logo, character and visual similarity; record findings and renames in Decision Log before store page/submission.
- Originality by design: story, characters, mechanics implementation, art prompts, UI and audio briefs are original; no copied assets/music/code; fonts open-licence; generated/commissioned content proof retained; contractor IP assignment/ownership terms required. This is a design statement, not legal clearance.

### 5.6 Terms, support and incident handling
- **Terms/EULA:** outline if required by chosen store/legal: licence to play, no warranty beyond consumer law, acceptable use (single-player offline; no cheating/harm), privacy reference, IP ownership, changes, contact. Legal review before publishing.
- **Support:** support contact and FAQ planned (store listing/support page); response target within 3 business days (`ASM`); common topics: save location/reset, Pins/stars, accessibility settings, refunds (storefront), privacy/consent. No support phone or child-directed channels.
- **Incident handling (privacy/purchase/ad-policy/security):** detect/report → disable or unpublish affected build/feature via store controls/local flag default (no remote server assumed) → notify producer + legal/privacy owner → contain/fix → document incident + root cause + player communication if required → re-test and record in Decision Log. P0 privacy/save defects block release/hotfix within 24–48 h.
- **Security:** no secrets/API keys in client; no account/password/cloud; analytics provider key (if any) restricted to analytics ingestion with platform restrictions; logs sanitized; no personal data in repo/telemetry; dependencies reviewed/licences recorded.

## 6. Release/legal acceptance criteria
- [x] Every platform policy item has a `POL` entry with source, date, owner and next review (`POL-001..010`; summary §1).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per platform (§3; 8 generated store assets + 6 real captures + video).
- [x] Soft-launch plan has 2–4 week window, metrics and go/no-go decision gates (`ASM`) (§4.1).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and ≥10-row risk register exist (§2; `registers/risk-register.md` 15 active risks).
- [x] Age rating, privacy policy outline, data inventory, consent, children's rules and disclosures specified (§5.1–§5.3).
- [x] Every third-party asset/package has a licence-register row or explicit "none assumed"/verify plan (§5.4).
- [x] Trademark and similarity check plan complete; actual search recorded as **HOLD** (§5.5).
- [x] 90-day post-launch plan has rollback/kill switches and review cadence (§4.3).
- [x] Legal/privacy sign-off owner and date recorded as **HOLD** awaiting assigned humans (§2.7).
- [x] No store copy violates ethics rule 15 (no guaranteed retention/revenue/addiction claims; internal targets labelled ASM) (§3.3).
- [ ] Actual policy URL re-check at build, legal/privacy sign-off, age-rating outcome, licence proofs, trademark/search and human milestone sign-offs — **HOLD** (`OQ-009`, `OQ-010`, `OQ-015`; no build/team/legal engagement yet).

**Compliance note:** Follows `modules/release-and-legal.md` at Standard checklist depth. All legal, policy, rating, licence-proof, trademark and sign-off items are marked honestly as HOLD where not yet performed; nothing here is legal advice or a claimed approval. Store/marketing copy describes real features only and never promises retention, revenue or addiction; no vendor/SDK or ad network is named.
