#!/usr/bin/env python3
"""
Legacy script 1 (formerly appV1.py):
Download Linux Java libraries from the 26.3 version manifest into ~/.minecraft/libraries.
"""

import json
import os
import urllib.request

MANIFEST_PATH = os.path.expanduser("~/.minecraft/versions/26.3/26.3.json")
BASE_DIR = os.path.expanduser("~/.minecraft/libraries")


def allowed(rules):
    if not rules:
        return True
    result = False
    for rule in rules:
        os_name = (rule.get("os") or {}).get("name")
        if os_name is None or os_name == "linux":
            result = rule.get("action") == "allow"
    return result


def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as handle:
        manifest = json.load(handle)

    for lib in manifest.get("libraries", []):
        if not allowed(lib.get("rules")):
            continue
        artifact = (lib.get("downloads") or {}).get("artifact")
        if not artifact:
            continue
        dest = os.path.join(BASE_DIR, artifact["path"])
        if os.path.exists(dest):
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        print("Downloading", artifact["path"])
        urllib.request.urlretrieve(artifact["url"], dest)

    print("Libraries done.")


if __name__ == "__main__":
    main()
