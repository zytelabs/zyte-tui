"""Result panel — interactive JSON tree viewer with save."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from textual.containers import Vertical
from textual.widgets import Tree, Static, Input, Button
from textual.message import Message


class ResultPanel(Vertical):
    """Displays extraction results as a collapsible JSON tree."""

    DEFAULT_CSS = """
    ResultPanel {
        height: 1fr;
        border: solid $primary;
    }
    ResultPanel > Static {
        height: 1;
        background: $surface;
        padding: 0 1;
    }
    ResultPanel > Tree {
        height: 1fr;
    }
    #save-bar {
        height: 3;
        layout: horizontal;
    }
    #save-bar Input {
        width: 1fr;
    }
    #save-bar Button {
        width: auto;
    }
    """

    class SaveRequested(Message):
        def __init__(self, path: str) -> None:
            super().__init__()
            self.path = path

    def __init__(self) -> None:
        super().__init__()
        self._data: Any = None

    def compose(self):
        yield Static("Result", id="result-header")
        yield Tree("result", id="result-tree")
        from textual.containers import Horizontal
        with Horizontal(id="save-bar"):
            yield Input(placeholder="Save path (e.g. result.json)", id="save-input")
            yield Button("Save", id="save-btn", variant="primary")

    def set_result(self, data: Any) -> None:
        """Populate the tree with JSON data."""
        self._data = data
        tree: Tree = self.query_one("#result-tree", Tree)
        tree.clear()
        tree.root.set_label("result")
        self._build_tree(tree.root, data)
        tree.root.expand()

    def _build_tree(self, node, data: Any) -> None:
        if isinstance(data, dict):
            for key, value in data.items():
                if isinstance(value, (dict, list)):
                    branch = node.add(f"{key}", expand=False)
                    self._build_tree(branch, value)
                else:
                    node.add_leaf(f"{key}: {self._format_value(value)}")
        elif isinstance(data, list):
            for i, item in enumerate(data):
                if isinstance(item, (dict, list)):
                    branch = node.add(f"[{i}]", expand=False)
                    self._build_tree(branch, item)
                else:
                    node.add_leaf(f"[{i}]: {self._format_value(item)}")
        else:
            node.add_leaf(self._format_value(data))

    def _format_value(self, value: Any) -> str:
        if value is None:
            return "null"
        if isinstance(value, str):
            truncated = value[:80] + "…" if len(value) > 80 else value
            return f'"{truncated}"'
        return str(value)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "save-btn" and self._data is not None:
            path_input: Input = self.query_one("#save-input", Input)
            path = path_input.value.strip()
            if path:
                try:
                    Path(path).write_text(json.dumps(self._data, indent=2))
                    self.post_message(self.SaveRequested(path))
                except OSError as e:
                    self.app.query_one("StatusBar").set_status(
                        f"Save failed: {e}", error=True, auto_clear=5
                    )
