"""Curated gap wave110 — AF411 checklist additions 2026-12-15 (McFarlane DC Multiverse Absolute Deathstroke, NECA TMNT Hamato Yoshi Premutated).
Hand-checked vs whole oneshot.json on 2026-12-15.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave110_data.json")

def build_dc_gap_wave110() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
