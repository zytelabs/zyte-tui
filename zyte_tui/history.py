"""URL history persistence."""

import json
from pathlib import Path

HISTORY_DIR = Path.home() / ".config" / "zyte-tui"
HISTORY_FILE = HISTORY_DIR / "history.json"
MAX_ENTRIES = 200


def load_history() -> list[str]:
    """Load URL history from disk."""
    if not HISTORY_FILE.exists():
        return []
    try:
        data = json.loads(HISTORY_FILE.read_text())
        if isinstance(data, list):
            return data[:MAX_ENTRIES]
    except (json.JSONDecodeError, OSError):
        pass
    return []


def save_url(url: str) -> None:
    """Add a URL to history (deduped, most recent first)."""
    history = load_history()
    url = url.strip()
    if not url:
        return
    if url in history:
        history.remove(url)
    history.insert(0, url)
    history = history[:MAX_ENTRIES]
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_FILE.write_text(json.dumps(history, indent=2))
