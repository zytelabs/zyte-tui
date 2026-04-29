# zyte-tui

A terminal user interface for interactive web data extraction powered by [Zyte API](https://docs.zyte.com/zyte-api/get-started.html). Built with [Textual](https://textual.textualize.io/) and wrapping [zyte-cli](https://github.com/zytedata/zyte-cli).

## Features

- **AI Extraction** — Extract structured data (products, articles, job postings, forum threads, SERPs) from any web page using Zyte's AI extraction.
- **HTTP Fetch** — Fetch raw HTTP responses through Zyte's proxy network.
- **Browser Render** — Get fully-rendered browser HTML for JavaScript-heavy pages.
- **Screenshots** — Capture page screenshots in JPEG or PNG format.
- **Scrapy Cloud** — Manage Scrapy Cloud jobs, view items/logs, deploy spiders, and more.
- **URL History** — Previously used URLs are persisted and available for reuse.
- **Session Log** — Review all extraction results from the current session in a scrollable log.

## Requirements

- Python 3.13+
- A [Zyte API key](https://app.zyte.com/account/apikey)
- [zyte-cli](https://github.com/zytedata/zyte-cli) installed and configured

## Installation

```bash
# Clone the repository
git clone https://github.com/your-org/zyte-tui.git
cd zyte-tui

# Install with uv
uv sync

# Or with pip
pip install -e .
```

## Configuration

Set your Zyte API key before running:

```bash
export ZYTE_API_KEY=your-api-key-here
```

Or configure it via `zyte-cli`:

```bash
zyte config set api_key YOUR_KEY
```

## Usage

```bash
# Run the TUI
zyte-tui

# Or via Python
python -m zyte_tui.app
```

### Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Ctrl+R` | Run the current command |
| `Ctrl+Q` | Quit |

### Workflow

1. Select a command from the sidebar tree (Extract, Fetch, Render, Screenshot, or Cloud).
2. Enter one or more URLs (one per line) in the URL input area.
3. Optionally set extraction source (`--from`) and geolocation.
4. Press **Run** or `Ctrl+R` to execute.
5. View results in the result panel. Previous results are available in the session log.

## Supported Commands

### Extract
| Command | Description |
|---------|-------------|
| `product` | Extract product data from a detail page |
| `product-list` | Extract products from a listing/category page |
| `product-navigation` | Extract pagination and product links |
| `article` | Extract article content |
| `article-list` | Extract articles from an index page |
| `article-navigation` | Extract pagination and article links |
| `page` | Extract general page content |
| `forum-thread` | Extract forum thread posts |
| `job-posting` | Extract job posting details |
| `job-navigation` | Extract job listing navigation |
| `serp` | Extract search engine results |

### Fetch & Render
| Command | Description |
|---------|-------------|
| `fetch` | Raw HTTP fetch through Zyte proxy |
| `render` | Browser-rendered HTML |
| `screenshot` | Page screenshot capture |

### Cloud
Manage Scrapy Cloud projects: list/cancel jobs, view items and logs, deploy spiders, and more.

## Project Structure

```
zyte_tui/
├── app.py              # Textual app entry point
├── history.py          # URL history persistence (~/.config/zyte-tui/)
├── screens/
│   └── main_screen.py  # Main screen orchestrating all widgets
└── widgets/
    ├── command_panel.py  # URL input, options form, run button
    ├── result_log.py     # Session result history
    ├── result_panel.py   # JSON result display
    ├── sidebar.py        # Command tree navigation
    └── status_bar.py     # Status messages and errors
```

## Development

```bash
# Install dev dependencies
uv sync

# Run directly
python main.py

# Run with textual dev tools
textual run --dev zyte_tui.app:ZyteTuiApp
```

## License

MIT
