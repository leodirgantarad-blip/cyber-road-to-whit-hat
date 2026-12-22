"""Memuat daftar klien NPC dari clients.json."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from cyber_road.core.client import Client

CLIENTS_FILE = Path(__file__).resolve().parent / "clients.json"


@lru_cache(maxsize=1)
def load_clients() -> tuple[Client, ...]:
    with CLIENTS_FILE.open(encoding="utf-8") as fh:
        payload = json.load(fh)
    return tuple(Client.from_dict(item) for item in payload.get("clients", []))


def get_client(client_id: str) -> Client | None:
    for client in load_clients():
        if client.id == client_id:
            return client
    return None
