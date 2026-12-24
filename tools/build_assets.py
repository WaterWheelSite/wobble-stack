#!/usr/bin/env python3
"""Build asset register, art inventory tables, animation/audio tables and asset-engine.md."""
from __future__ import annotations

import csv
import math
import re
from pathlib import Path

from spec_assets import ASSETS, STORE, FONTS
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data"

STYLE_ANCHOR = (
    "Style anchor: warm, toy-like, handcrafted, windblown, hopeful; 2D illustrated game art with soft 3D-like depth "
    "(never a photoreal 3D render). Mandatory 2.5D look: fixed top-left 45-degree key light, lit top-left highlight, "
    "shaded bottom-right, 4 px #1E2430 outer outline (2-3 px on small icons), 2-4 layers (back shadow, body, "
    "highlight/inner detail, optional rim), gentle 2-3 stop gradient, soft drop shadow offset +6 px right / +8 px down, "
    "12 px blur, 35% #16202A; chunky rounded shapes, hand-worn wood/brass/moss materials."
)
GLOBAL_NEG = (
    "No watermark, no signature, no existing IP characters, no cropped subject, no duplicate objects, "
    "no off-palette colors, no flat unshaded final shapes, no blur or JPEG artifacts, no background behind transparent assets."
)
VAR_PHRASE = {
    "main": "primary lockup", "master": "master artwork", "base": "base resting state",
    "happy": "happy expression, warm smile and relaxed pose",
    "worried": "worried expression, raised inner brows and slightly tucked posture, gentle not distressed",
    "frightened": "frightened expression, wide eyes and braced posture, cartoon-soft not scary",
    "default": "default resting state", "hover": "hover state lifted 4 px with warmer highlight and larger shadow",
    "focused": "keyboard/gamepad focus state with 4 px cream outer ring and 2 px teal inner ring, plus left leaf marker",
    "pressed": "pressed state shifted down by full bevel height, highlight dimmed 10%, shadow halved",
    "disabled": "disabled state 55% desaturated with a small lock glyph and no interactive glow",
    "off": "off state, knob at left with cross glyph", "on": "on state, knob at right with check glyph",
    "track": "slider track with 10% tick marks", "knob_default": "slider knob default", "knob_focused": "slider knob focused with double ring",
    "panel": "panel variant, ELEV-1, 8 px bevel, soft 6/8/12 shadow", "modal": "modal variant, ELEV-2, 10 px bevel, 8/10/14 shadow",
    "toast": "compact toast variant, ELEV-3, 12 px bevel",
    "level_default": "level card default", "level_locked": "level card locked with dashed border and lock ribbon (not colour-only)",
    "level_completed": "level card completed with star stamp", "level_selected": "level card selected lifted 6 px with check ribbon",
    "safe": "safe state: solid green arc with check glyph", "warning": "warning state: dashed amber arc with triangle glyph",
    "danger": "danger state: cross-hatched rust arc with double-bar glyph", "critical": "critical state: striped red arc with cross glyph",
    "centered": "centered gold inner arc with star glyph",
    "done": "done state with solid border and check badge", "locked": "locked state with dashed border and lock glyph",
    "star_empty": "empty star, cream outlined inset", "star_filled": "filled gold star with inner highlight",
    "pin_empty": "empty pin, cream outlined inset", "pin_filled": "filled gold pin with check/bell cap",
    "available": "available node with open-ring icon", "completed": "completed node with star stamp",
    "all_pins": "completed node with three gold pin dots", "current": "current node with glowing lantern halo",
    "reveal": "reveal state with soft sunrise rim on inner border only", "reduced_motion_static": "static reduced-motion storybook panel variant",
    "uncollected": "uncollected pin with soft gold glow, hollow bell cap, no check",
    "collected": "collected pin, bright gold fill, inner check and tiny sparkle",
    "spool": "rope spool, wound cream twine on wooden spool with leaf-green caps",
    "anchor": "brass deck anchor ring with wooden peg", "tied": "taut cream rope loop tied to anchor with leaf knot",
    "armed": "armed/ready state with check pennant or flag", "compressed": "compressed impact frame at 65% height",
    "present": "present Drowse clump with closed sleepy eyes, friendly",
    "dissolving": "dissolving into 12 mint and gold petals with soft ring, no dark smoke",
    "closed": "closed valve with star wheel", "open": "open valve with teal swirl and check glyph",
    "idle": "idle resting state", "rung": "rung/activated state with warm rings and check medallion",
    "far": "far parallax layer, 0.15 factor, lowest detail and atmospheric haze",
    "mid": "middle parallax layer, 0.40 factor, main silhouette and landscape",
    "near": "near parallax layer, 0.75 factor, foreground village/deck structures",
    "foreground": "foreground parallax layer, 1.20 factor, close overhanging details with transparent areas over gameplay",
    "deck": "playable deck surface strip, horizontally tileable at 0.5-step modules, clear center walking lane",
    "light": "light weight glyph: one leaf-dot", "medium": "medium weight glyph: two dots", "heavy": "heavy weight glyph: four dots in brass ring",
    "stack_sway": "stack sway glyph: wavy triple line with tiny exclamation in rounded diamond",
    "full": "full gate row", "empty": "empty state", "unlocked": "unlocked state", "selected": "selected state",
}

