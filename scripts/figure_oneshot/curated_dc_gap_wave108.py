"""Curated gap wave108 — AF411 D&D LJN vintage collectible mini figures.
Hand-checked vs whole oneshot.json on 2026-12-07.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave108_data.json")

def build_dc_gap_wave108() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
