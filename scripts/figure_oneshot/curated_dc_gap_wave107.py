"""Curated gap wave107 — AF411 MOTU Mondo sixth-scale holes.
Hand-checked vs whole oneshot.json on 2026-12-04.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave107_data.json")

def build_dc_gap_wave107() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
