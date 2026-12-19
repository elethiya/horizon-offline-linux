### 1. Downlaod the system dependency first

NOTE: for beeter understanding this guid watch this video on youtube
Link: 

NOTE: if you are using Windows then open this repo
Link: 

NOTE: if you are using Android then open this Video
Link: 

For debian, Ubuntu (all debain based distros)

```sudo apt install git curl wget python```

For Arch linux based distros

```sudo pacman -S git curl wget python```

### 2. now install the Horizon Offline launcher for linux

(orignal repo link https://github.com/gerdaroot/Horizon-Offline-launcher)

```curl -fsSL https://github.com/gerdaroot/Horizon-Offline-Launcher/releases/latest/download/install.sh | sh```

## 5. Download Pinned Minecraft 26.3 Files

`horizon-prepare` checks the exact SHA-1 hashes in `research-lock.json`, so the files must match exactly.

### 5.1 Create the cache folders

```bash
cd "$ENGINE"
mkdir -p .local/minecraft/26.3 \
         ~/.minecraft/versions/26.3 \
         ~/.minecraft/assets/indexes
```

### 5.2 Download the pinned 26.3 manifest

```bash
curl -s "https://piston-meta.mojang.com/v1/packages/11f1aefe473eefba0af62e3286c33b692807b2eb/26.3.json" \
  -o .local/minecraft/26.3/manifest.json

cp .local/minecraft/26.3/manifest.json ~/.minecraft/versions/26.3/26.3.json
```

### 5.3 Download client JAR, server JAR, and asset index

```bash
MANIFEST=".local/minecraft/26.3/manifest.json"

# Client JAR
curl -L "$(jq -r '.downloads.client.url' "$MANIFEST")" \
  -o ~/.minecraft/versions/26.3/26.3.jar

# Server JAR
curl -L "$(jq -r '.downloads.server.url' "$MANIFEST")" \
  -o "$ENGINE/server-26.3.jar"

# Asset index 34.json
curl -s "$(jq -r '.assetIndex.url' "$MANIFEST")" \
  -o ~/.minecraft/assets/indexes/34.json
```

### 5.4 Download the Linux Java libraries

```nano paaV1.py```

```python appV1.py```

### ✅ Verify

```bash
sha1sum ~/.minecraft/versions/26.3/26.3.jar ~/.minecraft/versions/26.3/26.3.json
```
```nano appV2.py```

```python appV2.py```

