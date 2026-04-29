"""Main screen — sidebar + command panel + result panel layout."""

from __future__ import annotations

import asyncio

from textual.screen import Screen
from textual.containers import Horizontal, Vertical
from textual.binding import Binding

from zyte_cli.client import ZyteClient
from zyte_cli.config import get_settings
from zyte_cli.commands.extract import (
    _build_payload,
    _build_result,
    _resolve_extract_from,
)
from zyte_cli.commands.fetch import run_fetch
from zyte_cli.commands.render import run_render
from zyte_cli.commands.screenshot import run_screenshot

from zyte_tui.history import save_url
from zyte_tui.widgets.sidebar import CommandSidebar, CommandSelected
from zyte_tui.widgets.command_panel import CommandPanel, RunRequested, EXTRACT_FIELD_MAP
from zyte_tui.widgets.result_panel import ResultPanel
from zyte_tui.widgets.result_log import ResultLog, ResultEntry, ResultSelected
from zyte_tui.widgets.status_bar import StatusBar


class MainScreen(Screen):
    """Primary application screen."""

    BINDINGS = [
        Binding("ctrl+r", "run", "Run extraction"),
        Binding("ctrl+q", "quit", "Quit"),
    ]

    DEFAULT_CSS = """
    #main-layout {
        layout: horizontal;
        height: 1fr;
    }
    #left-panel {
        width: 22;
        border-right: solid $surface-lighten-2;
    }
    #right-panel {
        width: 1fr;
    }
    """

    def compose(self):
        with Horizontal(id="main-layout"):
            with Vertical(id="left-panel"):
                yield CommandSidebar()
                yield ResultLog()
            with Vertical(id="right-panel"):
                yield CommandPanel()
                yield ResultPanel()
        yield StatusBar()

    def on_command_selected(self, event: CommandSelected) -> None:
        panel = self.query_one(CommandPanel)
        panel.set_command(event.group, event.command)

    def on_run_requested(self, event: RunRequested) -> None:
        self.run_worker(self._do_extraction(event), exclusive=True)

    async def _do_extraction(self, event: RunRequested) -> None:
        status = self.query_one(StatusBar)
        status.set_status(f"Extracting {event.command} from {len(event.urls)} URL(s)...")

        field = EXTRACT_FIELD_MAP.get(event.command, event.command)
        ef = _resolve_extract_from(event.options.get("extract_from"))
        geo = event.options.get("geolocation")

        try:
            settings = get_settings()
        except RuntimeError as e:
            status.set_status(str(e), error=True, auto_clear=5)
            return

        try:
            if event.command == "fetch":
                tasks = [
                    run_fetch(settings, url, geolocation=geo)
                    for url in event.urls
                ]
                results = await asyncio.gather(*tasks)
            elif event.command == "render":
                tasks = [
                    run_render(settings, url, geolocation=geo)
                    for url in event.urls
                ]
                results = await asyncio.gather(*tasks)
            elif event.command == "screenshot":
                tasks = [
                    run_screenshot(settings, url, geolocation=geo)
                    for url in event.urls
                ]
                results = await asyncio.gather(*tasks)
            else:
                async with ZyteClient(settings) as client:
                    tasks = []
                    for url in event.urls:
                        payload = _build_payload(url, field, ef, geo)
                        tasks.append(client.extract(payload))
                    raw_results = await asyncio.gather(*tasks)

                results = [_build_result(raw, field, url) for raw, url in zip(raw_results, event.urls)]
            data = results[0] if len(results) == 1 else results

            # Save URLs to history
            for url in event.urls:
                save_url(url)

            # Display result
            result_panel = self.query_one(ResultPanel)
            result_panel.set_result(data)

            # Add to session log
            log = self.query_one(ResultLog)
            log.add_entry(ResultEntry(command=event.command, urls=event.urls, data=data))

            status.set_status(
                f"Done · {event.command} · {len(event.urls)} URL(s) · OK"
            )
        except Exception as e:
            status.set_status(f"Error: {e}", error=True, auto_clear=5)

    def on_result_selected(self, event: ResultSelected) -> None:
        result_panel = self.query_one(ResultPanel)
        result_panel.set_result(event.entry.data)

    def action_run(self) -> None:
        panel = self.query_one(CommandPanel)
        panel._emit_run()

    def action_quit(self) -> None:
        self.app.exit()