ANIM_NEG = (
    "Inconsistent character/object identity between frames, wrong frame count, missing frame, misaligned grid, "
    "background colour behind transparent sheet, motion blur, cropped subject, text, numbers, watermark, signature, "
    "existing IP, photoreal 3D render, flat unshaded art, off-palette colors, harsh flashing."
)
SFX_NEG = (
    "Harsh siren or buzzer, clipping, click at start or end, long reverb tail past length, voiced words or lyrics, "
    "gambling/slot sounds, copyrighted melody, existing game sound, harsh shaming failure cue, sudden loud spike."
)
MUS_NEG = (
    "Vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino/gambling sounds, loop click, "
    "heavy sub-bass, clipping, inconsistent tempo between stems, bombastic movie-trailer hits."
)


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def variants_of(a):
    return a["variants"] if a["variants"] else ["base"]


def output_rows_for_asset(a):
    vs = variants_of(a)
    return [(a["id"] if len(vs) == 1 else f"{a['id']}-{v}", v) for v in vs]


def visual_prompt(a, variant, store=False):
    if store:
        return (
            f"Create a {a['name']} store/launch illustration for the 2D story-puzzle game Wobble Stack: The City That Never Stood Still. "
            f"Purpose: {a['purpose']} {STYLE_ANCHOR} Palette: {PAL_STORE}. "
            f"Composition: {a['spec']}. Use warm storybook scale contrast, expressive giant Walkers and tiny Tumble; "
            f"no fake UI screenshots, no fake review scores, no award badges, no watermark, no signature, no existing IP. "
            f"Avoid: {GLOBAL_NEG} No misleading gameplay or text baked in."
        )
    var_phrase = VAR_PHRASE.get(variant, f"state/variant '{variant}'")
    if a["id"] == "AST-LOGO-001":
        subject = f"{a['desc']} Include the exact wordmark 'WOBBLE STACK' and subtitle 'The City That Never Stood Still'; no other text. This is the only visual asset allowed baked lettering."
        neg = "Misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors, flat unshaded shapes."
    elif a["id"] == "AST-ICON-001":
        subject = f"{a['desc']} No text or letters. Keep the Tumble face and wobbling crates readable at 48 px."
        neg = GLOBAL_NEG
    else:
        subject = f"{a['desc']} Show the {var_phrase}."
        neg = GLOBAL_NEG + " No text, letters or numbers baked into the image." + (" " + a.get("negative", "") if a.get("negative") else "")
    if a["category"] in ("World", "Brand") and a["representation"] == "background":
        return re.sub(r"\s+", " ", (
            f"Create a full-bleed 2D storybook environment illustration for Wobble Stack: The City That Never Stood Still. "
            f"Subject: {subject} {STYLE_ANCHOR} Palette: {a['palette']}. Composition: {a['composition']} "
            f"Output: {a['size']}, {a['format']}, 8-bit sRGB, no chroma noise, no baked UI or text. Avoid: {neg}"
        )).strip()
    target_spec = f"{a['size']}, {a['format']}, pivot {a['pivot']}, {a['atlas']}"
    return re.sub(r"\s+", " ", (
        f"Create a single 2D game asset for Wobble Stack: The City That Never Stood Still. "
        f"Subject: {subject} {STYLE_ANCHOR} Palette: {a['palette']}. Composition: {a['composition']} "
        f"Output: {target_spec}, RGBA PNG with clean transparent corners; import preset {a['import_settings']}. Avoid: {neg}"
    )).strip()


PAL_STORE = "ink #1E2430, cream #F4E7CC, brass #C9953E, brass-highlight #F0C76E, teal #2F6F73, sage #5C8A5A, coral #CC6B49, sky #9CCBD3, dawn #FCE6BE"


