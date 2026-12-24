#!/usr/bin/env python3
"""Generate registers/id-registry.md and registers/traceability.csv for Wobble Stack."""
from __future__ import annotations

import csv
import re
from pathlib import Path

from spec_assets import ASSETS, STORE, FONTS
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS
from spec_tests import TESTS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"


def table_ids(rel, prefix):
    text = (DOCS / rel).read_text(encoding="utf-8")
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", text, re.M)


REQ = table_ids("registers/requirements.md", "REQ-")
ASM = table_ids("registers/assumptions.md", "ASM-")
DEC = table_ids("registers/decision-log.md", "DEC-")
OQ = table_ids("registers/open-questions.md", "OQ-")
RSK = table_ids("registers/risk-register.md", "RSK-")
POL = table_ids("registers/policy-register.md", "POL-")
ETH = table_ids("ethics-audit.md", "ETH-")
DM = table_ids("reward-map.md", "DM-")

# Requirement -> (design, system, component, asset_or_data)
REQ_MAP = {
    "REQ-001": ("mechanics.md §2-4", "GAME-BALANCE-01 / GAME-SESSION-01", "TumbleController, ObjectView, LevelSession", "data/levels/LVL-01-01.json"),
    "REQ-002": ("mechanics.md §3.1; simulation.md §3", "GAME-BALANCE-01", "TorqueCalculator, TiltDialHud", "AST-UI-008; data/levels/LVL-01-01.json"),
    "REQ-003": ("mechanics.md §4; simulation.md §2-3", "GAME-BALANCE-01 / GAME-SESSION-01", "StackRules, ObjectView", "AST-OBJ-001..004; data/levels/LVL-01-03.json"),
    "REQ-004": ("mechanics.md §3.1; simulation.md §3.3/§6", "GAME-BALANCE-01", "EventScheduler, WalkerView, TiltDialHud", "SFX-GP-017..021; ANM-CH-008..042"),
    "REQ-005": ("mechanics.md §3.1/§8; simulation.md §3.2", "GAME-SESSION-01", "LevelSession, SCR-FAIL-01", "AST-UI-006; SFX-GP-031/032"),
    "REQ-006": ("mechanics.md §3.1-3.2; levels.md §3", "GAME-BALANCE-01 / GAME-PROGRESS-01", "GoalEvaluator, StarEvaluator, SCR-WIN-01", "AST-UI-010; ANM-UI-040/041"),
    "REQ-007": ("mechanics.md §4; simulation.md §4", "GAME-BALANCE-01", "ToolRules, ObjectView, TiltDialHud", "AST-OBJ-007..012"),
    "REQ-008": ("mechanics.md §6-7; simulation.md §3.4", "GAME-BALANCE-01", "MoodMachine, WalkerView, SCR-PRE-01", "SFX-GP-027..029; ANM-CH-*"),
    "REQ-009": ("mechanics.md §2; screens-and-ui.md §7-8", "GAME-INPUT-01", "IInputIntents, UINavigator", "AST-UI-001..003"),
    "REQ-010": ("mechanics.md §6; levels.md §2", "GAME-TUTORIAL-01", "TutorialCoachView, SCR-TUT-01", "ANM-TUT-001..004"),
    "REQ-011": ("mechanics.md §7; levels.md §5", "GAME-HINT-01 / GAME-SESSION-01", "HintService, SCR-HINT-01", "data/levels/*.json solution steps"),
    "REQ-012": ("levels.md §1-5; levels.md §3", "GAME-LEVEL-01 / GAME-BALANCE-01", "LevelValidator, BalanceModel", "data/levels/LVL-*.json"),
    "REQ-013": ("mechanics.md §3.2; economy.md §3", "GAME-PROGRESS-01", "ProgressService, SCR-PLAY-01", "AST-OBJ-006; AST-UI-010"),
    "REQ-014": ("narrative.md §3-5", "GAME-STORY-01", "SCR-STORY-01, StoryService", "STB-001..028; AST-UI-012"),
    "REQ-015": ("economy.md §2-5", "GAME-PROGRESS-01", "ProgressService, SCR-MAP-01, SCR-LOG-01", "AST-UI-011; BOND-01..15"),
    "REQ-016": ("narrative.md §2; levels.md §4", "GAME-BALANCE-01 / GAME-STORY-01", "WalkerView, EventScheduler", "AST-CHAR-002..006; SFX-CH-007..031"),
    "REQ-017": ("screens-and-ui.md §1-2/§10", "GAME-UI-01", "UIManager, SCR-*", "AST-UI-001..012; ANM-UI-*"),
    "REQ-018": ("screens-and-ui.md §4-8", "GAME-UI-01", "UIManager, component prefabs", "AST-UI-001..012; AST-ICON-002"),
    "REQ-019": ("accessibility-localization.md §5; screens-and-ui.md §6", "GAME-LOCALIZATION-01", "LocalizationTable, LocalizedText", "AST-FONT-001/002; Strings_en.json"),
    "REQ-020": ("art-assets.md §1-5", "ArtPipeline", "ArtPipeline, LevelViewBuilder", "AST-* 51 base assets; data/asset-register.csv"),
    "REQ-021": ("animation-audio.md §1-4", "GAME-ANIM / GAME-VFX-01", "Animator, VfxDirector, UIManager", "ANM-* 140 sheets"),
    "REQ-022": ("animation-audio.md §5-7", "GAME-AUDIO-01", "AudioManager, HapticService", "SFX-*; MUS-*; HAP-001..007"),
    "REQ-023": ("technical-plan.md §1/§7/§10", "UnityProject", "BootStrap, CI pipeline", "Unity 6000.3 LTS; URP 2D; packages"),
    "REQ-024": ("simulation.md §2-3; technical-plan.md §4", "GAME-BALANCE-01", "BalanceModel, SimulationRunner", "data/levels/LVL-*.json"),
    "REQ-025": ("technical-plan.md §3", "GAME-SAVE-01", "SaveService, SCR-ERR-01", "SaveData v1 JSON; save.bak"),
    "REQ-026": ("technical-plan.md §5", "UnityProject", "Profiler/CI budgets, SimulationRunner", "device budgets; LevelViewBuilder"),
    "REQ-027": ("technical-plan.md §6; release-legal.md §1", "GAME-LIFECYCLE-01", "PlatformLifecycle, UIManager", "platform builds; POL-001..010"),
    "REQ-028": ("accessibility-localization.md §1-4", "GAME-A11Y", "AccessibilitySettings, TiltDialHud, VfxDirector", "AST-UI-008; AST-ICON-002; ANM-* RM"),
    "REQ-029": ("analytics-privacy.md §1-4", "GAME-ANALYTICS-01 / GAME-CONSENT-01", "AnalyticsRecorder, ConsentService, SCR-CONSENT-01", "ANL-001..025"),
    "REQ-030": ("ethics-audit.md ETH-001..034", "Ethics", "All systems", "ethics-audit.md; reward-map.md"),
    "REQ-031": ("release-legal.md §1-5; registers/policy-register.md", "Release", "Producer/legal processes, StorePipeline", "POL-001..010; STORE-001..008; SHOT-001..006"),
    "REQ-032": ("asset-engine.md; art-assets.md §5", "AssetPrompts", "asset-engine.md generator/audit", "AST-* 157 outputs; ANM 140; SFX 210; MUS 24; STORE 8"),
}


