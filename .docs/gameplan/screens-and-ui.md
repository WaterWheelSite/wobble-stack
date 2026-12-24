# Screens, UI and Design System — Wobble Stack

Owner module: `modules/ui-and-screens.md`. 2.5D depth look rules and asset contracts live in `art-assets.md`; animation IDs in `animation-audio.md`; measured accessibility/localization limits in `accessibility-localization.md`; feedback/colour-combo values in `reward-map.md`; analytics schema in `analytics-privacy.md`.

All screens target **landscape** (`1920×1080` reference, 16:9–20:9) on Android/iOS first and Windows desktop secondary; no web build is scoped (`ASM-002`).

## 1. Screen map and flow

**17 screens/overlays (`SCR-*`):** `SCR-BOOT-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-PRE-01`, `SCR-PLAY-01`, `SCR-TUT-01`, `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-WIN-01`, `SCR-FAIL-01`, `SCR-LOG-01`, `SCR-SET-01`, `SCR-CONSENT-01`, `SCR-CRED-01`, `SCR-ERR-01`, `SCR-QUIT-01`.

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01 Splash/Loading] --> FIRST{First launch?}
  FIRST -- yes --> STORY1[SCR-STORY-01 STB-001] --> MENU[SCR-MENU-01 Main Menu]
  FIRST -- no --> MENU
  MENU -->|Continue / Start| MAP[SCR-MAP-01 Walker Trail]
  MENU --> LOG[SCR-LOG-01 Walker Log]
  MENU --> SET[SCR-SET-01 Settings]
  MENU --> CRED[SCR-CRED-01 Credits]
  MENU -->|Back/Quit| QUIT[SCR-QUIT-01 Quit confirm]
  SET --> CONSENT[SCR-CONSENT-01 Privacy & Analytics]
  MAP --> PRE[SCR-PRE-01 Pre-Level Brief]
  MAP --> LOG
  MAP -->|Back| MENU
  PRE -->|Let's go| PLAY[SCR-PLAY-01 Gameplay + HUD]
  PRE -->|Back| MAP
  PLAY --> TUT[SCR-TUT-01 Tutorial coach overlay]
  PLAY --> STORY[SCR-STORY-01 Story beat overlay]
  PLAY --> HINT[SCR-HINT-01 Hint popup]
  PLAY --> PAUSE[SCR-PAUSE-01 Pause]
  PLAY -->|Tip-Out| FAIL[SCR-FAIL-01 Retry]
  PLAY -->|hold complete| WIN[SCR-WIN-01 Level Complete]
  PAUSE -->|Leave| QUIT
  PAUSE -->|Reset / Resume| PLAY
  PAUSE --> HINT
  PAUSE --> SET
  FAIL -->|Retry| PLAY
  FAIL -->|Back to map| MAP
  WIN -->|Continue to story| STORY --> MAP
  WIN -->|Next / Map| MAP
  WIN -->|Replay| PLAY
  LOG -->|Replay beat| STORY
  CRED -->|Back| MENU
  QUIT -->|Stay| PLAY
  QUIT -->|Leave level| MAP
  QUIT -->|Quit app| BOOTEND[App exits; progress saved]
  ERR[SCR-ERR-01 Error / Save recovery] -.->|Retry / Continue| PLAY
  CONSENT -->|Back/Done| SET
