"""Curated gap wave101 — AF411 NECA TMNT Universal Monsters holes.
Hand-checked vs whole oneshot.json on 2026-12-02.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave101_data.json")

def build_dc_gap_wave101() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
