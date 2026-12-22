"""Sistem terjemahan sederhana berbasis file JSON di folder locales/.

Urutan pencarian kunci: bahasa aktif -> bahasa fallback (en) -> kunci itu sendiri.
Dengan begitu bahasa yang belum lengkap tetap bisa dipakai tanpa crash.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from cyber_road.config import DEFAULT_LANGUAGE, FALLBACK_LANGUAGE, SUPPORTED_LANGUAGES

LOCALES_DIR = Path(__file__).resolve().parent / "locales"


@lru_cache(maxsize=None)
def _load_locale(lang: str) -> dict[str, str]:
    path = LOCALES_DIR / f"{lang}.json"
    if not path.is_file():
        return {}
    with path.open(encoding="utf-8") as fh:
        data: Any = json.load(fh)
    if not isinstance(data, dict):
        return {}
    return {str(k): str(v) for k, v in data.items()}


class I18n:
    """Penerjemah aktif. Ganti bahasa dengan set_language()."""

    def __init__(self, language: str = DEFAULT_LANGUAGE) -> None:
        self.language = DEFAULT_LANGUAGE
        self.set_language(language)

    def set_language(self, language: str) -> None:
        self.language = language if language in SUPPORTED_LANGUAGES else DEFAULT_LANGUAGE

    def t(self, key: str, **kwargs: Any) -> str:
        text = _load_locale(self.language).get(key)
        if text is None:
            text = _load_locale(FALLBACK_LANGUAGE).get(key, key)
        if kwargs:
            try:
                return text.format(**kwargs)
            except (KeyError, IndexError, ValueError):
                return text
        return text


_default = I18n()


def t(key: str, **kwargs: Any) -> str:
    """Shortcut global; dipakai modul yang tidak menyimpan instance I18n sendiri."""
    return _default.t(key, **kwargs)


def set_global_language(language: str) -> None:
    _default.set_language(language)
