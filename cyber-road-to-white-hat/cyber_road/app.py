"""Kelas aplikasi Textual utama. Menyimpan state pemain dan mengatur navigasi awal."""

from __future__ import annotations

from textual.app import App

from cyber_road.config import APP_TITLE, APP_VERSION
from cyber_road.core.player import Player
from cyber_road.i18n import set_global_language
from cyber_road.save_manager import delete_save, load_save, save_game
from cyber_road.ui.screens import BootScreen
from cyber_road.ui.theme import GAME_CSS


class CyberRoadApp(App):
    TITLE = APP_TITLE
    SUB_TITLE = f"v{APP_VERSION}"
    CSS = GAME_CSS

    def __init__(self) -> None:
        super().__init__()
        self.player: Player = Player.new()
        # Muat bahasa terakhir secara diam-diam agar layar boot sudah memakai bahasa yang benar.
        saved = load_save()
        if saved is not None:
            set_global_language(str(saved.get("language", "id")))

    def on_mount(self) -> None:
        self.push_screen(BootScreen())

    def persist(self) -> None:
        """Simpan progres sekarang. Kegagalan tulis tidak menghentikan game."""
        save_game(self.player.to_dict())

    def reset_progress(self) -> None:
        delete_save()
        self.player = Player.new()
        self.persist()
