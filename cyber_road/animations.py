"""Helper animasi murni (tanpa state UI). Semua dihitung per frame agar non-blocking."""

from __future__ import annotations

import random

SPINNER_FRAMES = ("|", "/", "-", "\\")
MATRIX_GLYPHS = "01<>/\\|[]{}$#%&*+=-:;~"
BAR_FULL = "\u2588"
BAR_EMPTY = "\u2591"


def spinner_frame(index: int) -> str:
    """Frame spinner berputar: | / - \\ ."""
    return SPINNER_FRAMES[index % len(SPINNER_FRAMES)]


def progress_bar(percent: int, width: int = 10) -> str:
    """Bar progres berbasis blok, contoh: [██████░░░░]  60%."""
    percent = max(0, min(100, int(percent)))
    filled = round(width * percent / 100)
    return f"[{BAR_FULL * filled}{BAR_EMPTY * (width - filled)}] {percent:3d}%"


def typewriter_slice(text: str, position: int) -> str:
    """Potongan teks yang sudah 'diketik' sampai posisi tertentu."""
    position = max(0, min(position, len(text)))
    return text[:position]


def matrix_frame(width: int, height: int, rng: random.Random, density: float = 0.18) -> str:
    """Satu frame efek Matrix rain berisi karakter acak."""
    rows = []
    for _ in range(height):
        row = "".join(
            rng.choice(MATRIX_GLYPHS) if rng.random() < density else " "
            for _ in range(width)
        )
        rows.append(row)
    return "\n".join(rows)