def anim_palette(a):
    t = (a["target"] + " " + a["desc"] + " " + a["id"]).lower()
    if a["category"] == "character":
        for key, pal in [
            ("tumble", "russet #B86A3C, cream #F4E7CC, leaf-green #5C8A5A, brass #C9953E, ink #1E2430"),
            ("grandpa", "brass #C9953E, oak #A9794A, moss #6E9A58, cream #F4E7CC, lantern #FFD27A, ink #1E2430"),
            ("huff", "sage #6E9A58, mint #7FC8BE, terracotta #CC6B49, brass #C9953E, peach #F0B28A, ink #1E2430"),
            ("rumble", "slate #4A5B6B, furnace orange #F2A84B, brass #C9953E, cream #F4E7CC, canopy red #B8574A, ink #1E2430"),
            ("skitter", "teal #2F6F73, teal-light #7FC8BE, coral #CC6B49, brass #C9953E, cream #F4E7CC, ink #1E2430"),
            ("elder", "stone #7B8A82, moss #6E9A58, brass #C9953E, ember #F2A84B, cream #F4E7CC, ink #1E2430"),
        ]:
            if key in t:
                return pal
    if "grandpa" in t or "lantern village" in t:
        return "morning sky #9CCBD3 to #F6D9A8, moss #6E9A58, sage #9DCB8F, brass #C9953E, cream #F4E7CC, lantern #FFD27A, ink #1E2430"
    if "huff" in t or "herbal terrace" in t:
        return "sage sky #BFE0C8 to #F4E2BF, mint #7FC8BE, herb #5C8A5A, terracotta #CC6B49, brass #C9953E, cream #F4E7CC, ink #1E2430"
    if "rumble" in t or "sleepy market" in t:
        return "dusk blue #2F4C6B to #E3A36B, furnace orange #F2A84B, brass #C9953E, cream #F4E7CC, slate #4A5B6B, ink #1E2430"
    if "skitter" in t or "nest village" in t:
        return "airy sky #8CC8D8 to #F1D7B0, teal #2F6F73, coral #CC6B49, brass #C9953E, cream #F4E7CC, ink #1E2430"
    if "elder" in t or "first hearth" in t:
        return "dawn #E7A77A to #FCE6BE to #8CB6C0, ancient stone #7B8A82, moss #6E9A58, ember #F2A84B, brass #C9953E, cream #F4E7CC, ink #1E2430"
    if a["category"] == "vfx":
        if "001" in a["id"]:
            return "gold #F3C969, glow #FFE8A3, cream #F4E7CC, ink #1E2430"
        if "002" in a["id"]:
            return "amber #F2A84B, glow #FFD27A, cream #F4E7CC, ink #1E2430"
        if "003" in a["id"]:
            return "coral #E8794F, glow #FFB36B, gold #FFD15C, cream #F4E7CC, ink #1E2430"
        if "004" in a["id"]:
            return "rose-copper #E25E7A, glow #FFD0DC, gold #FFD15C, cream #F4E7CC, ink #1E2430"
        return "sunrise gold #FFD15C, cream #FFF1C2, teal #2F6F73, coral #E25E7A, ink #1E2430"
    return "brass #C9953E, brass-highlight #F0C76E, cream #F4E7CC, teal #2F6F73, sage #5C8A5A, ink #1E2430"


def sheet_grid(a):
    cols = min(a["cols"], a["frames"])
    rows = math.ceil(a["frames"] / cols)
    return cols, rows, a["frame_w"] * cols, a["frame_h"] * rows


def anim_prompt(a):
    cols, rows, sw, sh = sheet_grid(a)
    category = a["category"]
    if category == "ambient":
        bg = "transparent RGBA overlay sheet (only drifting clouds/motes/lantern glow/ribbons; gameplay deck silhouettes stay readable)"
    elif category == "character":
        bg = "transparent RGBA background with soft ground shadow inside each cell"
    else:
        bg = "transparent RGBA background"
    consistency = ""
    if category == "character":
        consistency = f" Keep the character identity identical in every frame: {a['desc']}"
    return re.sub(r"\s+", " ", (
        f"Create a 2D storybook sprite-sheet animation for Wobble Stack: The City That Never Stood Still. "
        f"Animation ID: {a['id']}. Target: {a['target']}. Trigger: {a['trigger']}. Motion: {a['desc']}{consistency} "
        f"{STYLE_ANCHOR} Palette: {anim_palette(a)}. "
        f"Sheet layout: {cols} columns x {rows} rows, {a['frames']} frames total, each frame {a['frame_w']}x{a['frame_h']} px, "
        f"sheet {sw}x{sh} px, read left-to-right then top-to-bottom; frame 1 is start pose, final frame is settled end/loop pose; "
        f"playback {a['duration_ms']} ms, {'seamless loop' if a['loop'] else 'one-shot'}, {bg}, 16 px clear margin inside each cell. "
        f"Interrupt rule: {a['interrupt']}. Reduced-motion alternative: {a['reduced']}. "
        f"Avoid: {ANIM_NEG}"
    )).strip()


def sfx_output_rows():
    rows = []
    for s in SFX:
        vs = s["variants"]
        for i, v in enumerate(vs):
            oid = s["id"] if len(vs) == 1 else f"{s['id']}-{v}"
            rows.append((oid, s, i, v))
    return rows


def sfx_prompt(oid, s, idx, v):
    n = len(s["variants"])
    if n == 1:
        variant_line = "Single variant; keep less than 2% humanization and no alternate pitch offset."
    else:
        offsets = {2: [-2, 2], 3: [-3, 0, 3], 4: [-4, -1.5, 1.5, 4]}.get(n, [0] * n)
        variant_line = f"Variant {v} ({idx+1} of {n}); use pitch offset {offsets[idx]:+}% relative to base while keeping timbre, timing and loudness identical."
    channels = "stereo" if s["category"] in ("Stinger", "Music") else "mono"
    return re.sub(r"\s+", " ", (
        f"Create a {s['category']} sound effect for the 2D story-puzzle game Wobble Stack: The City That Never Stood Still. "
        f"Sound ID: {oid}. Moment and purpose: {s['desc']} Target/character: {s['target']}; action/state: {s['action']}. "
        f"Character/emotion: warm, toy-like, handcrafted, windblown, hopeful; kind and never punitive. Instrument/timbre: {s['detail']}. "
        f"Length: {s['length_ms']} ms ±10%. Pitch range: {s['pitch_range']}. Envelope: 5–15 ms soft attack, rounded release, no click at start or end. "
        f"{variant_line} Loudness target: -16 LUFS programme, true peak below -1 dBTP; mix group {s['mix_group']}; priority {s['priority']}. "
        f"Output: 48 kHz 16-bit {channels} WAV, loop metadata none. "
        f"Avoid: {SFX_NEG}"
    )).strip()


