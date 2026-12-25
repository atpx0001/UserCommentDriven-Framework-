#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
npm ci --ignore-scripts --no-audit --cache .venv/npm-cache
# Install the upstream statistics scripts separately from collected data.
curl -fsSL https://codeload.github.com/woctezuma/steam-reviews/tar.gz/f44ef96f176cb7ed3c97ee3359f867e860f0bb60 -o .venv/stats.tgz
echo "ae969450b9feefa702e27c10484e0c2e46d2110bfd4f68df9e0f896f2cf67590  .venv/stats.tgz" | sha256sum -c -
mkdir -p .venv/stats
tar -xf .venv/stats.tgz -C .venv/stats --strip-components=1
.venv/bin/pip install -r .venv/stats/requirements.txt pytest
.venv/bin/pip check
