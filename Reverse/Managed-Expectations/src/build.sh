#!/usr/bin/env bash
# Build Managed Expectations (net48) and stage the player artifact into ../dist/.
#
#   ./build.sh
#
# Requires: dotnet SDK (any version that can target net48 via
# Microsoft.NETFramework.ReferenceAssemblies) and python3.
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$SRC")"
DIST="$ROOT/dist"

echo "[*] generating Resources.resx from flag.txt"
python3 "$SRC/genres.py" "$SRC/flag.txt" "$SRC/Resources.resx"

echo "[*] building ManagedExpectations.exe"
rm -rf "$SRC/bin" "$SRC/obj"
dotnet build "$SRC/ManagedExpectations.csproj" -c Release --nologo -v minimal

EXE="$SRC/bin/Release/net48/ManagedExpectations.exe"
[ -f "$EXE" ] || { echo "[!] build produced no exe"; exit 1; }

echo "[*] self-check: the flag must validate, and must not appear in the binary"
python3 "$SRC/genres.py" --verify "$SRC/flag.txt" "$SRC/Resources.resx"
if grep -aq 'HIBCHB26' "$EXE"; then
    echo "[!] flag marker found in binary"; exit 1
fi

echo "[*] staging dist/"
find "$DIST" -mindepth 1 ! -name '.gitignore' -delete
cp "$EXE" "$DIST/ManagedExpectations.exe"

ls -l "$DIST"
echo "[+] done"