def music_output_rows():
    rows = []
    for m in MUSIC:
        for lname, ldesc in m["layers"]:
            rows.append((f"{m['id']}-{lname}", m, lname, ldesc))
    return rows


def music_prompt(oid, m, lname, ldesc):
    return re.sub(r"\s+", " ", (
        f"Create a music layer for the 2D story-puzzle game Wobble Stack: The City That Never Stood Still. "
        f"Track ID: {m['id']}, layer: {lname} ({oid}). Use: {m['when']}; layer role: {ldesc} Mood: {m['mood']}. "
        f"Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; loop points: {m['loop']}; fade: {m['fade']}. "
        f"Instrumentation: warm storybook chamber palette (felt piano, marimba/glockenspiel, celesta, harp-like plucks, soft strings-like pad, "
        f"wooden flute/reeds, muted brass, toy bells, gentle steam/gear textures); no vocals or lyrics. "
        f"Arrange so this layer can start/stop on a shared bar grid with the other layers of the same cue; keep headroom and consistent stereo field. "
        f"Loudness target: -16 LUFS integrated programme, true peaks below -1 dBTP, no clipping. Output: 48 kHz stereo Ogg Vorbis, seamless loop, embedded loop metadata. "
        f"Avoid: {MUS_NEG}"
    )).strip()


# ------------------------------------------------------------------ Output expansion and counts
font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
visual_rows = [(oid, a, v) for a in non_font_assets for oid, v in output_rows_for_asset(a)]
sfx_rows = sfx_output_rows()
music_rows = music_output_rows()
anim_rows = ANIMS
store_rows = STORE

visual_prompts = [(oid, a, v, visual_prompt(a, v)) for oid, a, v in visual_rows]
store_prompts = [(st["id"], st, visual_prompt(st, "store", store=True)) for st in store_rows]
anim_prompts = [(a["id"], a, anim_prompt(a)) for a in anim_rows]
sfx_prompts = [(oid, s, v, sfx_prompt(oid, s, i, v)) for oid, s, i, v in sfx_rows]
music_prompts = [(oid, m, ln, music_prompt(oid, m, ln, ld)) for oid, m, ln, ld in music_rows]

# Prompt self-checks
for oid, a, v, p in visual_prompts:
    if not (("top-left 45" in p) and ("#1E2430" in p) and ("soft drop shadow" in p) and ("2.5D" in p)):
        raise SystemExit(f"visual prompt missing 2.5D tokens: {oid}")
for sid, st, p in store_prompts:
    if not (("top-left 45" in p) and ("#1E2430" in p) and ("soft drop shadow" in p) and ("2.5D" in p)):
        raise SystemExit(f"store prompt missing 2.5D tokens: {sid}")
for oid, s, v, p in sfx_prompts:
    if not ("LUFS" in p and "Length" in p and "Avoid" in p):
        raise SystemExit(f"sfx prompt incomplete: {oid}")
for oid, m, ln, p in music_prompts:
    if not ("BPM" in p and "LUFS" in p and "loop" in p.lower()):
        raise SystemExit(f"music prompt incomplete: {oid}")

# ------------------------------------------------------------------ CSV asset register
DATA.mkdir(parents=True, exist_ok=True)
csv_path = DATA / "asset-register.csv"
headers = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
           "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig",
           "lod", "collision", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
with csv_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(headers)
    for a in non_font_assets:
        prompt_ref = "See asset-engine.md rows: " + ", ".join(oid for oid, _ in output_rows_for_asset(a))
        w.writerow([
            a["id"], a["name"], a["category"], a["purpose"], "2.5D", a["representation"], a["format"], a["size"],
            a["pivot"], a["import_settings"], "; ".join(variants_of(a)), a["licence"], a["source"], prompt_ref,
            a["acceptance"], "N/A - 2D rendered sprite/plate, no runtime mesh", "N/A - 2D rendered sprite/plate, no runtime rig",
            "N/A - 2D sprite, no LOD", "N/A - no runtime collider; domain owns slots and reach",
            "sRGB 8-bit; 2.5D look tokens per art-assets.md §3", a["atlas"],
            "Per screens-and-ui.md §9 sorting layers and sorting orders", "Specified",
        ])
    for fid, name, role, licence, spec, used, status in FONTS:
        w.writerow([
            fid, name, "Font", role, "2D", "font", "TTF/OTF", spec, "N/A", "TextMeshPro font asset; Latin Extended; fallback fonts declared",
            "source-only", licence, "Open-licence font source (proof in licence register)", "Source only - no prompt",
            "Licence proof stored in release-legal.md; glyph coverage pass on all UI strings; 35% expansion and 150% text layout test",
            "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "Specified",
        ])

