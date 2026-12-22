"""Tema visual: ikon ASCII, banner, dan palet warna. Tidak ada emoji sama sekali."""

from __future__ import annotations

ICONS: dict[str, str] = {
    "new": "[ > ]",
    "continue": "[ * ]",
    "settings": "[ # ]",
    "about": "[ ? ]",
    "quit": "[ x ]",
    "back": "[<]",
    "next": "[>]",
    "success": "[+]",
    "fail": "[-]",
    "hint": "[?]",
    "locked": "[#]",
    "credits": "[C]",
    "submit": "[>]",
    "buy": "[>]",
    "owned": "[*]",
    "clients": "@",
    "missions": ">_",
    "shop": "$",
}

BANNER = (
    "╔══════════════════════════════════════════════════════╗\n"
    "║   ██████╗██╗   ██╗██████╗ ███████╗██████╗           ║\n"
    "║  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗          ║\n"
    "║  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝          ║\n"
    "║  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗          ║\n"
    "║  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║          ║\n"
    "║   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝          ║\n"
    "║        >> ROAD TO WHITE HAT <<   v1.0.0              ║\n"
    "╚══════════════════════════════════════════════════════╝"
)

COLOR_PRIMARY = "green"
COLOR_ACCENT = "cyan"
COLOR_WARN = "#FFD700"
COLOR_DANGER = "#FF0044"
COLOR_DIM = "dim"

GAME_CSS = """
Screen {
    background: #050505;
    color: #00FF41;
    align: center top;
}

#banner {
    color: #00FFFF;
    text-style: bold;
    width: auto;
    padding: 0 1;
}

Button {
    width: 100%;
    margin: 0 0 1 0;
    background: #0B1F0E;
    color: #00FF41;
    border: none;
}

Button:hover {
    background: #123A1A;
}

Button:disabled {
    color: #3C5A40;
    background: #0A0F0B;
}

Input {
    margin: 1 0;
    border: round #00FF41;
    background: #0B1F0E;
    color: #00FF41;
}

#hud {
    height: 3;
    padding: 1 1;
    border: round #00FF41;
}

#message, #feedback, #shop_msg, #hub_msg, #title_msg {
    height: auto;
    min-height: 1;
    padding: 0 1;
}

.panel-row {
    height: auto;
}

#actions, #footer_actions, #lang_row {
    height: auto;
    margin: 1 0 0 0;
}

#actions Button, #footer_actions Button {
    width: 1fr;
    margin: 0 1 0 0;
}

#avatar {
    width: auto;
    margin-right: 2;
}

#brief {
    width: 1fr;
    height: auto;
    padding: 0 1;
}

#mission_list {
    height: 1fr;
    border: round #00FF41;
    padding: 0 1;
}

#clients_panel {
    width: 40%;
    height: auto;
}

#missions_panel {
    width: 1fr;
    height: 1fr;
}

#boot_log {
    height: auto;
    padding: 0 1;
}

#rain {
    height: auto;
    color: #008F11;
}
"""
