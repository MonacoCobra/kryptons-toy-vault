"""Curated gap wave89 — AF411 holes: Jazwares Micro Galaxy Squadron + Super7 ThunderCats Ultimates.
Hand-checked vs whole oneshot.json on 2026-11-30.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave89_data.json")

def build_dc_gap_wave89() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
