# Unity Technical Plan — Wobble Stack

Owner module: `modules/unity-engineering.md`. General principles live in `references/unity-production-standards.md`; dimension rules in `references/dimension-and-camera-guide.md`; domain rules in `mechanics.md`; model details in `simulation.md`; data format in `levels.md`; test design in `test-notes.md`; reuse decisions in `reuse-register.csv`.

Conventions: every unvalidated number is `ASM`. No ad, IAP, analytics vendor, notification or account SDK is named; analytics/consent sit behind abstract interfaces and ads/IAP/notifications do not exist (`DEC-006`).

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | LTS policy | **Unity 6000.3 LTS** — pin exact patch at project start (org tooling references editor `6000.3.30f1`; verify current LTS and available patch before bootstrap) | Stability, support, org pipeline alignment | Lead programmer |
| Render pipeline | **URP 2D Renderer** with 2D Lights + post-processing (bloom, vignette, colour adjustments limited by accessibility) | URP 17.x bundled with Unity 6000.3 LTS | 2.5D lighting, glow, mobile performance | Lead programmer |
| Scripting backend | IL2CPP for Android/iOS; Mono in Editor only | IL2CPP; ARM64 for Android, ARM64 for iOS | Performance, stripping, store requirements | Lead programmer |
| Minimum OS / API | Android 8.0 (API 26)+, target the API level currently required by Google Play at build (`POL-002`); iOS 15+ (verify current App Store minimum `POL-003`); Windows 10 64-bit, macOS 12+ (desktop secondary if Mac build is greenlit) | Verify current platform policy | Compatibility | Lead programmer |
| Input | Unity **Input System** 1.x behind `GAME-INPUT-01` intent layer | Touch, mouse+keyboard, gamepad | Parity and testability | Gameplay programmer |
| UI text | TextMeshPro (UGUI) with `LocalizedText` wrapper | TMP 3.x bundled | Crisp scalable text; 150% text | UI programmer |
| 2D tools | Sprites, Sprite Atlas, Sorting Groups, 2D Lights, URP; **no Unity 2D/3D physics** for gameplay outcomes | Custom deterministic domain | 2.5D sprite representation (`DEC-005`); determinism (`DEC-003`) | Lead programmer |
| Data format | Level definitions JSON (`wobble-level/1`, 8 sample fixtures) loaded into validated POCO/`ScriptableObject` models; configs as ScriptableObjects; saves JSON | Validated before build/import | Designer workflow, determinism | Gameplay programmer + designer |
| Testing | Unity Test Framework (EditMode + PlayMode) + Python design validator + replay bot | UTF 1.4.x bundled | Automated regression | QA/programmer |
| Localization | Keyed English string table (`Strings_en.json` / ScriptableObject) behind `GAME-LOCALIZATION-01`; evaluate Unity Localization package at implementation | English launch (`ASM-013`); keys/containers ready for expansion | No baked text; 35% expansion | UI programmer |
| Addressables | Unity Addressables 2.x for world/character/audio/level groups; always-resident `UI_Core` | Load on pre-level, unload on map return | Memory control on mobile | Lead programmer |
| Version control | Git + Git LFS for binary source art/audio; root `.gitignore` excludes Unity generated folders, `.claude/`, secrets | LFS patterns `*.png`, `*.psd`, `*.wav`, `*.ogg`, `*.fbx`, `*.blend` under `ArtSource/` and `AudioSource/` | Team workflow | Producer/programmer |
| Build automation | Configure organization `unity-publishing-pipeline` (`ORG-PIPE-01`) for profile-driven builds once Unity project exists; fallback manual Unity CLI batch build script | Python 3.11+, Unity build modules; run plan/audit/validate/compliance on first build | Consistent per-target builds | Producer/programmer |

**Explicitly out of scope / N/A systems:** Ads, IAP, subscriptions, notifications, accounts, cloud save, multiplayer/networking, leaderboards, social features, level editor runtime, procedural generation. No unused interfaces are built for absent systems. Multiplayer is not designed (no network module exists in this skill).

## 2. Architecture and key systems

