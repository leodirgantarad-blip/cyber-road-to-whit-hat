"""Entry point CLI: `python -m cyber_road` atau perintah `cyber-road`."""

from __future__ import annotations

import sys


def main() -> int:
    try:
        from cyber_road.app import CyberRoadApp
    except ImportError as exc:  # pragma: no cover - hanya saat dependency hilang
        print("[-] Dependency belum terpasang:", exc)
        print("[>] Jalankan: pip install -r requirements.txt")
        return 1

    app = CyberRoadApp()
    app.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
