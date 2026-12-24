#!/usr/bin/env python3
"""Rebuild GAME-DESIGN.md from tools/gdd_base.md and the owning register files."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"

TEMPLATE = ROOT / "tools" / "gdd_base.md"
text = TEMPLATE.read_text(encoding="utf-8")

SNAPSHOTS = {
    "<!-- SNAPSHOT_REQ -->": "registers/requirements.md",
    "<!-- SNAPSHOT_ASM -->": "registers/assumptions.md",
    "<!-- SNAPSHOT_DEC -->": "registers/decision-log.md",
    "<!-- SNAPSHOT_OQ -->": "registers/open-questions.md",
    "<!-- SNAPSHOT_RSK -->": "registers/risk-register.md",
    "<!-- SNAPSHOT_POL -->": "registers/policy-register.md",
}
for marker, rel in SNAPSHOTS.items():
    lines = (DOCS / rel).read_text(encoding="utf-8").splitlines()
    table = [ln for ln in lines if ln.strip().startswith("|")]
    if not table:
        raise SystemExit(f"no table rows found in {rel}")
    text = text.replace(marker, "\n".join(table))

(DOCS / "GAME-DESIGN.md").write_text(text, encoding="utf-8")
print(f"Wrote GAME-DESIGN.md ({len(text.splitlines())} lines, {len(text)} chars)")