def write_trace():
    rows = []
    for t in TESTS:
        for req in t["requirement_ids"]:
            design, system, comp, data = REQ_MAP[req]
            rows.append({
                "entity_type": "test", "entity_id": t["tc_id"], "requirement_id": req, "design_id": design,
                "system_id": system, "component_id": comp, "asset_or_data_id": data, "test_id": t["tc_id"],
                "status": "Specified — not run", "evidence": "test-notes.md §2",
            })
    beat_ids = [f"STB-{i:03d}" for i in range(1, 29)]
    for bid in beat_ids:
        rows.append({"entity_type": "story_beat", "entity_id": bid, "requirement_id": "REQ-014",
                     "design_id": "narrative.md §3-4", "system_id": "GAME-STORY-01", "component_id": "SCR-STORY-01 / StoryService",
                     "asset_or_data_id": bid, "test_id": "TC-STO-002", "status": "Specified", "evidence": "narrative.md §4"})
    for eid in ["EPI-001", "EPI-002", "EPI-003"]:
        rows.append({"entity_type": "epilogue", "entity_id": eid, "requirement_id": "REQ-014",
                     "design_id": "narrative.md §4", "system_id": "GAME-STORY-01", "component_id": "SCR-CRED-01 / SCR-LOG-01",
                     "asset_or_data_id": eid, "test_id": "TC-PRG-004", "status": "Specified", "evidence": "narrative.md §4"})
    screen_tests = {"SCR-BOOT-01": "TC-UI-001", "SCR-MENU-01": "TC-UI-002", "SCR-MAP-01": "TC-UI-003", "SCR-PRE-01": "TC-UI-005",
                    "SCR-PLAY-01": "TC-UI-004", "SCR-TUT-01": "TC-TUT-002", "SCR-STORY-01": "TC-UI-009", "SCR-PAUSE-01": "TC-UI-004",
                    "SCR-HINT-01": "TC-UI-006", "SCR-WIN-01": "TC-UI-007", "SCR-FAIL-01": "TC-UI-008", "SCR-LOG-01": "TC-PRG-004",
                    "SCR-SET-01": "TC-UI-010", "SCR-CONSENT-01": "TC-UI-011", "SCR-CRED-01": "TC-UI-002", "SCR-ERR-01": "TC-ERR-001",
                    "SCR-QUIT-01": "TC-UI-012"}
    for scr, tcid in screen_tests.items():
        rows.append({"entity_type": "screen", "entity_id": scr, "requirement_id": "REQ-017",
                     "design_id": "screens-and-ui.md §2", "system_id": "GAME-UI-01", "component_id": scr,
                     "asset_or_data_id": "AST-UI-001..012; AST-ICON-002", "test_id": tcid, "status": "Specified", "evidence": "screens-and-ui.md §2"})
    for c in range(1, 5):
        for i in range(1, 7):
            lid = f"LVL-{c:02d}-{i:02d}"
            rows.append({"entity_type": "level", "entity_id": lid, "requirement_id": "REQ-012",
                         "design_id": "levels.md §1-4", "system_id": "GAME-LEVEL-01 / GAME-BALANCE-01", "component_id": "PF-GAMEPLAY-LEVEL-ROOT",
                         "asset_or_data_id": f"data/levels/{lid}.json" if lid in {"LVL-01-01", "LVL-01-03", "LVL-02-01", "LVL-02-06", "LVL-03-02", "LVL-03-05", "LVL-04-02", "LVL-04-06"} else f"levels.md#{lid}",
                         "test_id": "TC-LVL-001", "status": "Specified — sample fixture" if lid in {"LVL-01-01", "LVL-01-03", "LVL-02-01", "LVL-02-06", "LVL-03-02", "LVL-03-05", "LVL-04-02", "LVL-04-06"} else "Specified — production authoring",
                         "evidence": "levels.md §1-4"})
    for bid_idx in range(1, 16):
        bid = f"BOND-{bid_idx:02d}"
        rows.append({"entity_type": "bond", "entity_id": bid, "requirement_id": "REQ-015",
                     "design_id": "economy.md §3", "system_id": "GAME-PROGRESS-01", "component_id": "ProgressService",
                     "asset_or_data_id": bid, "test_id": "TC-PRG-003", "status": "Specified", "evidence": "economy.md §3"})
    for i in range(1, 26):
        aid = f"ANL-{i:03d}"
        rows.append({"entity_type": "analytics_event", "entity_id": aid, "requirement_id": "REQ-029",
                     "design_id": "analytics-privacy.md §2", "system_id": "GAME-ANALYTICS-01", "component_id": "AnalyticsRecorder / ConsentService",
                     "asset_or_data_id": aid, "test_id": "TC-ANL-003", "status": "Specified", "evidence": "analytics-privacy.md §2"})
    for pid in POL:
        rows.append({"entity_type": "policy", "entity_id": pid, "requirement_id": "REQ-031",
                     "design_id": "registers/policy-register.md", "system_id": "Release", "component_id": "Producer/legal review",
                     "asset_or_data_id": pid, "test_id": "TC-REL-001", "status": "Recorded — verify at build", "evidence": "registers/policy-register.md"})
    for dmid in DM:
        rows.append({"entity_type": "reward", "entity_id": dmid, "requirement_id": "REQ-021",
                     "design_id": "reward-map.md §2", "system_id": "GAME-VFX-01", "component_id": "VfxDirector / UIManager",
                     "asset_or_data_id": "ANM-VFX-001..005; SFX-UI-012", "test_id": "TC-ANI-007", "status": "Specified", "evidence": "reward-map.md §2"})
    for eth in ETH:
        rows.append({"entity_type": "ethics", "entity_id": eth, "requirement_id": "REQ-030",
                     "design_id": "ethics-audit.md", "system_id": "Ethics", "component_id": "All systems",
                     "asset_or_data_id": "EQ-01..EQ-21", "test_id": "TC-ETH-001", "status": "PASS at design — build re-audit HOLD", "evidence": "ethics-audit.md"})
    for h in HAPTICS:
        rows.append({"entity_type": "haptic", "entity_id": h["id"], "requirement_id": "REQ-022",
                     "design_id": "animation-audio.md §7", "system_id": "GAME-AUDIO-01", "component_id": "HapticService",
                     "asset_or_data_id": h["id"], "test_id": "TC-AUD-010", "status": "Specified", "evidence": "animation-audio.md §7"})
    font_ids = {f[0] for f in FONTS}
    for a in ASSETS:
        if a["id"] in font_ids:
            rows.append({"entity_type": "font", "entity_id": a["id"], "requirement_id": "REQ-020",
                         "design_id": "art-assets.md §5", "system_id": "ArtPipeline", "component_id": "LocalizationTable",
                         "asset_or_data_id": a["id"], "test_id": "TC-A11Y-007", "status": "Source only — licence proof HOLD", "evidence": "release-legal.md §5.4"})
            continue
        rows.append({"entity_type": "asset", "entity_id": a["id"], "requirement_id": "REQ-020",
                     "design_id": "art-assets.md §5; asset-engine.md Batch 1", "system_id": "ArtPipeline", "component_id": "Presentation",
                     "asset_or_data_id": a["id"], "test_id": "TC-ART-001", "status": "Specified — not produced", "evidence": "data/asset-register.csv"})
    for f in FONTS:
        rows.append({"entity_type": "font", "entity_id": f[0], "requirement_id": "REQ-020",
                     "design_id": "art-assets.md §5", "system_id": "ArtPipeline", "component_id": "LocalizationTable",
                     "asset_or_data_id": f[0], "test_id": "TC-A11Y-007", "status": "Source only — licence proof HOLD", "evidence": "release-legal.md §5.4"})
    for a in ANIMS:
        rows.append({"entity_type": "animation", "entity_id": a["id"], "requirement_id": "REQ-021",
                     "design_id": "animation-audio.md §2; asset-engine.md Batch 2", "system_id": "GAME-ANIM / GAME-VFX-01", "component_id": "Animator / VfxDirector",
                     "asset_or_data_id": a["id"], "test_id": "TC-ANI-001", "status": "Specified — not produced", "evidence": "animation-audio.md §2"})
    for s in SFX:
        rows.append({"entity_type": "audio_sfx", "entity_id": s["id"], "requirement_id": "REQ-022",
                     "design_id": "animation-audio.md §5; asset-engine.md Batch 3", "system_id": "GAME-AUDIO-01", "component_id": "AudioManager",
                     "asset_or_data_id": s["id"], "test_id": "TC-AUD-001", "status": "Specified — not produced", "evidence": "animation-audio.md §5"})
    for m in MUSIC:
        rows.append({"entity_type": "audio_music", "entity_id": m["id"], "requirement_id": "REQ-022",
                     "design_id": "animation-audio.md §6; asset-engine.md Batch 4", "system_id": "GAME-AUDIO-01", "component_id": "AudioManager",
                     "asset_or_data_id": m["id"], "test_id": "TC-AUD-004", "status": "Specified — not produced", "evidence": "animation-audio.md §6"})
    for st in STORE:
        rows.append({"entity_type": "store_asset", "entity_id": st["id"], "requirement_id": "REQ-031",
                     "design_id": "release-legal.md §3; asset-engine.md Batch 5", "system_id": "Release", "component_id": "StorePipeline",
                     "asset_or_data_id": st["id"], "test_id": "TC-REL-002", "status": "Specified — not produced", "evidence": "release-legal.md §3"})
    path = DOCS / "registers" / "traceability.csv"
    fields = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
              "asset_or_data_id", "test_id", "status", "evidence"]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    return len(rows)