```

**Navigation rules:**
- Back/Android back/Esc: close top popup first; if no popup, return to parent screen; in `SCR-PLAY-01` Back opens `SCR-PAUSE-01` and never discards progress. On `SCR-MENU-01`, Back opens `SCR-QUIT-01` ("Leave Wobbleton?"). On `SCR-BOOT-01`, Back is disabled. On `SCR-CONSENT-01`, Back closes as "Not now" (stays opt-in off/undecided; game fully playable). On `SCR-ERR-01` blocking save error, Back does nothing until a choice is made.
- Navigation/purchase-like actions debounce **300 ms**; no purchases exist. Focus returns to the invoking control when a popup closes.
- App background/call/notification/focus loss: simulation pauses immediately, audio ducks/stops, current in-room attempt is not persisted (Pause screen explains "This level restarts from the beginning"); completed levels/settings are saved. On resume, show Pause (or resume from entry snapshot) — never resume mid-fall unpredictably.
- Deep links/notifications: `N/A — no notifications, push, or deep links exist (DEC-006)`.
- Web tab focus/browser resize/fullscreen exit: `N/A — Windows desktop build, no browser target in launch scope`; desktop focus loss handled like mobile backgrounding.
- Parent gate: `N/A — no purchases, external links, UGC or social features`; if external links are added post-launch, add a parent gate and policy row first.

### Screen-status matrix (all module-listed screens/states)
| Screen/state from module list | Status | ID or reason |
|---|---|---|
| Splash, Loading | Present | `SCR-BOOT-01` |
| Main Menu | Present | `SCR-MENU-01` |
| World/Level Map, Level Select | Present | `SCR-MAP-01` |
| Pre-Level (goal preview) | Present | `SCR-PRE-01` |
| Gameplay HUD | Present | `SCR-PLAY-01` |
| Pause | Present | `SCR-PAUSE-01` |
| Win | Present | `SCR-WIN-01` |
| Lose/Retry | Present | `SCR-FAIL-01` |
| Hint popup | Present | `SCR-HINT-01` |
| Tutorial overlays | Present | `SCR-TUT-01` |
| Collection/Album (Walker Log) | Present | `SCR-LOG-01` |
| Settings | Present | `SCR-SET-01` |
| Privacy/Consent & Consent Management | Present (combined; reopen from Settings) | `SCR-CONSENT-01` |
| Credits | Present | `SCR-CRED-01` |
| Offline/Error popup | Present | `SCR-ERR-01` |
| Quit/Leave confirmation | Present | `SCR-QUIT-01` |
| Story beat overlay (game-specific) | Present | `SCR-STORY-01` |
| Shop / Purchase / Restore | N/A — premium one-time purchase, no IAP or shop (`DEC-006`) | `monetization.md` N/A |
| Ad offer popups / rewarded ads | N/A — no ads (`DEC-006`) | `monetization.md` N/A |
| Daily Reward / Daily Puzzle | N/A — no daily loop (`DEC-006`) | `retention.md` N/A |
| Notification Settings | N/A — no notifications | `retention.md` N/A |
| Rate prompt | N/A — not in launch scope; if added, only after a positive 3★/chapter moment, max once per 90 days, never after fail/tutorial | — |
| Language selection screen | N/A — English-only launch (`ASM-013`); `SCR-SET-01` shows read-only "Language: English" | `accessibility-localization.md` |
| Parent Gate | N/A — no purchases/external links/UGC; add before enabling any | — |

## 2. Screen specifications

Format per screen: ID, purpose, requirements, preconditions, layout, elements, states, actions (with analytics/sound/animation IDs), transitions, back, edge cases, accessibility, analytics. Shared patterns (button feedback, 300 ms debounce, safe area, 48 dp targets, focus ring, reduced-motion substitutes) apply to every screen and are not repeated in full; screen-specific details follow.

### SCR-BOOT-01 — Splash and Loading
| Field | Content |
|---|---|
| Screen ID | `SCR-BOOT-01` |
| Purpose | Brand splash, boot services, load config/save/strings/audio, first-launch story trigger. |
| Requirements | `REQ-017`, `REQ-023`, `REQ-025`, `REQ-029` |
| Preconditions | App launch; always first screen. |
| Layout | Full-bleed `AST-SPLASH-001` with center-top `AST-LOGO-001`, `ANM-UI-027` brass gear spinner centered under logo at y=62%, loading caption y=70%, version text bottom-right safe inset 24 px. |
| Elements | `AST-SPLASH-001`, `AST-LOGO-001`, spinner, caption key `ui.boot.loading` ("Warming up the lanterns…"), version label; no buttons except Skip during minimum hold (not needed). |
| States | Loading; Ready (auto-transition); Slow load (>8 s shows "Still warming up — almost there."); Fatal load error → `SCR-ERR-01`; reduced-motion static gear + progress bar. |
| Actions | Boot services → load save → if first launch and STB-001 unseen, open `SCR-STORY-01` (STB-001) → `SCR-MENU-01`; otherwise → `SCR-MENU-01`. |
| Animations in/out | `ANM-UI-001` fade in; `ANM-UI-027` spinner; `ANM-UI-001` out. |
| Sounds | `MUS-001` base fades in 800 ms; no tap SFX. |
| Back behaviour | Back/Android back disabled; hardware Home exits app safely. |
| Edge cases | Cold start target ≤5 s (`ASM`); corrupt save → safe recovery route via `SCR-ERR-01`; missing audio/strings falls back silently/logged; app paused during load resumes loader. |
| Accessibility | Logo has accessible label "Wobble Stack — The City That Never Stood Still"; loading state announced via live region; no flashing; caption high-contrast ink on cream card. |
| Analytics | `ANL-001 app_open`, `ANL-002 first_open` (first ever launch only), `ANL-022 session_start`; none sent before consent (queued no-op until opt-in). |

### SCR-MENU-01 — Main Menu
| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Home hub: continue/start, Walker Log, Settings, Credits; show next goal and progress without pressure. |
| Requirements | `REQ-015`, `REQ-017`, `REQ-029` |
| Preconditions | Boot complete. |
| Layout | Background `AST-MENU-001` (subject right 60%); left column x=48–620 px safe area from y=120: logo top, progress ribbon (chapter + `Level n/24` + Pins `n/72`), primary "Continue"/"Start walking" bottom-left at y≈62–74% with 96 px height, secondary buttons row below (Walker Log, Credits), icon button Settings at top-right safe inset, version bottom-right. |
| Elements | `AST-MENU-001`, `AST-LOGO-001`, `AST-UI-001` primary (icon `play`), `AST-UI-002` secondary (Walker Log icon `star`, Credits icon `info`), `AST-UI-003` icon button (Settings glyph), `AST-UI-010` star/pin mini-pips; labels via keys (`ui.menu.continue`, `ui.menu.start`, `ui.menu.log`, `ui.menu.credits`, `ui.menu.settings`). |
| States | Default with save (Continue + "Ch n · Lvl n/24"); fresh save (Start walking, Log empty preview); first-launch consent overlay pending (non-blocking prompt after menu opens? — see `SCR-CONSENT-01`: show once as modal before first level, never during tutorial); reduced motion static. |
| Actions | Continue/Start → `SCR-MAP-01` (focus current node); Walker Log → `SCR-LOG-01`; Settings → `SCR-SET-01`; Credits → `SCR-CRED-01`; first-launch consent → open `SCR-CONSENT-01` once (can decline/back). Button SFX `SFX-UI-001..003`; ANM `ANM-UI-003..006`, `ANM-UI-001`. |
| Animations in/out | `ANM-UI-001`, `ANM-UI-028` ambient lantern drift; buttons `ANM-UI-003..006`. |
| Sounds | `MUS-001` (base + melody; chimes layer if any chapter complete); UI SFX. |
| Back behaviour | Opens `SCR-QUIT-01` ("Leave Wobbleton? Your journey is saved." → Stay focused / Quit). |
| Edge cases | Rapid double-tap debounced 300 ms; no save → defaults; save read error → `SCR-ERR-01`; notch/20:9 safe-area root; 150% text wraps buttons, never clips; app background saves settings and resumes menu. |
| Accessibility | Initial focus = primary Continue/Start; logical order primary → Log → Credits → Settings; labels include shortcut/role; no auto-playing voice; reduced-motion removes `ANM-UI-028`; sound-off fully visual. |
| Analytics | `ANL-022` already fired; no screen-specific event; starting a level fires `ANL-005` in `SCR-PLAY-01`. |

### SCR-MAP-01 — Walker Trail Map
| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Browse 4 chapters and 24 levels; select next/replay level; view completion, stars, Pins, chapter/Walker progression. |
| Requirements | `REQ-012`, `REQ-013`, `REQ-015`, `REQ-017` |
| Preconditions | From Menu or after Win/Fail/Quit. |
| Layout | Full-bleed panoramic map (Walker trail across 4 chapter sections) with top bar: Back icon left, title "Walker Trail", summary strip center-right (`Pins n/72 · Stars n/72 · Bond n/15`), Walker Log icon right. Horizontal scroll/pan area with 24 `AST-UI-011` nodes on a dashed path; chapter headings; current node auto-centered; selected node card opens at bottom (name, Walker, stars, Pins, best badge, "View/Play" primary). |
| Elements | Map background/path (`AST-WORLD-*` thumbnails/silhouettes), `AST-UI-011` nodes, `AST-UI-007` selected card, `AST-UI-010` pips, `AST-ICON-002` back/log/lock/check/star/pin icons, Tumble map avatar (`AST-CHAR-001` mini), summary text. |
| States | Loading (spinner); loaded; node locked/available/completed/all_pins/current; chapter locked; empty none (fresh save has node 1 available); error fallback with Retry. |
| Actions | Tap node → select (card updates; `ANM-UI-013`); tap Play/View → `SCR-PRE-01` for selected unlocked node; locked node → `ANM-UI-014` + "Complete the previous level to open this path."; Back → Menu; Log → `SCR-LOG-01`; chapter card plays `ANM-UI-033` when newly unlocked; map avatar walks `ANM-UI-038`; node unlock `ANM-MAP-001/002/005`; SFX `SFX-UI-001..003/013`. |
| Animations in/out | `ANM-UI-001` in/out, `ANM-MAP-003` path draw on new unlock, `ANM-MAP-004` Walker ambient, `ANM-MAP-006` new world reveal, `ANM-UI-038` avatar. |
| Sounds | `MUS-001`; milestone stinger only when newly unlocked (`SFX-MILE-001` handled on transition from win, not repeatedly on map open). |
| Back behaviour | Returns to `SCR-MENU-01`; Android back same; if a chapter reveal is playing, first Back skips it to final map view. |
| Edge cases | 24 nodes on narrow phone pan/scroll with clamped edges; rapid node taps debounce; locked chapters show no spoiler text; reduced motion disables parallax/pan reveals; save load failure → `SCR-ERR-01`. |
| Accessibility | Nodes labelled "Level 1-1 One Wobbly Step, available, 0 of 3 stars, 0 of 3 Pins"; focus order chapter 1→4, nodes 01→06; keyboard/gamepad left/right moves focus with visible `ANM-UI-026` ring; touch targets ≥48 dp; non-colour node states (lock/star/pins). |
| Analytics | No new event on pure browsing; `ANL-006/018/019` are fired on Win summary, not repeated here. |

### SCR-PRE-01 — Pre-Level Brief
| Field | Content |
|---|---|
| Screen ID | `SCR-PRE-01` |
| Purpose | Set expectations before play: goal chips, star criteria, next event preview, Walker portrait, Gentle Assist toggle. |
| Requirements | `REQ-006`, `REQ-008`, `REQ-017`, `REQ-028` |
| Preconditions | Unlocked level selected on Map. |
| Layout | Dimmed map; centered `AST-UI-006` modal (max width 1280 px) with left 38% Walker `AST-CHAR-*` portrait on world-tinted backdrop, right 62% content: level name + type/tier chip, one-line premise, goal chips row, star criteria line ("★★★ = all 3 Pins + centered finish + safe hold 2.0 s"), next event preview (icon + label + warning ms), Gentle Assist toggle row (`leaf`), bottom right primary "Let's go" + secondary "Back". |
| Elements | `AST-UI-007` or `AST-UI-006`, `AST-UI-009` goal chips, `AST-UI-010` pins/stars, `AST-UI-004` toggle, `AST-CHAR-*` portrait, `AST-ICON-002` goal/leaf/play/back icons. |
| States | Standard, Tutorial (safe badge "No tipping here"), Story (story badge), Relief ("Gentler rhythm"), locked (not reachable through UI); loading of level data; data error → `SCR-ERR-01`. |
| Actions | "Let's go" → load level → `SCR-PLAY-01` (`ANL-005`); Back → Map; Gentle Assist toggle → saves setting, `ANL-015`; SFX `SFX-UI-001..003`, `SFX-UI-009`, `SFX-UI-010`; ANM `ANM-UI-002`, `ANM-UI-010`, `ANM-UI-012` toast. |
| Animations in/out | `ANM-UI-002` popup; `ANM-UI-001` to gameplay; toggle `ANM-UI-010`. |
| Sounds | `MUS-001` continues softly; UI SFX. |
| Back behaviour | Closes to Map; focus returns to selected node. |
| Edge cases | 150% text grows panel vertically or scrolls, primary stays visible; 20:9 safe area; rapid "Let's go" debounced; level data invalid → error dialog, Map unchanged; story beats queued for level play after "Let's go" (intro beat first), not on this screen. |
| Accessibility | Focus starts "Let's go"; goal chips have icon+text not colour only; portrait has alt text ("Grandpa, a giant brass-and-oak tortoise Walker"); toggle labelled "Gentle Assist, off. Softens Walker wobbles by 25%. Does not affect stars." |
| Analytics | `ANL-015 gentle_assist_changed` on toggle; `ANL-005 level_start` when level entry completes. |

### SCR-PLAY-01 — Gameplay and HUD
| Field | Content |
|---|---|
| Screen ID | `SCR-PLAY-01` |
| Purpose | Core play: read Tilt Dial/forecast, move Tumble, manipulate objects/tools, complete goals and still-hold. |
| Requirements | `REQ-001..011`, `REQ-017`, `REQ-028` |
| Preconditions | Level loaded from Pre-Level (or Retry/Replay). |
| Layout | World scene 1920×1080: background layers, deck, homes, objects, Tumble. **Top-left:** goal chips row (Beacon/Chimes/Valves/Drowse) + Pin counter `n/3` + Gentle Assist leaf chip (if on). **Top-center:** `AST-UI-008` Tilt Dial 320×180 px with numeric `T`, band label, forecast strip (next 2 events, icon+label+countdown), hold ring overlay `ANM-UI-031`. **Top-right:** Hint, Undo, Pause icon buttons (56 px visual, 48 dp touch) in safe inset. **Bottom-left (touch):** movement pad (`CTRL-01`). **Bottom-right:** large Grab/Place button (primary style), Hop button, Interact button arranged for one-hand reach. **Bottom-center:** optional caption/subtitle strip (toggles), contextual chip (e.g., "Carry a grey Drowse node here"). **Debug/Weight View:** hold Tilt Dial 0.4 s or Settings toggles `AST-OBJ-014` weight glyphs. |
| Elements | World assets (`AST-WORLD-*`, `AST-CHAR-*`, `AST-OBJ-*`), HUD `AST-UI-008`, `AST-UI-009`, `AST-UI-010`, `AST-UI-003`, `AST-ICON-002` icons (hint/undo/pause/leaf), `AST-OBJ-014` overlays, `AST-VFX-*` particles, controls overlay (touch only). |
| States | Playing; story overlay open; tutorial coach; hint open; paused; hold active (ring); critical (danger border glow + vibrate text, no red full flash); fail transition; complete transition; reduced motion; sound off; 150% text; Gentle Assist on. |
| Actions | `CTRL-01..12`; goal chip updates (`ANM-UI-037`); dial settle (`ANM-UI-030`); hold ring (`ANM-UI-031`); Pin counter (`ANM-UI-036/043`); mood icon (`SFX-GP-027..029`); event tell/forecast (`SFX-GP-017/018/019/021/035/036`); fail (`ANM-UI-032` → `SCR-FAIL-01`); win (`ANM-GP-013` → `SCR-WIN-01`); Hint → `SCR-HINT-01`; Pause → `SCR-PAUSE-01`; tutorial overlay `SCR-TUT-01`; story beat overlay `SCR-STORY-01`. |
| Animations in/out | `ANM-UI-001` in; on complete/fail `ANM-UI-032` / win sequence (`reward-map.md` / `animation-audio.md` §2.1). |
| Sounds | Level `MUS-002..007` adaptive stems; SFX per `animation-audio.md`; SFX-UI for HUD. |
| Back behaviour | Opens `SCR-PAUSE-01` (never leaves immediately); Android back same; if story overlay open, first Back skips/closes story; if hint open, closes hint. |
| Edge cases | Rapid taps debounce 300 ms; multi-touch move+hop allowed; background/call auto-pauses and saves; low FPS logic fixed-step; Tumble off-deck auto-rescued; invalid placements rejected with soft nudge; 20:9 notch safe area; 150% text chips wrap/scroll; app resume shows Pause; no network dependence. |
| Accessibility | Touch targets ≥48 dp/96 px visual; keyboard/gamepad parity; Tilt Dial band uses colour+pattern+glyph+text; forecast always icon+text+countdown; sound-off substitutes for every SFX; reduced-motion replaces taps/particles/shake with static badges/text, caps tilt visual; haptics optional; captions for Walker tells available; focus can reach HUD controls in order Pause → Hint → Undo → controls; screen reader announces band changes/events/goals. |
| Analytics | `ANL-005 level_start`, `ANL-006/007` via summaries, `ANL-008 level_quit`, `ANL-009 hint_used`, `ANL-010 undo_used`, `ANL-011 reset_used`, `ANL-012 walker_event`, `ANL-013 pin_collected`, `ANL-014 mood_changed`, `ANL-015 gentle_assist_changed`, `ANL-016/017` via story overlay; all consent-gated. |

### SCR-TUT-01 — Tutorial Coach overlay
| Field | Content |
|---|---|
| Screen ID | `SCR-TUT-01` |
| Purpose | Teach one idea at a time with short prompt, ghost pointer/highlight, skip/replay; never blocks play or fails the player. |
| Requirements | `REQ-010`, `REQ-028` |
| Preconditions | Level has tutorial/reminder prompt and `tutorial_complete`/tip flag allows it. |
| Layout | Compact non-modal coach card top-center below dial or left above controls: icon + one short line + step dots `1/4` + text button "Skip tips"; pointer/highlight overlay via `ANM-TUT-001..004`. Card uses `AST-UI-006-panel` styling at 60% width max, never covers Tilt Dial, goal chips or target. |
| Elements | Card frame (`AST-UI-006` panel style), `AST-ICON-002` step icon (hint/hand/leaf), pointer/highlight overlays, Skip tips text button. |
| States | Step prompt; nudge on wrong input; completed step; all tips skipped; replay tips (from Settings) re-enables; reduced motion static pointer arrow; sound off captions. |
| Actions | Player performs target action → advance (`ANL-003`); Skip tips → hide all tutorial prompts for this profile, save flag; last step complete → `ANL-004 tutorial_complete`; wrong input → `ANM-TUT-004` + `SFX-UI-004`, no fail; pointer animations `ANM-TUT-001..004`. |
| Animations in/out | `ANM-UI-012` style toast-like slide in (80 ms variant of card), `ANM-UI-001` not used; `ANM-TUT-*`. |
| Sounds | Soft UI tick only (`SFX-UI-003/015`); no voice-over. |
| Back behaviour | Back opens Pause; tutorial state persists for the attempt; no loss. |
| Edge cases | Prompts appear only when relevant and never overlap story/fail/win; rapid skip debounce 300 ms; 150% text card expands upward; captions always on if sound off; 20:9 safe area. |
| Accessibility | One line ≤80 chars, large body text, icon+text; pointer motion replaced by static arrows; every prompt has sound-off and reduced-motion variant; skip focusable at all times. |
| Analytics | `ANL-003 tutorial_step` per shown/advanced step; `ANL-004 tutorial_complete` when first-10 tutorial sequence completes; skipped recorded in params of the next step? Use `tutorial_step` param `skipped:true` on skip. |

### SCR-STORY-01 — Story Beat overlay
| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Deliver a 2-line story beat with optional illustration and guaranteed skip/replay. |
| Requirements | `REQ-014`, `REQ-017`, `REQ-028` |
| Preconditions | Triggered by Boot (STB-001), level entry/exit, chapter card, credits, or Walker Log replay. |
| Layout | Dimmed background; centered `AST-UI-012` story card 1200×480 px (max 72% width) with speaker ribbon top-left, character portrait/world vignette at left 30% (or centered wide for narrator), two large lines at right, page dots, primary "Continue"/"Next" bottom-right, "Skip" pill top-right. |
| Elements | `AST-UI-012` card, `AST-CHAR-*` portrait or `AST-WORLD-*`/`AST-CRED-001` vignette, `AST-UI-001/002` buttons, `AST-ICON-002` skip/back icons. |
| States | Line reveal (default both lines visible immediately for readability; optional fade only if motion allowed); last beat; replay mode (badge "Replay from Walker Log", no reward change); skipped; reduced motion static; 150% text (card grows, text wraps, buttons stay visible). |
| Actions | Continue/Next → next line or close; Skip → close, mark seen, `ANL-017`; close → invoke follow-up (next beat / map / summary); replay close → Walker Log; SFX `SFX-UI-011`, `SFX-STORY-001` for reveal beats; ANM `ANM-UI-018`, `ANM-UI-045`. |
| Animations in/out | `ANM-UI-018`, `ANM-UI-045`; reduced motion static. |
| Sounds | Current music ducked −8 dB; `SFX-UI-011` page/card; `SFX-STORY-001` on reveal-tagged beats; no VO; captions are the text itself. |
| Back behaviour | Back = Skip (records seen, closes). Never blocks progression; no purchase prompt. |
| Edge cases | Rapid Advance/Skip debounce 300 ms; two lines ≤72 chars each per `narrative.md`; 35% expansion + 150% text must wrap inside card; no more than 2 lines; app background pauses story; if skipped on first view, still unlocked in Walker Log. |
| Accessibility | Text is real TMP text (not baked); high contrast; speaker name has role; focus starts Primary Continue; Skip reachable in one Tab/one touch; captions always visible; no audio-only meaning; reduced motion removes card slide/medallion pop. |
| Analytics | `ANL-016 story_beat_seen` on display/close; `ANL-017 story_skipped` on Skip; no analytics event for Walker Log replay (local only) or params mark `replay:true` and suppressed for consent? Keep simple: replay does not fire `ANL-016`; no online data. |

### SCR-PAUSE-01 — Pause
| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Safe pause with Resume, Reset, Hint, Settings, Replay Tips, Leave; explains that unfinished attempts reset on resume/leave. |
| Requirements | `REQ-017`, `REQ-025` |
| Preconditions | Back/Pause in `SCR-PLAY-01` or auto-pause on background. |
| Layout | Centered modal `AST-UI-006-modal` 760×760 px with heading "Paused", level name + "This level restarts from the beginning if you resume after closing the app." info line, vertical button stack: Resume (primary, focused), Hint (secondary), Reset Level (secondary; hold 0.6 s radial ring), Settings (secondary), Replay Tips (secondary, visible once tutorial exists), Leave Level (secondary). Sound/music sliders quick row optional (not required; Settings has them). |
| Elements | `AST-UI-006` modal, `AST-UI-001/002` buttons, `AST-ICON-002` icons (play/hint/reset/settings/back). |
| States | Default; Reset holding (`ANM-UI-009` ring); auto-paused on focus loss; reduced motion; returning from Settings/Consent reopens pause. |
| Actions | Resume → play; Reset → hold 600 ms → reset level entry, `ANL-011`; Hint → `SCR-HINT-01`; Settings → `SCR-SET-01`; Replay Tips → set replay flag, show first tip when resume; Leave → `SCR-QUIT-01`; SFX `SFX-UI-001..008`; ANM `ANM-UI-002`, `ANM-UI-039`, `ANM-UI-009`. |
| Animations in/out | `ANM-UI-039` tray drop, `ANM-UI-002`; reduced motion static panel. |
| Sounds | Music/SFX duck −10 dB over 120 ms; `SFX-UI-002`; no tension loop. |
| Back behaviour | Back/Resume closes Pause; Android back same; never loses persistent progress. |
| Edge cases | Auto-pause on background cannot be dismissed before resume; rapid reset taps need full 600 ms hold; Reset does not change saved stars/Pins; 150% text scrolls stack; 20:9 safe area. |
| Accessibility | Focus starts Resume; Reset labelled "Hold to reset level"; all actions keyboard/gamepad; info line readable; no timer. |
| Analytics | `ANL-011 reset_used` on reset; `ANL-008 level_quit` when Leave confirmed; `ANL-010 undo_used` is in-play only. |

### SCR-HINT-01 — Hint popup
| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Free, unlimited three-tier hints derived from the validated solution/solver. |
| Requirements | `REQ-011`, `REQ-017`, `REQ-028` |
| Preconditions | From HUD Hint or Pause; level in play. |
| Layout | Centered-right overlay panel `AST-UI-006-panel` 760×560 px: heading "Need a nudge?", three tabs Read / Next / Show me; body icon + 1–2 short lines (localization keys); footer note "Always free. No limit."; Close/Done secondary; tabs and text never cover the Tilt Dial or the main target area beyond a ghost highlight. |
| Elements | `AST-UI-006` panel, `AST-UI-002/003` buttons, `AST-ICON-002` hint/leaf/close icons, `ANM-TUT-001..003` ghost pointer/highlight overlays. |
| States | Default Read; Next (exact action highlight); Show me (ghost 1–2 steps); loading (solver, spinner ≤500 ms); no-route (suggests Reset); reduced motion static pointer/target ring; sound off all text. |
| Actions | Tab select (`ANM-UI-023`, `SFX-UI-003`); request tier (`ANL-009 hint_used`, tier param); Show me plays ghost only, never alters state; close → back to play; if advice says Reset, provide "Open Pause → Reset" hint path (not auto-destructive). |
| Animations in/out | `ANM-UI-020`, `ANM-UI-023`, `ANM-TUT-001..003`; reduced motion static highlights. |
| Sounds | `SFX-UI-006` open; `SFX-UI-003` tab; no voice-over. |
| Back behaviour | Back closes hint and returns to play/Pause without state change. |
| Edge cases | Rapid tab/tap debounce 300 ms; hint request while solver busy queues once; hint after arbitrary player state uses bounded search; if no solution within budget, Tier 1 principle + Reset suggestion only (never a wrong step); no hint currency/ads/IAP. |
| Accessibility | Full text, icon companions, focus order tabs → Close, ghost overlays have text equivalent; 150% text wraps; screen reader reads hint body and tier. |
| Analytics | `ANL-009 hint_used` with params `tier` (read/next/show_me), `level_id`; free hint count only for design tuning, not displayed as pressure. |

### SCR-WIN-01 — Level Complete
| Field | Content |
|---|---|
| Screen ID | `SCR-WIN-01` |
| Purpose | Celebrate completion, show truthful stars/Pins/Bond/walker reaction, save, preview next step. |
| Requirements | `REQ-006`, `REQ-013`, `REQ-014`, `REQ-015`, `REQ-025`, `REQ-028` |
| Preconditions | Hold complete triggers win transition. |
| Layout | Dimmed world; centered storybook result panel `AST-UI-006-modal` 1280×760 px: heading "Steady!" + level name; left 40% Walker celebrate illustration; right 60%: 3 star slots, Pin trio `n/3`, centered finish badge ("Centered finish!" if achieved), Bond bell row if earned, soft stats line (hints/undos/time, informational), next unlock teaser; bottom buttons: primary "Continue" (if story beat queued) or "Next level"/"Chapter map" (finale), secondary "Replay" & "Map". No purchase/shop/ad. |
| Elements | `AST-UI-006`, `AST-UI-010` stars/pips, `AST-UI-009` chips, `AST-CHAR-*` Walker, `AST-UI-001/002` buttons, `AST-ICON-002` icons; `ANM-UI-040/041/042`, `ANM-VFX-004`, Walker celebrate `ANM-CH-*`. |
| States | Reveal (skipable by tap "Skip"); 1/2/3★ variants; pin trio; bond bell milestone; chapter finale (chapter card next); replay (no new Bond but star/Pin improvements acknowledged); reduced motion static card; 150% text scroll. |
| Actions | Primary → next beat/level/map; secondary Replay → reload level; Map → `SCR-MAP-01`; Skip reveal → final values; save occurs before animations finish; SFX `SFX-WIN-001/002/003`, `SFX-UI-012`, `SFX-MILE-003` if bond; `ANL-006`, `ANL-018` finale, `ANL-019` bond, `ANL-013`? pin events fired in play. |
| Animations in/out | `ANM-UI-002` panel + `ANM-VFX-004` + `ANM-UI-040/041/042`; timeline in `animation-audio.md` §2.1. |
| Sounds | 200 ms quiet dip then win stinger; Walker celebrate; music afterglow pad; no ad/purchase CTA. |
| Back behaviour | Back/Android back → Map (saved); if story beat pending, Back skips beat as seen → Map; never lose completion. |
| Edge cases | Rapid taps debounced 300 ms; double completion idempotent (no duplicate Bond/Pins/star downgrade); app killed on result → completion already saved (replay if not); 20:9 safe area; 150% text keeps primary button visible; reduced motion no confetti/slow-mo. |
| Accessibility | Focus starts primary; result values readable text ("2 stars, 3 of 3 Pins, centered finish"); star/pin states icon+label; animation skipable; no flashing >3/s; captions for Walker reaction. |
| Analytics | `ANL-006 level_win` (params level_id, stars, pins, centered, hold_peak_st, hints_used, undos_used, time_s, assist_used), `ANL-018 chapter_complete` if finale, `ANL-019 bond_earned` if milestone; consent-gated. |

### SCR-FAIL-01 — Tip-Out / Retry
| Field | Content |
|---|---|
| Screen ID | `SCR-FAIL-01` |
| Purpose | Gentle recovery from Tip-Out: reassure, Retry fast, optional Gentle Assist after 3 fails, no shame/ads/purchase. |
| Requirements | `REQ-005`, `REQ-008`, `REQ-017`, `REQ-030` |
| Preconditions | Tip-Out at `SYS-010`. |
| Layout | Dimmed cushioned deck; centered modal `AST-UI-006-modal` 900×560 px: heading "A little wobble!", body "The deck tipped too far — but everyone is safe. Let's steady it together.", optional truthful near-miss line ("So close — 0.3 from green"), buttons: Retry (primary, focused, largest), Back to Map (secondary); after 3 fails in this session, one quiet optional row "Want a gentler walk? Gentle Assist softens the Walker's wobbles." [Turn on Gentle Assist] (secondary) / [Not now] (text). No ads, no purchase, no timer. |
| Elements | `AST-UI-006`, `AST-UI-001` Retry, `AST-UI-002` Back/Gentle Assist, `AST-UI-004`? no, `AST-ICON-002` retry/leaf/back icons. |
| States | Default; near-miss line (only if computed truthfully); Gentle Assist offer (once after 3 fails, not in tutorial, not re-nagged if declined this session); assist already on (no offer); reduced motion. |
| Actions | Retry → restore entry state in <1 s (`ANL-007` fail already recorded; retry not a new fail); Back to Map → Map; Turn on Gentle Assist → save setting, `ANL-015`, stay on fail screen with Retry focused; Not now → dismiss row for session; SFX `SFX-GP-031` on entry, `SFX-GP-032` on Retry; ANM `ANM-UI-032`. |
| Animations in/out | `ANM-UI-032` cushion transition + `ANM-UI-002`; reduced motion static cushion badge/panel, no desaturate animation. |
| Sounds | Soft cushion `SFX-GP-031`, gentle `SFX-UI-014`; no buzzer, no sad trombone, no ad. |
| Back behaviour | Back/Android back = Back to Map (failed attempt has no persistent progress to lose); Retry always available. |
| Edge cases | Rapid Retry taps debounce 300 ms; tutorial never reaches fail; 3-fail counter resets on level exit/Retry? Keep per-level per-session `fail_count_in_session`; if Gentle Assist declined, no repeat in same session; app background from fail saves nothing lost; near-miss line only truthful; 150% text panel scrolls with Retry pinned. |
| Accessibility | Focus on Retry; Retry and Back both ≥48 dp; failure reason icon+text; no red flash; reduced-motion static; sound-off text; screen reader announces failure and Retry action. |
| Analytics | `ANL-007 level_fail` at Tip-Out (params level_id, t_peak_st, band, fail_reason, attempt_index, assist_used, min_distance_st); no event for choosing "Not now". |

### SCR-LOG-01 — Walker Log (Story Journal, Bonds, Pins)
| Field | Content |
|---|---|
| Screen ID | `SCR-LOG-01` |
| Purpose | Replay story beats, review Walker Bonds and benefits, track Hearth Pins per level. |
| Requirements | `REQ-013`, `REQ-014`, `REQ-015`, `REQ-017` |
| Preconditions | From Menu or Map. |
| Layout | Full-screen parchment journal `AST-UI-006-panel` style with header "Walker Log", Back icon left, three tabs: Story / Walkers / Pins. **Story:** chapter tabs + list of 28 beats (seen: icon+title+snippet; unseen: lock + "Keep walking"); selecting seen beat opens `SCR-STORY-01` replay. **Walkers:** 5 Walker cards with portrait, name, Bond bells `n/3`, next milestone sentence, benefit description if earned; Tumble note at top. **Pins:** 24 rows/4 chapter groups with 3 pin pips each and totals `n/72`; no currency. |
| Elements | `AST-UI-006` panel, `AST-UI-007` cards, `AST-UI-010` bells/pins, `AST-UI-011` mini nodes optional, `AST-CHAR-*` portraits, `AST-ICON-002` icons (back, lock, star, pin, bond). |
| States | Story tab unseen/seen/replay; Walkers bond 0–3; Pins empty/partial/complete (3/3), all 72 complete emblem if achieved; fresh save empty states; reduced motion; 150% text scroll. |
| Actions | Tab switch (`ANM-UI-023`); page turn (`ANM-UI-029`); select beat → replay overlay; play epilogue from credits if finale complete? Credits accessible from Menu; return to Menu/Map on Back; SFX `SFX-UI-003/011/015`. |
| Animations in/out | `ANM-UI-001`, `ANM-UI-023`, `ANM-UI-029`, `ANM-UI-042` new bond; reduced motion cross-fade. |
| Sounds | `MUS-001` low; UI SFX; replay beat uses `SFX-UI-011`. |
| Back behaviour | Returns to previous screen (Map or Menu); closes replay overlay first if open; Android back same. |
| Edge cases | 28 beats/24 pin rows scroll; long translated text 150% wraps; replays never re-award Bond/Pins; unseen epilogue hides until finale complete; fresh save shows friendly empty copy (no guilt); app background keeps tab state. |
| Accessibility | Tab roles and labels; list items button roles; portrait alt text; bond benefit text spelled out (not icon-only); Pins `n/3` readable; focus order Back → tabs → content; 48 dp rows. |
| Analytics | No analytics for local browsing/replay; Walker Log content changes are already recorded by story/level events. |

### SCR-SET-01 — Settings
| Field | Content |
|---|---|
| Screen ID | `SCR-SET-01` |
| Purpose | Independent audio, motion/display, text, gameplay assist, privacy and about controls. |
| Requirements | `REQ-009`, `REQ-010`, `REQ-015`, `REQ-028`, `REQ-029` |
| Preconditions | From Menu, Pause or Credits. |
| Layout | Centered `AST-UI-006-modal` 1100×840 px with heading "Settings" and scrollable grouped list: **Audio** Master/Music/SFX sliders, Haptics toggle; **Motion & Display** Reduce motion, High contrast, Colourblind palette (Default / Deuteranopia-safe / Tritanopia-safe? Provide "Colour-safe patterns" on/off and palette mode), Weight View, Captions for audio cues; **Text** 100% / 150%; **Gameplay** Gentle Assist, Replay tips, Difficulty info? no; **Privacy** Analytics consent row "Review choices" → `SCR-CONSENT-01`; **About** Language: English (read-only), Version, Credits. Bottom primary Done, secondary Back; auto-save debounce 300 ms. |
| Elements | `AST-UI-006`, `AST-UI-004` toggles, `AST-UI-005` sliders, `AST-UI-002/001` buttons, `AST-UI-012` toast, `AST-ICON-002` icons (sound/music/haptics/leaf/consent/back). |
| States | Default; changed (toast "Saved" + `ANM-UI-034`); slider dragging; toggle; disabled language row; reset? no reset all; reduced-motion preview applies instantly; consent row shows current value (Off/On/Not chosen). |
| Actions | Toggle/slider → apply immediately, save debounced, `ANL-020 setting_changed` (param name, value; no sensitive data); Gentle Assist → also `ANL-015`; Review choices → `SCR-CONSENT-01`; Replay tips → shows first tutorial reminder on next level; Done/Back → parent screen; SFX `SFX-UI-009/010/013`. |
| Animations in/out | `ANM-UI-002`, `ANM-UI-010/011`, `ANM-UI-034`, `ANM-UI-012` toast; reduced motion cross-fade. |
| Sounds | `MUS-001` volume reflects slider live; UI SFX. |
| Back behaviour | Saves debounced changes and returns to parent (Menu/Pause); Android back same. |
| Edge cases | Rapid slider drag debounced; storage full on save → toast "Couldn't save setting — it will still apply this session" (`SCR-ERR-01`? non-blocking toast + log); haptics unsupported → toggle hidden or disabled with note; 150% text scroll list; changing text size wraps rows without clipping; 20:9 safe area. |
| Accessibility | All settings keyboard/gamepad/AT accessible; labels not colour-only; slider values announced; focus ring visible; 48 dp targets; "Reduce motion" and "High contrast" previews instant; consent entry equal prominence. |
| Analytics | `ANL-020 setting_changed`, `ANL-015 gentle_assist_changed`; only if analytics consent is on. |

### SCR-CONSENT-01 — Privacy and Analytics Consent
| Field | Content |
|---|---|
| Screen ID | `SCR-CONSENT-01` |
| Purpose | Opt-in choice for minimal anonymous analytics; also consent management/withdrawal from Settings; rejecting equal to accepting and fully playable. |
| Requirements | `REQ-029`, `REQ-030`, `EQ-20` |
| Preconditions | First launch after Menu (shown once as modal), or from Settings → Privacy. |
| Layout | Centered modal `AST-UI-006-modal` 920×640 px: heading "Help us make Wobble Stack steadier?", plain-language body (what is collected: anonymous level progress, fails, hint counts, device type/performance; what is never collected: name, contacts, location, advertising ID, text; can change anytime in Settings; game fully playable either way), two equal-size side-by-side buttons: **Don't share** (secondary, focused by default? focus neutral) and **Share anonymous data** (primary); link-like text button "Read more" expands inline details (no external link); close/back = no change/off. No pre-ticked toggle, no dark pattern, no repeated nagging. |
| Elements | `AST-UI-006`, `AST-UI-001` and `AST-UI-002` equal-width buttons, `AST-UI-012` info panel for details, `AST-ICON-002` consent/shield leaf icon. |
| States | First-launch undecided (default off); accepted; declined; withdrawn (from Settings, queue cleared); loading save; offline (choice stored locally; if accepted, events queue with cap 200); reduced motion static. |
| Actions | Share → set consent true, save, `ANL-021 consent_changed` (consent=true) then session events may queue; Don't share → set consent false, save, clear queue, no network event; Read more → expands inline details; Done/Back → Settings/Menu; SFX `SFX-UI-001/002/009/013`; ANM `ANM-UI-035`, `ANM-UI-002`. |
| Animations in/out | `ANM-UI-002`, `ANM-UI-035`; reduced motion static. |
| Sounds | `SFX-UI-001/002`; no ominous music. |
| Back behaviour | If first-launch prompt: closes as "not now" (consent remains off/undecided; game proceeds playable); from Settings: returns to Settings. Never blocks play. |
| Edge cases | Rapid double tap debounced 300 ms; changing choice multiple times commits last; withdrawal clears queue immediately; offline accepted choice queues capped events; save failure → choice still respected in memory + error toast; consent never required for core play. |
| Accessibility | Both choices equal visual size and prominence; body text 4.5:1; focus starts neutral heading/details or first button with visible ring; screen reader reads full explanation; 150% text expands modal/scrolls; no tiny close icon only. |
| Analytics | `ANL-021 consent_changed` only fires after an affirmative choice (param consent=true/false? Firing on decline would violate no-events-before-consent; therefore decline is stored locally only and `ANL-021` fires only after opt-in, including later withdrawal with consent=false? Withdrawal can be sent as last event? Safer: `ANL-021` only when consent true; withdrawal is local and clears queue. Document in analytics doc). |

### SCR-CRED-01 — Credits and Licences
| Field | Content |
|---|---|
| Screen ID | `SCR-CRED-01` |
| Purpose | Warm credits, epilogue line if finale complete, font/audio/art licences and AI/commission disclosure. No external links at launch. |
| Requirements | `REQ-014`, `REQ-031` |
| Preconditions | From Menu anytime; from Win finale. |
| Layout | Background `AST-CRED-001`; scrollable parchment column center (max 900 px wide): "Wobble Stack — The City That Never Stood Still", team credits roll, "Made with warmth…" thank-you line, epilogue block (canon STB-028 + `EPI-001/002/003` variant if finale complete), licences block (Fredoka, Atkinson Hyperlegible — SIL OFL 1.1; original art/audio; tools and platform notices), AI/commission disclosure note, version; Replay ending button if finale complete (plays `ANM-WORLD-005` showcase); Back button top-left. |
| Elements | `AST-CRED-001`, `AST-UI-006-panel`, `AST-UI-002` Back, `AST-UI-001` Replay ending (if unlocked), `AST-ICON-002` back/play icons; text keys. |
| States | Default scroll; finale not complete (epilogue hidden, Replay hidden, no spoiler); finale complete (epilogue + replay); reduced motion static illustration and manual scroll; 150% text scroll. |
| Actions | Scroll; Replay ending → plays `ANM-WORLD-005` / `SFX-MILE-002` showcase, then returns; Back → Menu; SFX `SFX-UI-001/002`. |
| Animations in/out | `ANM-UI-001`; ending showcase uses `ANM-WORLD-005` (static in reduced motion). |
| Sounds | `MUS-008` base/swell/finale layers softly; `SFX-MILE-002` on replay ending only. |
| Back behaviour | Returns to Menu (or Win summary if opened from finale flow — in that flow primary is Continue to Credits, Back = Map). |
| Edge cases | 150% text scrolls; long names/licences wrap; no external hyperlinks require parent gate; app background saves; replay ending doesn't re-award anything. |
| Accessibility | Real text, high contrast, focusable Back/Replay, scrollable with keyboard/gamepad; captions/credits readable; ending showcase skippable and static in reduced motion. |
| Analytics | None (local screen); session_end fires on app exit if consented. |

### SCR-ERR-01 — Error, Offline and Save Recovery popup
| Field | Content |
|---|---|
| Screen ID | `SCR-ERR-01` |
| Purpose | Friendly plain-language error, recovery and offline handling; never raw codes or personal data. |
| Requirements | `REQ-017`, `REQ-025`, `REQ-027` |
| Preconditions | Save read/write failure, invalid level data, audio/asset missing (non-fatal logged), storage full, load failure. |
| Layout | Centered modal `AST-UI-006-modal` 840×480 px: icon (info/leaf), clear plain-language title + one short body ("We couldn't read your saved journey. Your backup is still safe."), primary recovery action (Retry / Try backup / Continue offline) and secondary safe action (Start fresh only after backup failure; Continue offline for non-blocking errors); tiny expandable "Details for support" shows sanitized code only (no paths/PII). |
| Elements | `AST-UI-006`, `AST-UI-001/002`, `AST-ICON-002` info/leaf icons. |
| States | Recoverable error (Retry), save corruption main→backup, both corrupt (Start fresh / Retry), storage full write failure (Continue session / Retry), invalid level (Back to Map), non-fatal asset missing (Continue + log), offline (normal play continues; no error). |
| Actions | Retry → rerun operation; Try backup → load `.bak`; Continue offline/in session → proceed without persistence with warning; Start fresh → only after both files unreadable, double confirm via `SCR-QUIT-01`-style confirm; Back to Map → Map; SFX `SFX-UI-014`; ANM `ANM-UI-002`. |
| Animations in/out | `ANM-UI-002`; reduced motion static. |
| Sounds | `SFX-UI-014` soft comfort; no alarm. |
| Back behaviour | Non-blocking errors: Back = Continue. Blocking save corruption: Back does nothing until primary/secondary choice (focus trapped within modal); never deletes a readable backup automatically. |
| Edge cases | Crash during save leaves temp ignored and main/backup intact; storage full keeps previous save; unknown newer save version refuses overwrite with message + Retry/Continue without saving; log sanitized (no full paths/tokens/PII); offline never blocks normal play. |
| Accessibility | Clear title/body, focus on primary recovery, destructive "Start fresh" never default focus, high contrast, screen reader reads details; 150% text scroll. |
| Analytics | `ANL-024 error_logged` (error_code sanitized, screen, recoverable bool), `ANL-025 save_failure` (operation, reason enum); only when consent on; also kept in local sanitized diagnostic log. |

### SCR-QUIT-01 — Leave / Quit Confirmation
| Field | Content |
|---|---|
| Screen ID | `SCR-QUIT-01` |
| Purpose | Confirm leaving gameplay or exiting app; protect the player from accidental loss without nagging. |
| Requirements | `REQ-017`, `REQ-025` |
| Preconditions | Pause → Leave, or Menu → Back/Quit, or corrupted-save Start fresh double-confirm. |
| Layout | Centered modal `AST-UI-006-modal` 720×420 px: title/body per context: (a) leave level: "Leave this level? Your place here will reset. Completed levels and Pins are saved." buttons Stay (primary, focused) / Leave (secondary); (b) quit app from menu: "Leave Wobbleton? Your journey is saved." Stay (primary) / Quit (secondary); (c) Start fresh: "Start a new journey? Your old save can't be recovered." Stay/Keep save (primary) / Start fresh (secondary, requires second confirm tap or hold 0.8 s? Use hold 0.8 s). |
| Elements | `AST-UI-006`, `AST-UI-001/002`, `AST-ICON-002` back/leaf icons. |
| States | Default; hold-to-start-fresh ring; reduced motion. |
| Actions | Stay → close to Pause/Menu; Leave → discard only current attempt → Map (`ANL-008 level_quit reason=leave_level`); Quit → save and exit app (`ANL-023 session_end reason=user_quit`); Start fresh → hold 0.8 s → clear save after double confirm → Menu fresh; SFX `SFX-UI-001/002`. |
| Animations in/out | `ANM-UI-002`, hold ring `ANM-UI-009`; reduced motion static. |
| Sounds | `SFX-UI-002`; no guilt cue. |
| Back behaviour | Back/Android back = Stay (safe default). |
| Edge cases | Rapid taps debounce; OS back during quit cancels; progress saved before Quit; never lose completed levels/Pins; hold-to-wipe prevents accidental loss; 150% text wraps. |
| Accessibility | Focus on Stay; destructive action secondary and not default; clear labels; keyboard/gamepad; screen reader reads consequences; 48 dp. |
| Analytics | `ANL-008 level_quit` on Leave; `ANL-023 session_end` on Quit (reason user_quit, duration, levels_completed_session); Start fresh logs local only. |

## 3. System UI rules (applied)

- **Main menu:** 4 primary entries max (Continue/Start, Walker Log, Credits, Settings); Continue/Start largest and in lower-left half for one-hand phone reach; no daily gift, ad, shop, battle pass or notification badge; next reward/progress visible as current chapter/Pins ribbon; Settings reachable in one tap.
- **Back:** closes top popup first, then parent; gameplay Back opens Pause; Android back never instantly drops a level; focus restored to invoking element.
- **Rapid taps:** all navigation/action buttons debounce ≥300 ms; confirmation dialogs only accept one choice; Retry, Reset, Skip and Save are idempotent.
- **Lifecycle:** pause on focus loss/background; stop sim clock; save settings/progress/consent debounced/immediate; restore audio focus over 160 ms; no network dependency anywhere; app resume returns to Pause (if in level) or current screen.
- **Rate prompt:** not in launch scope (`N/A`). If added later: only after a 3★ win or chapter completion, never after fail/tutorial, max once per 90 days, never incentivised, dismiss equal prominence.
- **Consent:** first-launch prompt once after Menu; re-open from Settings; both choices equal size; declining stored locally only and never blocks play; withdrawal clears queue.
- **Popup stack rules:** only one modal at a time; toast can coexist above modal but never receives focus or blocks input; Story overlay pauses sim; Hint does not pause but blocks gameplay input while open; Pause blocks sim and gameplay input; Error blocking modal blocks everything until choice; Back handled top-down.

## 4. Visual identity and 2.5D look application

See `art-assets.md` §1–§3 for pillars, adjectives, reference images, world descriptions and the full 2.5D look table. UI applies it as:
- All panels/cards/popups/buttons use bevel + layered face + warm brass rivets/teal inner line + soft drop shadow from elevation stack (ELEV-0..3); **no flat unshaded final rectangles**.
- `AST-UI-001/002` buttons look raised by 8/12 px and travel that exact height on press; icon buttons 6 px.
- HUD Tilt Dial is a physical brass gauge with cream face and tick marks; band arcs add pattern + glyph, never a flat colour bar alone.
- Reward-hit colours come only from `reward-map.md` §1; base UI stays calm cream/brass/teal; brightest sunrise gold reserved for Level 4–5 hits/milestones.
- UI high-contrast mode: stronger 3 px ink outlines, solid cream backing behind text on world, remove low-contrast texture, keep depth but flatten baking; reduced motion removes all elevation bounce/shimmer, keeping static shadows.

## 5. Colour tokens

Contrast ratios below are sRGB relative-luminance ratios calculated for the design tokens (verify in-engine with a contrast tool at build).

| Token | Hex | Usage | Contrast pair (ratio) |
|---|---|---|---|
| `--c-primary` | `#C9953E` | Primary button face, accents, brass | Ink `#1E2430` on primary: **5.82:1** (PASS normal text) |
| `--c-primary-hi` | `#F0C76E` | Top-left button highlight, hover | Ink on highlight: **9.70:1** |
| `--c-primary-deep` | `#7A5524` | Brass lower lip/shadow accent | Decorative only |
| `--c-secondary` | `#2F6F73` | Secondary surfaces, focus inner ring, selected outline | Cream `#F4E7CC` on teal: **4.71:1** (PASS normal text) |
| `--c-secondary-deep` | `#1E4A4D` | Dark teal screen backing / strong panel | Cream on deep: >7:1 (verify) |
| `--c-secondary-light` | `#7FC8BE` | Teal highlights, spring/chime accents | Ink on light teal: >7:1 |
| `--c-accent` | `#CC6B49` | Coral accent, highlights | Ink on coral: ~4.9:1 (verify); use ink text only |
| `--c-bg-1` | `#9CCBD3` → `#F6D9A8` | Morning sky gradient/world backdrop | Ink on sky: **8.81:1** |
| `--c-bg-2` | `#F3E3C2` | Parchment backdrop/story card | Ink on parchment: ~12:1 |
| `--c-surface` | `#F4E7CC` | Panel/card/button face | Ink on surface: **12.70:1** |
| `--c-surface-2` | `#EAD6AE` | Inset/secondary surfaces | Secondary text `#4E5A66` on surface-2: **4.95:1** (PASS) |
| `--c-text-primary` | `#1E2430` | All body/heading text on light surfaces | 12.70:1 on surface |
| `--c-text-secondary` | `#4E5A66` | Captions, helper text, metadata | 5.76:1 on surface; 4.95:1 on surface-2 (PASS) |
| `--c-success` | `#4F7D4C` (text/icon), `#5C8A5A` (arc fill) | Safe band, done badges | Pair with check glyph + "Safe"; cream text on success fill only ≥18 px bold or use ink on cream badge (3.92:1 cream on fill fails normal text → **never small cream text on success fill**) |
| `--c-warning` | `#C07A1E` / arc `#D98A2B` | Warning band | Ink text on amber badge >5:1; dashed triangle + "Close to tipping" |
| `--c-error` | `#B5483C` | Critical/fail icons, destructive outline | Cream on error **4.33:1 fails normal text** → use ink `#1E2430` text on cream badge or large bold cream text with icon; never rely on red alone |
| `--c-disabled` | `#A7A199` | Disabled fills; ink text 4.5:1? Use `#6B675F` label on `#E6DCC6` for readable disabled text | verify disabled label ≥4.5:1; lock glyph present |
| `--c-focus-ring` | outer `#F4E7CC` + inner `#2F6F73` | Focus ring (4 px outer + 2 px inner) | Ring contrast ≥3:1 against cream, teal and world: verified by double ring |
| `--c-selected` | `#FFD15C` fill + check ribbon | Selected/locked distinction | Ink on gold: **10.76:1** |
| `--c-pressed` | `#1E4A4D` overlay 20% | Pressed state darkening + travel | shape changes (down 8/12 px) |
| Gameplay safe | fill `#5C8A5A`, solid arc + check glyph + label "Safe" | Tilt Dial safe | Colour + solid pattern + check + text |
| Gameplay warning | fill `#D98A2B`, dashed arc + triangle + label "Warning" | Tilt Dial warning | Colour + dashed + triangle + text |
| Gameplay danger | fill `#C25B3A`, cross-hatch + double-bar + label "Danger" | Tilt Dial danger | Colour + hatch + double bar + text |
| Gameplay critical | fill `#B5483C`, diagonal stripes + cross + label "Tipping!" | Tip-Out imminent | Colour + stripes + cross + text + gentle pulse ≤2/s |
| Gameplay centered | fill `#FFD15C`, inner gold arc + star + label "Centered" | 3★ finish zone | Colour + inner arc + star + text |
| Drowse | `#8A8B8F` / `#C9C7BD` | Drowse nodes, mood | Soft purple-grey, sleepy closed-eye icon, never black/red |
| Rope / spring / chime / pin / platform | brass `#C9953E`, teal `#2F6F73`, amber `#F2A84B`, gold `#FFD15C`, wood `#A9794A` | Tool accents | Each tool also has unique icon and silhouette |