**Layers (aligned to `references/unity-production-standards.md` §2, scaled to a small team):**
- `Game.Domain` — pure C# logic: `BalanceModel`, `TorqueCalculator` (fixed-point `long` centi-units), `EventScheduler`, `MoodMachine`, `ToolRules`, `GoalEvaluator`, `StarEvaluator`, `LevelDefinition` POCOs, `DomainSnapshot`, `ActionHistory`. No `UnityEngine` dependency except optional math structs; unit-testable in EditMode.
- `Game.Application` — `LevelSession` state machine (`SYS-001..012`), `BalanceSimulationService`, `HintService` (bounded deterministic search + canonical steps), `ProgressService`, `BondService`, `TutorialService`, `ConsentService`, `StoryService`.
- `Game.Infrastructure` — `SaveService` (atomic local JSON), `AnalyticsRecorder` (abstract adapter, queue cap 200), `LocalizationTable`, `PlatformLifecycle`, `LevelRepository` (JSON + validation), `AddressableContentService`, `DiagnosticsLog` (sanitized).
- `Game.Presentation` — MonoBehaviours: `LevelViewBuilder`, `ObjectView`, `TumbleController`, `WalkerView` (tells, mood), `TiltDialHud`, `VfxDirector`, `CameraRig`, `AudioManager`, `UIManager`/screens, `TutorialCoachView`, `StoryBeatView`, `TweenDriver` (no third-party tween dependency unless evaluated).
- `Game.Content` — ScriptableObjects: `GameConfig`, `ChapterConfig`, `WalkerConfig`, `StringTable`, `AudioCatalog`, `AccessibilityConfig`; level JSON files under `Assets/Game/Data/Levels/` (Addressable).
- `Game.Tests` — EditMode (pure domain, torque, events, Mood, stars, save, analytics recorder, validation) and PlayMode (flows, UI navigation, input mapping, save recovery, smoke).

**Assembly boundaries:** `WobbleStack.Domain.asmdef` (no refs), `WobbleStack.Application.asmdef` (refs Domain), `WobbleStack.Infrastructure.asmdef` (refs Domain/Application), `WobbleStack.Presentation.asmdef` (refs all), `WobbleStack.Content.asmdef` (refs Domain), `WobbleStack.Tests.EditMode/PlayMode`. Dependencies point inward only; Presentation never referenced by Domain/Application.

**Scene loading:** `Boot` (bootstrap services, load save/config/strings/audio settings, splash) → `MainMenu` → `Map` → `Gameplay` (single scene, level built from data into pooled prefabs, chapter Addressables loaded on pre-level confirm, unloaded on return to map; ≤1.0 s load target) → `Credits`. Overlays are prefabs on `Canvas_Overlay`/`Canvas_Modal`/`Canvas_Toast`; one base scene loaded at a time. Pools: VFX particles, toasts, map nodes, list items, object views (max 24 gameplay objects + 3 homes + tools, `ASM`).

