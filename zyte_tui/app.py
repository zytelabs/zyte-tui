"""zyte-tui — TUI application entry point."""

from textual.app import App

from zyte_tui.screens.main_screen import MainScreen


class ZyteTuiApp(App):
    """A TUI wrapper around zyte-cli."""

    TITLE = "zyte-tui"
    CSS = """
    Screen {
        background: $background;
    }
    .error {
        color: $error;
    }
    """

    def on_mount(self) -> None:
        self.push_screen(MainScreen())


def main() -> None:
    app = ZyteTuiApp()
    app.run()


if __name__ == "__main__":
    main()
