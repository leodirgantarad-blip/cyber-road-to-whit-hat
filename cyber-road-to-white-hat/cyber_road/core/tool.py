"""Tool virtual yang bisa dibeli di shop. Hanya representasi simulasi, tanpa efek nyata."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class VirtualTool:
    id: str
    name: str
    price: int
    name_key: str
    description_key: str


VIRTUAL_TOOLS: tuple[VirtualTool, ...] = (
    VirtualTool(
        id="password_cracker",
        name="PasswordCracker",
        price=200,
        name_key="tool.password_cracker",
        description_key="tool.password_cracker.desc",
    ),
    VirtualTool(
        id="net_sniffer",
        name="NetSniffer",
        price=400,
        name_key="tool.net_sniffer",
        description_key="tool.net_sniffer.desc",
    ),
    VirtualTool(
        id="osint_suite",
        name="OSINT-Suite",
        price=300,
        name_key="tool.osint_suite",
        description_key="tool.osint_suite.desc",
    ),
    VirtualTool(
        id="crypto_breaker",
        name="CryptoBreaker",
        price=600,
        name_key="tool.crypto_breaker",
        description_key="tool.crypto_breaker.desc",
    ),
)

_BY_ID = {tool.id: tool for tool in VIRTUAL_TOOLS}


def get_tool(tool_id: str) -> VirtualTool | None:
    return _BY_ID.get(tool_id)
