#!/usr/bin/env python3
"""Print a local study-report HTML file to PDF with a Chromium-based browser."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def find_browser(explicit):
    names = ("chrome-headless-shell", "chromium", "chromium-browser", "google-chrome", "msedge")
    if explicit:
        candidate = shutil.which(explicit) or explicit
        if Path(candidate).is_file():
            return str(Path(candidate).resolve())
        raise SystemExit(f"Browser not found: {explicit}")

    for name in names:
        if path := shutil.which(name):
            return path

    if os.name == "nt":
        local = Path(os.environ.get("LOCALAPPDATA", ""))
        playwright = local / "ms-playwright"
        shells = sorted(
            playwright.glob("chromium_headless_shell-*/chrome-headless-shell-win64/chrome-headless-shell.exe"),
            reverse=True,
        )
        if shells:
            return str(shells[0])
        for directory in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"), str(local)):
            if not directory:
                continue
            for relative in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
                browser = Path(directory) / relative
                if browser.is_file():
                    return str(browser)
    elif sys.platform == "darwin":
        browser = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        if browser.is_file():
            return str(browser)
    raise SystemExit("Chromium-based browser not found. Pass its executable path with --browser.")


def print_pdf(source, destination, browser, timeout, no_sandbox):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="study-report-", dir=destination.parent) as name:
        work = Path(name)
        draft = work / "report.pdf"
        command = [
            browser,
            "--headless",
            "--disable-gpu",
            "--disable-background-networking",
            "--no-first-run",
            "--no-pdf-header-footer",
            "--generate-pdf-document-outline",
            f"--user-data-dir={work / 'profile'}",
            f"--print-to-pdf={draft}",
        ]
        if no_sandbox:
            command.append("--no-sandbox")
        command.append(source.as_uri())
        try:
            result = subprocess.run(
                command, capture_output=True, text=True, timeout=timeout, errors="replace"
            )
        except subprocess.TimeoutExpired:
            raise SystemExit(f"Browser did not finish printing in {timeout:g} seconds.") from None
        if result.returncode or not draft.is_file():
            message = result.stderr.strip()
            raise SystemExit(f"Browser export failed.\n{message[-1400:]}")
        with draft.open("rb") as file:
            if file.read(5) != b"%PDF-":
                raise SystemExit("Browser did not produce a valid PDF header.")
        try:
            os.link(draft, destination)
        except FileExistsError:
            raise SystemExit("The output was created while printing; choose a different path.") from None
        except OSError as error:
            raise SystemExit(f"Could not save the PDF: {error}") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="Path to the local .html report")
    parser.add_argument("--output", type=Path, help="Destination PDF; defaults to the HTML file's stem")
    parser.add_argument("--browser", help="Chromium-based browser executable or path")
    parser.add_argument("--timeout", type=float, default=35, help="Maximum browser time in seconds")
    parser.add_argument(
        "--no-sandbox",
        action="store_true",
        help="Opt out of the browser's sandbox only in an environment that permits it and for trusted local HTML",
    )
    args = parser.parse_args()
    source = args.html.resolve()
    if source.suffix.lower() not in (".html", ".htm") or not source.is_file():
        parser.error("HTML input must be an existing local .html or .htm file")
    destination = args.output.resolve() if args.output else source.with_suffix(".pdf")
    if destination.suffix.lower() != ".pdf":
        parser.error("the output path must end in .pdf")
    if destination.exists():
        parser.error("the output already exists; choose a different path")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    print_pdf(source, destination, find_browser(args.browser), args.timeout, args.no_sandbox)
    print(destination)


if __name__ == "__main__":
    main()