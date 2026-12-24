# Accessibility and Localization — Wobble Stack

Owner module: `modules/accessibility-and-localization.md`. Measurable rules here are implemented by `screens-and-ui.md`, `art-assets.md` §3, `animation-audio.md` §4/§7 and `reward-map.md`; tests live in `test-notes.md` (`TC-A11Y-*`, `TC-UI-*`, `TC-ANI-*`, `TC-AUD-*`). Targets WCAG 2.2 AA for UI plus mobile platform accessibility guidance (`ASM` verification at build).

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance | Design implementation | Test IDs |
|---|---|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text (≥24 px regular / ≥19 px bold) and essential UI/graphics ≥ **3:1**; colour never the only signal. | Contrast check on every token pair (`screens-and-ui.md` §5); greyscale + colourblind simulation pass on all screens and gameplay states. | Ink `#1E2430` on cream `#F4E7CC` = 12.70:1; secondary `#4E5A66` on cream = 5.76:1; cream on teal `#2F6F73` = 4.71:1; ink on brass = 5.82:1. Warning/error never rely on small cream text on fill (fails 4.5:1) — ink on cream badge + icon instead. All gameplay bands pair colour + pattern + glyph + label. | `TC-A11Y-001`, `TC-A11Y-006` |
| Colourblind modes | Palette variant plus shape/icon/pattern backup for every colour-coded gameplay element. | Test all gameplay colours in protanopia, deuteranopia and tritanopia simulation; every band/state distinguishable by pattern+glyph+text. | Tilt Dial: solid/check/safe; dashed/triangle/warning; cross-hatch/double-bar/danger; stripes/cross/critical; inner arc/star/centered. Object weight glyphs 1/2/4 dots; tool icons; goal icons; Pin/star filled shapes; Settings "Palette: Standard / Deuteranopia-friendly / Tritanopia-friendly" + always-on patterns. | `TC-A11Y-001` |
| Sound-off play | Whole game completable with sound off; every critical audio cue has a visual, text or haptic substitute. | Complete all 24 levels/tutorial/prototype with audio muted; check each SFX row's sound-off substitute. | Every Walker tell has icon + label + countdown + body animation; band changes have pattern + glyph + text; hold has ring + numeric + ticks; goals/Pins/chime/Drowse/valve/Beacon/fail/win all have visible text/icon states; story is textual; `animation-audio.md` §5 sound-off column filled for every SFX. | `TC-A11Y-002`, `TC-AUD-008` |
| Reduced motion | Settings toggle removes screen shake, flash, zoom, rapid motion and parallax; replaces with static cues. | Compare each of 140 `ANM` rows with reduced motion on; no shake/slow-mo/parallax/particle bursts; gameplay still fully understandable and playable. | Settings → Reduce motion (independent toggle; follows OS setting on first launch if detectable, never forced off); all `ANM` rows carry an explicit RM alternative; camera cuts; ambient loops stop; reward cards static; tilt visual ≤3° static; event tells icon+text. | `TC-A11Y-004`, `TC-ANI-008` |
| Text size | Settings option for larger text ≥ **150%** of body size without clipping or losing actions. | Layout check at 100% and 150% on 7-resolution matrix (`screens-and-ui.md` §7); every screen and HUD readable; buttons remain reachable. | Text scale toggle 100% / 150% (body 26→39 px, caption 22→33 px); layouts use layout groups, scroll views, max-height panels with pinned primary actions; no fixed-width label boxes. | `TC-A11Y-008` |
| Screen reader and semantics | Every interactive element has a label and role; state changes are announced; focus order logical. | Screen-reader pass on menu, HUD, settings, consent, fail/win, story; live-region announcements for band/event/goal changes (platform screen reader on mobile + accessible UGUI labels). | `AccessibleLabel` components on all controls; `AccessibilityAnnouncer` for Tilt Dial band changes (debounced ≥500 ms), Walker event warning (once per occurrence), goal updates, fail/win, toast; portraits have alt text; HUD dial exposes "Tilt Dial, value +2.4 stone-steps, safe. Next: Grandpa's step in 2 seconds." | `TC-A11Y-006`, `TC-UI-009` |
| Keyboard and controller navigation | Complete play and navigation with keyboard and gamepad, visible focus, logical order, no focus trap. | Full menu → consent → 24 levels → credits by keyboard only and gamepad only; visible focus ring on every control; Back works. | Input System bindings `CTRL-01..12`; `UINavigator` explicit focus order; focus ring `ANM-UI-026`; Hint/Pause/Settings reachable; no mouse-only affordance; "Tap twice" alternative for hold actions. | `TC-INP-001..004`, `TC-A11Y-006` |
| Touch targets and one-hand play | Minimum **48×48 dp** targets; primary actions reachable one-handed on phones; adjacent targets spaced. | Measure every interactive bound on device (≥48 dp); primary Continue/Start bottom-left, main action buttons bottom-right thumb arc; spacing ≥8 dp. | HUD icon buttons visual 72 px/48 dp hit; movement pad bottom-left; Grab/Place large bottom-right; Hop/Interact above within thumb reach; menu primary in lower-left; no double-tap or multi-touch required. | `TC-A11Y-003`, `TC-INP-002` |
| Haptics toggle | Independent on/off; haptics never the only feedback. | Toggle test; with haptics off all 7 `HAP` events have visual/audio backup. | Settings → Haptics toggle; `HAP-001..007` map in `animation-audio.md` §7; every event has visual + sound. | `TC-AUD-010`, `TC-A11Y-003` |
| High contrast | Optional high-contrast mode/outline for gameplay objects and UI. | Visual check in low-light and bright-light scenarios; all text/UI/gameplay objects remain distinguishable. | Settings → High contrast: 3 px ink outline + solid cream backing behind HUD text, 2 px cream outline on world objects, stronger dial band patterns, remove low-contrast texture; static depth retained. | `TC-A11Y-006` |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; respect platform/WCAG guidance. | Frame-by-frame analysis of every VFX/ANM; flash counter pass; fail transition no red flash; reward glow local. | Combo/burst/payoff caps (flash duration ≤300 ms, local glows, no full-screen white); sky/dawn transitions slow gradients; warning pulse ≤2/s; `ANM-VFX-*` reviewed; scene lights change ≤3 times/s. | `TC-A11Y-005` |
| Captions and text alternatives | Captions for meaningful story and audio cues; no meaning carried only by sound. | Review every SFX sound-off substitute; enable captions strip shows "[Grandpa's step in 2 s]" / "[Huff sneezes]" / "[Chime rings]" / "[Walker is worried]". | Story cards always text; `caption strip` at bottom center (toggle, default ON) displays Walker tells, Sneeze/Roll/Gust, chime/dial safe/mood; all key words in HUD labels. | `TC-A11Y-002`, `TC-AUD-011` |
| Accessible tutorial | Tutorial follows tutorial rules and accessibility variants (standard, sound-off, reduced-motion, 150%). | Test first-10 tutorial prompts in standard, muted, reduced-motion and 150% text modes. | `SCR-TUT-01`: one line, icon + text + step dots, static arrow in reduced motion, no time limit, skip always visible, replay from Settings; prompts never audio-only. | `TC-TUT-001..005`, `TC-A11Y-010` |
| Pause and exit | Pause/leave safely without losing major progress. | Navigate every screen with Back/Home; backgrounding auto-pauses; quit confirm protects current attempt. | Pause via Back/Esc/icon; background auto-pause; leave confirm; completed levels/Pins/Bonds saved; in-room attempt reset is disclosed. | `TC-UI-004`, `TC-PLT-001` |
| Motor / cognitive support | No timed fail, no forced precision, no rapid-tap requirement; optional Gentle Assist; clear readable language. | Test with low-skill/accessibility testers; no fail from inactivity; hold actions have "tap twice" alternate (Settings → Input: Hold actions Standard / Tap twice). | Unlimited Undo/Reset/hints; Gentle Assist ×0.75 impulses; "Tap twice" alternative for Reset/Start fresh/Weight View holds; no QTEs, no timers, clear one-idea tutorial; plain-language UI. | `TC-A11Y-003`, `TC-INP-004` |

