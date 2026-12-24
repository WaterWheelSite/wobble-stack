#!/usr/bin/env python3
"""Validate the Wobble Stack design package: files, counts, registers, IDs, samples, prompts, traceability."""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))

from spec_assets import ASSETS, STORE, FONTS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_tests import TESTS  # noqa: E402
from sample_levels import recompute  # noqa: E402

errors: list[str] = []
warnings: list[str] = []


def err(msg: str):
    errors.append(msg)


def read(rel: str) -> str:
    p = DOCS / rel
    if not p.exists():
        err(f"missing file: {rel}")
        return ""
    return p.read_text(encoding="utf-8")


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "economy.md", "simulation.md", "art-assets.md",
    "animation-audio.md", "technical-plan.md", "accessibility-localization.md",
    "analytics-privacy.md", "release-legal.md", "asset-engine.md", "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv", "data/asset-register.csv",
]
for rel in REQUIRED_FILES:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 80:
        err(f"missing or too small deliverable: {rel}")

SAMPLE_IDS = ["LVL-01-01", "LVL-01-03", "LVL-02-01", "LVL-02-06", "LVL-03-02", "LVL-03-05", "LVL-04-02", "LVL-04-06"]
for lid in SAMPLE_IDS:
    p = DOCS / "data" / "levels" / f"{lid}.json"
    if not p.exists():
        err(f"missing sample level JSON: {lid}")


def ids_from_table(rel: str, prefix: str) -> list[str]:
    p = DOCS / rel
    if not p.exists():
        return []
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", p.read_text(encoding="utf-8"), re.M)


# ---------------------------------------------------------------- register counts
req_ids = ids_from_table("registers/requirements.md", "REQ-")
asm_ids = ids_from_table("registers/assumptions.md", "ASM-")
dec_ids = ids_from_table("registers/decision-log.md", "DEC-")
oq_ids = ids_from_table("registers/open-questions.md", "OQ-")
risk_ids = ids_from_table("registers/risk-register.md", "RSK-")
pol_ids = ids_from_table("registers/policy-register.md", "POL-")
eth_ids = ids_from_table("ethics-audit.md", "ETH-")
dm_ids = ids_from_table("reward-map.md", "DM-")

for name, ids_, expected in [("REQ", req_ids, 32), ("ASM", asm_ids, 24), ("DEC", dec_ids, 17), ("OQ", oq_ids, 15),
                             ("RSK", risk_ids, 15), ("POL", pol_ids, 10), ("ETH", eth_ids, 34), ("DM", dm_ids, 22)]:
    if len(ids_) != expected or len(set(ids_)) != expected:
        err(f"{name}: expected {expected} unique rows, got {len(ids_)} rows / {len(set(ids_))} unique")

eth_text = read("ethics-audit.md")
for i in range(1, 22):
    q = f"EQ-{i:02d}"
    if q not in eth_text:
        err(f"ethics audit missing question {q}")
if "FIX" in eth_text and "| FIX |" in eth_text:
    err("ethics audit has an open FIX row")

# ---------------------------------------------------------------- tests and requirements
tc_ids = re.findall(r"^\|\s*`(TC-[A-Z0-9-]+)`\s*\|", read("test-notes.md"), re.M)
if len(TESTS) != 130 or len(tc_ids) != 130 or len(set(tc_ids)) != 130:
    err(f"test cases expected 130 unique; spec={len(TESTS)} table={len(tc_ids)} unique={len(set(tc_ids))}")
tc_set = set(tc_ids)
tc_req_map: dict[str, list[str]] = {}
for t in TESTS:
    tc_req_map[t["tc_id"]] = t["requirement_ids"]

req_text = read("registers/requirements.md")
for req in req_ids:
    row = next((ln for ln in req_text.splitlines() if ln.startswith(f"| `{req}` |")), "")
    mentioned = re.findall(r"`(TC-[A-Z0-9-]+)`", row)
    if not mentioned:
        err(f"requirement {req} has no test IDs")
    for tc in mentioned:
        if tc not in tc_set:
            err(f"requirement {req} references unknown test {tc}")