# ------------------------------------------------------------------ id registry
families = []
for i in REQ:
    families.append((i, "Requirement", "registers/requirements.md", "Specified"))
for i in ASM:
    families.append((i, "Assumption", "registers/assumptions.md", "Open — default applied"))
for i in DEC:
    families.append((i, "Decision", "registers/decision-log.md", "Recorded"))
for i in OQ:
    families.append((i, "Open question", "registers/open-questions.md", "Open"))
for i in RSK:
    families.append((i, "Risk", "registers/risk-register.md", "Active"))
for i in POL:
    families.append((i, "Policy", "registers/policy-register.md", "Recorded — verify at build"))
for i in ETH:
    families.append((i, "Ethics audit row", "ethics-audit.md", "PASS at design; build re-audit HOLD"))
for i in DM:
    families.append((i, "Reward row", "reward-map.md", "Specified"))
for t in TESTS:
    families.append((t["tc_id"], "Test case", "test-notes.md", "Specified — not run"))
for i in range(1, 29):
    families.append((f"STB-{i:03d}", "Story beat", "narrative.md", "Specified"))
for i in range(1, 4):
    families.append((f"EPI-{i:03d}", "Epilogue variant", "narrative.md", "Specified"))
for scr in ["SCR-BOOT-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-PRE-01", "SCR-PLAY-01", "SCR-TUT-01", "SCR-STORY-01",
            "SCR-PAUSE-01", "SCR-HINT-01", "SCR-WIN-01", "SCR-FAIL-01", "SCR-LOG-01", "SCR-SET-01", "SCR-CONSENT-01",
            "SCR-CRED-01", "SCR-ERR-01", "SCR-QUIT-01"]:
    families.append((scr, "Screen/overlay", "screens-and-ui.md", "Specified"))
