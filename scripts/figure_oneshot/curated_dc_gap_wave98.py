"""Curated gap wave98 — AF411 Kenner Super Powers 1984-86 holes.
Hand-checked vs whole oneshot.json on 2026-12-02.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave98_data.json")

def build_dc_gap_wave98() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
