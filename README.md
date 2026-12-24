# Wobble Stack — The City That Never Stood Still

A 2.5D side-scrolling, story-driven puzzle adventure about **Tumble**, a tiny caretaker who keeps living villages steady on the backs of giant mechanical **Walkers** — and discovers why the ancient giants are slowly falling asleep.

> **An entire world stands on the back of giants. And sometimes, even giants need someone to keep them standing.**

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a design package, **not** a Unity project, playable build, generated asset pack or approved release.

## Start here

- **Master document:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — 22 sections, register snapshots, traceability summary and final self-check.
- **Progress, gates and next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — **539 generated-output prompts** (visual, animation, SFX variants, music stems, store) + source-only fonts/captures.
- **Test suite:** [`.docs/gameplan/test-notes.md`](.docs/gameplan/test-notes.md) — **130 concrete test cases**, prototype protocol and honest HOLD gates.

## Package map

| Area | File |
|---|---|
| Game profile, classification axes, Experience Hypothesis | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (20 active, 3 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Reuse audit (19 candidates) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Controls, rules, objects, tools, tutorial, hints, recovery | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Deterministic torque, events, Mood, tuning, validation scenarios | [`simulation.md`](.docs/gameplan/simulation.md) |
| 4 chapters × 6 levels, difficulty curve, 8 full samples, `wobble-level/1` | [`levels.md`](.docs/gameplan/levels.md) + [`data/levels/`](.docs/gameplan/data/levels/) |
| Cast, 28 story beats, 4 mystery boxes, epilogues | [`narrative.md`](.docs/gameplan/narrative.md) |
| Progression without currency: unlocks, 15 Bond milestones, 72 Pins | [`economy.md`](.docs/gameplan/economy.md) |
| 17 screens/overlays, tokens, components, prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| 5-step reward colour ladder, 22 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| Art direction, 2.5D look, asset inventory | [`art-assets.md`](.docs/gameplan/art-assets.md) + [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 140 animations, 91 SFX definitions → 210 variants, 8 cues → 24 stems, haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6000.3 LTS baseline, systems, save, budgets, CI, debug strip | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measurable accessibility rules and English localization workflow | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| Default-off consent-gated analytics, 25 events, KPIs, decision rules | [`analytics-privacy.md`](.docs/gameplan/analytics-privacy.md) |
| Policy, store, legal, production plan, licences, IP, incidents | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Ethics audit (`EQ-01..EQ-21`, 34 rows) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Registers | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; 3D-rendered sprites on layered 2D sets (5 world kits × far/mid/near/foreground + deck).
- **Scope:** 4 chapters × 6 handcrafted levels = **24 levels**; **28 skippable story beats**; **72 Hearth Pins**; 6 characters (Tumble + Grandpa, Huff, Rumble, Skitter, Elder); ~95–120 min with story plus 3★/Pin mastery.
- **Core rule:** `T = T_fixed + Σ m_i·(x_i − p) + T_sway` in stone-steps; `|T| ≤ T_safe` is safe; tilt `θ = 22°·clamp(T/(2.5·T_safe),−1,1)`; Tip-Out at `|T| ≥ 2.5·T_safe` for 1.2 s; win = goals + 2.0 s safe hold.
- **Stars (`DEC-017`):** ★ complete · ★★ + all 3 Pins · ★★★ centered finish (`|T| ≤ 0.5·T_safe`) + no warning during final hold. Stars never gate content.
- **Failure is gentle:** Tip-Out only; Retry under 1 s; off-deck falls auto-rescued; tutorial never fails; no timers, lives, ads or purchases.
- **Assumed platform/model (pending confirmation):** Android + iOS landscape first + Windows desktop secondary; touch, mouse+keyboard, gamepad; English; premium one-time purchase; no ads, IAP, subscriptions, live ops or notifications (`ASM-002/003`, `DEC-006`).
- **Assets:** 51 base `AST-*` assets → 157 visual outputs; 140 animation sheets; 91 SFX defs → 210 variants; 8 music cues → 24 stems; 8 generated store assets; 2 source-only fonts (Fredoka, Atkinson Hyperlegible — SIL OFL 1.1); **539 generated prompts, zero missing**.

## Status

- **Design package:** complete at Gates 1, 2, 3 and 5; `python tools/validate_package.py` → **PASS**.
- **Gate 4 — Prototype:** **HOLD — awaiting prototype test results.** No Unity greybox build or 5-player playtest has been run (`OQ-011`).
- **Gate 6 — Release:** **HOLD — verification pending.** No build, engine/device test, generated asset, playtest, legal/privacy/trademark sign-off, age rating or store submission exists (`OQ-009/010/012`).
- **Next steps:** confirm assumptions and assign human owners (M0) → bootstrap Unity and build the 3-level greybox prototype (M1, 2 days effort) → run the Round 1 playtest protocol in `test-notes.md` §6 to clear Gate 4 → vertical slice (M2).

## Validate / regenerate the package

Requires Python 3.10+ (standard library only). Run from the repository root:

```powershell
python tools/sample_levels.py
python tools/build_assets.py
python tools/build_tests.py
python tools/build_registers.py
python tools/build_gdd.py
python tools/validate_package.py
```

- `validate_package.py` checks deliverables, register counts, cross-referenced IDs, 130 tests, 8 sample-level JSONs with recomputed torque/peak/stars, 539 prompt rows, traceability and required master-document sections.
- `sample_levels.py` regenerates and verifies the 8 sample level fixtures. `build_assets.py` regenerates the register, tables and `asset-engine.md`; `build_tests.py` regenerates the test tables; `build_registers.py` regenerates `id-registry.md` and `traceability.csv`; `build_gdd.py` rebuilds `GAME-DESIGN.md`.

The commands validate the **design package**, not a Unity build (none exists).

## Working assumptions

All values marked `ASM` in [`.docs/gameplan/registers/assumptions.md`](.docs/gameplan/registers/assumptions.md) are starting assumptions pending human confirmation or measured evidence — notably Standard preset, Android/iOS + Windows, 12+, premium one-time purchase, 4–6 person/~9-month/$120k–$220k scope, 24 levels, 3D-rendered sprite pipeline, torque/event/tool constants, Gentle Assist not reducing stars, English-only launch and budget bands. Decisions are logged in [`decision-log.md`](.docs/gameplan/registers/decision-log.md); open items in [`open-questions.md`](.docs/gameplan/registers/open-questions.md).

No part of this package grants legal approval, trademark clearance, age rating or store acceptance; those remain HOLD until performed by responsible humans.