**Colourblind-safe palette variant:** Settings → "Colour-safe signals" (default **ON** for all players? Make pattern + glyph backups always-on, no toggle needed; offer "High contrast" and "Palette: Standard / Deuteranopia-friendly / Tritanopia-friendly" for colours). Deuteranopia/tritanopia-friendly variants shift safe/warning toward blue/orange+distinct luminance and rely on always-present solid/dashed/cross-hatch/striped patterns + check/triangle/double-bar/cross glyphs + labels. Reward colours keep shape/pitch backups; no information is colour-only.

## 6. Typography

| Role | Font | Weight | Size / line height at 1920×1080 | Notes |
|---|---|---|---|---|
| Title | Fredoka (`AST-FONT-001`) | SemiBold/Bold | 56 / 64 px | Screen/Menu/Win headings; allows 2-line wrap. |
| Heading | Fredoka | SemiBold | 40 / 48 px | Panel/section titles. |
| Subheading | Fredoka | Medium | 30 / 38 px | Card/Walker/Level names. |
| Body | Atkinson Hyperlegible (`AST-FONT-002`) | Regular/Bold | 26 / 36 px (minimum 24) | Story lines, help, settings labels; 150% option → 39 / 54 px. |
| Button | Atkinson Hyperlegible | Bold | 28 / 34 px | Uppercase avoided except short labels; icon + label. |
| Caption | Atkinson Hyperlegible | Regular | 22 / 30 px (minimum 20) | Metadata, captions, forecast labels; 150% → 33/45. |
| Number / HUD | Atkinson Hyperlegible | Bold tabular | 32 / 38 px (dial value 36) | Supports +/- and decimal; no slashed zero confusion. |
| Overline/chip | Atkinson Hyperlegible | Bold | 20 / 26 px | Short goal chips, Pins `n/3`, badges. |

