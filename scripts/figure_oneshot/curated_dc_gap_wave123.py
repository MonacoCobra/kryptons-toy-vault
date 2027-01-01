"""Curated gap wave123 - AF411 checklist additions 2027-01-01."""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave123_data.json")

def build_dc_gap_wave123() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