**Key system table**

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| Input (`GAME-INPUT-01`) | Map touch/mouse+keyboard/gamepad to intents; focus navigation; hold detection for Reset/Start fresh/dial Weight View | `IInputIntents`: Move, Hop, GrabPlace, Interact, Hint, Undo, ResetHold, Pause, Advance, Skip, Back, Navigate; events; `FakeInputSource` for tests | Device disconnect → keyboard/mouse fallback; popup open ignores gameplay intents; rapid taps debounced 300 ms | `FakeInputSource`; `TC-INP-001..004` |
| Level loader/validator (`GAME-LEVEL-01`) | Load `wobble-level/1` JSON by ID → validate schema/bounds/events/goals/solution → build model | `Validate(level) -> ValidationReport`; `Load(id) -> LevelDefinition` | Invalid level → `SCR-ERR-01` + sanitized `ERR-LEVEL-001`; last safe state remains | Validator tests with corrupt fixtures; `TC-DAT-001..005` |
| Balance simulation (`GAME-BALANCE-01`) | Fixed 50 ms tick; torque, tilt, band, slide, events, Mood, tools, goals, hold, stars in exact order (`simulation.md` §3.2); snapshot hash | `Reset(level, bond, flags)`; `Tick(inputs)`; `Snapshot`; events `OnBandChanged`, `OnWalkerEventTelegraph/Fire`, `OnMoodChanged`, `OnHoldProgress`, `OnTipOut`, `OnLevelComplete` | Integer math prevents NaN/overflow; invariant failure logs `ERR-SIM-002` and resets entry; pausing stops sim clock | 100-run determinism, sample replay, `TC-SIM-001..010` |
| Level session (`GAME-SESSION-01`) | `SYS-001..012`; accept intents; Undo last 20; Reset; Retry; Pause/Resume; story overlay hooks; win/fail transitions | `Start(levelId)`, `Apply(intent)`, `Undo()`, `Reset()`, `Retry()`, `Pause()`, `Resume()`, `Complete()`; events | Invalid intent rejected without state change; app background auto-pause; always escapable via Retry/Reset/Back | PlayMode flows `TC-GP-001..016`, `TC-UI-*` |
| Hint service (`GAME-HINT-01`) | Validate canonical solution; bounded deterministic search (A*, ≤200k states) for arbitrary state; produce Read/Next/Show-me steps; truthful near-miss | `Hint(level, state, tier) -> HintResult`; `NearestSafeDistance(state)` | No solution in budget → Read principle + suggest Reset; never emits an unverified step; cache ≤32 entries | Canonical replay, search tests `TC-GP-013..015` |
| Story service (`GAME-STORY-01`) | Queue/play STB beats; first-seen tracking; skip/replay; choose EPI by total Bond; replay from Log | `Queue(beatId)`, `Play(beatId, replay)`, `Skip()`, `GetEpilogueVariant()` | Missing beat key → English fallback + dev key display; skip still marks seen; playback never blocks save | `TC-STO-001..003` |
| Progress/Bond (`GAME-PROGRESS-01`) | Idempotent completion, stars max, Pins, Bond milestones `BOND-01..15`, unlocks, beats seen; never gates on stars | `CompleteLevel(id, result)`; `IsUnlocked(id)`; `GrantBond(walkerId, levelId)`; `RecordBeat(id)`; `GetLog()` | Out-of-range values clamped; duplicate completion no-op for Bond; works offline; no clock rules | `TC-PRG-001..005` |
| Save (`GAME-SAVE-01`) | Versioned atomic JSON save + `.bak`, corruption fallback, migration chain, 64 KB cap, debounce | `Save(SaveData)`, `Load() -> LoadResult`, `RestoreBackup()`, `Migrate(json)` | Temp write ignored on crash; backup preserved; corrupt-both → `SCR-ERR-01` safe dialog; unknown newer version refuses overwrite; storage full keeps prior save | Fault injection `TC-SAV-001..007` |
| Tutorial service (`GAME-TUTORIAL-01`) | First-10 prompt state, one-idea steps, skip-all, replay tips, accessibility variants | `OnState(state)`, `SkipAll()`, `ReplayTips()`, `CompleteStep()` | Missing key → key shown in dev / English fallback; skip flag persists; wrong input gentle nudge | `TC-TUT-001..005` |
| Audio manager (`GAME-AUDIO-01`) | Adaptive music stems, crossfades, ducking/quiet dip, SFX voices ≤16 with variant rotation, mixer groups, focus handling, haptics toggle | `PlayMusic(id)`, `SetMusicStem(layer, on)`, `PlaySfx(id, worldPos?)`, `Duck(db, ms)`, `Haptic(id)`, `OnFocusLost/Gained` | Missing clip → silent + sanitized `ERR-AUDIO-001`; 16-voice priority stealing; focus loss ducks/suspends and restores 160 ms; no audio-only critical info | Recorder adapter + `TC-AUD-001..012` |
| UI manager (`GAME-UI-01`) | 17 screens/overlays, stack, Back, 300 ms debounce, focus restoration, safe-area root, toast queue, input blocking rules | `Push(screen, args)`, `Pop()`, `ShowOverlay(id, args)`, `CloseTop()`, `Back()`, `Toast(key)` | Missing screen/arg → ignore + log `ERR-UI-001`; rapid taps debounced; modal blocks lower input; focus restored | PlayMode smoke `TC-UI-001..016` + layout matrix |
| Camera rig (`GAME-CAM-01`) | Side-view framing, Tumble follow, deck lean visual, parallax layers, event framing, story pan, reduced-motion cuts | `SetFocus(x)`, `PlayEventShot(kind)`, `SetReducedMotion(bool)`, `ShowStoryVignette(id)` | Reduced-motion → instant cuts, no pan/shake/parallax drift; never affects domain | `TC-ANI-004`, aspect matrix |
| VFX director (`GAME-VFX-01`) | Pooled particles/rings/combo steps 1–5, chime wave, Drowse petals, confetti, flash cap ≤3/s, reduced-motion static substitutes | `PlayCombo(step, pos)`, `PlayCue(id, pos)`, `SetReducedMotion(bool)`, `StopAll()` | Reduced-motion/OS setting swaps to static card/outline; pool exhaustion drops lowest priority safely; no flash above cap | VFX timing `TC-ANI-001..008`, `TC-A11Y-005` |
| Analytics wrapper (`GAME-ANALYTICS-01`) | Consent-gated event tracking, snake_case versioned events, queue cap 200, dedupe, offline drop-oldest, no-op adapter | `Track(eventId, params)`, `SetConsent(bool)`, `Withdraw()`, `Flush()` | No consent → no-op + no queue; offline queue capped; provider failure retries backoff, never blocks game; withdrawal clears queue | Recording adapter `TC-ANL-001..006` |
| Consent (`GAME-CONSENT-01`) | First-launch choice, persisted default off/undecided, withdrawal, reopen | `GetConsent()`, `SetConsent(bool)`, `OnChanged` | Offline keeps choice; reject/withdraw never blocks play; decline stored locally only | `TC-ANL-001..004` |
| Localization (`GAME-LOCALIZATION-01`) | Key lookup, 150% text scaling, font fallback, pseudo-localization dev mode, string validation | `Get(key)`, `SetTextScale(1.0/1.5)`, `ValidateKeys()` | Missing key → English fallback + dev key; no baked text | `TC-A11Y-007..010` |
| Error/diagnostics (`GAME-ERROR-01`) | Sanitized error codes, user-friendly dialogs, logs without PII/paths/tokens, max retry 2 | `ErrorBus.Report(code, context)` | Friendly `SCR-ERR-01`; never exposes raw errors; support details code only | `TC-ERR-001`, `TC-SAV-*` |
| Platform lifecycle (`GAME-LIFECYCLE-01`) | Pause/resume/focus, Android back, low-memory warning, orientation lock, quit, safe-area/notch | `OnPause`, `OnResume`, `OnBack`, `OnLowMemory`, `OnQuit` | Auto-pause + save settings/progress; low memory trims pools/unloads unused chapter assets; app kill → unfinished attempt resets, completed progress safe | `TC-PLT-001..004` |
| Feature flags (`GAME-FLAGS-01`) | Local config flags: `auto_assist_fail_count` (3), `show_weight_view_default` (false), `hint_search_budget` (200000), `analytics_enabled` (false until consent), `diagnostics_verbose` (dev only) | `Flags.Get<T>(id)` | Missing config → safe defaults; no remote service | Unit tests |

