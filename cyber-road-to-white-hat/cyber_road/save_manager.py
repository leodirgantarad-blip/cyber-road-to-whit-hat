"""Save dan load progres pemain ke ~/.cyber_road/save.json.

Format file dijaga tetap sederhana dan tahan terhadap file yang rusak:
jika JSON tidak valid, game memakai state default alih-alih crash.
"""

from __future__ import annotations

import json
import os
import tempfile
from typing import Any

from cyber_road.config import DEFAULT_LANGUAGE, SAVE_DIR, SAVE_FILE, STARTING_CREDITS

SAVE_VERSION = 1


def default_state() -> dict[str, Any]:
    return {
        "version": SAVE_VERSION,
        "credits": STARTING_CREDITS,
        # Kredit awal bukan hasil kerja, jadi tidak dihitung untuk kenaikan tier.
        "total_earned": 0,
        "tier": 1,
        "owned_tools": [],
        "completed_missions": [],
        "language": DEFAULT_LANGUAGE,
    }


def load_save() -> dict[str, Any] | None:
    """Kembalikan state tersimpan, atau None jika belum ada / rusak."""
    if not SAVE_FILE.is_file():
        return None
    try:
        with SAVE_FILE.open(encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(data, dict):
        return None
    merged = default_state()
    merged.update({k: v for k, v in data.items() if k in merged})
    return merged


def save_game(state: dict[str, Any]) -> bool:
    """Tulis state secara atomik (tulis ke file sementara lalu ganti)."""
    try:
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
        fd, tmp_path = tempfile.mkstemp(dir=str(SAVE_DIR), suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(state, fh, ensure_ascii=False, indent=2)
        os.replace(tmp_path, SAVE_FILE)
        return True
    except OSError:
        return False


def delete_save() -> None:
    try:
        SAVE_FILE.unlink()
    except FileNotFoundError:
        pass