- Licences: both SIL OFL 1.1; proofs recorded in `release-legal.md` licence register. Fallbacks: Fredoka → Nunito (rounded) → system rounded sans; Atkinson Hyperlegible → system sans-serif (Noto Sans / Arial) with glyph fallback. Launch language English (Latin Extended coverage), 35% text expansion reserve, RTL mirroring-ready layouts (`N/A` RTL languages at launch but containers use `start/end`).
- Text never baked into images (except approved logo wordmark). Numbers plain (`12`, `0.5`), units shown in helper text (stone-steps only in Weight View; main UI uses plain "Safe / Close to tipping" with needle); no currency/date formats needed. `Tilt` value displayed as `+2.4` with minus sign U+2212.

## 7. Layout and resolution

- **Reference:** 1920×1080 landscape; CanvasScaler `Scale With Screen Size`, reference 1920×1080, match width/height 0.5; safe-area root applies notch/rounded-corner insets on every screen; 48 px base side safe margin (plus notch) and 24 px top/bottom at reference; min control spacing 16 px reference (≥8 dp).
- **Supported aspect:** 16:9 to 20:9 landscape phones (1.78–2.22); 16:10 and 21:9 desktops clamped. Layouts anchor HUD to safe corners; panels max-width 86% of safe width and max-height 86% with internal scroll; backgrounds use aspect-fill crop with focal points (Tumble/Walker subject) defined per world.
- **Spacing scale:** 4, 8, 12, 16, 24, 32, 48, 64, 96 px; corner radii 12 (small), 20 (card/chip), 28 (panel), 36 (modal), 48 (pill), 50% (icon).
- **Touch targets:** visual ≥96×96 reference px / measured minimum **48×48 dp** for every interactive target (icon button visual 56–72 px with 48 dp hit); adjacent targets ≥8 dp apart; primary bottom-right actions within thumb arc.
- **Layout test matrix (manual, every UI test build):**