for t in TESTS:
    for req in t["requirement_ids"]:
        if req not in req_ids:
            err(f"test {t['tc_id']} references unknown requirement {req}")
    for k in ("tc_id", "requirement_ids", "area", "preconditions", "steps", "expected_result", "type", "priority", "platforms"):
        if not t.get(k):
            err(f"test {t.get('tc_id')} missing field {k}")
    if t["type"] not in ("manual", "automated", "both"):
        err(f"test {t['tc_id']} bad type")
    if t["priority"] not in ("P0", "P1", "P2", "P3"):
        err(f"test {t['tc_id']} bad priority")

# ---------------------------------------------------------------- sample levels
sample_defs = []
for lid in SAMPLE_IDS:
    p = DOCS / "data" / "levels" / f"{lid}.json"
    if not p.exists():
        continue
    try:
        lv = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"{lid}: invalid JSON: {e}")
        continue
    sample_defs.append(lv)
    if lv.get("schema_version") != "wobble-level/1":
        err(f"{lid}: bad schema_version")
    if lv.get("id") != lid:
        err(f"{lid}: id mismatch")
    if lv.get("chapter") != "CH-" + lid.split("-")[1]:
        err(f"{lid}: chapter mismatch")
    if lv.get("walker") not in {"WALKER-GRANDPA", "WALKER-HUFF", "WALKER-RUMBLE", "WALKER-SKITTER", "WALKER-ELDER"}:
        err(f"{lid}: unknown walker")
    deck = lv["deck"]
    L, P, T = deck["length_steps"], deck["pivot_step"], deck["t_safe_st"]
    if not (0 < P < L and 4.0 <= T <= 7.0):
        err(f"{lid}: deck/pivot/T_safe out of range")
    if lid == "LVL-01-01" and deck.get("fail_enabled") is not False:
        err("LVL-01-01 must have fail_enabled false")
    obj_ids = [o["id"] for o in lv["objects"]]
    if len(obj_ids) != len(set(obj_ids)):
        err(f"{lid}: duplicate object IDs")
    for o in lv["objects"]:
        if not (0 <= o["start_x_step"] <= L):
            err(f"{lid}: object {o['id']} start_x out of deck")
    if len(lv["pins"]) != 3 or len({p["id"] for p in lv["pins"]}) != 3:
        err(f"{lid}: must have exactly 3 unique Pins")
    for pin in lv["pins"]:
        if not (0 <= pin["x_step"] <= L) or pin["height_step"] not in (0.0, 2.0):
            err(f"{lid}: bad Pin {pin['id']}")
    if not (1 <= len(lv["events"]) <= 4):
        err(f"{lid}: bad event count")
    for e in lv["events"]:
        if e["at_ms"] < e["warning_ms"] + 1500:
            err(f"{lid}: event {e['id']} at_ms too early for warning")
        if e["repeat_ms"] and e["repeat_ms"] < e["duration_ms"] + 1500:
            err(f"{lid}: event {e['id']} repeat too short")
        if not (-4.0 <= e["impulse_st"] <= 4.0 and e["impulse_st"] != 0):
            err(f"{lid}: event {e['id']} impulse out of range or zero")
        if e["warning_ms"] < 1500 or e["warning_ms"] > 2000:
            err(f"{lid}: event {e['id']} warning_ms outside 1500-2000")
        if e["duration_ms"] not in (300, 350, 400, 450, 500, 550, 600, 650, 700, 750, 800, 850, 900):
            err(f"{lid}: event {e['id']} duration_ms invalid")
    # goals/tool references
    tools = lv["tools"]
    chime_ids = {c["id"] for c in tools.get("chimes", [])}
    valve_ids = {v["id"] for v in tools.get("valves", [])}
    goals = lv["goals"]
    for c in goals.get("chimes", []):
        if c not in chime_ids:
            err(f"{lid}: goal chime {c} not defined")
    for v in goals.get("valves", []):
        if v not in valve_ids:
            err(f"{lid}: goal valve {v} not defined")
    if not any([goals.get("beacon"), goals.get("chimes"), goals.get("valves"), goals.get("clear_all_drowse")]):
        err(f"{lid}: no goals")
    # tool objects & reach/radius comments
    for r in tools.get("ropes", []):
        if r["object_id"] not in obj_ids or r["object_id"] not in [o["id"] for o in lv["objects"] if o["kind"] == "rope_spool"]:
            err(f"{lid}: rope tool object mismatch")
    for sp in tools.get("springs", []):
        if sp["object_id"] not in [o["id"] for o in lv["objects"] if o["kind"] == "spring_pad"]:
            err(f"{lid}: spring tool object mismatch")
    # solution coverage
    sol = lv["solution"]
    placements = {p["object_id"]: p for p in sol["placements"]}
    removed = set(sol.get("removed_object_ids", []))
    for oid in obj_ids:
        if oid not in removed and oid not in placements:
            err(f"{lid}: object {oid} missing from solution")
        if oid in removed and oid not in placements and next(o for o in lv["objects"] if o["id"] == oid)["kind"] != "drowse_node":
            err(f"{lid}: non-Drowse removed {oid}")
    for oid in removed:
        if oid not in obj_ids:
            err(f"{lid}: removed unknown object {oid}")
    if not sol.get("steps"):
        err(f"{lid}: solution steps missing")
    if sol.get("pins_collected") != 3:
        err(f"{lid}: sample solution should collect 3 Pins")
    if goals.get("clear_all_drowse"):
        drowse = {o["id"] for o in lv["objects"] if o["kind"] == "drowse_node"}
        if drowse != removed:
            err(f"{lid}: clear_all_drowse but removed set {removed} != Drowse set {drowse}")
    if goals.get("chimes") and "ring" not in " ".join(sol["steps"]).lower():
        err(f"{lid}: chime goal without ring step")
    if goals.get("valves"):
        for rid in removed:
            pass
        if "valve" not in " ".join(sol["steps"]).lower():
            err(f"{lid}: valve goal without valve step")
    try:
        r = recompute(lv)
    except Exception as e:  # noqa: BLE001
        err(f"{lid}: recompute failed: {e}")
        continue
    if abs(r["torque"] - sol["expected_torque_st"]) > 1e-6 or abs(r["peak"] - sol["expected_peak_torque_st"]) > 1e-6 or r["stars"] != sol["expected_stars"]:
        err(f"{lid}: recompute mismatch {r} vs stored {sol['expected_torque_st']}/{sol['expected_peak_torque_st']}/{sol['expected_stars']}")
    if abs(r["torque"]) > 0.5 * T + 1e-9:
        err(f"{lid}: final torque not centered for 3-star sample")
    if r["peak"] > T + 1e-9:
        err(f"{lid}: final peak exceeds T_safe for 3-star sample")
    if sol.get("spring_damps_all_events"):
        if not tools.get("springs"):
            err(f"{lid}: spring_damps_all_events without spring")
        sp_obj = tools["springs"][0]["object_id"]
        if sp_obj not in placements:
            err(f"{lid}: spring not placed in solution")