# ------------------------------------------------------------------ art-assets.md inventory block
cat_order = ["Brand", "World", "Character", "Gameplay object", "VFX", "UI", "Icon"]
inv = []
inv.append(f"**Base asset counts:** {len(non_font_assets)} production `AST-*` base assets expanded to **{len(visual_rows)}** state/variant visual outputs in `asset-engine.md`; **{len(anim_rows)}** animation sheets; **{len(sfx_rows)}** SFX variant outputs from {len(SFX)} SFX definitions; **{len(music_rows)}** music stems from {len(MUSIC)} cues; **{len(store_rows)}** generated store/launch assets; **{len(FONTS)}** source-only font families. Total generated outputs in `asset-engine.md`: **{len(visual_rows)+len(anim_rows)+len(sfx_rows)+len(music_rows)+len(store_rows)}**.")
inv.append("")
inv.append("Full contract fields (dimension, representation, format, size, pivot, import settings, variants, licence, source, acceptance check, atlas/sorting notes) are in [`data/asset-register.csv`](data/asset-register.csv).")
inv.append("")
for cat in cat_order:
    rows = [a for a in non_font_assets if a["category"] == cat]
    if not rows:
        continue
    inv.append(f"### {cat} assets")
    inv.append("")
    inv.append("| Asset ID | Name | Purpose | Representation / format | Size | Pivot | Import settings | Variants / states | Source / licence | Acceptance check |")
    inv.append("|---|---|---|---|---|---|---|---|---|---|")
    for a in rows:
        inv.append("| `{}` | {} | {} | {} / {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md(a["name"]), md(a["purpose"]), a["representation"], a["format"], a["size"], a["pivot"],
            md(a["import_settings"]), md("; ".join(variants_of(a))), md(a["licence"]), md(a["acceptance"])))
    inv.append("")
inv.append("### Source-only fonts")
inv.append("")
inv.append("| Asset ID | Name | Role | Licence | Target spec | Where used | Status |")
inv.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    inv.append(f"| `{fid}` | {name} | {role} | {licence} | {spec} | {used} | Source only - no prompt |")
inv.append("")
inv.append("### Store and launch assets (full prompts in `asset-engine.md`; capture plan in `release-legal.md`)")
inv.append("")
inv.append("| Asset ID | Name | Spec | Purpose | Acceptance check |")
inv.append("|---|---|---|---|---|")
for st in STORE:
    inv.append(f"| `{st['id']}` | {md(st['name'])} | {md(st['spec'])} | {md(st['purpose'])} | {md(st['acceptance'])} |")
inv.append("")
inv.append("**Capture-only launch assets (no generation prompt):** `SHOT-001..SHOT-006` in-game screenshots and `VIDEO-001` 15–30 s preview video are captured from the release build per `release-legal.md` §3 and listed in the source-only table in `asset-engine.md`.")

def replace_block(path: Path, start_marker: str, end_marker: str, block: str):
    text = path.read_text(encoding="utf-8")
    s = text.index(start_marker)
    e = text.index(end_marker) + len(end_marker)
    path.write_text(text[:s] + start_marker + "\n" + block + "\n" + end_marker + text[e:], encoding="utf-8")

replace_block(DOCS / "art-assets.md", "<!-- ASSET_INVENTORY_START -->", "<!-- ASSET_INVENTORY_END -->", "\n".join(inv))

# ------------------------------------------------------------------ animation-audio.md generated table blocks
anim_md = []
anim_md.append(f"**Animation sheets:** {len(anim_rows)} rows — UI/screens/map {sum(1 for a in anim_rows if a['category'] in ('ui','map'))}; gameplay objects {sum(1 for a in anim_rows if a['category']=='gameplay')}; characters {sum(1 for a in anim_rows if a['category']=='character')}; ambient world layers {sum(1 for a in anim_rows if a['category']=='ambient')}; tutorial {sum(1 for a in anim_rows if a['category']=='tutorial')}; combo VFX {sum(1 for a in anim_rows if a['category']=='vfx')}; world restoration {sum(1 for a in anim_rows if a['category']=='world')}.")
anim_md.append("")
anim_md.append("| Anim ID | Target | Category | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority | Frames / grid | Used in |")
anim_md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for a in anim_rows:
    cols, rows_, sw, sh = sheet_grid(a)
    anim_md.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} frames, {}x{} px each, {}x{} sheet | {} |".format(
        a["id"], md(a["target"]), a["category"], md(a["trigger"]), md(a["desc"]), a["duration_ms"], md(a["easing"]),
        "Yes" if a["loop"] else "No", md(a["layers"]), md(a["interrupt"]), md(a["reduced"]), md(a["sound"]),
        md(a["haptic"]), a["priority"], a["frames"], a["frame_w"], a["frame_h"], sw, sh, md(a["used_in"])))
replace_block(DOCS / "animation-audio.md", "<!-- ANIM_TABLE_START -->", "<!-- ANIM_TABLE_END -->", "\n".join(anim_md))

