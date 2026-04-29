"""Result log — session history of past requests."""

from __future__ import annotations

from typing import Any

from textual.widgets import ListView, ListItem, Label
from textual.message import Message


class ResultEntry:
    """A single result log entry."""

    def __init__(self, command: str, urls: list[str], data: Any) -> None:
        self.command = command
        self.urls = urls
        self.data = data


class ResultSelected(Message):
    """Emitted when a past result is clicked."""

    def __init__(self, entry: ResultEntry) -> None:
        super().__init__()
        self.entry = entry


class ResultLog(ListView):
    """Scrollable log of past session results."""

    DEFAULT_CSS = """
    ResultLog {
        height: auto;
        max-height: 10;
        border-top: solid $surface-lighten-2;
    }
    """

    def __init__(self) -> None:
        super().__init__(id="result-log")
        self._entries: list[ResultEntry] = []

    def add_entry(self, entry: ResultEntry) -> None:
        self._entries.insert(0, entry)
        n_urls = len(entry.urls)
        label = f"{entry.command} ({n_urls} URL{'s' if n_urls != 1 else ''})"
        item = ListItem(Label(label))
        self.insert(0, [item])

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        idx = self.index
        if idx is not None and idx < len(self._entries):
            self.post_message(ResultSelected(self._entries[idx]))