**Explicit N/A systems:** Ad system, IAP/purchase system, Notification system, Account/cloud save, Economy/wallet. No code interfaces are built for them. Analytics provider is selected at implementation behind `IAnalyticsAdapter`; a `NullAnalyticsAdapter` and `RecordingAnalyticsAdapter` ship for tests/offline.

## 3. Save system

- **What is saved (`SaveData` v1):** `schema_version` (int), `profile_created_at` (informational), `tutorial_complete` bool, `tutorial_skipped` bool, `tips_seen[]`, `levels_completed` map keyed by `LVL-ID` → `{stars: 0–3, pins: 0–3, data_version: int, completed_at_utc (informational), best_center_st: number|null}`, `chapters_completed[]`, `bond` map `WALKER-*` → 0–3, `beats_seen[]` (STB IDs in first-seen order), `epilogue_variant` (`EPI-001..003`), `epilogue_seen` bool, `finale_complete` bool, `settings {master_volume, music_volume, sfx_volume, haptics, reduced_motion, high_contrast, colour_mode, text_scale (1.0|1.5), captions, weight_view, gentle_assist}`, `consent {analytics: bool, decided: bool}`, `stats` (local counters only: attempts, hints_total, resets_total and total_play_s).
- **Not persisted:** in-room simulation state, action history, Mood, event schedule, Pin positions within an unfinished attempt, particles. Unfinished level restarts from authored entry state on next entry (`SYS-006` entry snapshot). Design is deliberate (`simulation.md` §9) and shown on Pause.
- **When saved:** immediately after level completion (before Win summary animation finishes), chapter completion, Bond/story changes; debounced 300 ms for settings/consent; on app pause/background; on quit confirmation. Rapid saves coalesced.
- **Atomic write:** write `save.tmp` → flush/fsync → `File.Replace(save.tmp, save.json, save.bak)`; keep one `save.bak`; max save size **64 KB** (`ASM`). A crash leaves either old main + backup or new main + old backup intact.
- **Corruption recovery:** on load, validate JSON parse + schema + range clamps. If main fails → try `save.bak`. If both fail → `SCR-ERR-01` ("We couldn't read your saved journey. Start fresh?" [Try backup again] / [Start fresh (hold 0.8 s)]); log sanitized `ERR-SAVE-002`. Never delete a readable backup before a new save succeeds.
- **Versioning & migration:** `schema_version` integer; chain `Migrate_v1_to_v2` and each later migration in order; unknown newer version refuses overwrite with message. Example migration test: adding `colour_mode` and `epilogue_seen` in v2 sets defaults and bumps version; v1 fixture loads in regression tests.
- **Clock manipulation:** `N/A — no timers, streaks, daily rewards, events or offline earnings exist`; timestamps are informational only and never gate content. Progress relies only on completion flags.
- **Offline / reinstall:** fully local at `Application.persistentDataPath/save.json`; no account/cloud; reinstall starts fresh (store copy states "Progress is saved on this device"). Android Auto Backup disabled for the save to keep deterministic fresh-install behaviour (`ASM`; verify platform policy at build).
- **Save tests (`TC-SAV-001..007`):** kill mid-write temp ignored; storage full keeps prior save; corrupt main → backup; corrupt both → safe dialog; rapid saves debounce; v1→v2 migration fixture; app background during save; unknown newer version refuses overwrite.

