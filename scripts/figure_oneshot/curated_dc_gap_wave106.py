"""Curated gap wave106 — AF411 McFarlane BTAS multipack hole.
Hand-checked vs whole oneshot.json on 2026-12-03.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave106_data.json")

def build_dc_gap_wave106() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
