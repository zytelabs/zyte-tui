"""Command panel — URL input + options form + Run button."""

from __future__ import annotations

from textual.containers import Vertical, Horizontal
from textual.widgets import TextArea, Select, Input, Button, Static, Label
from textual.message import Message

from zyte_tui.history import load_history


# Options per command group
EXTRACT_FROM_OPTIONS = [
    ("auto", "auto"),
    ("http (httpResponseBody)", "http"),
    ("browser (browserHtml)", "browser"),
    ("browser-only (browserHtmlOnly)", "browser-only"),
]

# Map command names to their extraction field name
EXTRACT_FIELD_MAP = {
    "product": "product",
    "product-list": "productList",
    "product-navigation": "productNavigation",
    "article": "article",
    "article-list": "articleList",
    "article-navigation": "articleNavigation",
    "page": "pageContent",
    "forum-thread": "forumThread",
    "job-posting": "jobPosting",
    "job-navigation": "jobPostingNavigation",
    "serp": "serp",
}


class RunRequested(Message):
    """Emitted when the user clicks Run."""

    def __init__(self, command: str, group: str, urls: list[str], options: dict) -> None:
        super().__init__()
        self.command = command
        self.group = group
        self.urls = urls
        self.options = options


class CommandPanel(Vertical):
    """URL input and option fields for the selected command."""

    DEFAULT_CSS = """
    CommandPanel {
        height: auto;
        max-height: 50%;
        border: solid $accent;
        padding: 1;
    }
    #url-area {
        height: 5;
    }
    #options-row {
        height: 3;
        layout: horizontal;
    }
    #options-row Select {
        width: 30;
    }
    #options-row Input {
        width: 20;
    }
    #action-row {
        height: 3;
        layout: horizontal;
    }
    #action-row Button {
        margin-right: 1;
    }
    """

    def __init__(self) -> None:
        super().__init__()
        self._current_command: str = "product"
        self._current_group: str = "Extract"

    def compose(self):
        yield Label("URLs (one per line):")
        yield TextArea(id="url-area")
        with Horizontal(id="options-row"):
            yield Select(
                EXTRACT_FROM_OPTIONS,
                prompt="--from",
                id="extract-from-select",
                value="auto",
            )
            yield Input(placeholder="Geolocation (e.g. US)", id="geo-input")
        with Horizontal(id="action-row"):
            yield Button("Run (Ctrl+R)", id="run-btn", variant="success")

    def set_command(self, group: str, command: str) -> None:
        """Update the panel for the selected command."""
        self._current_group = group
        self._current_command = command

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "run-btn":
            self._emit_run()

    def _emit_run(self) -> None:
        url_area: TextArea = self.query_one("#url-area", TextArea)
        raw_text = url_area.text.strip()
        urls = [u.strip() for u in raw_text.splitlines() if u.strip()]
        if not urls:
            return

        from_select: Select = self.query_one("#extract-from-select", Select)
        geo_input: Input = self.query_one("#geo-input", Input)

        options = {
            "extract_from": from_select.value if from_select.value != "auto" else None,
            "geolocation": geo_input.value.strip() or None,
        }

        self.post_message(
            RunRequested(
                command=self._current_command,
                group=self._current_group,
                urls=urls,
                options=options,
            )
        )