## 4. Determinism and repeatability

- **Determinism approach:** pure custom simulation with **integer centi-units** at fixed 50 ms tick (`simulation.md` §2–§3); no `Rigidbody`, `Collider`, `Physics2D`, `Time.deltaTime`-dependent domain math. Torque `T_c` is signed integer centistone-steps; rounding uses one tested `RoundHalfAway`; event occurrences deterministic from authored `at_ms`/`repeat_ms`; Mood and tool effects deterministic; no RNG in domain.
- **Cosmetic randomness:** particles/pitch variation use a per-session seeded `IRandomService` (`seed = session start ticks`, logged in dev builds for replay); cosmetic seed cannot enter domain inputs.
- **Repeatability proof:** 100 repeated replays of 8 sample level canonical input logs (and 8 extra edge fixtures: mood transition, spring cooldown, rope save, Drowse dissolve, stack sway sign, hold boundary, Tip-Out boundary, fail+goal order) must produce identical canonical JSON snapshot hash and identical outcome on at least two device classes (low-end Android + Windows desktop) — `TC-SIM-009`, `TC-SIM-010`, `TC-PRF-004`. If Unity float rendering differs, only presentation differs; domain hash must match.
- **Frame-rate independence:** `SimulationRunner` accumulates `Time.unscaledDeltaTime` only while Playing, executes at most 4 ticks/frame (200 ms), drops excess rather than spiral; event clock is sim time; pause stops accumulation. Low FPS may reduce visual smoothness, never change outcome. Tests run the same log at 10/30/60/144 FPS frame deltas and compare outcomes (`TC-SIM-010`).
- **Settle/stuck/out-of-bounds:** no solver-stuck state; Reset always available. Sliding fixed 0.5 step per 500 ms; out-of-bounds clamped to edge; invalid data rejected at load; runtime invariant failure logs sanitized `ERR-SIM-002` and resets entry.
- **Resume:** app background pauses sim; in-room attempt is not persisted by design; resume restarts from authored entry state (domain deterministic), matching Pause notice. Completed progress is saved and never rolled back.

## 5. Performance budgets

Budgets are `ASM` starting points to validate on representative devices (`OQ-012`, `ASM-017`). **Target 60 FPS; never below 30 FPS** during gameplay on all supported targets.

