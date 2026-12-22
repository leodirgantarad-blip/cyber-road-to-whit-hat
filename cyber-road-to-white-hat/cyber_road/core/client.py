"""Model klien NPC. Setiap klien punya 4 ekspresi avatar berbasis ASCII."""

from __future__ import annotations

from dataclasses import dataclass, field

from cyber_road.config import EXPRESSIONS


@dataclass(frozen=True)
class Client:
    id: str
    name: str
    color: str
    personality: str
    greeting_key: str
    avatars: dict[str, str] = field(default_factory=dict)

    def avatar(self, expression: str = "neutral") -> str:
        if expression not in EXPRESSIONS:
            expression = "neutral"
        return self.avatars.get(expression, self.avatars.get("neutral", ""))

    @classmethod
    def from_dict(cls, raw: dict) -> "Client":
        avatars = {key: str(raw.get("avatars", {}).get(key, "")) for key in EXPRESSIONS}
        return cls(
            id=str(raw["id"]),
            name=str(raw["name"]),
            color=str(raw.get("color", "#FFFFFF")),
            personality=str(raw.get("personality", "")),
            greeting_key=str(raw.get("greeting_key", "")),
            avatars=avatars,
        )
