#!/usr/bin/env python3
"""Refresh the usage numbers in README.md from the GitHub and npm APIs.

Each number sits between <!--m:key--> and <!--/m--> markers. A metric that
cannot be fetched keeps its current value, so a network failure never writes
made-up data. The file is rewritten only when at least one value changes.

Usage:
    python update.py                     # anonymous GitHub API, 60 requests/hour
    GITHUB_TOKEN=... python update.py    # authenticated
"""

from __future__ import annotations

import json
import logging
import os
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path
from typing import Callable

OWNER = "keelbismark"
README = Path(__file__).with_name("README.md")
TIMEOUT_S = 15
MARKER = re.compile(r"<!--m:(?P<key>[a-z_]+)-->(?P<value>.*?)<!--/m-->")

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("update")


def get_json(url: str) -> object:
    headers = {"Accept": "application/json", "User-Agent": f"{OWNER}-profile"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=TIMEOUT_S) as response:
        return json.load(response)


def releases(repo: str) -> list[dict]:
    result: list[dict] = []
    page = 1
    while True:
        batch = get_json(f"https://api.github.com/repos/{OWNER}/{repo}/releases?per_page=100&page={page}")
        if not isinstance(batch, list) or not batch:
            return result
        result.extend(batch)
        if len(batch) < 100:
            return result
        page += 1


def release_downloads(repo: str) -> int:
    return sum(asset["download_count"] for release in releases(repo) for asset in release["assets"])


def release_count(repo: str) -> int:
    return len(releases(repo))


def stars(repo: str) -> int:
    data = get_json(f"https://api.github.com/repos/{OWNER}/{repo}")
    return int(data["stargazers_count"])


def npm_last_month(package: str) -> int:
    data = get_json(f"https://api.npmjs.org/downloads/point/last-month/{package}")
    return int(data["downloads"])


METRICS: dict[str, Callable[[], int]] = {
    "qed_npm": lambda: npm_last_month("qed-standard"),
    "oag_downloads": lambda: release_downloads("OpenAntigravity"),
    "oag_releases": lambda: release_count("OpenAntigravity"),
    "tgws_downloads": lambda: release_downloads("tg-ws-proxy-android"),
    "tgws_stars": lambda: stars("tg-ws-proxy-android"),
    "ftb_downloads": lambda: release_downloads("ftb-skies-2-aero-ru"),
}


def fetch_all() -> dict[str, str]:
    values: dict[str, str] = {}
    for key, fetch in METRICS.items():
        try:
            values[key] = f"{fetch():,}"
        except Exception as exc:  # keep the current value on any API or parsing failure
            log.warning("%s: keeping current value (%s)", key, exc)
    return values


def apply(text: str, values: dict[str, str]) -> tuple[str, bool]:
    changed = False

    def replace(match: re.Match[str]) -> str:
        nonlocal changed
        new = values.get(match["key"])
        if new is None or new == match["value"]:
            return match[0]
        changed = True
        return f"<!--m:{match['key']}-->{new}<!--/m-->"

    return MARKER.sub(replace, text), changed


def main() -> int:
    text = README.read_text(encoding="utf-8")
    missing = set(METRICS) - {m["key"] for m in MARKER.finditer(text)}
    if missing:
        log.error("README is missing markers: %s", ", ".join(sorted(missing)))
        return 1

    values = fetch_all()
    text, changed = apply(text, values)
    if not changed:
        log.info("No changes.")
        return 0

    text, _ = apply(text, {"updated": date.today().isoformat()})
    README.write_text(text, encoding="utf-8")
    log.info("Updated: %s", ", ".join(f"{k}={v}" for k, v in values.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