| Metric | Low-end Android (reference class: 4 GB RAM, 2020–2021 mid-range GPU) | Mid Android (6 GB) | High Android / iOS (8 GB) | Windows desktop (min GTX 1050-class / integrated Iris Xe) | Notes / validation |
|---|---|---|---|---|---|
| Target FPS | 60 target, never below 30; p95 ≥30, avg ≥55 | 60 | 60 | 60 | Measure 3 representative levels (LVL-03-05, 04-02, 04-06) + menus. |
| Draw calls / batches | ≤120 world + ≤40 UI | ≤150 + ≤40 | ≤180 + ≤50 | ≤200 + ≤50 | Sprite atlases + SRP Batcher; profile in Frame Debugger. |
| Working memory | ≤1.2 GB | ≤1.6 GB | ≤2.0 GB | ≤2.5 GB | Addressables unload per chapter; monitor on-device. |
| Initial install / build size | ≤250 MB download (AAB optimized) | ≤250 MB | ≤250 MB | ≤800 MB installed | Verify current store limits (`POL`); art/audio compression. |
| Cold start to Menu | ≤5.0 s on low-end | ≤4.0 s | ≤3.0 s | ≤3.0 s | Include splash minimum brand hold ≤1.0 s. |
| Level load (pre-level confirm → playable) | ≤1.5 s | ≤1.0 s | ≤0.8 s | ≤0.8 s | Pooled prefabs + Addressables preload during brief. |
| Retry to playable | <1.0 s on all targets | <1.0 s | <1.0 s | <1.0 s | Mandatory `REQ-005`; no scene reload; reset pools + domain snapshot. |
| GC allocation in gameplay | ≤1 KB/frame gameplay; 0 B/frame in domain tick | ≤1 KB | ≤1 KB | ≤1 KB | Reuse lists/snapshots; no LINQ/string concat in hot path. |
| Texture / audio memory | ≤450 MB texture + ≤60 MB audio | ≤650 MB + ≤80 MB | ≤850 MB + ≤100 MB | ≤1.0 GB + ≤120 MB | Per-chapter loading; BC7/ASTC; streaming music. |
| 30-minute soak | No leak/crash; memory growth ≤5%; avg FPS stable | Same | Same | Same | `TC-PRF-005`; battery/thermal check on devices. |
| Battery/thermal (low-end) | ≤12% battery per 30 min gameplay (`ASM`); no thermal throttle below 30 FPS | — | — | — | Measure with device battery tools; reduce VFX layers if exceeded. |

**Memory-warning handling:** `OnLowMemory` trims VFX/map pools, unloads non-current chapter assets, drops caches; never corrupts state; if still insufficient, logs and returns to Map with save intact. **Desktop focus loss:** pause + duck audio; no web context loss (N/A — no web target). Profile milestones: art spike (first level ≤ budget), vertical slice (all 3 devices + PC), beta (soak + 24 levels). If budgets fail, reduce world layer count/particle caps/atlas sizes before cutting gameplay features; record DEC.

## 6. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Monetization differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Android (primary) | AAB, ARM64 + ARMv7 if required, IL2CPP, target current required API (`POL-002`), minSdk 26; download ≤250 MB `ASM` | 10–20 min sessions, landscape, resume via Pause | Low tier: 2,048 atlases, lower ambient overlay update, ≤120 particles; high: full | Touch controls + gamepad; Android back = Pause/Back rules; hold-to-reset | None (premium purchase on store; no in-app ads/IAP) | Auto-pause/save on background; back opens Pause; low-memory trims; save local, auto-backup off; haptics toggle; notch safe-area. |
| iOS (primary) | Xcode archive/IPA via Unity Cloud/CI or Mac runner, ARM64, minimum iOS 15+ (verify `POL-003`), size ≤250 MB `ASM` | Same | Same low-tier options; respect silent switch for music; haptics via Taptic | Touch + gamepad (MFi); no Android back; swipe-back gesture disabled in gameplay (use Pause) | None | Same save; background grace minimal; auto-pause; privacy nutrition label matches analytics opt-in. |
| Windows desktop (secondary, direct download) | Windows x64 IL2CPP or Mono (IL2CPP preferred), zipped installer; installed ≤800 MB `ASM`; verify distribution storefront later (`OQ-013`) | 10–20 min sessions, windowed/fullscreen, keyboard+mouse or gamepad | No low-tier trimming unless min-spec flagged; 2560 background textures retained | A/D/arrows + E/F/Space/Z/H/Esc/P + mouse; gamepad full parity; keyboard-only completes game | None (premium one-time purchase via chosen storefront/direct; add POL rows when chosen) | Save in `%USERPROFILE%/AppData/LocalLow/...`; focus loss pauses/ducks; quit confirm from Menu; no web-specific fullscreen/context rules. |
| macOS desktop | Optional secondary build if greenlit (macOS 12+, Apple Silicon/Intel) — `ASM`/OQ-013 | Same | Same | Same | None | Same save path conventions; not counted in launch scope until decided. |

