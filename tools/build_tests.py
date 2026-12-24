#!/usr/bin/env python3
"""Generate test-notes.md test case table and coverage summary."""
from pathlib import Path
from collections import Counter, defaultdict
from spec_tests import TESTS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def fmt_list(xs):
    if isinstance(xs, str):
        xs = [xs]
    return ", ".join(f"`{x}`" if not x.startswith("http") else x for x in xs)


lines = []
lines.append("| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for t in TESTS:
    lines.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
        t["tc_id"], fmt_list(t["requirement_ids"]), fmt_list(t["entity_ids"]), md(t["area"]), md(t["preconditions"]),
        md(t["steps"]), md(t["expected_result"]), t["type"], t["priority"], md(t["platforms"])))

block = "\n".join(lines)
text = (DOCS / "test-notes.md").read_text(encoding="utf-8")
s = text.index("<!-- TEST_TABLE_START -->")
e = text.index("<!-- TEST_TABLE_END -->") + len("<!-- TEST_TABLE_END -->")
text = text[:s] + "<!-- TEST_TABLE_START -->\n" + block + "\n<!-- TEST_TABLE_END -->" + text[e:]

area_counts = Counter(t["tc_id"].split("-")[1] for t in TESTS)
prio = Counter(t["priority"] for t in TESTS)
typ = Counter(t["type"] for t in TESTS)
cov = []
cov.append(f"**Total test cases:** {len(TESTS)} (unique IDs: {len({t['tc_id'] for t in TESTS})}). **Priority split:** P0 {prio.get('P0',0)}, P1 {prio.get('P1',0)}, P2 {prio.get('P2',0)}, P3 {prio.get('P3',0)}. **Type split:** automated {typ.get('automated',0)}, manual {typ.get('manual',0)}, both {typ.get('both',0)}.")
cov.append("")
cov.append("| Area code | Area | Test count | Primary coverage |")
cov.append("|---|---|---|---|")
area_names = {
    "GP": "Core gameplay rules, controls, tools, recovery, tutorial", "SIM": "Balance simulation, events, Mood, determinism",
    "DAT": "Level data, validator, coverage fixtures", "LVL": "Launch content audit", "INP": "Input mapping and parity",
    "PRG": "Progression, unlocks, Bond, Pins, Log", "STO": "Narrative beats and copy", "ANI": "Animation coverage and timelines",
    "AUD": "SFX, music, mix, haptics, sound-off", "UI": "Screens, navigation, components, layout", "A11Y": "Accessibility and localization",
    "SAV": "Save, migration, corruption, storage", "PRF": "Performance, soak, determinism on devices", "PLT": "Platform lifecycle",
    "TEC": "Technical baseline and debug strip", "BLD": "CI and reproducible builds", "ANL": "Analytics and privacy",
    "ETH": "Ethics audit and Thank You Test", "REL": "Policy, store, legal, production", "ART": "Art coverage and visual review",
    "TUT": "Tutorial flow and variants", "ERR": "Error handling and sanitization",
}
for code, n in sorted(area_counts.items()):
    cov.append(f"| `{code}` | {area_names.get(code, code)} | {n} | `TC-{code}-*` |")
cov.append("")
cov_block = "\n".join(cov)
s = text.index("<!-- TEST_COVERAGE_START -->")
e = text.index("<!-- TEST_COVERAGE_END -->") + len("<!-- TEST_COVERAGE_END -->")
text = text[:s] + "<!-- TEST_COVERAGE_START -->\n" + cov_block + "\n<!-- TEST_COVERAGE_END -->" + text[e:]
(DOCS / "test-notes.md").write_text(text, encoding="utf-8")
print(f"Wrote {len(TESTS)} test cases; P0={prio.get('P0',0)} P1={prio.get('P1',0)} P2={prio.get('P2',0)} P3={prio.get('P3',0)}")
