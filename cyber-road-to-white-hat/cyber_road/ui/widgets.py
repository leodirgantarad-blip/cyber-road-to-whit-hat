"""Widget Textual kustom dan builder Rich (Panel, Table) untuk tampilan game."""

from __future__ import annotations

from typing import Iterable

from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from textual.widgets import Static

from cyber_road.animations import progress_bar, spinner_frame, typewriter_slice
from cyber_road.core.client import Client
from cyber_road.core.mission import Mission
from cyber_road.core.player import Player
from cyber_road.core.tool import VIRTUAL_TOOLS, VirtualTool
from cyber_road.i18n import t
from cyber_road.ui.theme import COLOR_ACCENT, COLOR_PRIMARY, COLOR_WARN, ICONS


# ---------------------------------------------------------------------------
# Widget animasi
# ---------------------------------------------------------------------------
class TypewriterText(Static):
    """Teks yang diketik huruf per huruf memakai set_interval (tidak memblokir UI)."""

    def __init__(self, full_text: str, speed: float = 0.03, **kwargs) -> None:
        super().__init__("", **kwargs)
        self._full_text = full_text
        self._position = 0
        self._speed = speed
        self._timer = None

    def on_mount(self) -> None:
        self._timer = self.set_interval(self._speed, self._advance)

    def _advance(self) -> None:
        self._position += 1
        self.update(typewriter_slice(self._full_text, self._position))
        if self._position >= len(self._full_text):
            self.finish()

    def finish(self) -> None:
        """Tampilkan seluruh teks sekaligus dan hentikan animasi."""
        self._position = len(self._full_text)
        self.update(self._full_text)
        if self._timer is not None:
            self._timer.stop()
            self._timer = None

    @property
    def duration(self) -> float:
        return len(self._full_text) * self._speed


class SpinnerText(Static):
    """Indikator loading berputar: | / - \\."""

    def __init__(self, **kwargs) -> None:
        super().__init__("", **kwargs)
        self._index = 0
        self._timer = None

    def start(self) -> None:
        self._index = 0
        self.stop()
        self._timer = self.set_interval(0.1, self._tick)
        self._tick()

    def stop(self) -> None:
        if self._timer is not None:
            self._timer.stop()
            self._timer = None
        self.update("")

    def _tick(self) -> None:
        self.update(Text(f"{spinner_frame(self._index)} {t('ui.loading')}", style=COLOR_ACCENT))
        self._index += 1


# ---------------------------------------------------------------------------
# Builder Rich
# ---------------------------------------------------------------------------
def hud_text(player: Player) -> Text:
    return Text.assemble(
        (f"{ICONS['credits']} {t('hud.credits', value=player.credits)}", f"bold {COLOR_WARN}"),
        ("    ", ""),
        (f"[T{player.tier}] {t(f'tier.{player.tier}')}", f"bold {COLOR_ACCENT}"),
        ("    ", ""),
        (f"{t('hud.tools')}: {len(player.owned_tools)}", COLOR_PRIMARY),
    )


def client_roster(clients: Iterable[Client]) -> Panel:
    grid = Table.grid(padding=(0, 2))
    grid.add_column()
    grid.add_column()
    for client in clients:
        grid.add_row(
            Text(f"{ICONS['clients']} {client.name}", style=f"bold {client.color}"),
            Text(client.personality, style="dim"),
        )
    return Panel(grid, title=t("hub.clients"), border_style=COLOR_PRIMARY)


def mission_button_label(mission: Mission, player: Player) -> str:
    if player.has_completed(mission.id):
        mark = ICONS["success"]
        status = t("mission.done")
    elif mission.tier > player.tier:
        mark = ICONS["locked"]
        status = t("mission.tier_locked", tier=mission.tier)
    else:
        mark = ICONS["missions"]
        status = f"T{mission.tier}"
    return f"{mark} {mission.id}  {t(mission.title_key)}  [{status}]  +{mission.reward}"


def client_panel(client: Client | None, expression: str = "neutral") -> Panel:
    if client is None:
        return Panel(Text("?"), border_style=COLOR_PRIMARY)
    return Panel(
        Text(client.avatar(expression), style=f"bold {client.color}"),
        title=client.name,
        border_style=client.color,
    )


def mission_data_text(mission: Mission) -> Text:
    lines: list[str] = []
    data = mission.data
    for item in data.get("lines", []):
        lines.append(str(item))
    for key, value in data.items():
        if key == "lines":
            continue
        if isinstance(value, list):
            value = ", ".join(str(v) for v in value)
        lines.append(f"{key.upper()}: {value}")
    return Text("\n".join(lines), style=COLOR_PRIMARY)


def shop_status(tool: VirtualTool, player: Player) -> str:
    if player.owns(tool.id):
        return t("shop.owned")
    if player.can_afford(tool.price):
        return t("shop.available")
    return t("shop.locked")


def shop_table(player: Player) -> Table:
    table = Table(
        header_style=f"bold {COLOR_PRIMARY}",
        border_style=COLOR_PRIMARY,
        expand=True,
    )
    table.add_column(t("shop.col_tool"))
    table.add_column(t("shop.col_price"), justify="right")
    table.add_column(t("shop.col_status"))
    table.add_column(t("shop.col_desc"))
    for tool in VIRTUAL_TOOLS:
        table.add_row(
            Text(t(tool.name_key), style=f"bold {COLOR_ACCENT}"),
            f"{tool.price} cr",
            shop_status(tool, player),
            Text(t(tool.description_key), style="dim"),
        )
    return table


def progress_line(label: str, percent: int) -> Text:
    return Text(f"{ICONS['next']} {label} {progress_bar(percent)}", style=COLOR_PRIMARY)