**Orientation/lifecycle:** landscape locked on mobile; safe-area insets applied to HUD/menus; app background auto-pauses simulation, stops music, saves; low-memory warning trims; OS calls interrupt audio and restore; no network required for any feature. Platform policies tracked in `registers/policy-register.md` (`POL-001..010`) with review dates.

## 7. Build, CI, release and rollback

- **Versioning:** semantic `major.minor.patch` + build number (`build.yml` counter or CI run number); `schema_version` separate for save; content `wobble-level/1`; artifact names `wobble-stack_<version>_<platform>_<arch>_<build>.<ext>`; signed builds stored in release artifact storage (storage service selected by producer; no secret committed to repo).
- **Build profiles:** `dev` (development build, logs, debug menu, cheats), `qa` (release stripping, diagnostics verbose off, test IDs on), `release_android`, `release_ios`, `release_windows`. Debug/cheat menu compiles only when `DEV_BUILD` symbol or `#if UNITY_EDITOR || DEVELOPMENT_BUILD`; release scan asserts class absent (IL2CPP stripped) and no cheat key bindings active.
- **Reproducible build steps (documented in repo `README` at M1):** checkout pinned commit → verify Unity version → restore packages (`Packages/manifest.json`) → run design/content validator (`python tools/validate_package.py` for docs; Unity level validator for 24 levels) → EditMode tests → PlayMode smoke → build target via `unity-publishing-pipeline` (or Unity CLI batch script) → size/contamination audit → upload artifact. Exact Unity patch and package versions recorded in `ProjectSettings`/manifest once project is created.
- **CI pipeline:** static checks (format, no open placeholder markers in shipping content, string key extraction), Python docs validator, Unity EditMode tests (torque, events, mood, goals, stars, save migration, analytics recorder, level validation), PlayMode smoke (boot → menu → map → play → win/fail/retry → pause/back → save), build each target on tag/nightly, artifact retention; failures block release tags.
- **Release checklist:** all `test-notes.md` P0/P1 pass on build; 24 levels validated + human-played; save v1 tests; accessibility passes; device matrix; privacy/consent tests; policy register re-checked; store assets/copy/trailer captured from release build; ethics audit re-run; traceability complete; no `TEMP-ASSET`; debug menu stripped; licence/IP sign-off (`OQ-010`); age rating complete.
- **Staged rollout/rollback:** mobile store staged rollout (e.g., 10% → 50% → 100%, `ASM` if supported; verify current store capabilities); desktop release gating via direct download/build page. Rollback = unpublish/halt rollout to previous version; saves are forward-compatible within schema v1 (newer save on old build refuses overwrite rather than corrupting). Hotfix policy: P0 within 24–48 h; never push a build without smoke tests.
- **Feature flags/kill switches:** `analytics_enabled` (default off until consent), `tutorial_enabled`, `gentle_assist_default`, `hint_search_budget`, `diagnostics_verbose`; local config only. No remote server exists; post-launch changes ship as builds. If a live config service is added later, it must sit behind an interface with safe defaults/offline behaviour and a new module/policy review.

## 8. Debug and cheat menu (QA/Development only)

