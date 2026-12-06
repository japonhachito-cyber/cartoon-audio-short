#!/usr/bin/env bash
# Create a new 3D short project: bash tools/setup.sh <project_dir>
# Requirements: Node >= 22.6, Python 3 + numpy/Pillow, FFmpeg, Playwright + Chromium.
set -Eeuo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
P="${1:?Usage: bash tools/setup.sh <project_dir>}"
mkdir -p "$P"
P="$(cd "$P" && pwd)"

for f in "$KIT/vendor/three.module.js" "$KIT/vendor/toon.ts"; do
  if [[ ! -f "$f" ]]; then
    echo "Missing vendored dependency: $f" >&2
    echo "This 3D kit package is incomplete. Re-download the complete kit." >&2
    exit 1
  fi
done

if ! node -e "const m=require('node:module'); if(typeof m.stripTypeScriptTypes !== 'function') process.exit(1)" 2>/dev/null; then
  echo "Node.js 22.6 or newer is required (module.stripTypeScriptTypes is unavailable)." >&2
  exit 1
fi

mkdir -p "$P/web/lib" "$P/work" "$P/stills" "$P/out" "$P/node_modules"
cp "$KIT"/engine/*.js "$KIT"/engine/index.html "$P/web/"
cp "$KIT/example/soldier/story.js" "$P/web/story.js"
cp "$KIT/example/soldier/audio.py" "$P/audio.py"
cp "$KIT/tools"/*.mjs "$KIT/tools"/*.py "$P/"
cp "$KIT/tools/finish.sh" "$P/finish.sh"
cp "$KIT/vendor/three.module.js" "$P/web/lib/three.module.js"

node - "$KIT/vendor/toon.ts" "$P/web/toonbase.js" <<'NODE'
const fs = require('node:fs');
const { stripTypeScriptTypes } = require('node:module');
const [source, target] = process.argv.slice(2);
const input = fs.readFileSync(source, 'utf8');
fs.writeFileSync(target, stripTypeScriptTypes(input, { mode: 'transform' }));
NODE

cat "$P/web/toonbase.js" "$P/web/roman.js" > "$P/web/toon.js"

# Link a global Playwright installation if available; otherwise explain how to add it.
if command -v npm >/dev/null 2>&1; then
  GLOBAL_NODE_MODULES="$(npm root -g 2>/dev/null || true)"
  if [[ -n "$GLOBAL_NODE_MODULES" && -d "$GLOBAL_NODE_MODULES/playwright" && ! -e "$P/node_modules/playwright" ]]; then
    ln -s "$GLOBAL_NODE_MODULES/playwright" "$P/node_modules/playwright"
  fi
fi

chmod +x "$P/finish.sh"
echo "3D project ready: $P"
echo "Next: place voice.mp3 in the project, edit web/story.js and audio.py, then follow the Skill workflow."
echo "If Playwright is not installed: npm install --global playwright && npx playwright install chromium"
