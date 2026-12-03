"""Curated gap wave104 — AF411 MOTU Origins Turtles of Grayskull name-only holes (Shelby OK 2026-12-03).
Hand-checked vs whole oneshot.json on 2026-12-03.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave104_data.json")

def build_dc_gap_wave104() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
