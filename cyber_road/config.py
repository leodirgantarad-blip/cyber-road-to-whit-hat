"""Konfigurasi global game: lokasi save, bahasa default, konstanta tier, dan warna klien."""

from __future__ import annotations

from pathlib import Path

from cyber_road import __version__

APP_VERSION = __version__
APP_TITLE = "CYBER :: ROAD TO WHITE HAT"
APP_TAGLINE = ">> Game terminal edukasi ethical hacking - 100% offline, 100% simulasi <<"

SAVE_DIR = Path.home() / ".cyber_road"
SAVE_FILE = SAVE_DIR / "save.json"

DEFAULT_LANGUAGE = "id"
SUPPORTED_LANGUAGES = ("id", "en", "ru", "ja", "es", "de", "fr", "pt")
FALLBACK_LANGUAGE = "en"

STARTING_CREDITS = 500

# Ambang kredit total untuk naik tier (dihitung dari kredit yang pernah didapat).
TIER_THRESHOLDS = {1: 0, 2: 300, 3: 800, 4: 1600, 5: 2800}

TIER_TITLE_KEYS = {
    1: "tier.1",
    2: "tier.2",
    3: "tier.3",
    4: "tier.4",
    5: "tier.5",
}

CLIENT_COLORS = {
    "mr_x": "#00FFFF",
    "nadia": "#FF00FF",
    "prof_ario": "#FFD700",
    "zero": "#00FF41",
    "ghost": "#FF0044",
}

EXPRESSIONS = ("neutral", "talk", "angry", "happy")

# Kredit pembuat (tampil di menu About). Ganti placeholder dengan data kamu sebelum rilis.
CREATOR_NAME = "[NAMA KAMU]"
CREATOR_TELEGRAM = "@[USERNAME]"
CREATOR_WHATSAPP = "[LINK]"
CREATOR_GITHUB = "github.com/[USERNAME]"
CREATOR_LICENSE = "MIT"
