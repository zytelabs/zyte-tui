"""Status bar widget."""

from textual.widgets import Static
from textual.timer import Timer


class StatusBar(Static):
    """Bottom status bar showing request state and errors."""

    DEFAULT_CSS = """
    StatusBar {
        dock: bottom;
        height: 1;
        background: $surface;
        color: $text-muted;
        padding: 0 1;
    }
    """

    def __init__(self) -> None:
        super().__init__("Ready")
        self._clear_timer: Timer | None = None

    def set_status(self, text: str, error: bool = False, auto_clear: float = 0) -> None:
        """Update the status bar text."""
        self.update(text)
        if error:
            self.add_class("error")
        else:
            self.remove_class("error")
        if auto_clear > 0:
            if self._clear_timer:
                self._clear_timer.stop()
            self._clear_timer = self.set_timer(auto_clear, self._clear)

    def _clear(self) -> None:
        self.update("Ready")
        self.remove_class("error")