# ---------------------------------------------------------------- narrative / screens / levels map
narr = read("narrative.md")
try:
    ds = narr.index("## 4. Story delivery table")
    de = narr.index("## 5. How the world visibly changes", ds)
    delivery_sec = narr[ds:de]
except ValueError:
    delivery_sec = ""
    err("narrative delivery section not found")
beats = re.findall(r"^\|\s*`(STB-\d{3})`\s*\|[^|]*\|[^|]*\|\s*([^|]+)\|", delivery_sec, re.M)
beat_ids = []
for bid, text in beats:
    beat_ids.append(bid)
    quoted = re.findall(r'"([^"]*)"', text)
    if len(quoted) != 2:
        err(f"story beat {bid} has {len(quoted)} quoted lines, expected 2")
    for q in quoted:
        if len(q) > 72:
            err(f"story beat {bid} line over 72 chars ({len(q)}): {q}")
    # mapped screen/level must exist
    cells = next((ln for ln in delivery_sec.splitlines() if ln.startswith(f"| `{bid}` |")), "")
    cols = [c.strip() for c in cells.strip("|").split("|")]
    loc = cols[1] if len(cols) > 1 else ""
    for m in re.findall(r"`(LVL-\d{2}-\d{2}|SCR-[A-Z]+-\d{2})`", loc):
        if m.startswith("LVL-") and not re.match(r"LVL-0[1-4]-0[1-6]", m):
            err(f"story beat {bid} maps unknown level {m}")
