"""Ping IndexNow (Bing, Yandex, Seznam, Naver) about fresh pages of the Lab site.

Usage:
    python indexnow_ping.py
    python indexnow_ping.py https://kidjinbruh-del.github.io/notes/new-note.html
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HOST = "kidjinbruh-del.github.io"
ENDPOINT = "https://api.indexnow.org/IndexNow"

DEFAULT_URLS = [
    f"https://{HOST}/",
    f"https://{HOST}/llms.txt",
    f"https://{HOST}/KILO_CONTEXT.md",
    f"https://{HOST}/notes/mikrotik-without-api.html",
    f"https://{HOST}/notes/why-rust-backend.html",
    f"https://{HOST}/notes/local-first.html",
]


def load_key():
    files = sorted(ROOT.glob("indexnow-*.txt"))
    if not files:
        raise SystemExit("No indexnow-*.txt key file found in repository root")
    path = files[0]
    key = path.read_text(encoding="utf-8").strip()
    return key, path.name


def main():
    key, filename = load_key()
    key_location = f"https://{HOST}/{filename}"
    urls = sys.argv[1:] or DEFAULT_URLS

    # GitHub Pages must already serve the key file, otherwise IndexNow rejects it.
    try:
        with urllib.request.urlopen(key_location, timeout=15) as response:
            served = response.read(256).decode("utf-8").strip()
        if served != key:
            raise SystemExit(f"Key file at {key_location} does not match local key")
    except urllib.error.HTTPError as error:
        raise SystemExit(f"Key file not published yet (HTTP {error.code}). Wait for Pages build.")

    body = json.dumps({
        "host": HOST,
        "key": key,
        "keyLocation": key_location,
        "urlList": urls,
    }, ensure_ascii=False).encode("utf-8")

    request = urllib.request.Request(
        ENDPOINT, data=body, method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            print(f"IndexNow: HTTP {response.status} for {len(urls)} URLs")
    except urllib.error.HTTPError as error:
        print(f"IndexNow failed: HTTP {error.code} {error.read().decode('utf-8', 'replace')}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
