#!/usr/bin/env python3
"""Open an HTML file in the default browser."""

import sys
import os
import webbrowser
from pathlib import Path


def main():
    if len(sys.argv) < 2:
        print("Usage: open_browser.py <html-file-path>")
        sys.exit(1)

    html_path = Path(sys.argv[1]).resolve()

    if not html_path.exists():
        print(f"Error: File not found: {html_path}")
        sys.exit(1)

    url = f"file://{html_path}"
    print(f"Opening: {url}")
    webbrowser.open(url)


if __name__ == "__main__":
    main()