if sorted(set(beat_ids)) != [f"STB-{i:03d}" for i in range(1, 29)]:
    err(f"story beat IDs mismatch: {sorted(set(beat_ids))}")
if len(beats) != 28:
    err(f"expected 28 delivery beats, got {len(beats)}")
epi_ids = re.findall(r"^\|\s*`(EPI-\d{3})`\s*\|", narr, re.M)
if epi_ids != ["EPI-001", "EPI-002", "EPI-003"]:
    err(f"EPI rows mismatch: {epi_ids}")
for lv in sample_defs:
    for bid in lv.get("story_beats", []):
        if bid not in beat_ids:
            err(f"{lv['id']}: story beat {bid} missing from delivery table")

# levels map: 24 unique IDs
levels_md = read("levels.md")
map_ids = re.findall(r"^\|\s*`(LVL-\d{2}-\d{2})`\s*\|", levels_md, re.M)
expected_levels = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)]
# dedupe: some sample tables are not row-leading; map should have 24
if sorted(set(map_ids)) != expected_levels or len(map_ids) != 24:
    err(f"levels.md launch map mismatch: {len(map_ids)} rows, unique {sorted(set(map_ids))}")
for lid in SAMPLE_IDS:
    if f"`{lid}`" not in levels_md:
        err(f"levels.md missing sample {lid}")

screens_text = read("screens-and-ui.md")
scr_ids = re.findall(r"^###\s+(SCR-[A-Z]+-\d{2})\b", screens_text, re.M)
expected_screens = ["SCR-BOOT-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-PRE-01", "SCR-PLAY-01", "SCR-TUT-01",
                    "SCR-STORY-01", "SCR-PAUSE-01", "SCR-HINT-01", "SCR-WIN-01", "SCR-FAIL-01", "SCR-LOG-01",
                    "SCR-SET-01", "SCR-CONSENT-01", "SCR-CRED-01", "SCR-ERR-01", "SCR-QUIT-01"]
if sorted(scr_ids) != sorted(expected_screens) or len(scr_ids) != 17:
    err(f"screens sections mismatch: {len(scr_ids)} -> {sorted(set(scr_ids))}")

# ---------------------------------------------------------------- asset specs / prompts / tables
font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
base_ids = {a["id"] for a in non_font_assets} | font_ids
visual_output_ids = []
for a in non_font_assets:
    vs = a["variants"] if a["variants"] else ["base"]
    for v in vs:
        visual_output_ids.append(a["id"] if len(vs) == 1 else f"{a['id']}-{v}")
if len(non_font_assets) != 51 or len(visual_output_ids) != 157:
    err(f"AST counts mismatch: base={len(non_font_assets)} outputs={len(visual_output_ids)}")
anim_ids = [a["id"] for a in ANIMS]
if len(anim_ids) != 140 or len(set(anim_ids)) != 140:
    err(f"ANM count mismatch: {len(anim_ids)} / unique {len(set(anim_ids))}")
sfx_ids = {s["id"] for s in SFX}
sfx_output_ids = []
for s in SFX:
    vs = s["variants"]
    for v in vs:
        sfx_output_ids.append(s["id"] if len(vs) == 1 else f"{s['id']}-{v}")
if len(SFX) != 91 or len(sfx_output_ids) != 210 or len(set(sfx_output_ids)) != 210:
    err(f"SFX counts mismatch: defs={len(SFX)} outputs={len(sfx_output_ids)} unique={len(set(sfx_output_ids))}")
mus_ids = {m["id"] for m in MUSIC}
mus_output_ids = [f"{m['id']}-{ln}" for m in MUSIC for ln, _ in m["layers"]]
if len(MUSIC) != 8 or len(mus_output_ids) != 24:
    err(f"MUS counts mismatch: cues={len(MUSIC)} stems={len(mus_output_ids)}")
