import json
import os
import urllib.request

manifest = json.load(open(os.path.expanduser("~/.minecraft/versions/26.3/26.3.json")))
base = os.path.expanduser("~/.minecraft/libraries")

def allowed(rules):
    if not rules:
        return True
    result = False
    for r in rules:
        os_name = r.get("os", {}).get("name")
        if os_name is None or os_name == "linux":
            result = (r["action"] == "allow")
    return result

for lib in manifest["libraries"]:
    if not allowed(lib.get("rules")):
        continue
    art = lib.get("downloads", {}).get("artifact")
    if not art:
        continue
    dest = os.path.join(base, art["path"])
    if os.path.exists(dest):
        continue
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    print("Downloading", art["path"])
    urllib.request.urlretrieve(art["url"], dest)

print("Libraries done.")
