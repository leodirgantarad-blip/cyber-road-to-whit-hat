"""Semua screen game: boot, menu utama, hub, misi, shop, about, dan settings."""

from __future__ import annotations

import random

from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import Screen
from textual.widgets import Button, Input, Static

from cyber_road.animations import matrix_frame
from cyber_road.clients import get_client, load_clients
from cyber_road.config import (
    APP_VERSION,
    SUPPORTED_LANGUAGES,
    CREATOR_GITHUB,
    CREATOR_LICENSE,
    CREATOR_NAME,
    CREATOR_TELEGRAM,
    CREATOR_WHATSAPP,
)
from cyber_road.core.mission import Mission
from cyber_road.core.player import Player
from cyber_road.core.tool import VIRTUAL_TOOLS, get_tool
from cyber_road.i18n import set_global_language, t
from cyber_road.missions.loader import get_mission, load_missions
from cyber_road.save_manager import delete_save, load_save
from cyber_road.ui.theme import BANNER, COLOR_ACCENT, COLOR_DANGER, COLOR_PRIMARY, COLOR_WARN, ICONS
from cyber_road.ui.widgets import (
    SpinnerText,
    TypewriterText,
    client_panel,
    client_roster,
    hud_text,
    mission_button_label,
    mission_data_text,
    progress_line,
    shop_table,
)

BOOT_RAIN_FRAMES = 14
BOOT_STEPS: tuple[tuple[str, int], ...] = (
    ("boot.kernel", 80),
    ("boot.shell", 100),
    ("boot.fs", 100),
)
LANGUAGE_LABELS = {
    "id": "Bahasa Indonesia",
    "en": "English",
    "ru": "Русский",
    "ja": "日本語",
    "es": "Español",
    "de": "Deutsch",
    "fr": "Français",
    "pt": "Português",
}


class BaseScreen(Screen):
    """Screen dasar: Escape kembali ke layar sebelumnya bila ada."""

    BINDINGS = [("escape", "back", "Back")]

    def action_back(self) -> None:
        if len(self.app.screen_stack) > 2:
            self.app.pop_screen()

    def set_message(self, widget_id: str, text: str, style: str = COLOR_PRIMARY) -> None:
        self.query_one(f"#{widget_id}", Static).update(Text(text, style=style))


# ---------------------------------------------------------------------------
# Boot
# ---------------------------------------------------------------------------
class BootScreen(BaseScreen):
    BINDINGS = [("enter", "continue_boot", "Continue")]

    def __init__(self) -> None:
        super().__init__()
        self._rng = random.Random()
        self._step = 0
        self._done = False
        self._lines: list[Text] = []
        self._timer = None

    def compose(self) -> ComposeResult:
        yield Static(BANNER, id="banner")
        yield Static("", id="rain")
        yield Static("", id="boot_log")

    def on_mount(self) -> None:
        self._timer = self.set_interval(0.12, self._tick)

    def _tick(self) -> None:
        rain = self.query_one("#rain", Static)
        if self._step < BOOT_RAIN_FRAMES:
            rain.update(matrix_frame(64, 5, self._rng))
            self._step += 1
            return
        if self._step == BOOT_RAIN_FRAMES:
            rain.update("")
            self._step += 1
            return

        index = self._step - BOOT_RAIN_FRAMES - 1
        if index < len(BOOT_STEPS):
            key, percent = BOOT_STEPS[index]
            self._lines.append(progress_line(t(key), percent))
        elif not self._done:
            self._lines.append(Text(f"{ICONS['success']} {t('boot.ready')}", style=f"bold {COLOR_ACCENT}"))
            self._lines.append(Text(t("ui.press_enter"), style="dim"))
            self._done = True
            if self._timer is not None:
                self._timer.stop()
        self._step += 1
        log = Text("\n").join(self._lines)
        self.query_one("#boot_log", Static).update(log)

    def action_continue_boot(self) -> None:
        if self._done:
            self.app.switch_screen(TitleScreen())


# ---------------------------------------------------------------------------
# Menu utama
# ---------------------------------------------------------------------------
class TitleScreen(BaseScreen):
    def __init__(self) -> None:
        super().__init__()
        self._confirm_new = False

    def compose(self) -> ComposeResult:
        yield Static(BANNER, id="banner")
        with Vertical(id="menu"):
            yield Button(f"{ICONS['new']} {t('menu.new_game')}", id="new_game")
            yield Button(f"{ICONS['continue']} {t('menu.continue')}", id="continue")
            yield Button(f"{ICONS['settings']} {t('menu.settings')}", id="settings")
            yield Button(f"{ICONS['about']} {t('menu.about')}", id="about")
            yield Button(f"{ICONS['quit']} {t('menu.quit')}", id="quit")
        yield Static("", id="title_msg")

    def action_back(self) -> None:
        """Di menu utama Escape tidak melakukan apa-apa."""

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id or ""
        if button_id == "new_game":
            self._new_game()
        elif button_id == "continue":
            self._continue_game()
        elif button_id == "settings":
            self.app.push_screen(SettingsScreen())
        elif button_id == "about":
            self.app.push_screen(AboutScreen())
        elif button_id == "quit":
            self.app.exit()

    def _new_game(self) -> None:
        if load_save() is not None and not self._confirm_new:
            self._confirm_new = True
            self.set_message("title_msg", t("new.confirm_reset"), COLOR_WARN)
            return
        self._confirm_new = False
        self.app.player = Player.new()
        self.app.persist()
        self.app.push_screen(HubScreen())

    def _continue_game(self) -> None:
        data = load_save()
        if data is None:
            self.set_message("title_msg", t("continue.none"), COLOR_DANGER)
            return
        self.app.player = Player.from_dict(data)
        set_global_language(self.app.player.language)
        self.app.push_screen(HubScreen())