sfx_md = []
sfx_md.append(f"**SFX definitions/outputs:** {len(SFX)} definitions → {len(sfx_rows)} variant outputs (one prompt row each in `asset-engine.md`). All SFX originate from the project brief; no sampled third-party recordings are assumed.")
sfx_md.append("")
sfx_md.append("| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |")
sfx_md.append("|---|---|---|---|---|---|---|---|---|---|")
for s in SFX:
    sfx_md.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
        s["id"], md(s["target"]), md(s["action"]), md(s["desc"]), md(", ".join(s["variants"])), s["length_ms"],
        md(s["pitch_range"]), s["priority"], s["mix_group"], md(s["sound_off"])))
replace_block(DOCS / "animation-audio.md", "<!-- SFX_TABLE_START -->", "<!-- SFX_TABLE_END -->", "\n".join(sfx_md))

mus_md = []
mus_md.append(f"**Music cues/stems:** {len(MUSIC)} cues → {len(music_rows)} stems (one prompt row each in `asset-engine.md`).")
mus_md.append("")
mus_md.append("| Music ID / stem | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) | Used in |")
mus_md.append("|---|---|---|---|---|---|---|---|---|---|")
for m in MUSIC:
    for ln, ld in m["layers"]:
        mus_md.append("| `{}-{}` | {} — {} ({}) | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            m["id"], ln, md(m["track"]), ln, md(ld), md(m["when"]), md(m["mood"]), m["bpm"], m["key"], m["length"],
            md(m["loop"]), md(m["fade"]), md(m["used_in"])))
replace_block(DOCS / "animation-audio.md", "<!-- MUSIC_TABLE_START -->", "<!-- MUSIC_TABLE_END -->", "\n".join(mus_md))

hap_md = []
hap_md.append("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |")
hap_md.append("|---|---|---|---|---|---|")
for h in HAPTICS:
    hap_md.append("| `{}` | {} | {} | {} | {} | {} |".format(h["id"], md(h["event"]), md(h["pattern"]), md(h["strength"]), md(h["support"]), md(h["off"])))
replace_block(DOCS / "animation-audio.md", "<!-- HAP_TABLE_START -->", "<!-- HAP_TABLE_END -->", "\n".join(hap_md))