## 2. Gameplay-specific accessibility design

- **Tilt Dial is a four-signal instrument:** colour + pattern (solid/dashed/cross-hatch/striped/inner-gold) + glyph (check/triangle/double-bar/cross/star) + text label ("Safe / Warning / Danger / Tipping! / Centered") + numeric `T` and tilt arrow. Forecast strip always has icon + Walker-labelled text + countdown. A player who cannot see colour can play every level from patterns/glyphs/text; a player who cannot hear can play from visuals; a player with reduced motion gets static cues; a player with low colour vision gets palette options and shape cues.
- **Walker tells are never audio/colour-only:** each event has telegraphed countdown + label + icon + body animation + caption + optional haptic; the Tilt Dial forecast previews effective impulse after modifiers and explains mood/frightened effects via icon and text ("Frightened: next event +20%; stay in green 3 s to calm").
- **No punishment for accessibility choices:** Gentle Assist, hints, Undo, Reset, reduced motion, sound off, 150% text and "tap twice" hold actions never reduce stars, Bond, Pins, story or ending; no accessibility feature is monetised or nagged.
- **Screen reader gameplay:** the game is fully playable with visual + screen-reader summaries: dial value/band and next event are announced on change (debounced), goal/Pin/chime/fail/win announced; object manipulation requires visual targeting, so screen reader support targets menus/settings/consent/story/HUD status, and a detailed control guide is provided in Settings → Accessibility (honest limitation recorded in `OQ-014`; full non-visual gameplay is not claimed).
- **Colour-safe palette:** `accessibility-localization.md` §1; `screens-and-ui.md` §5 lists palettes; all state differences use two or more signals (e.g., filled star vs empty outline; pin check; lock glyph + dashed border; goal check badge).

