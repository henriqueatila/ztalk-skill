#!/usr/bin/env bash
# Gera dist/ztalk.zip para upload no Claude.ai/Desktop (Configurações > Skills).
# Plataformas: Linux, macOS e WSL (requer bash e zip ou python3).
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/dist"
mkdir -p "$out"
rm -f "$out/ztalk.zip"
cd "$root/skills"
if command -v zip >/dev/null 2>&1; then
  zip -qr "$out/ztalk.zip" ztalk -x '*.DS_Store'
else
  python3 - "$out/ztalk.zip" <<'PY'
import os, sys, zipfile
dest = sys.argv[1]
with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
    for base, _, files in os.walk("ztalk"):
        for f in files:
            if f != ".DS_Store":
                z.write(os.path.join(base, f))
PY
fi
echo "Gerado: $out/ztalk.zip"
