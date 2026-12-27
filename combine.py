#!/usr/bin/env python3
"""Combines the manifests listed in plugins.txt into one manifest.json.

A plugin whose manifest can't be read keeps the entry it already has, so one bad download never drops a
plugin. The exit code is then 1, after manifest.json has been written.
"""
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "manifest.json")
RETRY_WAIT = float(os.environ.get("RETRY_WAIT", "10"))


def fetch(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                plugins = json.load(r)
            if not isinstance(plugins, list) or not plugins:
                raise ValueError("no plugins in it")
            for p in plugins:
                if not p["guid"] or not p["name"] or not p["versions"]:
                    raise ValueError("an entry lacks a guid, name or versions")
                for v in p["versions"]:
                    if not all(v.get(k) for k in ("version", "targetAbi", "sourceUrl", "checksum")):
                        raise ValueError("a version entry is incomplete")
            return plugins
        except Exception as e:
            error = e
            if attempt < 2:
                time.sleep(RETRY_WAIT)
    raise error


def main():
    with open(os.path.join(HERE, "plugins.txt")) as f:
        urls = [s.strip() for s in f if s.strip() and not s.startswith("#")]
    try:
        with open(OUT) as f:
            old = json.load(f)
    except FileNotFoundError:
        old = []

    combined, seen, failed = [], set(), False
    for url in urls:
        try:
            plugins = [dict(p, _from=url) for p in fetch(url)]
        except Exception as e:
            failed = True
            plugins = [p for p in old if p.get("_from") == url]
            print(f"::error::{url}: {e}. Kept {len(plugins)} earlier entry.")
        for p in plugins:
            if p["guid"].lower() in seen:
                failed = True
                print(f"::error::{url}: {p['name']} has the same guid as another plugin; left out.")
                continue
            seen.add(p["guid"].lower())
            combined.append(p)
            print(f"{p['name']}: {p['versions'][0]['version']}")

    with open(OUT, "w") as f:
        json.dump(combined, f, indent=2)
        f.write("\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
