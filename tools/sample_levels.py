#!/usr/bin/env python3
"""Authoritative data for the 8 fully specified Wobble Stack sample levels.

Run this script to regenerate the JSON fixtures under .docs/gameplan/data/levels/.
The package validator recomputes torque and stars from the written JSON; this
module only keeps the fixture source readable.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "data" / "levels"


def obj(oid, kind, name, mass, x, start_h=1, stackable=True, movable=True, note=""):
    return {
        "id": oid, "kind": kind, "name": name, "mass_st": mass, "width_steps": 1.0,
        "start_x_step": x, "start_stack_height": start_h, "stackable": stackable,
        "movable": movable, "note": note,
    }


def pin(level_id, n, x, height=0.0):
    return {"id": f"PIN-{level_id}-{n}", "x_step": x, "height_step": height}


def ev(eid, kind, at_ms, repeat_ms, warning_ms, impulse, duration_ms, label):
    return {
        "id": eid, "kind": kind, "at_ms": at_ms, "repeat_ms": repeat_ms,
        "warning_ms": warning_ms, "impulse_st": impulse, "duration_ms": duration_ms,
        "label": label,
    }


LEVELS = [
    {
        "schema_version": "wobble-level/1", "id": "LVL-01-01", "chapter": "CH-01",
        "walker": "WALKER-GRANDPA", "name": "One Wobbly Step", "type": "Tutorial",
        "tier": "Tutorial", "relief": False,
        "teaching": "Move, grab/place, read the Tilt Dial and ring the Beacon; no Tip-Out is possible.",
        "story_beats": ["STB-002", "STB-003"], "music": "MUS-002", "estimated_time_s": 90,
        "deck": {"length_steps": 10.0, "pivot_step": 5.0, "t_safe_st": 5.0, "fail_enabled": False},
        "fixed_torque_st": 1.5,
        "homes": [{"id": "HOME-L0101-1", "name": "Tumble's Lantern House", "x_step": 4.5, "width_steps": 1.5}],
        "objects": [
            obj("OBJ-L0101-BALE1", "straw_bale", "Straw Bale", 0.5, 1.0),
            obj("OBJ-L0101-CRATE1", "standard_crate", "Standard Crate", 2.0, 2.0),
        ],
        "tools": {
            "ropes": [], "springs": [], "platform": None, "valves": [], "chimes": [],
            "beacon": {"x_step": 9.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-01-01", 1, 7.5, 0.0), pin("LVL-01-01", 2, 8.5, 0.0), pin("LVL-01-01", 3, 3.0, 2.0)],
        "events": [
            ev("EVT-L0101-STEP-A", "step", 6000, 6000, 1500, 1.0, 500, "Grandpa's gentle step"),
            ev("EVT-L0101-STEP-B", "step", 9000, 6000, 1500, -1.0, 500, "Grandpa's gentle step"),
        ],
        "goals": {"beacon": True, "chimes": [], "valves": [], "clear_all_drowse": False},
        "solution": {
            "steps": [
                "Pick up Straw Bale at 1.0, place it at 3.0.",
                "Pick up Standard Crate at 2.0 and stack it on the bale at 3.0 (height 2); hop up and collect Pin 3 at height 2.0.",
                "Pick the crate off the top and place it at 3.5; pick up the bale and place it at 7.5.",
                "Collect Pins 1 and 2 at 7.5 and 8.5; walk to the Beacon at 9.0 and Interact.",
                "Keep the needle in the green and centered gold for the 2.0 s hold as the gentle steps pass.",
            ],
            "placements": [
                {"object_id": "OBJ-L0101-BALE1", "x_step": 7.5},
                {"object_id": "OBJ-L0101-CRATE1", "x_step": 3.5},
            ],
            "removed_object_ids": [], "pins_collected": 3, "expected_torque_st": -0.25,
            "expected_peak_torque_st": 1.25, "expected_stars": 3, "spring_damps_all_events": False,
        },
    },
    {
        "schema_version": "wobble-level/1", "id": "LVL-01-03", "chapter": "CH-01",
        "walker": "WALKER-GRANDPA", "name": "Step by Step", "type": "Standard",
        "tier": "Easy", "relief": False,
        "teaching": "Stack up to 2 high to reach a high Hearth Pin, then spread the weights near the middle.",
        "story_beats": ["STB-004"], "music": "MUS-002", "estimated_time_s": 150,
        "deck": {"length_steps": 12.0, "pivot_step": 6.0, "t_safe_st": 5.0, "fail_enabled": True},
        "fixed_torque_st": -1.0,
        "homes": [{"id": "HOME-L0103-1", "name": "The High Cupboard", "x_step": 9.5, "width_steps": 1.5}],
        "objects": [
            obj("OBJ-L0103-BALEA", "straw_bale", "Straw Bale A", 0.5, 9.0),
            obj("OBJ-L0103-CRATEA", "standard_crate", "Standard Crate A", 2.0, 10.0),
            obj("OBJ-L0103-CRATEB", "standard_crate", "Standard Crate B", 2.0, 2.0),
            obj("OBJ-L0103-BALEB", "straw_bale", "Straw Bale B", 0.5, 1.0),
        ],
        "tools": {
            "ropes": [], "springs": [], "platform": None, "valves": [], "chimes": [],
            "beacon": {"x_step": 11.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-01-03", 1, 8.5, 0.0), pin("LVL-01-03", 2, 9.5, 2.0), pin("LVL-01-03", 3, 2.5, 0.0)],
        "events": [
            ev("EVT-L0103-STEP-A", "step", 8000, 7000, 1500, 1.2, 500, "Grandpa's step"),
            ev("EVT-L0103-STEP-B", "step", 11500, 7000, 1500, -1.2, 500, "Grandpa's step"),
            ev("EVT-L0103-STUMBLE", "stumble", 16000, 14000, 1800, 2.0, 800, "Grandpa's stumble"),
        ],
        "goals": {"beacon": True, "chimes": [], "valves": [], "clear_all_drowse": False},
        "solution": {
            "steps": [
                "Pick up Straw Bale B at 1.0, carry it to 9.5 and place it. Pick up Standard Crate A at 10.0 and stack it on the bale (height 2); hop up and collect Pin 2 at height 2.0.",
                "Walk through Pin 3 at 2.5 and Pin 1 at 8.5 as you pass.",
                "Pick Standard Crate B at 2.0, carry it to 4.0 and place it.",
                "Pick Standard Crate A off the stack, carry it to 7.5 and place it.",
                "Pick Straw Bale B from 9.5, carry it to 6.5 and place it; carry Straw Bale A from 9.0 to 6.0.",
                "Walk to the Beacon at 11.0 and Interact; keep the dial centered for 2.0 s through the next event.",
            ],
            "placements": [
                {"object_id": "OBJ-L0103-BALEA", "x_step": 6.0},
                {"object_id": "OBJ-L0103-CRATEA", "x_step": 7.5},
                {"object_id": "OBJ-L0103-CRATEB", "x_step": 4.0},
                {"object_id": "OBJ-L0103-BALEB", "x_step": 6.5},
            ],
            "removed_object_ids": [], "pins_collected": 3, "expected_torque_st": -1.75,
            "expected_peak_torque_st": 2.95, "expected_stars": 3, "spring_damps_all_events": False,
        },
    },
    {
        "schema_version": "wobble-level/1", "id": "LVL-02-01", "chapter": "CH-02",
        "walker": "WALKER-HUFF", "name": "Hay-Fever Hamlet", "type": "Standard",
        "tier": "Medium", "relief": False,
        "teaching": "Tie a loose crate to a Rope Anchor before Huff sneezes; then counterweight the sneeze's swing.",
        "story_beats": ["STB-008"], "music": "MUS-003", "estimated_time_s": 180,
        "deck": {"length_steps": 12.0, "pivot_step": 6.0, "t_safe_st": 5.0, "fail_enabled": True},
        "fixed_torque_st": 1.5,
        "homes": [{"id": "HOME-L0201-1", "name": "Huff's Herb Stall", "x_step": 8.0, "width_steps": 1.5}],
        "objects": [
            obj("OBJ-L0201-CRATE1", "standard_crate", "Loose Crate", 2.0, 8.0),
            obj("OBJ-L0201-COUNTER", "counterweight_block", "Counterweight Block", 4.0, 3.0),
            obj("OBJ-L0201-CRATE2", "standard_crate", "Garden Crate", 2.0, 10.0),
            obj("OBJ-L0201-ROPE", "rope_spool", "Rope Spool", 1.0, 2.0, stackable=False),
        ],
        "tools": {
            "ropes": [{"id": "ROPE-L0201-1", "object_id": "OBJ-L0201-ROPE", "anchor_x_steps": 8.5}],
            "springs": [], "platform": None, "valves": [], "chimes": [],
            "beacon": {"x_step": 11.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-02-01", 1, 9.5, 0.0), pin("LVL-02-01", 2, 5.5, 2.0), pin("LVL-02-01", 3, 1.5, 0.0)],
        "events": [
            ev("EVT-L0201-SNEEZE", "sneeze", 9000, 13000, 1800, 3.2, 700, "Huff's sneeze"),
            ev("EVT-L0201-STEP", "step", 15000, 13000, 1500, -0.8, 500, "Huff's step"),
        ],
        "goals": {"beacon": True, "chimes": [], "valves": [], "clear_all_drowse": False},
        "solution": {
            "steps": [
                "Pick up the Rope Spool at 2.0, carry it to the Rope Anchor at 8.5 and place it; the Loose Crate at 8.0 is now secured.",
                "Collect Pin 1 at 9.5 and Pin 3 at 1.5.",
                "Pick up the Counterweight Block at 3.0, carry it to 5.5 and place it.",
                "Pick up the Garden Crate at 10.0, carry it to 5.5 and stack it on the Counterweight Block; hop up and collect Pin 2 at height 2.0. Pick the crate off the top and place it at 2.5.",
                "Walk to the Beacon at 11.0 and Interact; hold the needle centered and safe for 2.0 s while the sneeze and step pass.",
            ],
            "placements": [
                {"object_id": "OBJ-L0201-CRATE1", "x_step": 8.0, "secured": True},
                {"object_id": "OBJ-L0201-COUNTER", "x_step": 5.5, "secured": False},
                {"object_id": "OBJ-L0201-CRATE2", "x_step": 2.5, "secured": False},
                {"object_id": "OBJ-L0201-ROPE", "x_step": 8.5, "secured": False},
            ],
            "removed_object_ids": [], "pins_collected": 3, "expected_torque_st": -1.0,
            "expected_peak_torque_st": 2.2, "expected_stars": 3, "spring_damps_all_events": False,
        },
    },
    {
        "schema_version": "wobble-level/1", "id": "LVL-02-06", "chapter": "CH-02",
        "walker": "WALKER-SKITTER", "name": "The Feathered Compass", "type": "Story",
        "tier": "Hard", "relief": False,
        "teaching": "Spring-damp the first bank, rope the loose crate, and center the load before Skitter changes course.",
        "story_beats": ["STB-013", "STB-014"], "music": "MUS-003", "estimated_time_s": 240,
        "deck": {"length_steps": 12.0, "pivot_step": 6.0, "t_safe_st": 4.5, "fail_enabled": True},
        "fixed_torque_st": -2.0,
        "homes": [{"id": "HOME-L0206-1", "name": "Skitter's Nest Houses", "x_step": 9.0, "width_steps": 2.0}],
        "objects": [
            obj("OBJ-L0206-CRATEA", "standard_crate", "Loose Crate", 2.0, 8.0),
            obj("OBJ-L0206-COUNTERA", "counterweight_block", "Counterweight Block", 4.0, 10.0),
            obj("OBJ-L0206-BALEA", "straw_bale", "Straw Bale", 0.5, 2.0),
            obj("OBJ-L0206-SPRING", "spring_pad", "Spring Pad", 1.0, 1.0, stackable=False),
            obj("OBJ-L0206-ROPE", "rope_spool", "Rope Spool", 1.0, 3.0, stackable=False),
        ],
        "tools": {
            "ropes": [{"id": "ROPE-L0206-1", "object_id": "OBJ-L0206-ROPE", "anchor_x_steps": 8.0}],
            "springs": [{"id": "SPRING-L0206-1", "object_id": "OBJ-L0206-SPRING", "socket_x_steps": 7.0}],
            "platform": None, "valves": [], "chimes": [],
            "beacon": {"x_step": 11.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-02-06", 1, 2.5, 0.0), pin("LVL-02-06", 2, 5.0, 2.0), pin("LVL-02-06", 3, 4.0, 0.0)],
        "events": [
            ev("EVT-L0206-BANK1", "bank", 8000, 23000, 2000, 4.0, 900, "Skitter banks right"),
            ev("EVT-L0206-GUST", "gust", 15000, 23000, 1500, -2.0, 600, "Tail-wind gust"),
            ev("EVT-L0206-BANK2", "bank", 23000, 23000, 2000, 3.0, 900, "Skitter banks left"),
        ],
        "goals": {"beacon": True, "chimes": [], "valves": [], "clear_all_drowse": False},
        "solution": {
            "steps": [
                "Place the Spring Pad from 1.0 on the Spring Socket at 7.0 before the first bank so it damps the +4.0 st·sp bank.",
                "Collect Pin 1 at 2.5.",
                "Pick up the Rope Spool at 3.0, carry it to the Rope Anchor at 8.0 and place it; the Loose Crate at 8.0 is secured.",
                "Pick up the Counterweight Block at 10.0, carry it to 5.0 and place it.",
                "Pick up the Straw Bale at 2.0, carry it to 5.0 and stack it on the Counterweight Block; hop up and collect Pin 2 at height 2.0. Pick the bale off the top and place it at 6.0; collect Pin 3 at 4.0 on the way.",
                "Walk to the Beacon at 11.0 and Interact; hold centered and safe through the bank, gust and bank cycle.",
            ],
            "placements": [
                {"object_id": "OBJ-L0206-CRATEA", "x_step": 8.0, "secured": True},
                {"object_id": "OBJ-L0206-COUNTERA", "x_step": 5.0, "secured": False},
                {"object_id": "OBJ-L0206-BALEA", "x_step": 6.0, "secured": False},
                {"object_id": "OBJ-L0206-SPRING", "x_step": 7.0, "secured": False},
                {"object_id": "OBJ-L0206-ROPE", "x_step": 8.0, "secured": False},
            ],
            "removed_object_ids": [], "pins_collected": 3, "expected_torque_st": 1.0,
            "expected_peak_torque_st": 3.6, "expected_stars": 3, "spring_damps_all_events": True,
        },
    },
    {
        "schema_version": "wobble-level/1", "id": "LVL-03-02", "chapter": "CH-03",
        "walker": "WALKER-RUMBLE", "name": "Sleepy Gears", "type": "Standard",
        "tier": "Hard", "relief": False,
        "teaching": "Stack to reach the Waker Chime, ring it to dissolve the Drowse node, then center the remaining weights.",
        "story_beats": ["STB-016"], "music": "MUS-004", "estimated_time_s": 210,
        "deck": {"length_steps": 12.0, "pivot_step": 6.0, "t_safe_st": 5.0, "fail_enabled": True},
        "fixed_torque_st": 2.0,
        "homes": [{"id": "HOME-L0302-1", "name": "Rumble's Gear Market", "x_step": 8.0, "width_steps": 2.0}],
        "objects": [
            obj("OBJ-L0302-DROWSE1", "drowse_node", "Drowse Node", 4.0, 9.0, stackable=False),
            obj("OBJ-L0302-CRATE1", "standard_crate", "Standard Crate", 2.0, 10.0),
            obj("OBJ-L0302-COUNTER", "counterweight_block", "Counterweight Block", 4.0, 2.0),
            obj("OBJ-L0302-BALE1", "straw_bale", "Straw Bale 1", 0.5, 1.0),
            obj("OBJ-L0302-BALE2", "straw_bale", "Straw Bale 2", 0.5, 3.0),
        ],
        "tools": {
            "ropes": [], "springs": [], "platform": None, "valves": [],
            "chimes": [{"id": "CHIME-L0302-1", "x_step": 8.0, "reach_height_step": 2.0, "required": True,
                        "drowse_remove_radius_steps": 3.0}],
            "beacon": {"x_step": 11.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-03-02", 1, 1.5, 0.0), pin("LVL-03-02", 2, 8.0, 2.0), pin("LVL-03-02", 3, 4.5, 0.0)],
        "events": [
            ev("EVT-L0302-ROLL1", "roll", 12000, 19000, 2000, 3.6, 900, "Rumble rolls toward the left"),
            ev("EVT-L0302-STEP", "step", 17000, 19000, 1500, -1.0, 500, "Rumble's heavy step"),
            ev("EVT-L0302-ROLL2", "roll", 22000, 19000, 2000, 3.0, 900, "Rumble settles back"),
        ],
        "goals": {"beacon": True, "chimes": ["CHIME-L0302-1"], "valves": [], "clear_all_drowse": True},
        "solution": {
            "steps": [
                "Pick up Standard Crate at 10.0, carry it to 8.0 and place it.",
                "Pick up Straw Bale 1 at 1.0, carry it to 8.0 and stack it on the crate (height 2); hop up, collect Pin 2 at height 2.0, and Interact to ring Chime 1. The chime dissolves Drowse Node at 9.0 (1.0 step away).",
                "Pick Straw Bale 1 off the top and place it at 5.5; pick Standard Crate from 8.0 and place it at 5.0.",
                "Pick up Counterweight Block at 2.0, carry it to 6.0 and place it; carry Straw Bale 2 from 3.0 to 7.0.",
                "Collect Pin 1 at 1.5 and Pin 3 at 4.5; walk to the Beacon at 11.0 and Interact.",
                "Hold centered and safe for 2.0 s while Rumble's roll and step repeat.",
            ],
            "placements": [
                {"object_id": "OBJ-L0302-CRATE1", "x_step": 5.0},
                {"object_id": "OBJ-L0302-COUNTER", "x_step": 6.0},
                {"object_id": "OBJ-L0302-BALE1", "x_step": 5.5},
                {"object_id": "OBJ-L0302-BALE2", "x_step": 7.0},
            ],
            "removed_object_ids": ["OBJ-L0302-DROWSE1"], "pins_collected": 3,
            "expected_torque_st": 0.25, "expected_peak_torque_st": 3.85, "expected_stars": 3,
            "spring_damps_all_events": False,
        },
    },
    {
        "schema_version": "wobble-level/1", "id": "LVL-03-05", "chapter": "CH-03",
        "walker": "WALKER-GRANDPA", "walker_secondary": "WALKER-RUMBLE",
        "name": "The Bridge of Backs", "type": "Spectacle",
        "tier": "Hard", "relief": False,
        "teaching": "Balance a bridge between two Walkers: ring one chime, empty one valve, move the platform weight and keep the shared deck centered.",
        "story_beats": ["STB-018"], "music": "MUS-004", "estimated_time_s": 270,
        "deck": {"length_steps": 16.0, "pivot_step": 8.0, "t_safe_st": 6.0, "fail_enabled": True},
        "fixed_torque_st": 0.0,
        "homes": [{"id": "HOME-L0305-1", "name": "Bridge Market Row", "x_step": 8.0, "width_steps": 2.0}],
        "objects": [
            obj("OBJ-L0305-DROWSE1", "drowse_node", "Drowse Node Right", 4.0, 12.0, stackable=False),
            obj("OBJ-L0305-DROWSE2", "drowse_node", "Drowse Node Left", 3.0, 3.0, stackable=False),
            obj("OBJ-L0305-CRATE1", "standard_crate", "Standard Crate", 2.0, 14.0),
            obj("OBJ-L0305-COUNTER", "counterweight_block", "Counterweight Block", 4.0, 1.0),
            obj("OBJ-L0305-BALE1", "straw_bale", "Straw Bale", 0.5, 15.0),
        ],
        "tools": {
            "ropes": [], "springs": [],
            "platform": {"id": "PLATFORM-L0305-1", "start_x_step": 10.0, "rail_min_step": 8.0,
                         "rail_max_step": 10.0, "mass_st": 2.0, "platform_x_step": 8.0},
            "valves": [{"id": "VALVE-L0305-1", "x_step": 13.0, "required": True}],
            "chimes": [{"id": "CHIME-L0305-1", "x_step": 5.0, "reach_height_step": 2.0, "required": True,
                        "drowse_remove_radius_steps": 3.0}],
            "beacon": {"x_step": 15.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-03-05", 1, 1.5, 0.0), pin("LVL-03-05", 2, 11.0, 2.0), pin("LVL-03-05", 3, 7.0, 0.0)],
        "events": [
            ev("EVT-L0305-SWAYA", "step", 10000, 17000, 2000, 4.0, 800, "The bridge sways right"),
            ev("EVT-L0305-SWAYB", "step", 17000, 17000, 2000, -4.0, 800, "The bridge sways left"),
            ev("EVT-L0305-SWAYC", "step", 24000, 17000, 2000, 3.0, 800, "Rumble leans in"),
        ],
        "goals": {"beacon": True, "chimes": ["CHIME-L0305-1"], "valves": ["VALVE-L0305-1"], "clear_all_drowse": True},
        "solution": {
            "steps": [
                "Pick up Counterweight Block at 1.0, carry it to 5.0 and place it.",
                "Pick up Straw Bale at 15.0, carry it to 5.0 and stack it on the Counterweight Block; hop up and Interact to ring Chime 1. The chime dissolves Drowse Node Left at 3.0 (2.0 steps away). Pick the bale off the top.",
                "Pick up Standard Crate at 14.0, carry it to 11.0 and place it; stack the bale on the crate at 11.0, hop up, collect Pin 2 at height 2.0 and pick the bale off.",
                "Place the bale at 7.5; carry the Counterweight Block from 5.0 to 6.5.",
                "Pick up Drowse Node Right at 12.0, carry it to Valve 1 at 13.0 and Interact to open the valve and remove the node.",
                "Stand on the Movable Platform at 10.0, hold Grab + left, and ride it to 8.0.",
                "Collect Pin 1 at 1.5 and Pin 3 at 7.0; walk to the Beacon at 15.0 and Interact.",
                "Hold centered and safe for 2.0 s while the bridge sways.",
            ],
            "placements": [
                {"object_id": "OBJ-L0305-CRATE1", "x_step": 11.0},
                {"object_id": "OBJ-L0305-COUNTER", "x_step": 6.5},
                {"object_id": "OBJ-L0305-BALE1", "x_step": 7.5},
            ],
            "removed_object_ids": ["OBJ-L0305-DROWSE1", "OBJ-L0305-DROWSE2"], "pins_collected": 3,
            "expected_torque_st": -0.25, "expected_peak_torque_st": 4.25, "expected_stars": 3,
            "spring_damps_all_events": False, "platform_x_step": 8.0,
        },
    },
    {
        "schema_version": "wobble-level/1", "id": "LVL-04-02", "chapter": "CH-04",
        "walker": "WALKER-ELDER", "name": "The Memory Orchard", "type": "Standard",
        "tier": "Medium", "relief": False,
        "teaching": "Elder's slow long steps hit harder: arm the Spring Pad first, empty the Drowse valve and center the orchard load.",
        "story_beats": ["STB-022"], "music": "MUS-005", "estimated_time_s": 210,
        "deck": {"length_steps": 12.0, "pivot_step": 6.0, "t_safe_st": 4.0, "fail_enabled": True},
        "fixed_torque_st": -1.5,
        "homes": [{"id": "HOME-L0402-1", "name": "The Memory Orchard", "x_step": 8.5, "width_steps": 2.0}],
        "objects": [
            obj("OBJ-L0402-DROWSE1", "drowse_node", "Drowse Node", 4.0, 9.0, stackable=False),
            obj("OBJ-L0402-COUNTER", "counterweight_block", "Counterweight Block", 4.0, 2.0),
            obj("OBJ-L0402-CRATE1", "standard_crate", "Standard Crate", 2.0, 10.0),
            obj("OBJ-L0402-BALE1", "straw_bale", "Straw Bale", 0.5, 1.0),
            obj("OBJ-L0402-SPRING", "spring_pad", "Spring Pad", 1.0, 3.0, stackable=False),
        ],
        "tools": {
            "ropes": [],
            "springs": [{"id": "SPRING-L0402-1", "object_id": "OBJ-L0402-SPRING", "socket_x_steps": 8.0}],
            "platform": None,
            "valves": [{"id": "VALVE-L0402-1", "x_step": 10.0, "required": True}],
            "chimes": [], "beacon": {"x_step": 11.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-04-02", 1, 1.5, 0.0), pin("LVL-04-02", 2, 5.5, 2.0), pin("LVL-04-02", 3, 3.5, 0.0)],
        "events": [
            ev("EVT-L0402-LONGSTEP1", "long_step", 11000, 21000, 2000, 4.0, 900, "Elder's long step"),
            ev("EVT-L0402-LONGSTEP2", "long_step", 18000, 21000, 2000, -3.2, 900, "Elder's counter-step"),
            ev("EVT-L0402-GUST", "gust", 25000, 21000, 1500, -2.0, 600, "Orchard gust"),
        ],
        "goals": {"beacon": True, "chimes": [], "valves": ["VALVE-L0402-1"], "clear_all_drowse": True},
        "solution": {
            "steps": [
                "Place the Spring Pad from 3.0 on the Spring Socket at 8.0 before the first long step so the +4.0 st·sp long step is damped.",
                "Collect Pin 1 at 1.5 and Pin 3 at 3.5.",
                "Pick up the Counterweight Block at 2.0, carry it to 5.5 and place it; carry the Straw Bale from 1.0 to 5.5 and stack it on the block; hop up, collect Pin 2 at height 2.0, and pick the bale off the top.",
                "Place the bale at 5.0; pick up the Standard Crate at 10.0, carry it to 7.5 and place it.",
                "Pick up the Drowse Node at 9.0, carry it to Valve 1 at 10.0 and Interact to remove it.",
                "Walk to the Beacon at 11.0 and Interact; hold centered and safe through the next long-step cycle.",
            ],
            "placements": [
                {"object_id": "OBJ-L0402-COUNTER", "x_step": 5.5},
                {"object_id": "OBJ-L0402-CRATE1", "x_step": 7.5},
                {"object_id": "OBJ-L0402-BALE1", "x_step": 5.0},
                {"object_id": "OBJ-L0402-SPRING", "x_step": 8.0},
            ],
            "removed_object_ids": ["OBJ-L0402-DROWSE1"], "pins_collected": 3,
            "expected_torque_st": 1.0, "expected_peak_torque_st": 3.6, "expected_stars": 3,
            "spring_damps_all_events": True,
        },
    },
    {
        "schema_version": "wobble-level/1", "id": "LVL-04-06", "chapter": "CH-04",
        "walker": "WALKER-ELDER", "walker_secondary": "WALKER-HERD",
        "name": "The City That Never Stood Still", "type": "Story",
        "tier": "Expert", "relief": False,
        "teaching": "Finale: use stack-reached chimes to wake both sides, clear both Drowse nodes, move the platform weight and center Elder for the Long Step.",
        "story_beats": ["STB-026", "STB-027", "STB-028"], "music": "MUS-005", "estimated_time_s": 300,
        "deck": {"length_steps": 14.0, "pivot_step": 7.0, "t_safe_st": 5.0, "fail_enabled": True},
        "fixed_torque_st": 0.0,
        "homes": [{"id": "HOME-L0406-1", "name": "The First Hearth", "x_step": 7.0, "width_steps": 2.5}],
        "objects": [
            obj("OBJ-L0406-DROWSE1", "drowse_node", "Drowse Node Right", 4.0, 11.0, stackable=False),
            obj("OBJ-L0406-DROWSE2", "drowse_node", "Drowse Node Left", 3.0, 2.0, stackable=False),
            obj("OBJ-L0406-COUNTER1", "counterweight_block", "Counterweight Block Left", 4.0, 1.0),
            obj("OBJ-L0406-COUNTER2", "counterweight_block", "Counterweight Block Right", 4.0, 13.0),
            obj("OBJ-L0406-CRATE1", "standard_crate", "Standard Crate", 2.0, 12.0),
            obj("OBJ-L0406-BALE1", "straw_bale", "Straw Bale", 0.5, 3.0),
            obj("OBJ-L0406-SPRING", "spring_pad", "Spring Pad", 1.0, 4.0, stackable=False),
        ],
        "tools": {
            "ropes": [],
            "springs": [{"id": "SPRING-L0406-1", "object_id": "OBJ-L0406-SPRING", "socket_x_steps": 8.0}],
            "platform": {"id": "PLATFORM-L0406-1", "start_x_step": 6.0, "rail_min_step": 4.0,
                         "rail_max_step": 7.0, "mass_st": 2.0, "platform_x_step": 7.0},
            "valves": [],
            "chimes": [
                {"id": "CHIME-L0406-1", "x_step": 9.0, "reach_height_step": 2.0, "required": True,
                 "drowse_remove_radius_steps": 3.0},
                {"id": "CHIME-L0406-2", "x_step": 3.0, "reach_height_step": 2.0, "required": True,
                 "drowse_remove_radius_steps": 3.0},
            ],
            "beacon": {"x_step": 13.0},
            "rope_length_steps": 4.0, "spring_cooldown_ms": 4000, "chime_reach_step": 2.0,
        },
        "pins": [pin("LVL-04-06", 1, 1.5, 0.0), pin("LVL-04-06", 2, 9.0, 2.0), pin("LVL-04-06", 3, 13.5, 0.0)],
        "events": [
            ev("EVT-L0406-LONGSTEP1", "long_step", 12000, 27000, 2000, 4.0, 900, "Elder's long step"),
            ev("EVT-L0406-LONGSTEP2", "long_step", 21000, 27000, 2000, -4.0, 900, "The herd answers"),
            ev("EVT-L0406-BANK", "bank", 30000, 27000, 2000, 3.0, 900, "The whole city leans in"),
        ],
        "goals": {"beacon": True, "chimes": ["CHIME-L0406-1", "CHIME-L0406-2"], "valves": [], "clear_all_drowse": True},
        "solution": {
            "steps": [
                "Place the Spring Pad from 4.0 on the Spring Socket at 8.0 so every long step in the cycling schedule is damped.",
                "Collect Pin 1 at 1.5.",
                "Pick up Straw Bale at 3.0 and stage it at 9.0; pick up Counterweight Block Left at 1.0, carry it to 3.0 and place it; pick the bale from 9.0 and stack it on the block at 3.0; hop up, ring Chime 2 at 3.0 to dissolve Drowse Node Left at 2.0, and pick the bale off the top.",
                "Pick up Standard Crate at 12.0, carry it to 9.0 and place it; carry the bale to 9.0 and stack it on the crate; hop up, collect Pin 2 at height 2.0, and ring Chime 1 at 9.0 to dissolve Drowse Node Right at 11.0. Pick the bale off the top.",
                "Carry Counterweight Block Left from 3.0 to 7.5; place the bale at 6.5; move Standard Crate from 9.0 to 8.5; carry Counterweight Block Right from 13.0 to 6.0.",
                "Stand on the Movable Platform at 6.0, hold Grab + right, and ride it to 7.0.",
                "Collect Pin 3 at 13.5; walk to the Beacon at 13.0 and Interact. Hold the centered gold zone for 2.0 s through the Long Step cycle.",
            ],
            "placements": [
                {"object_id": "OBJ-L0406-COUNTER1", "x_step": 7.5},
                {"object_id": "OBJ-L0406-COUNTER2", "x_step": 6.0},
                {"object_id": "OBJ-L0406-CRATE1", "x_step": 8.5},
                {"object_id": "OBJ-L0406-BALE1", "x_step": 6.5},
                {"object_id": "OBJ-L0406-SPRING", "x_step": 8.0},
            ],
            "removed_object_ids": ["OBJ-L0406-DROWSE1", "OBJ-L0406-DROWSE2"], "pins_collected": 3,
            "expected_torque_st": 1.75, "expected_peak_torque_st": 4.35, "expected_stars": 3,
            "spring_damps_all_events": True, "platform_x_step": 7.0,
        },
    },
]


def recompute(level: dict) -> dict:
    """Compute final static torque and worst event peak from a level's solution."""
    pivot = level["deck"]["pivot_step"]
    t_safe = level["deck"]["t_safe_st"]
    sol = level["solution"]
    by_id = {o["id"]: o for o in level["objects"]}
    placements = {p["object_id"]: p for p in sol["placements"]}
    removed = set(sol.get("removed_object_ids", []))
    total = level["fixed_torque_st"]
    for oid, o in by_id.items():
        if oid in removed:
            continue
        if oid not in placements:
            raise ValueError(f"{level['id']}: object {oid} missing from solution placements")
        total += o["mass_st"] * (placements[oid]["x_step"] - pivot)
    plat = level["tools"].get("platform")
    if plat:
        px = sol.get("platform_x_step", plat["start_x_step"])
        if not (plat["rail_min_step"] <= px <= plat["rail_max_step"]):
            raise ValueError(f"{level['id']}: platform outside rail")
        total += plat["mass_st"] * (px - pivot)
    total = round(total, 2)
    impulses = [e["impulse_st"] for e in level["events"]]
    if sol.get("spring_damps_all_events"):
        impulses = [round(i * 0.65, 4) for i in impulses]
    peak = round(max(abs(total + i) for i in impulses), 2) if impulses else abs(total)
    pins = sol["pins_collected"]
    centered = abs(total) <= 0.5 * t_safe + 1e-9
    if pins == 3 and centered and peak <= t_safe + 1e-9:
        stars = 3
    elif pins == 3:
        stars = 2
    else:
        stars = 1
    return {"torque": total, "peak": peak, "stars": stars}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for level in LEVELS:
        r = recompute(level)
        sol = level["solution"]
        assert abs(r["torque"] - sol["expected_torque_st"]) < 1e-9, (level["id"], r, sol)
        assert abs(r["peak"] - sol["expected_peak_torque_st"]) < 1e-9, (level["id"], r, sol)
        assert r["stars"] == sol["expected_stars"], (level["id"], r, sol)
        assert abs(r["torque"]) <= 0.5 * level["deck"]["t_safe_st"] + 1e-9, (level["id"], "not centered")
        assert r["peak"] <= level["deck"]["t_safe_st"] + 1e-9, (level["id"], "peak over safe for 3-star sample")
        (OUT / f"{level['id']}.json").write_text(json.dumps(level, indent=2) + "\n", encoding="utf-8")
        print(f"{level['id']}: T={r['torque']:+.2f} st.sp peak={r['peak']:.2f} stars={r['stars']} OK")


if __name__ == "__main__":
    main()