store_ids = [st["id"] for st in STORE]
if len(store_ids) != 8:
    err("STORE count mismatch")
hap_ids = {h["id"] for h in HAPTICS}
if len(hap_ids) != 7:
    err("HAPTICS count mismatch")
anl_ids = {f"ANL-{i:03d}" for i in range(1, 26)}

# asset-engine rows by exact first-column ID
ae_text = read("asset-engine.md")
ae_row_ids = re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", ae_text, re.M)
expected_generated = visual_output_ids + anim_ids + sfx_output_ids + mus_output_ids + store_ids
expected_source = list(font_ids) + [f"SHOT-{i:03d}" for i in range(1, 7)] + ["VIDEO-001"]
for oid in expected_generated:
    c = ae_row_ids.count(oid)
    if c != 1:
        err(f"asset-engine expected exactly one prompt row for {oid}, got {c}")
for oid in expected_source:
    c = ae_row_ids.count(oid)
    if c < 1:
        err(f"asset-engine missing source-only row {oid}")
if "PASS — zero missing prompts" not in ae_text:
    err("asset-engine coverage result not PASS")
for token in ["top-left 45", "#1E2430", "soft drop shadow", "2.5D"]:
    if ae_text.count(token) < 150:
        err(f"asset-engine prompt style token weak: {token} count={ae_text.count(token)}")

# animation-audio tables
aa_text = read("animation-audio.md")
for aid in anim_ids:
    if f"`{aid}`" not in aa_text:
        err(f"animation-audio.md missing ANM {aid}")
for sid in sfx_ids:
    if f"`{sid}`" not in aa_text:
        err(f"animation-audio.md missing SFX {sid}")
for mid in mus_ids:
    if f"`{mid}-" not in aa_text and f"`{mid}`" not in aa_text:
        err(f"animation-audio.md missing MUS {mid}")
for hid in hap_ids:
    if f"`{hid}`" not in aa_text:
        err(f"animation-audio.md missing HAP {hid}")

# asset register CSV
reg_path = DOCS / "data" / "asset-register.csv"
reg_ids = set()
try:
    with reg_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            reg_ids.add(row["asset_id"])
except Exception as e:  # noqa: BLE001
    err(f"asset-register.csv unreadable: {e}")
for base in base_ids:
    if base not in reg_ids:
        err(f"asset-register.csv missing {base}")
if len(reg_ids) != 53:
    err(f"asset-register.csv expected 53 rows (51 assets + 2 fonts), got {len(reg_ids)}")
art_text = read("art-assets.md")
for base in non_font_assets:
    if f"`{base['id']}`" not in art_text:
        err(f"art-assets.md missing base asset {base['id']}")

# ---------------------------------------------------------------- cross-reference scan across docs
all_docs = {p.name: p.read_text(encoding="utf-8") for p in DOCS.glob("*.md")}
all_docs.update({f"registers/{p.name}": p.read_text(encoding="utf-8") for p in (DOCS / "registers").glob("*.md")})
all_docs["data/asset-register.csv"] = reg_path.read_text(encoding="utf-8") if reg_path.exists() else ""


def check_refs(pattern: str, valid: set[str], label: str):
    pat = re.compile(pattern)
    missing = {}
    for fname, text in all_docs.items():
        if fname in ("id-registry.md", "traceability.csv"):
            continue
        for m in pat.findall(text):
            tok = m.rstrip(".,;:")
            if tok in valid:
                continue
            if any(tok.startswith(v + "-") for v in valid):
                continue
            missing.setdefault(tok, set()).add(fname)
    for tok, files in sorted(missing.items()):
        err(f"unknown {label} reference {tok} in {sorted(files)}")