for c in range(1, 5):
    for i in range(1, 7):
        lid = f"LVL-{c:02d}-{i:02d}"
        sample = lid in {"LVL-01-01", "LVL-01-03", "LVL-02-01", "LVL-02-06", "LVL-03-02", "LVL-03-05", "LVL-04-02", "LVL-04-06"}
        families.append((lid, "Level", "levels.md", "Specified — sample JSON present" if sample else "Specified — production authoring"))
for i in range(1, 7):
    families.append((f"CH-{i:02d}", "Character", "narrative.md", "Specified"))
for w in ["WALKER-GRANDPA", "WALKER-HUFF", "WALKER-RUMBLE", "WALKER-SKITTER", "WALKER-ELDER"]:
    families.append((w, "Walker", "levels.md / narrative.md", "Specified"))
for i in range(1, 14):
    families.append((f"OBJ-{i:03d}", "Gameplay object kind", "mechanics.md", "Specified"))
for i in range(1, 13):
    families.append((f"MECH-{i:03d}", "Mechanic", "mechanics.md", "Specified"))
for i in range(1, 13):
    families.append((f"CTRL-{i:02d}", "Control", "mechanics.md", "Specified"))
for i in range(1, 16):
    families.append((f"BOND-{i:02d}", "Bond milestone", "economy.md", "Specified"))