## 3. Reduced-motion specification (exact)

| Effect | Default | Reduced-motion replacement |
|---|---|---|
| Camera shake | ≤2 px micro-shake only in Burst; none in Payoff | Removed entirely; static ring/badge |
| Slow motion | Level payoff optional 0.5× for 400 ms | Removed; instant result card |
| Zoom/push-in | Story/chapter gentle pan/zoom 3–6 s | Static card cut (140 ms cross-fade) |
| Parallax drift | Ambient overlay loops `ANM-AMB-001..020` | Loop disabled; static layer art only |
| Button bounce | 4 px overshoot spring 160–220 ms | Press travel removed; instant state + outline change |
| Particles/confetti | Petal/sparkle bursts up to 36 motes | No particles; static colour card, icon badge, text |
| Hold ring sweep | Clockwise sweep 2.0 s | 4-segment numeric bar `x/2.0 s` |
| Walker body tell | Roll/sneeze/bank body motion + sway | Static pose + icon + label + countdown + text; deck tilt visual capped at 3° |
| Map pan/avatar hop | Camera pan + hopping avatar | Instant map focus + avatar snap + drawn path |
| Story card motion | Slide/scale/medallion pop | Static storybook panel + full text + Skip/Continue |
| Tilt Dial needle | 6% overshoot settle | Direct snap to final angle + label/icon update |
| Fail transition | 25% desaturate + cushion inflate | Static "Cushioned — everyone is safe" badge + panel |

OS "Reduce Motion" is read on first launch as the default; the in-game toggle is authoritative and saved.

## 4. Sound-off substitution matrix (critical cues)

| Critical cue | Audio (examples) | Visual/text/haptic substitute |
|---|---|---|
| Walker event warning | Walker tell SFX `SFX-CH-*` + event telegraph `SFX-GP-017..019/021/035/036` | Forecast icon + label ("Huff's sneeze") + countdown bar/seconds + body tell + caption strip + optional haptic; Tilt Dial forecast ghost |
| Event fires / deck impulse | `SFX-GP-023..025` | Deck tilt/objects respond + screen banner ("Sneeze!", "Roll!") + dust/wind effect + forecast card transitions |
| Dial band change | `SFX-GP-027..029`, `SFX-GP-037` | Arc pattern + glyph + text label + numeric `T`; `AccessibilityAnnouncer` speaks band |
| Hold progress / complete | `SFX-GP-015/016/033` | Ring fill + numeric `x/2.0 s` + tick marks; check icon on completion |
| Pin / chime / Drowse / valve | `SFX-GP-010..013/022/034` | Counter bump `n/3`, chime check, Drowse petal fade + "Cleared", valve check "Drained" |
| Fail / Retry | `SFX-GP-031/032`, `SFX-UI-014` | Cushion badge + text "Everyone is safe. Let's steady it together." + focused Retry; Retry plays visual reset |
| Story beat / reveal | `SFX-UI-011`, `SFX-STORY-001` | Story card text always visible; captions; reveal beats tagged with icon; Walker Log replay |
| Reward level | `SFX-WIN-001..003`, `SFX-UI-012` | Star icons fill, numeric totals, centred finish badge, Walker celebrate, result text |

