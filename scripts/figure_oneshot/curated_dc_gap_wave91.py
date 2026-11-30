"""Curated gap wave91 — AF411 cross-line holes (Masterverse, DCUC, SW Retro, Super7 G.I. Joe ReAction).
Hand-checked vs whole oneshot.json on 2026-11-30.
"""
from __future__ import annotations
import json
from pathlib import Path

_DATA = Path(__file__).with_name("_dc_gap_wave91_data.json")

def build_dc_gap_wave91() -> list[dict]:
    if not _DATA.is_file():
        return []
    return json.loads(_DATA.read_text())
