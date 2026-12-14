"""Curated gap wave109 — AF411 checklist additions since 2026-11-27 (Valaverse Action Force, Mythic Legions, Micro Galaxy Squadron Vault).
Hand-checked vs whole oneshot.json on 2026-12-14.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave109_data.json")

def build_dc_gap_wave109() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
