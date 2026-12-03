"""Curated gap wave103 — AF411 NECA TMNT name-only 2-pack holes (Shelby OK 2026-12-03).
Hand-checked vs whole oneshot.json on 2026-12-03.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave103_data.json")

def build_dc_gap_wave103() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