for i in range(1, 26):
    families.append((f"ANL-{i:03d}", "Analytics event", "analytics-privacy.md", "Specified"))
for h in HAPTICS:
    families.append((h["id"], "Haptic pattern", "animation-audio.md", "Specified"))
for a in ASSETS:
    families.append((a["id"], "Asset (base)", "art-assets.md", "Specified — not produced"))
for f in FONTS:
    families.append((f[0], "Font", "art-assets.md", "Source only — proof HOLD"))
for a in ANIMS:
    families.append((a["id"], "Animation sheet", "animation-audio.md", "Specified — not produced"))
for s in SFX:
    families.append((s["id"], "SFX definition", "animation-audio.md", "Specified — not produced"))
for m in MUSIC:
    families.append((m["id"], "Music cue", "animation-audio.md", "Specified — not produced"))
for st in STORE:
    families.append((st["id"], "Store/launch asset", "release-legal.md", "Specified — not produced"))

seen = set()
lines = ["# ID Registry — Wobble Stack", "",
         "Every entity ID used in the package, its owning file and status. IDs are stable; a renamed ID must be updated everywhere, with traceability re-checked.",
         "",
         f"**Total IDs registered:** {len({x[0] for x in families})} (rows below: {len(families)}; duplicates suppressed).",
         "",
         "| ID | Type | Owning file | Status |", "|---|---|---|---|"]
for eid, typ, owner, status in families:
    if eid in seen:
        continue
    seen.add(eid)
    lines.append(f"| `{eid}` | {typ} | {owner} | {status} |")
lines += ["", "Status vocabulary: Specified → Tested → Blocked. At design stage all gameplay/asset/test IDs are **Specified**; tests are not yet run, assets are not yet produced, and Gates 4/6 remain **HOLD**."]
(DOCS / "registers" / "id-registry.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"id-registry: {len(seen)} IDs; traceability: {write_trace()} rows")
