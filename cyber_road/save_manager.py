
# cyber_road/save_manager.py
import hmac
import hashlib
import json
import base64
from pathlib import Path

SAVE_PATH = Path.home() / ".cyber_road" / "save.json"

# --- secret dipecah biar tidak kelihatan literal di source ---
_S1 = b"c1b3r"
_S2 = b"r0ad"
_S3 = b"wh1t3"
_S4 = b"h4t"
_SECRET = _S1 + _S2 + _S3 + _S4


def _sign(raw: bytes) -> str:
    return hmac.new(_SECRET, raw, hashlib.sha256).hexdigest()


def save(state: dict) -> None:
    raw = json.dumps(state, sort_keys=True, separators=(",", ":")).encode()
    payload = {
        "sig": _sign(raw),
        "data": base64.b64encode(raw).decode(),
    }
    SAVE_PATH.parent.mkdir(parents=True, exist_ok=True)
    SAVE_PATH.write_text(json.dumps(payload, indent=2))


def load() -> dict | None:
    if not SAVE_PATH.exists():
        return None
    try:
        payload = json.loads(SAVE_PATH.read_text())
        raw = base64.b64decode(payload["data"])
        if not hmac.compare_digest(payload["sig"], _sign(raw)):
            raise ValueError("tampered")
        state = json.loads(raw)
        _validate(state)          # lihat strategi 2
        return state
    except Exception:
        # save rusak / dipalsukan -> simpan sebagai backup, mulai ulang
        try:
            SAVE_PATH.rename(SAVE_PATH.with_suffix(".tampered"))
        except OSError:
            pass
        return None