Full SFX list with substitutions: `animation-audio.md` §5 (generated SFX table). QA plays complete levels muted (`TC-A11Y-002`).

## 5. Localization

- **Launch languages:** **English (`en`)** only (`ASM-013`, `OQ-006`). Reasons: small-team Standard launch, short two-line story beats, low text volume, premium scope. Architecture is localization-ready for later languages; no other language is claimed.
- **String keys:** `ui.<screen>.<element>` (e.g., `ui.menu.continue`, `ui.win.centered_finish`), `story.stb_001.l1/l2`, `story.speaker.grandpa`, `level.lvl_01_01.name`, `level.lvl_01_01.teaching`, `hint.<level>.<tier>.<n>`, `a11y.caption.step`, `consent.*`, `credits.*`. Keys are stable and unique; no display string used as key; English table `Strings_en.json` and `LocalizationTable` ScriptableObject validated for missing/duplicate keys. No text baked into images except `AST-LOGO-001` approved wordmark.
- **Fonts:** `AST-FONT-001` Fredoka (display, SemiBold/Bold) and `AST-FONT-002` Atkinson Hyperlegible (body, Regular/Bold), both **SIL Open Font License 1.1**; Latin Extended glyph coverage; fallbacks Nunito/system rounded sans and system sans. TMP dynamic SDF atlases ≥2048² built for ASCII + Latin-1 + punctuation (`… — – ' " → ·`); missing glyphs fall back, never tofu. Licence proofs recorded in `release-legal.md` (§5 licence register; proof files pending `HOLD`).
- **Text expansion:** reserve **35%** expansion for body/buttons (40% in story cards with wrap/scroll), test pseudo-long expansions (e.g., German-like strings) on all 7 layout sizes; titles may wrap to 2 lines; no truncation without ellipsis + accessible full label. 150% text toggle is independent of language.
- **Formatting:** numbers plain Western digits (`0.5`, `1,234` only for large local stats); T tilt value signed with `−`/`+`; no currency/date/time in gameplay; times in summaries as `m:ss`; plural rules via ICU MessageFormat-ready keys (`{count, plural, one {# Pin} other {# Pins}}`) evaluated by a small `PluralFormatter`; no gendered player pronouns in UI copy (Tumble is "they"; Walkers referred to by name or "it/he/she" according to established character? Use character names and neutral phrasing where possible; official copy in `narrative.md` uses he for Grandpa/Elder/Rumble/Huff and she for Skitter — keep character-specific and localize consciously; player copy avoids gendered assumptions about the player).
- **Right-to-left:** Arabic/Hebrew not in launch (`N/A`); containers use `start/end` anchors, mirror-ready icons except directional Back/undo checks that must flip; pseudo-RTL layout test reserved before any RTL language is added. No RTL rendering is claimed at launch.
- **Workflow:** author keyed English strings in code/data → key extraction/validation (`ValidateKeys()`; design validator checks story tables) → pseudo-localization pass (swap vowels/lengthen strings, test 35% expansion) → translation (future) → in-context QA on device → store metadata localization (future). At launch, English in-context QA + 150% text + 35% pseudo-long fixture on all screens.
- **Content check:** English copy reviewed against age 12+ and `narrative.md` tone rules: no profanity, no guilt/shame, no scary content, no real brands; store listing/localized metadata (English) reviewed under `release-legal.md`.
- **Translator context (future-ready):** strings include developer notes for context (`story.speaker.*`, `ui.dial.band.*`), max line length hints, and no concatenated sentences; all interpolation uses named placeholders.