| Test ID | Resolution / aspect | Class | Checks |
|---|---|---|---|
| `LAY-01` | 1280×720 (16:9) | Low-end Android / small | All buttons reachable, text no clip at 100%/150%, dial visible. |
| `LAY-02` | 1920×1080 (16:9) | Reference phone / desktop | Pixel reference; focus order; safe areas. |
| `LAY-03` | 2340×1080 (19.5:9) | Notched phone | Notch/safe-area insets; HUD corners clear. |
| `LAY-04` | 2400×1080 (20:9) | Tall phone | Extreme 20:9; panel max-height scroll; dial not clipped. |
| `LAY-05` | 2560×1600 (16:10) | Tablet | Touch targets not too small; content max-width; map spacing. |
| `LAY-06` | 3440×1440 (21:9) | Desktop ultrawide (clamped) | Side pillarbox/clamped world; HUD safe inset; no stretched art. |
| `LAY-07` | 1024×768 (4:3 clamped) | Small desktop window | Min supported window: panels scroll, primary buttons visible, no overlap. |

## 8. Components

| Component | Dimensions / tokens at 1080p | States (all have visual + non-colour cue) | ANM / SFX | Notes |
|---|---|---|---|---|
| Primary button | 96 px min height (hero 112 px), radius 28, bevel 12 px, ELEV-1; padding 32×24; icon 40 px left | default, hover, focused, pressed, disabled/locked, loading (spinner), success | `ANM-UI-003..007`, `SFX-UI-001/003/013` | `AST-UI-001`; min touch 48 dp; label Atkinson Bold 28. |
| Secondary button | 88 px min height, radius 24, bevel 8 px | default, focused, pressed, disabled, selected | `ANM-UI-008`, `SFX-UI-002` | `AST-UI-002`; visually lighter than primary. |
| Icon button | 72 px visual circle, 48 dp hit, bevel 6 px | default, focused, pressed, disabled, holding (Reset ring) | `ANM-UI-009/026`, `SFX-UI-006/007/008/002` | `AST-UI-003` + glyph overlay. |
| Toggle | 128×64 px visual track, knob 56 px; row 72 px high | off, on, focused, disabled, saving | `ANM-UI-010`, `SFX-UI-009` | `AST-UI-004`; check/cross glyph + text. |
| Slider | track 480×40, knob 72, 10% detents | default, dragged, focused, disabled | `ANM-UI-011`, `SFX-UI-010` | `AST-UI-005`; percent label. |
| Tab | 160×64 px min, underline 6 px | default, focused, selected, disabled | `ANM-UI-023`, `SFX-UI-003` | Used in Hint, Log, Settings, Story. |
| Card | 3:2, radius 24, bevel 8, ELEV-2 | default, selected, locked, completed, focused, pressed | `ANM-UI-013/014`, `SFX-UI-003/004` | `AST-UI-007`. |
| Popup/panel | max 86% safe area; radius 36, bevel 10–12, ELEV-2/3; padding 48 | opening, open, closing, blocking, scrollable, reduced-motion static | `ANM-UI-002`, `SFX-UI-002/005/006` | `AST-UI-006` variants. |
| Toast | 420×96 max, radius 20, ELEV-3, bottom-right safe inset | info, success, warning, dismissed, reduced-motion static | `ANM-UI-012`, `SFX-UI-015` | Never blocks input; max 2 stacked; auto-dismiss 2.6 s. |
| Progress / hold ring | 240 px ring around dial; 8 px track; 4 tick marks | 0–100%, centered gold, reset, complete | `ANM-UI-031`, `SFX-GP-015/016/033` | Numeric label `x/2.0 s`; segmented in reduced motion. |
| Star rating | 3× 96 px stars | empty, filled, popping, reduced-motion instant | `ANM-UI-040`, `SFX-UI-012` | `AST-UI-010`. |
| Pin counter (resource chip; no currency) | 160×64 px chip; max 3 pips | 0/3, partial, full, bump, trio bloom | `ANM-UI-036/043`, `SFX-GP-022/034` | `AST-UI-009` + `AST-UI-010`; no currency value. |
| Badge/stamp | 72 px medallion | goal done, lock, notice, check | `ANM-UI-015/037`, `SFX-UI-013` | Non-colour glyph + label. |
| Tooltip | 320×auto px, radius 16, ELEV-3 | show, hide, pinned (touch long-press) | `ANM-UI-012` style fade, `SFX-UI-015` | Short helper; never sole carrier of critical info. |
| List item | 88 px min height, padding 24 | default, focused, selected, disabled | `ANM-UI-013/026`, `SFX-UI-003` | Walker Log/Settings. |
| Level node | 112 px visual circle (+hit 56 dp) | locked, available, completed, all_pins, current, focused, pressed | `ANM-MAP-001/002/005`, `ANM-UI-025/026`, `SFX-UI-003/013` | `AST-UI-011`. |
| Loading spinner | 96 px gear | loading, slow, done | `ANM-UI-027`, none | Static gear + text/bar in reduced motion. |
| Scroll view | viewport within panel; scrollbar 8 px | default, scrolling, bounce, edge, reduced motion no bounce | `ANM-UI-017`, `SFX-UI-015` | Keyboard/gamepad focus scrolls item into view; wheel/touch drag. |
| Confirmation dialog | modal 720×420, ELEV-3 | default, destructive hold, focused | `ANM-UI-002/009`, `SFX-UI-002` | `SCR-QUIT-01`; Stay focused by default. |
| Consent toggle/choice | two equal buttons + inline details | undecided, accepted, declined, withdrawn, focused | `ANM-UI-035`, `SFX-UI-013` | `SCR-CONSENT-01`; no pre-tick; reject = accept. |
| Parent-gate input | `N/A — no purchases/external links/UGC; add before enabling any` | — | — | — |
| Currency chip | `N/A — no currency exists`; Pin counter chip covers the resource-chip pattern | — | — | — |

