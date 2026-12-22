"""State pemain: kredit, tier, tool yang dimiliki, dan misi yang sudah selesai."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from cyber_road.config import TIER_THRESHOLDS
from cyber_road.core.tool import VIRTUAL_TOOLS, get_tool
from cyber_road.save_manager import default_state


@dataclass
class Player:
    credits: int = 0
    total_earned: int = 0
    tier: int = 1
    owned_tools: set[str] = field(default_factory=set)
    completed_missions: set[str] = field(default_factory=set)
    language: str = "id"

    @classmethod
    def new(cls) -> "Player":
        state = default_state()
        return cls.from_dict(state)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Player":
        player = cls(
            credits=int(data.get("credits", 0)),
            total_earned=int(data.get("total_earned", 0)),
            tier=int(data.get("tier", 1)),
            owned_tools=set(data.get("owned_tools", [])),
            completed_missions=set(data.get("completed_missions", [])),
            language=str(data.get("language", "id")),
        )
        player.tier = player.compute_tier()
        return player

    def to_dict(self) -> dict[str, Any]:
        return {
            "version": 1,
            "credits": self.credits,
            "total_earned": self.total_earned,
            "tier": self.tier,
            "owned_tools": sorted(self.owned_tools),
            "completed_missions": sorted(self.completed_missions),
            "language": self.language,
        }

    def compute_tier(self) -> int:
        current = 1
        for tier, threshold in sorted(TIER_THRESHOLDS.items()):
            if self.total_earned >= threshold:
                current = tier
        return current

    def add_credits(self, amount: int) -> int:
        """Tambah kredit dan perbarui tier. Kembalikan tier baru jika naik, selain itu 0."""
        if amount <= 0:
            return 0
        self.credits += amount
        self.total_earned += amount
        previous = self.tier
        self.tier = self.compute_tier()
        return self.tier if self.tier > previous else 0

    def owns(self, tool_id: str) -> bool:
        return tool_id in self.owned_tools

    def can_afford(self, price: int) -> bool:
        return self.credits >= price

    def buy_tool(self, tool_id: str) -> str:
        """Beli tool. Kembalikan status: 'ok', 'owned', 'insufficient', atau 'unknown'."""
        tool = get_tool(tool_id)
        if tool is None:
            return "unknown"
        if self.owns(tool_id):
            return "owned"
        if not self.can_afford(tool.price):
            return "insufficient"
        self.credits -= tool.price
        self.owned_tools.add(tool_id)
        return "ok"

    def has_completed(self, mission_id: str) -> bool:
        return mission_id in self.completed_missions

    def complete_mission(self, mission_id: str, reward: int) -> int:
        """Tandai misi selesai dan beri reward sekali saja. Kembalikan tier baru jika naik."""
        if self.has_completed(mission_id):
            return 0
        self.completed_missions.add(mission_id)
        return self.add_credits(reward)

    @staticmethod
    def shop_catalog() -> tuple:
        return VIRTUAL_TOOLS