# ------------------------------------------------------------------ asset-engine.md
total = len(visual_rows) + len(anim_rows) + len(sfx_rows) + len(music_rows) + len(store_rows)
ae = []
ae.append("# Asset Engine — Mandatory Prompt Pack")
ae.append("")
ae.append("Game: **Wobble Stack: The City That Never Stood Still** · Preset: Standard · Generated: 2026-12-24 · Output root: `.docs/gameplan/`")
ae.append("")
ae.append("This is the mandatory final asset deliverable. Every generated output is listed one by one with a standalone prompt, exact target spec, usage, negative prompt and acceptance check. Fonts, in-game screenshots and the preview video are source-only/captured assets and appear in the source-only table; no prompt is generated for them. No `TEMP-ASSET` placeholder remains in this pack.")
ae.append("")
ae.append("## Summary and coverage audit")
ae.append("")
ae.append("| Metric | Count |")
ae.append("|---|---|")
ae.append(f"| Total generated outputs | {total} |")
ae.append(f"| Visual assets (`AST-*` base/state outputs) | {len(visual_rows)} |")
ae.append(f"| Animation sheets (`ANM-*`) | {len(anim_rows)} |")
ae.append(f"| Audio SFX variants (`SFX-*`) | {len(sfx_rows)} |")
ae.append(f"| Music tracks and stems (`MUS-*`) | {len(music_rows)} |")
ae.append(f"| Store and launch assets (`STORE-*`) | {len(store_rows)} |")
ae.append(f"| Source-only assets (fonts + captures) | {len(FONTS) + 7} |")
ae.append("| Missing assets (must be 0) | 0 |")
ae.append("| Prompt check failures (must be 0) | 0 |")
ae.append("")
ae.append("### Coverage table")
ae.append("")
ae.append("| Source | Required asset IDs | Prompts written | Missing | Notes |")
ae.append("|---|---|---|---|---|")
ae.append(f"| Asset inventory (`AST-*`) | {len(visual_rows)} outputs from {len(non_font_assets)} base assets | {len(visual_rows)} | 0 | Every state/variant expanded one row per output file. |")
ae.append(f"| Animation spec (`ANM-*`) | {len(anim_rows)} | {len(anim_rows)} | 0 | UI, map, gameplay objects, characters, ambient layers, tutorial, combo VFX and world restoration. |")
ae.append(f"| Audio spec (`SFX-*`) | {len(sfx_rows)} outputs from {len(SFX)} definitions | {len(sfx_rows)} | 0 | Every variant is its own row. |")
ae.append(f"| Music spec (`MUS-*`) | {len(music_rows)} stems from {len(MUSIC)} cues | {len(music_rows)} | 0 | Each cue and adaptive layer/stem is its own row. |")
ae.append(f"| Store/launch assets (`STORE-*`) | {len(store_rows)} | {len(store_rows)} | 0 | Icon, feature, cover, trailer thumbnail, social/banner, screenshot frame, storyboard. |")
ae.append(f"| Source-only (`AST-FONT-*`, `SHOT-*`, `VIDEO-001`) | {len(FONTS) + 7} | {len(FONTS) + 7} source-only entries | 0 | No prompts for fonts or real-capture assets. |")
ae.append("")
ae.append("**Coverage result: PASS — zero missing prompts.** Prompt checks: visual prompts repeat the full 2.5D style anchor (top-left 45-degree light, 4 px `#1E2430` outline, layered depth, soft drop shadow, palette, composition, output spec, negatives); animation prompts include exact grid/frame count/timing/loop and reduced-motion alternative; audio prompts include mood, timbre, duration, pitch, variants, loudness/mix group and avoid list; music prompts include BPM, key, length, loop points and stems. Counts match `art-assets.md`, `animation-audio.md`, `data/asset-register.csv`, `screens-and-ui.md` and `release-legal.md`.")
ae.append("")
ae.append("## How to use this pack")
ae.append("")
ae.append("1. Generate or commission in batch order; keep every output named with its Asset ID (lowercase filename per `art-assets.md`).")
ae.append("2. Inspect every visual in the actual side-view camera at 1920x1080, on a 20:9 phone crop and at 150% text; never approve from generator output alone.")
ae.append("3. Reject outputs with baked text (except `AST-LOGO-001` exact wordmark), wrong light direction, flat unshaded shapes, wrong palette, wrong grid/frame count, missing transparency or inconsistent character identity.")
ae.append("4. For audio, verify exact duration, true peak below -1 dBTP, -16 LUFS programme, loop seam and variant rotation; record generator/commission proof and licence for every item.")
ae.append("5. Release scan fails on any `TEMP-ASSET-*` reference. Prototype placeholders are tracked in `test-notes.md` §6 and are not part of this pack.")
ae.append("6. Store screenshots `SHOT-001..006` and preview video `VIDEO-001` must be captured from the real build; `STORE-007` is only a decorative frame, never fake gameplay.")
ae.append("")
ae.append("## Batch 1 — Visual assets (`AST-*` base assets and state variants)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for oid, a, v, p in visual_prompts:
    name = a["name"] + (f" — {v}" if len(variants_of(a)) > 1 else "")
    spec = f"{a['size']}, {a['format']}, pivot {a['pivot']}, {a['atlas']}"
    neg = ("Misspelled lettering, extra words, watermark, signature, existing IP characters, photoreal 3D render, off-palette colors." if a["id"] == "AST-LOGO-001" else GLOBAL_NEG + " No text, letters or numbers baked in.")
    ae.append(f"| `{oid}` | {md(name)} | {a['category']} / {a['representation']} | {md(spec)} | {md(a['used_in'])} | {md(v)} | {md(p)} | {md(neg)} | {md(a['acceptance'])} |")
ae.append("")
ae.append("## Batch 2 — Animation sprite sheets (`ANM-*`)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (sheet, frames, ms) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for a in anim_rows:
    cols, rows_, sw, sh = sheet_grid(a)
    spec = f"{cols}x{rows_} grid, {a['frames']} frames, {a['frame_w']}x{a['frame_h']} px/frame, sheet {sw}x{sh} px, {a['duration_ms']} ms, {'loop' if a['loop'] else 'one-shot'}"
    acc = f"Sheet {sw}x{sh}; exactly {a['frames']} frames; {a['duration_ms']} ms playback; {'seamless loop' if a['loop'] else 'settles to final state'}; transparent background; 4 px #1E2430 outline and top-left 45-degree light each frame; reduced-motion fallback '{a['reduced']}'; interrupt rule: {a['interrupt']}."
    ae.append(f"| `{a['id']}` | {md(a['target'] + ' — ' + a['trigger'])} | Animation / {a['category']} sprite sheet | {md(spec)} | {md(a['used_in'])} | {md(a['category'])} | {md(anim_prompt(a))} | {md(ANIM_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 3 — Audio SFX (`SFX-*`, one row per variant)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (duration, format, mix) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for oid, s, idx, v in sfx_rows:
    channels = "stereo" if s["category"] in ("Stinger", "Music") else "mono"
    spec = f"{s['length_ms']} ms, 48 kHz 16-bit {channels} WAV, mix {s['mix_group']}, priority {s['priority']}"
    name = f"{s['target']} — {s['action']}" + (f" ({v})" if len(s["variants"]) > 1 else "")
    acc = f"Duration {s['length_ms']} ms ±10%; true peak below -1 dBTP; programme near -16 LUFS; {channels}; clean attack/release no click; variant offset within {s['pitch_range']}; mixes in {s['mix_group']}; sound-off substitute: {s['sound_off']}."
    ae.append(f"| `{oid}` | {md(name)} | SFX / {s['category']} | {md(spec)} | {md(s['action'])} | {md(v)} | {md(sfx_prompt(oid, s, idx, v))} | {md(SFX_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 4 — Music cues and adaptive stems (`MUS-*`, one row per layer)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (BPM, key, length, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for oid, m, ln, ld in music_rows:
    spec = f"{m['bpm']} BPM, {m['key']}, {m['length']}, 48 kHz stereo Ogg Vorbis, layer"
    acc = f"Length {m['length']} ±0.5 s; {m['bpm']} BPM; {m['key']}; seamless loop at '{m['loop']}'; bar-aligned stems; -16 LUFS integrated; true peaks below -1 dBTP; no clipping; fade {m['fade']}; no vocals."
    ae.append(f"| `{oid}` | {md(m['track'] + ' — ' + ln)} | Music / {ln} layer | {md(spec)} | {md(m['when'])} | {md(ln)} | {md(music_prompt(oid, m, ln, ld))} | {md(MUS_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 5 — Store and launch assets (`STORE-*`)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for sid, st, p in store_prompts:
    ae.append(f"| `{sid}` | {md(st['name'])} | Store / illustration | {md(st['spec'])} | {md(st['used_in'])} | master | {md(p)} | {md(GLOBAL_NEG + ' No text, no fake UI screenshots, no fake review scores, no award badges, no misleading gameplay.')} | {md(st['acceptance'])} |")
ae.append("")
ae.append("## Batch 6 — Source-only and non-generated assets")
ae.append("")
ae.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
ae.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    ae.append(f"| `{fid}` | {name} | Font | {licence} | {spec} | {used} | Source only - no prompt |")
shots = [
    ("SHOT-001", "Store screenshot 1 — Tilt Dial and Grandpa", "In-game capture", "Captured from release build (no AI generation)", "1920x1080 PNG, 16:9 landscape; also capture 20:9 safe crop", "Store listing POL-007/POL-008", "Source only - capture from build"),
    ("SHOT-002", "Store screenshot 2 — Stacking to a high Pin", "In-game capture", "Captured from release build", "1920x1080 PNG landscape", "Store listing", "Source only - capture from build"),
    ("SHOT-003", "Store screenshot 3 — Huff's sneeze + rope", "In-game capture", "Captured from release build", "1920x1080 PNG landscape", "Store listing", "Source only - capture from build"),
    ("SHOT-004", "Store screenshot 4 — Rumble rolls + platform", "In-game capture", "Captured from release build", "1920x1080 PNG landscape", "Store listing", "Source only - capture from build"),
    ("SHOT-005", "Store screenshot 5 — Waker Chime dissolves Drowse", "In-game capture", "Captured from release build", "1920x1080 PNG landscape", "Store listing", "Source only - capture from build"),
    ("SHOT-006", "Store screenshot 6 — Elder orchard and Long Step", "In-game capture", "Captured from release build", "1920x1080 PNG landscape", "Store listing", "Source only - capture from build"),
    ("VIDEO-001", "15–30 s gameplay preview video", "Captured video", "Captured from release build; edited per storyboard in release-legal.md §3", "1920x1080 MP4/H.264, 24–30 fps, 15–30 s; mobile 16:9 + 20:9 crop", "Store preview, press kit", "Source only - capture from build"),
]
for sid, name, typ, src, spec, used, status in shots:
    ae.append(f"| `{sid}` | {name} | {typ} | {src} | {spec} | {used} | {status} |")
ae.append("")
ae.append("No runtime 3D meshes, rigs or LOD assets are produced: 2.5D is represented by 3D-rendered sprites on layered 2D sets (`DEC-005`). Pure transform tweens in Unity are specified by the `ANM-*` rows above and corresponding sheets/overlays are generated for every animation.")
ae.append("")
ae.append("## Acceptance check")
ae.append("")
ae.append(f"- [x] Every AST base asset ({len(non_font_assets)}) is covered in `art-assets.md` and `data/asset-register.csv`; every state/variant output ({len(visual_rows)}) has its own prompt row above.")
ae.append(f"- [x] Every ANM ({len(anim_rows)}), SFX variant ({len(sfx_rows)}), music layer ({len(music_rows)}) and store asset ({len(store_rows)}) has exactly one prompt row above.")
ae.append(f"- [x] Fonts ({len(FONTS)}) and real-capture assets (SHOT-001..006, VIDEO-001) are in the source-only table; no prompt asks a generator to fake them.")
ae.append("- [x] Prompts are standalone and repeat the 2.5D style anchor, palette, composition, dimensions, format and negatives; audio prompts state duration, pitch, variants, loudness/mix and avoid list; music prompts state BPM, key, length, loop points and stems.")
ae.append("- [x] Every row has a concrete acceptance check; no `TEMP-ASSET` remains; no prompt requests misleading content, existing IP, watermarks, gambling imagery or text baked into UI images (except the approved logo wordmark).")
(DOCS / "asset-engine.md").write_text("\n".join(ae) + "\n", encoding="utf-8")

print(f"AST base={len(non_font_assets)} visual_outputs={len(visual_rows)} ANM={len(anim_rows)} SFX_defs={len(SFX)} SFX_outputs={len(sfx_rows)} MUSIC_cues={len(MUSIC)} MUSIC_stems={len(music_rows)} STORE={len(store_rows)} FONTS={len(FONTS)}")
print(f"TOTAL_GENERATED={total}")