## 6. Test matrix and evidence

| Test | Method | Pass criterion | Status |
|---|---|---|---|
| `TC-A11Y-001` Contrast + colourblind | Automated token contrast checker + manual simulation of every screen/band/object in protanopia/deuteranopia/tritanopia/greyscale | All text ≥4.5:1 (large ≥3:1), UI/essential graphics ≥3:1; every state distinguishable without colour | Design tokens calculated; in-build check **HOLD** |
| `TC-A11Y-002` Sound-off playthrough | Complete all 24 levels + tutorial muted | All goals/events/story/win/fail understood; no audio-only requirement | Design complete; in-build **HOLD** |
| `TC-A11Y-003` Touch targets/one-hand/inputs | Device measurement + keyboard/gamepad/touch runs; "tap twice" hold alternative | Targets ≥48 dp; every control reachable; all input modes complete LVL-01-01 and one platform level | Design complete; in-build **HOLD** |
| `TC-A11Y-004` Reduced motion | Run prototype/vertical slice with Reduce motion on | No shake/slow-mo/parallax/particles; all meaning preserved; every ANM has RM variant | Design complete; in-build **HOLD** |
| `TC-A11Y-005` Photosensitivity | Frame-by-frame review of all VFX/ANM + flash counter | ≤3 flashes/s; no full-screen white flash | Design rule set; review **HOLD** |
| `TC-A11Y-006` High contrast + screen reader | Screen-reader pass on menus/HUD/settings/consent/story; low/bright light visual check | All interactive elements labelled with role; band/event/goal changes announced; high contrast readable | Design complete; device **HOLD** |
| `TC-A11Y-007` Key table + missing key | Automated key extraction/validator + missing-key fixture | No missing/duplicate keys; fallback English in release, key visible dev | Design workflow; **HOLD** |
| `TC-A11Y-008` 150% text + 35% expansion | Layout test matrix 7 sizes, 100%/150%, pseudo-long strings | No clipping/overlap; all actions remain visible/tappable | Design constraints; **HOLD** |
| `TC-A11Y-009` Pseudo-localization | Run EN with expanded strings on all screens | Layouts hold; no baked text in images (except logo) | Design workflow; **HOLD** |
| `TC-A11Y-010` Accessible tutorial | First 10 levels in standard, muted, reduced-motion, 150% | All prompts understood; skip/replay work; no timer/fail | Design complete; **HOLD** |

## 7. Acceptance criteria
- [x] Every accessibility item has a measurable acceptance criterion and test case (§1, §6).
- [x] Sound-off, reduced-motion, muted/keyboard/gamepad playthroughs are in the test plan (§1, §6; `TC-A11Y-002/003/004`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified (§1–§3).
- [x] Keyboard/gamepad navigation and screen-reader labels are specified, with the visual-targeting limitation honestly recorded (§1–§2, `OQ-014`).
- [x] Launch languages (English), fonts (SIL OFL 1.1), RTL plan (N/A launch, mirror-ready), expansion rule (35%), string-key workflow specified (§5).
- [x] No text is baked into images except the approved logo wordmark (`AST-LOGO-001`); `AST-UI-012` and every other UI frame are text-free (§5, `art-assets.md`).
- [x] Settings contain independent sound, music, haptics, reduced-motion, high-contrast, text-size, captions and Gentle Assist controls (`SCR-SET-01`).
- [x] Touch targets and focus order specified with measurement acceptance; one-hand layout planned (§1, `screens-and-ui.md` §7).
- [ ] Actual device/emulator verification, frame-by-frame flash review, screen-reader pass, pseudo-localization and contrast tool run on the build — **HOLD**: no build exists (`OQ-012`, `OQ-014`).

**Compliance note:** Follows `modules/accessibility-and-localization.md` and `references/ethics.md` rule 13. Accessibility choices never penalise stars/story and are available from Settings and Gentle Assist prompts. Language/localization claims are limited to English at launch; no translation, RTL rendering or full non-visual gameplay is claimed without evidence.
