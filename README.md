# Minecraft 26.3 Downloader for Horizon Offline Launcher (Linux)

Instructions and scripts to download and verify the pinned **Minecraft 26.3** files expected by `horizon-prepare` (matching the SHA-1 hashes in `research-lock.json`).

> **Scripts included (legacy):**
> - **`sc1.py`** (formerly `appV1.py`) — Minimal single-threaded script that downloads Linux Java libraries into `~/.minecraft/libraries`.
> - **`sc2.py`** (formerly `appV2.py`) — Parallel script that downloads version JSON, client JAR, Linux libraries, and assets with SHA-1 verification.

---

## 1. Install System Dependencies

> **Notes (add your links before publishing):**
> - Video walkthrough: `<!-- Coming Soon | YouTube link -->`
> - Windows guide: `<!-- Coming Soon | Windows repo link -->`
> - Android guide: `<!-- Coming Soon | Android video link -->`

### Debian / Ubuntu (and derivatives)
```bash
sudo apt update
sudo apt install -y git curl wget jq python3
```

### Arch Linux (and derivatives)
```bash
sudo pacman -S --needed git curl wget jq python
```

---

## 2. Install Horizon Offline Launcher (Linux)

Original repository: https://github.com/gerdaroot/Horizon-Offline-launcher

```bash
curl -fsSL [https://github.com/gerdaroot/Horizon-Offline-Launcher/releases/latest/download/install.sh](https://github.com/gerdaroot/Horizon-Offline-Launcher/releases/latest/download/install.sh) | sh
```

---

## 3. Set Your Working Paths

Define `ENGINE` before running the manual steps below:

```bash
export ENGINE="$PWD"
```

---

## 4. Download Pinned Minecraft 26.3 Files

### Using `sc2.py` (Legacy `appV2.py` — Full Parallel Fetch)

```bash
# Default: Horizon launcher's linked Minecraft folder
python3 sc2.py

# Or target a specific Minecraft directory
python3 sc2.py ~/.minecraft
```

### Manual Step-by-Step

#### 4.1 Create cache and Minecraft folders
```bash
cd "$ENGINE"
mkdir -p .local/minecraft/26.3 \
         ~/.minecraft/versions/26.3 \
         ~/.minecraft/assets/indexes
```

#### 4.2 Download the pinned `26.3` manifest
```bash
MANIFEST_URL="[https://piston-meta.mojang.com/v1/packages/11f1aefe473eefba0af62e3286c33b692807b2eb/26.3.json](https://piston-meta.mojang.com/v1/packages/11f1aefe473eefba0af62e3286c33b692807b2eb/26.3.json)"

curl -fsSL "$MANIFEST_URL" -o .local/minecraft/26.3/manifest.json
cp .local/minecraft/26.3/manifest.json ~/.minecraft/versions/26.3/26.3.json
```

#### 4.3 Download client JAR, server JAR, and asset index
```bash
MANIFEST=".local/minecraft/26.3/manifest.json"

# Client JAR
curl -fSL "$(jq -r '.downloads.client.url' "$MANIFEST")" \
  -o ~/.minecraft/versions/26.3/26.3.jar

# Server JAR
curl -fSL "$(jq -r '.downloads.server.url' "$MANIFEST")" \
  -o "$ENGINE/server-26.3.jar"

# Asset index 34.json
curl -fsSL "$(jq -r '.assetIndex.url' "$MANIFEST")" \
  -o ~/.minecraft/assets/indexes/34.json
```

#### 4.4 Download Linux Java libraries (`sc1.py` — Legacy `appV1.py`)
```bash
python3 sc1.py
```

---

## 5. Verify Downloads

```bash
sha1sum ~/.minecraft/versions/26.3/26.3.jar ~/.minecraft/versions/26.3/26.3.json
```

Once all files pass verification, run **Prepare** again in the Horizon Offline Launcher.