**Component build notes:** all components use `ELEV` tokens from `art-assets.md` §3; shadows are separate sliced sprites or soft-shadow components, never baked into faces; focus ring is a separate overlay child so it is never clipped; every interactive component has a runtime `Selectable` with explicit navigation and `ContentSizeFitter`/layout group for 150% text.

## 9. Icon and asset inventory

Complete per-asset contract table and counts are in `art-assets.md` §5 and [`data/asset-register.csv`](data/asset-register.csv); every state/variant has a standalone prompt in `asset-engine.md`. UI-specific inventory summary:

| Asset ID | Name | Type | States / variants | Format / size | Atlas | Notes |
|---|---|---|---|---|---|---|
| `AST-LOGO-001` | Wobble Stack logo | Brand/UI | main (1) | PNG alpha 1280×440 | Standalone | Only asset with baked wordmark. |
| `AST-ICON-001` | App icon | Brand/UI | master (1) | PNG 1024×1024 | Standalone | Store 512 via `STORE-001`. |
| `AST-SPLASH-001`, `AST-MENU-001`, `AST-CRED-001` | Splash, menu, ending backgrounds | Background | master each | PNG 2560×1440 | Standalone | No baked UI/text. |
| `AST-UI-001` | Primary button | UI sprite | default, hover, focused, pressed, disabled (5) | PNG alpha 640×224, 9-slice 48 | Atlas_UI | ELEV-1 + bevel 12. |
| `AST-UI-002` | Secondary button | UI sprite | default, focused, pressed, disabled (4) | PNG alpha 640×224, 9-slice 48 | Atlas_UI | Bevel 8. |
| `AST-UI-003` | Icon button | UI sprite | default, focused, pressed, disabled (4) | PNG alpha 160×160 | Atlas_UI | 48 dp hit. |
| `AST-UI-004` | Toggle | UI sprite | off, on, disabled (3) | PNG alpha 256×128 | Atlas_UI | Glyph cues. |
| `AST-UI-005` | Slider | UI sprite | track, knob_default, knob_focused (3) | PNG alpha 512×128 / 128×128 | Atlas_UI | 10% detents. |
| `AST-UI-006` | Panel/modal/toast | UI sprite | panel, modal, toast (3) | PNG alpha 1024×1024, 9-slice 64 | Atlas_UI | ELEV-1/2/3. |
| `AST-UI-007` | Level card | UI sprite | level_default, level_locked, level_completed, level_selected (4) | PNG alpha 768×512, 9-slice 48 | Atlas_UI | Non-colour lock/star. |
| `AST-UI-008` | Tilt Dial | UI sprite | safe, warning, danger, critical, centered (5) | PNG alpha 640×360 | Atlas_HUD | Pattern + glyph per band. |
| `AST-UI-009` | Goal chip | UI sprite | default, done, locked (3) | PNG alpha 384×112, 9-slice 40 | Atlas_HUD | Text expansion safe. |
| `AST-UI-010` | Stars/pins pips | UI icon sprite | star_empty, star_filled, pin_empty, pin_filled (4) | PNG alpha 160×160 | Atlas_UI | Shape differs. |
| `AST-UI-011` | Map node | UI sprite | locked, available, completed, all_pins, current (5) | PNG alpha 256×256 | Atlas_Map | 5 states. |
| `AST-UI-012` | Story card frame | UI sprite | default, reveal, reduced_motion_static (3) | PNG alpha 1600×640, 9-slice 80 | Atlas_UI | Two-line safe area. |
| `AST-ICON-002` | Icon glyph set | Icon | 22 icons: hint, undo, reset, pause, play, home, map, settings, sound, music, haptics, leaf, lock, check, star, pin, bond, back, skip, close, info, consent | PNG alpha 128×128/cell, 11×2 atlas 1408×256 | Atlas_UI | Inked, consistent weight; no text. |

