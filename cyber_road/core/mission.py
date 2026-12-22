"""Model misi dan pengecekan jawaban. Semua puzzle murni logika lokal, tanpa jaringan."""

from __future__ import annotations

import base64
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Mission:
    id: str
    tier: int
    client_id: str
    type: str
    title_key: str
    brief_key: str
    hint_key: str
    solution: str
    reward: int
    requires_tool: str | None = None
    data: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "Mission":
        required = ("id", "tier", "client_id", "type", "title_key", "brief_key",
                    "hint_key", "solution", "reward")
        missing = [key for key in required if key not in raw]
        if missing:
            raise ValueError(f"Misi {raw.get('id', '?')} kekurangan field: {missing}")
        return cls(
            id=str(raw["id"]),
            tier=int(raw["tier"]),
            client_id=str(raw["client_id"]),
            type=str(raw["type"]),
            title_key=str(raw["title_key"]),
            brief_key=str(raw["brief_key"]),
            hint_key=str(raw["hint_key"]),
            solution=str(raw["solution"]),
            reward=int(raw["reward"]),
            requires_tool=raw.get("requires_tool"),
            data=dict(raw.get("data", {})),
        )

    def check(self, answer: str) -> bool:
        """Bandingkan jawaban pemain. Tidak sensitif huruf besar/kecil dan spasi di tepi."""
        return _normalize(answer) == _normalize(self.solution)

    def caesar_text(self) -> str:
        return str(self.data.get("cipher", ""))

    def decoded_base64(self) -> str:
        """Dipakai hanya untuk validasi data misi; pemain tetap harus men-decode sendiri."""
        return base64.b64decode(str(self.data.get("cipher", ""))).decode("utf-8")


def _normalize(value: str) -> str:
    return " ".join(value.strip().split()).lower()