| Cheat / tool | Purpose | Gate | Release strip proof |
|---|---|---|---|
| Unlock all levels | QA access to all 24 levels | `DEV_BUILD` + debug menu (long-press version 7×) | Code compiled only under `#if UNITY_EDITOR || DEVELOPMENT_BUILD`; release build scan asserts no `DebugCheatMenu` type/assets and no cheat input bindings. |
| Grant Bond / Pins | Test Bond variants, Pin totals | Same | Same; progress tests also use DI fixtures, not cheats. |
| Set Tilt Dial band / force event | Test Mood/Frightened/fail flows | Same | Same. |
| Force Tip-Out / complete | Test fail/win sequences | Same | Same. |
| Teleport to Beacon / Chime | QA speed | Same | Same. |
| Set event time scale / step ticks | Determinism and timing tests | Same | Same. |
| Seed viewer / snapshot hash overlay | Replay debugging | `QA_BUILD` and `DEV_BUILD` only | Stripped in release; no seed/hash display UI. |
| Skip story / replay any beat | Story QA | Dev only | Story replay from Log remains a real feature; dev shortcut stripped. |
| Analytics debug overlay / recorded queue | Privacy/consent QA | Dev/QA only | Stripped in release; recorder adapter used in tests. |

## 9. Coding standards and hygiene

- **C# style:** .NET/C# 9 compatible with Unity 6000.3 LTS; nullable reference types enabled where practical; file-scoped namespaces; one public type per file; namespaces `WobbleStack.<Layer>.<Area>`; no service locator/singleton for domain rules; dependency injection via composition root in `Boot`/`Gameplay` bootstrap; immutable value types (`readonly struct`) for torque/snapshot/IDs; domain IDs as constants/`LevelId` value type rather than raw strings in logic.
- **Data hygiene:** all authored content uses stable IDs (`LVL-`, `OBJ-`, `ST-`, `AST-`, `ANM-`, `SFX-`, `MUS-`, `STB-`), never array index/display name as key; content validator runs before build; ScriptableObject references validated; no magic numbers outside config/data classes.
- **Logging:** levels `Info` (build/lifecycle), `Warn` (recoverable), `Error` (failures) via `DiagnosticsLog`; no PII, full file paths, tokens, or raw exceptions shown to users; release builds drop verbose logs; sanitized error codes only.
- **Error handling:** recoverable errors → friendly `SCR-ERR-01`/toast; never silently swallow; keep prior safe state; max 2 retries then fallback; no unhandled exceptions in Update/intent paths.
- **Git:** trunk-based with short feature branches; PR review by one other developer for domain/save/consent/analytics; commit messages describe why; no Claude attribution (user global rule); large binaries via Git LFS; generated docs/tools in `tools/` committed text.
- **Dependencies:** prefer Unity built-in packages; every third-party package version/licence recorded in `release-legal.md` licence register before adoption; no ads/IAP/analytics SDKs unless business model changes.
- **Architecture decisions:** record non-trivial choices in `decision-log.md`; update affected traceability rows and tests; no unused abstraction layers.

## 10. Technical acceptance criteria
- [x] Unity version, render pipeline, packages and reproducible build steps are recorded (§1, §7).
- [x] Every system has responsibility, interface, failure/offline behaviour and test hook (§2).
- [x] Ads, purchases, analytics, consent and notifications are behind interfaces that work offline; core gameplay never depends on optional services — only analytics/consent exist, both offline-safe; absent systems explicitly N/A (§2).
- [x] Save is atomic with backup, version number and migration; clock manipulation N/A with reason (§3).
- [x] Physics determinism approach is honest and testable: custom fixed-step integer simulation, no Unity physics outcomes, 100-run and multi-FPS tests specified (§4).
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load time, build size and 30-minute soak (§5).
- [x] Platform adaptation table covers every target platform; policy entries exist (`POL-001..010`); verify at build (§6).
- [x] Debug/cheat menu listed with strip proof plan (§8).
- [x] Multiplayer `N/A — not requested`; no networking designed (§2).
- [ ] Unity project exists, builds reproducibly, and actual device budgets/tests pass — **HOLD**: no Unity project, build, device run or CI exists yet (`OQ-011`, `OQ-012`).

**Compliance note:** Follows `modules/unity-engineering.md` and `references/unity-production-standards.md`. Every section distinguishes design decisions from unverified engine/device evidence; no build, CI run or performance number is claimed as measured. Vendor names are not used for analytics/ads/IAP.