All UI buttons/cards/panels are animated by the ANM IDs in `animation-audio.md` §2 and sound IDs in §5. Audio cross-references: `MUS-001` menu/map, `MUS-002..007` levels, `MUS-008` credits.

## 10. Unity scene and prefab plan

- **Scenes (additive load strategy):** `Boot` (bootstrap, services, splash UI) → `MainMenu` (menu + shared modal canvas) → `Map` (Walker Trail + shared modal canvas) → `Gameplay` (level scene assembled from data + HUD + overlay canvas) → `Credits`. Only one base scene loaded at a time; overlays/popups are prefabs on `OverlayCanvas`; transition via `ANM-UI-001`; gameplay scene unloads chapter addressables on return to map.
- **Prefab list (IDs owner: UI programmer under art direction):**

| Prefab ID | Contents | Owner |
|---|---|---|
| `PF-UI-PRIMARY-BTN`, `PF-UI-SECONDARY-BTN`, `PF-UI-ICON-BTN` | Button image state layers, TMP label, icon slot, focus ring overlay, press travel tween, SFX hook | UI programmer |
| `PF-UI-TOGGLE`, `PF-UI-SLIDER`, `PF-UI-TAB`, `PF-UI-CARD`, `PF-UI-LEVEL-NODE`, `PF-UI-TOAST`, `PF-UI-MODAL` | Components per §8 with 150% layout support | UI programmer |
| `PF-HUD-ROOT` | Safe-area canvas, Dial (needle/band/forecast/hold ring), goal chips, pin counter, top-right buttons, touch controls | UI programmer |
| `PF-OVERLAY-STORY` | `AST-UI-012` card, portrait, text, Skip/Continue, page dots | UI programmer |
| `PF-OVERLAY-TUTORIAL`, `PF-OVERLAY-HINT`, `PF-OVERLAY-PAUSE`, `PF-OVERLAY-WIN`, `PF-OVERLAY-FAIL`, `PF-OVERLAY-QUIT`, `PF-OVERLAY-ERROR`, `PF-OVERLAY-CONSENT` | Screen-specific content per §2 | UI programmer |
| `PF-GAMEPLAY-LEVEL-ROOT` | World layers, deck, object container, Tumble, VFX pool, light rig, audio emitters | Gameplay programmer |

