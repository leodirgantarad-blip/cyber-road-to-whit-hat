"""Memuat dan memvalidasi missions.json."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from cyber_road.core.mission import Mission

MISSIONS_FILE = Path(__file__).resolve().parent / "missions.json"


@lru_cache(maxsize=1)
def load_missions() -> tuple[Mission, ...]:
    with MISSIONS_FILE.open(encoding="utf-8") as fh:
        payload = json.load(fh)
    raw_missions = payload.get("missions", [])
    missions = tuple(Mission.from_dict(item) for item in raw_missions)

    seen: set[str] = set()
    for mission in missions:
        if mission.id in seen:
            raise ValueError(f"ID misi ganda: {mission.id}")
        seen.add(mission.id)
        if not 1 <= mission.tier <= 5:
            raise ValueError(f"Tier tidak valid pada misi {mission.id}")
    return missions


def missions_by_tier(tier: int) -> tuple[Mission, ...]:
    return tuple(m for m in load_missions() if m.tier == tier)


def get_mission(mission_id: str) -> Mission | None:
    for mission in load_missions():
        if mission.id == mission_id:
            return mission
    return None