check_refs(r"\bANM-(?:UI|GP|CH|AMB|MAP|TUT|VFX|WORLD)-\d{3}\b", set(anim_ids), "ANM")
check_refs(r"\bSFX-(?:CH|GP|UI|WIN|MILE|STORY)-\d{3}\b", sfx_ids, "SFX")
check_refs(r"\bMUS-\d{3}\b", mus_ids, "MUS")
check_refs(r"\bAST-(?:LOGO|ICON|SPLASH|MENU|CRED|UI|WORLD|CHAR|OBJ|VFX|FONT)-\d{3}\b", base_ids, "AST")
check_refs(r"\bSCR-[A-Z]+-\d{2}\b", set(expected_screens), "SCR")
check_refs(r"\bANL-\d{3}\b", anl_ids, "ANL")
check_refs(r"\bHAP-\d{3}\b", hap_ids, "HAP")
check_refs(r"\bPOL-\d{3}\b", set(pol_ids), "POL")
check_refs(r"\bSTB-\d{3}\b", set(beat_ids) | {f"STB-{i:03d}" for i in range(1, 29)}, "STB")
check_refs(r"\bEPI-\d{3}\b", {"EPI-001", "EPI-002", "EPI-003"}, "EPI")
check_refs(r"\bDM-\d{3}\b", set(dm_ids) | {f"DM-{i:03d}" for i in range(1, 23)}, "DM")
check_refs(r"\bSTORE-\d{3}\b", set(store_ids), "STORE")
check_refs(r"\bSHOT-\d{3}\b", {f"SHOT-{i:03d}" for i in range(1, 7)}, "SHOT")
check_refs(r"\bLVL-\d{2}-\d{2}\b", set(expected_levels), "LVL")
check_refs(r"\bETH-\d{3}\b", set(eth_ids), "ETH")

# test references across docs
valid_extra_tests = tc_set | {"TC-PROTO"}
for fname, text in all_docs.items():
    for tok in set(re.findall(r"\bTC-(?:[A-Z0-9]+-\d{3}|PROTO)\b", text)):
        if tok not in valid_extra_tests:
            err(f"unknown test reference {tok} in {fname}")

# narrative character ids
for i in range(1, 7):
    if f"CH-{i:02d}" not in narr:
        err(f"narrative missing CH-{i:02d}")

# levels references in narrative/mechanics/levels JSON
for lv in sample_defs:
    pass

# ---------------------------------------------------------------- placeholder / banned phrase scan
BANNED = ["TBD", "to be determined", "etc.", "and so on", "TODO", "FIXME"]
for fname, text in all_docs.items():
    if fname in ("reuse-register.csv",):
        continue
    for word in BANNED:
        if word in text:
            # show the first line for quick fixing
            for ln in text.splitlines():
                if word in ln:
                    err(f"banned placeholder '{word}' in {fname}: {ln[:140]}")
                    break

# ---------------------------------------------------------------- traceability
trace_path = DOCS / "registers" / "traceability.csv"
trace_reqs, trace_tests, trace_entities = set(), set(), set()
trace_rows = []
try:
    with trace_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            trace_rows.append(row)
            trace_reqs.add(row["requirement_id"])
            trace_tests.add(row["test_id"])
            trace_entities.add(row["entity_id"])
            if row["test_id"] not in tc_set:
                err(f"traceability unknown test {row['test_id']} for {row['requirement_id']}")
            if row["requirement_id"] not in req_ids:
                err(f"traceability unknown requirement {row['requirement_id']}")
            for k in ("design_id", "system_id", "component_id", "asset_or_data_id"):
                if not row[k].strip() or row[k].strip().upper() in ("TBD", "N/A"):
                    err(f"traceability missing {k} for {row['entity_id']}")
except Exception as e:  # noqa: BLE001
    err(f"traceability.csv unreadable: {e}")

for req in req_ids:
    if req not in trace_reqs:
        err(f"traceability missing requirement {req}")
for tc in tc_set:
    if tc not in trace_tests:
        err(f"traceability missing test {tc}")
for fam, ids_ in [("STB", {f"STB-{i:03d}" for i in range(1, 29)}), ("SCR", set(expected_screens)),
                  ("LVL", set(expected_levels)), ("ANL", anl_ids), ("POL", set(pol_ids)), ("DM", set(dm_ids)),
                  ("AST", set(base_ids)), ("ANM", set(anim_ids)), ("SFX", sfx_ids), ("MUS", mus_ids),
                  ("STORE", set(store_ids)), ("ETH", set(eth_ids))]:
    missing = sorted(ids_ - trace_entities)
    if missing:
        err(f"traceability missing {fam} entities: {missing[:8]} ({len(missing)} total)")