# ---------------------------------------------------------------------------
# Hub
# ---------------------------------------------------------------------------
class HubScreen(BaseScreen):
    def compose(self) -> ComposeResult:
        yield Static("", id="hud")
        with Horizontal(classes="panel-row"):
            yield Static(client_roster(load_clients()), id="clients_panel")
            with VerticalScroll(id="mission_list"):
                for mission in load_missions():
                    yield Button(
                        mission_button_label(mission, self.app.player),
                        id=f"mission_{mission.id}",
                    )
        with Horizontal(id="footer_actions"):
            yield Button(f"{ICONS['shop']} {t('shop.title')}", id="shop")
            yield Button(f"{ICONS['back']} {t('ui.back')}", id="back")
        yield Static("", id="hub_msg")

    def on_mount(self) -> None:
        self._refresh()

    def on_screen_resume(self) -> None:
        self._refresh()

    def _refresh(self) -> None:
        player: Player = self.app.player
        self.query_one("#hud", Static).update(hud_text(player))
        for mission in load_missions():
            button = self.query_one(f"#mission_{mission.id}", Button)
            button.label = mission_button_label(mission, player)
            button.disabled = player.has_completed(mission.id) or mission.tier > player.tier

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id or ""
        if button_id.startswith("mission_"):
            mission = get_mission(button_id[len("mission_"):])
            if mission is not None:
                self.app.push_screen(MissionScreen(mission))
        elif button_id == "shop":
            self.app.push_screen(ShopScreen())
        elif button_id == "back":
            self.app.pop_screen()


# ---------------------------------------------------------------------------
# Misi
# ---------------------------------------------------------------------------
class MissionScreen(BaseScreen):
    def __init__(self, mission: Mission) -> None:
        super().__init__()
        self.mission = mission
        self.client = get_client(mission.client_id)
        self._busy = False
        self._done = False

    def compose(self) -> ComposeResult:
        mission = self.mission
        yield Static(
            Text(f"{t(mission.title_key)}  [T{mission.tier}]  +{mission.reward} cr", style=f"bold {COLOR_ACCENT}"),
            id="mission_title",
        )
        with Horizontal(id="dialog"):
            yield Static(client_panel(self.client, "talk"), id="avatar")
            yield TypewriterText(t(mission.brief_key), id="brief")
        yield Static(mission_data_text(mission), id="data")
        yield Static(Text(f">_  {t('mission.prompt')}", style=COLOR_PRIMARY), id="prompt")
        yield Input(placeholder=t("mission.placeholder"), id="answer")
        yield SpinnerText(id="spinner")
        yield Static("", id="feedback")
        with Horizontal(id="actions"):
            yield Button(f"{ICONS['hint']} {t('mission.hint')}", id="hint")
            yield Button(f"{ICONS['submit']} {t('mission.submit')}", id="submit", variant="primary")
            yield Button(f"{ICONS['back']} {t('ui.back')}", id="back")

    def on_mount(self) -> None:
        brief = self.query_one("#brief", TypewriterText)
        self.set_timer(brief.duration + 0.3, self._settle_avatar)
        required = self.mission.requires_tool
        if required and not self.app.player.owns(required):
            tool = get_tool(required)
            name = t(tool.name_key) if tool else required
            self.set_message("feedback", f"{ICONS['locked']} {t('mission.need_tool', tool=name)}", COLOR_DANGER)
            self.query_one("#answer", Input).disabled = True
            self.query_one("#submit", Button).disabled = True

    def _settle_avatar(self) -> None:
        if self.client is not None:
            self.query_one("#avatar", Static).update(client_panel(self.client, "neutral"))

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id or ""
        if button_id == "submit":
            self._submit()
        elif button_id == "hint":
            self.set_message("feedback", f"{ICONS['hint']} {t(self.mission.hint_key)}", COLOR_WARN)
        elif button_id == "back":
            self.app.pop_screen()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self._submit()

    def _submit(self) -> None:
        if self._busy or self._done:
            return
        answer = self.query_one("#answer", Input).value
        if not answer.strip():
            self.set_message("feedback", t("mission.empty"), COLOR_WARN)
            return
        self._busy = True
        self.query_one("#spinner", SpinnerText).start()
        self.set_timer(0.9, lambda: self._verdict(answer))

    def _verdict(self, answer: str) -> None:
        self.query_one("#spinner", SpinnerText).stop()
        self._busy = False
        if not self.mission.check(answer):
            self.set_message("feedback", f"{ICONS['fail']} {t('mission.fail')}", f"bold {COLOR_DANGER}")
            return

        player: Player = self.app.player
        tier_up = player.complete_mission(self.mission.id, self.mission.reward)
        self.app.persist()
        lines = [f"{ICONS['success']} {t('mission.success')}  {t('mission.reward_text', reward=self.mission.reward)}"]
        if tier_up:
            lines.append(f"{ICONS['success']} {t('tier.up', tier=t(f'tier.{tier_up}'))}")
        self.set_message("feedback", "\n".join(lines), f"bold {COLOR_PRIMARY}")
        self._done = True
        self.query_one("#answer", Input).disabled = True
        self.query_one("#submit", Button).disabled = True