- **Canvas structure:** `Canvas_WorldHUD` Screen Space-Camera (or Overlay) sorting order 100, CanvasScaler 1920×1080 match 0.5, safe-area child stretches with inset; `Canvas_Overlay` sorting order 200 for story/tutorial/hint/pause; `Canvas_Modal` sorting order 300 for win/fail/settings/consent/error/quit; `Canvas_Toast` sorting order 400, non-interactive except explicit close; `Canvas_Fade` sorting order 500 for `ANM-UI-001`. UI Raycaster blocks gameplay input when any modal open; Hint blocks gameplay input but allows close; Tutorial card is non-blocking except skip button.
- **Sorting layers / orders (world):** `BackgroundFar` −1000, `BackgroundMid` −800, `BackgroundNear` −600, `DeckBack` −400, `GameplayObjects` −200..+200 sorted by (stack layer, x), `Tumble` 0 (rendered with y-sorting group), `DeckFront` 250, `Foreground` 600, `WorldVFX` 700, `StoryVignette` 800; UI canvases above. Exact parallax factors 0.15/0.40/0.75/1.20; ambient loops pause when HUD canvas disabled or pause/story open.
- **Folder structure (Unity project, to create at M1):** `Assets/Game/Scripts/{Domain,Application,Infrastructure,Presentation,Content}`; `Assets/Game/Art/{Brand,UI,Icons,World/C01..C05,Characters,Objects,VFX,Fonts}`; `Assets/Game/Audio/{SFX,Music,Mixers}`; `Assets/Game/Data/{Levels,Walkers,Strings,Config}`; `Assets/Game/Prefabs/{UI,Gameplay,Overlays,World}`; `Assets/Game/Scenes/{Boot,MainMenu,Map,Gameplay,Credits}`; `Assets/Game/Tests/{EditMode,PlayMode}`; `Assets/Game/ThirdParty`; `ArtSource/` (outside Assets, Git LFS). Addressables groups: `UI_Core` (always loaded, ≤40 MB), `World_C01..C05` (load per chapter, unload on map return), `Characters_<Walker>` (load with level), `Audio_SFX_<chapter>` (preload per level), `Audio_Music` (streamed); pools for particles, toasts, map nodes, list items; pools return on level exit.
- **Navigation stack & input blocking:** `UINavigator` (stack of screens/popups; Back pops top; focus restoration; 300 ms debounce). Modal blocks lower input & pauses sim; Story overlay pauses sim and blocks gameplay input; Hint blocks gameplay input while open; Toast never blocks.
- **Asset addressing / unload:** world/character/audio groups loaded via Addressables on pre-level confirm, unloaded after returning to Map; shared UI atlas always resident; level data JSON in Addressables `Levels_<chapter>`; load ≤1.0 s target (`ASM`).

## 11. UI acceptance criteria
- [x] Every screen and popup has an ID, layout, elements, states, actions, edge cases, accessibility and analytics in §2 (17/17).
- [x] Every interactive element has an asset ID or defined typography token (§8–§9).
- [x] Every component has every required state and a focus state for keyboard/gamepad (§8).
- [x] 2.5D look applied consistently: reference `art-assets.md` §3, no flat unshaded final rectangles; elevation ELEV-0..3 used everywhere (§4).
- [x] Every background/foreground/character/button state has real `ANM` IDs per `animation-audio.md` §2 (map in coverage table).
- [x] Reward colour combo from `reward-map.md` is wired to combo/reward UI (`AST-UI-008/010`, `ANM-UI-030/031/040/041`, `ANM-VFX-001..005`).
- [ ] All layouts pass the 7-resolution test matrix without overlap/clipping — **HOLD** (no build; `TC-UI-013..016`).
- [ ] Text remains readable at 150% scale without losing actions — **HOLD** (`TC-A11Y-008`).
- [x] No colour-only information and no unsafe flashing by design (patterns + glyphs + labels; flash limit in `accessibility-localization.md`).
- [x] All sounds, animations and analytics events use real IDs (`SFX-*`, `ANM-*`, `ANL-*` tables).
- [x] First-launch overlays comply with ethics: consent equal-prominence opt-in; no ads/purchases/notifications exist.
- [ ] Back, 300 ms debounce, focus loss and pause rules tested in engine — **HOLD** (`TC-UI-001..012`).

**Compliance note:** Follows `modules/ui-and-screens.md`. Sizes, tokens, states, ANM/SFX IDs and analytics events are real IDs defined in the linked files; no screen adds a shop, ad, purchase, daily reward, notification or social pressure. The 2.5D look system is owned by `art-assets.md` and applied, not redefined, here.