# ---------------------------------------------------------------- deliverable manifest / progress / master doc
manifest = read("deliverable-manifest.md")
for rel in ["GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv", "mechanics.md",
            "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md", "narrative.md",
            "economy.md", "simulation.md", "art-assets.md", "animation-audio.md", "technical-plan.md",
            "accessibility-localization.md", "analytics-privacy.md", "release-legal.md", "asset-engine.md"]:
    if rel not in manifest:
        err(f"deliverable-manifest missing {rel}")
if "HOLD" not in read("PROGRESS.md"):
    err("PROGRESS.md missing honest HOLD status")
gdd = read("GAME-DESIGN.md")
for section in ["## 1. Document control", "## 2. Game profile", "## 3. Module activation", "## 4. Core mechanics",
                "## 5. Simulation and balance", "## 6. Levels and content", "## 7. Narrative", "## 8. Progression",
                "## 9. Screens and UI", "## 10. Art and assets", "## 11. Animation and audio", "## 12. Reward map",
                "## 13. Technical plan", "## 14. Accessibility and localization", "## 15. Analytics and privacy",
                "## 16. QA and playtesting", "## 17. Release, legal and production", "## 18. Ethics audit",
                "## 19. Asset prompt pack", "## 20. Register snapshots", "## 21. Traceability summary",
                "## 22. Final self-check"]:
    if section not in gdd:
        err(f"GAME-DESIGN.md missing section heading: {section}")
for token in ["HOLD — awaiting prototype test results", "HOLD — verification pending", "PASS — zero missing prompts"]:
    if token not in gdd:
        err(f"GAME-DESIGN.md missing status token: {token}")

# id registry coverage
idreg = read("registers/id-registry.md")
for fam, ids_ in [("REQ", set(req_ids)), ("ASM", set(asm_ids)), ("DEC", set(dec_ids)), ("OQ", set(oq_ids)),
                  ("RSK", set(risk_ids)), ("POL", set(pol_ids)), ("ETH", set(eth_ids)), ("DM", set(dm_ids)),
                  ("STB", {f"STB-{i:03d}" for i in range(1, 29)}), ("SCR", set(expected_screens)),
                  ("LVL", set(expected_levels)), ("ANL", anl_ids), ("AST", set(base_ids)),
                  ("ANM", set(anim_ids)), ("SFX", sfx_ids), ("MUS", mus_ids), ("STORE", set(store_ids))]:
    missing = sorted(ids_ - set(re.findall(r"`?(" + fam + r"-[A-Z0-9-]+)`?", idreg)))
    if missing:
        err(f"id-registry missing {fam}: {missing[:8]} ({len(missing)} total)")
for tc in tc_set:
    if tc not in idreg:
        err(f"id-registry missing test {tc}")
        break

# ---------------------------------------------------------------- summary
if errors:
    print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
    for e in errors[:120]:
        print(" -", e)
    if len(errors) > 120:
        print(f" ... {len(errors)-120} more")
    sys.exit(1)
print("PASS: Wobble Stack design package validated")
print(f"  files={len(REQUIRED_FILES)+8} registers: REQ={len(req_ids)} ASM={len(asm_ids)} DEC={len(dec_ids)} OQ={len(oq_ids)} RSK={len(risk_ids)} POL={len(pol_ids)} ETH={len(eth_ids)} DM={len(dm_ids)}")
print(f"  tests={len(tc_ids)} samples={len(sample_defs)} screens={len(scr_ids)} beats={len(beats)} levels={len(map_ids)} trace_rows={len(trace_rows)}")
print(f"  assets: base={len(non_font_assets)} visual={len(visual_output_ids)} ANM={len(anim_ids)} SFX={len(sfx_output_ids)} MUS={len(mus_output_ids)} STORE={len(store_ids)} prompts={len(expected_generated)} source_only={len(expected_source)}")
if warnings:
    for w in warnings:
        print(" warn:", w)
