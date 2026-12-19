#!/usr/bin/env python3
"""
Download Minecraft 26.3 game files (version JSON, client JAR, libraries,
assets) from Mojang into a Minecraft folder, so Horizon can prepare from it.

Usage:
    python3 mc-fetch-26.3.py                 # default: Horizon launcher's linked folder
    python3 mc-fetch-26.3.py ~/.minecraft    # or any Minecraft folder

Safe to re-run: files that already exist with the right SHA-1 are skipped.
"""
import hashlib
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

VERSION = "26.3"
MANIFEST_URL = ("https://piston-meta.mojang.com/v1/packages/"
                "11f1aefe473eefba0af62e3286c33b692807b2eb/26.3.json")
DEFAULT_DIR = "~/.local/share/horizon-launcher/linked-minecraft"

ROOT = os.path.realpath(os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DIR))


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, dest, expected_sha1=None):
    """Download url to dest unless it already exists with the right hash."""
    if os.path.exists(dest) and (expected_sha1 is None or sha1(dest) == expected_sha1):
        return False
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".part"
    urllib.request.urlretrieve(url, tmp)
    if expected_sha1 and sha1(tmp) != expected_sha1:
        os.remove(tmp)
        raise RuntimeError(f"Checksum mismatch: {dest}")
    os.replace(tmp, dest)
    return True


def allowed(rules):
    if not rules:
        return True
    result = False
    for r in rules:
        os_name = r.get("os", {}).get("name")
        if os_name is None or os_name == "linux":
            result = r["action"] == "allow"
    return result


def run_parallel(jobs, label):
    done = failed = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(fetch, *job) for job in jobs]
        for i, fut in enumerate(futures, 1):
            try:
                if fut.result():
                    done += 1
            except Exception as e:  # keep going, report at the end
                failed += 1
                print(f"  ! {e}")
            if i % 200 == 0 or i == len(futures):
                print(f"  {label}: {i}/{len(futures)}", end="\r")
    print(f"\n  {label}: {done} downloaded, {len(jobs) - done - failed} already OK, {failed} failed")
    return failed


def main():
    print(f"Minecraft folder: {ROOT}")
    vdir = os.path.join(ROOT, "versions", VERSION)

    # 1. Version JSON
    json_path = os.path.join(vdir, f"{VERSION}.json")
    fetch(MANIFEST_URL, json_path, MANIFEST_URL.split("/")[-2])
    manifest = json.load(open(json_path))
    print("✔ version JSON")

    # 2. Client JAR
    client = manifest["downloads"]["client"]
    fetch(client["url"], os.path.join(vdir, f"{VERSION}.jar"), client["sha1"])
    print("✔ client JAR")

    # 3. Libraries (Linux only, including natives)
    lib_jobs = []
    for lib in manifest["libraries"]:
        if not allowed(lib.get("rules")):
            continue
        art = lib.get("downloads", {}).get("artifact")
        if art:
            lib_jobs.append((art["url"], os.path.join(ROOT, "libraries", art["path"]), art["sha1"]))
    failed = run_parallel(lib_jobs, "libraries")

    # 4. Asset index + asset objects
    idx = manifest["assetIndex"]
    idx_path = os.path.join(ROOT, "assets", "indexes", f"{idx['id']}.json")
    fetch(idx["url"], idx_path, idx["sha1"])
    objects = json.load(open(idx_path))["objects"]
    asset_jobs = []
    for obj in objects.values():
        h = obj["hash"]
        asset_jobs.append((f"https://resources.download.minecraft.net/{h[:2]}/{h}",
                           os.path.join(ROOT, "assets", "objects", h[:2], h), h))
    failed += run_parallel(asset_jobs, "assets")

    if failed:
        print(f"\n✘ {failed} file(s) failed. Run the script again to retry them.")
        sys.exit(1)
    print("\n✔ All Minecraft 26.3 files are in place. Run Prepare in the Horizon launcher again.")


if __name__ == "__main__":
    main()