# ---------------------------------------------------------------------------
# Shop
# ---------------------------------------------------------------------------
class ShopScreen(BaseScreen):
    def compose(self) -> ComposeResult:
        yield Static("", id="hud")
        yield Static(shop_table(self.app.player), id="catalog")
        with Vertical(id="buy_buttons"):
            for tool in VIRTUAL_TOOLS:
                yield Button(self._buy_label(tool.id), id=f"buy_{tool.id}")
        with Horizontal(id="footer_actions"):
            yield Button(f"{ICONS['back']} {t('ui.back')}", id="back")
        yield Static("", id="shop_msg")

    def on_mount(self) -> None:
        self._refresh()

    def on_screen_resume(self) -> None:
        self._refresh()

    def _buy_label(self, tool_id: str) -> str:
        tool = get_tool(tool_id)
        if tool is None:
            return tool_id
        return f"{ICONS['buy']} {t(tool.name_key)}  {tool.price} cr"

    def _refresh(self) -> None:
        player: Player = self.app.player
        self.query_one("#hud", Static).update(hud_text(player))
        self.query_one("#catalog", Static).update(shop_table(player))
        for tool in VIRTUAL_TOOLS:
            button = self.query_one(f"#buy_{tool.id}", Button)
            button.label = self._buy_label(tool.id)
            button.disabled = player.owns(tool.id)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id or ""
        if button_id.startswith("buy_"):
            status = self.app.player.buy_tool(button_id[len("buy_"):])
            keys = {
                "ok": ("shop.bought", COLOR_PRIMARY),
                "owned": ("shop.owned", COLOR_WARN),
                "insufficient": ("shop.insufficient", COLOR_DANGER),
                "unknown": ("shop.unknown", COLOR_DANGER),
            }
            key, style = keys[status]
            if status == "ok":
                self.app.persist()
            self.set_message("shop_msg", t(key), style)
            self._refresh()
        elif button_id == "back":
            self.app.pop_screen()


# ---------------------------------------------------------------------------
# About
# ---------------------------------------------------------------------------
class AboutScreen(BaseScreen):
    def compose(self) -> ComposeResult:
        grid = Table.grid(padding=(0, 2))
        grid.add_column(style=f"bold {COLOR_ACCENT}")
        grid.add_column()
        rows = (
            (t("about.creator"), CREATOR_NAME),
            (t("about.version"), APP_VERSION),
            (t("about.license"), CREATOR_LICENSE),
            (t("about.telegram"), CREATOR_TELEGRAM),
            (t("about.whatsapp"), CREATOR_WHATSAPP),
            (t("about.github"), CREATOR_GITHUB),
        )
        for label, value in rows:
            grid.add_row(label, value)
        yield Static(Panel(grid, title=t("menu.about"), border_style=COLOR_PRIMARY), id="about_panel")
        yield Static(Text(t("about.disclaimer"), style="dim"), id="about_note")
        with Horizontal(id="footer_actions"):
            yield Button(f"{ICONS['back']} {t('ui.back')}", id="back")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "back":
            self.app.pop_screen()


# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------
class SettingsScreen(BaseScreen):
    def __init__(self) -> None:
        super().__init__()
        self._confirm_reset = False

    def compose(self) -> ComposeResult:
        yield Static(Text(t("settings.language"), style=f"bold {COLOR_ACCENT}"))
        with Vertical(id="lang_row"):
            for code in SUPPORTED_LANGUAGES:
                yield Button(f"{ICONS['next']} {LANGUAGE_LABELS[code]}", id=f"lang_{code}")
        yield Button(f"{ICONS['fail']} {t('settings.reset')}", id="reset")
        with Horizontal(id="footer_actions"):
            yield Button(f"{ICONS['back']} {t('ui.back')}", id="back")
        yield Static("", id="settings_msg")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id or ""
        if button_id.startswith("lang_"):
            code = button_id[len("lang_"):]
            player: Player = self.app.player
            player.language = code
            set_global_language(code)
            self.app.persist()
            self.app.switch_screen(TitleScreen())
        elif button_id == "reset":
            if not self._confirm_reset:
                self._confirm_reset = True
                self.set_message("settings_msg", t("settings.reset_confirm"), COLOR_WARN)
                return
            delete_save()
            self.app.reset_progress()
            self.app.switch_screen(TitleScreen())
        elif button_id == "back":
            self.app.pop_screen()
