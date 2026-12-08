#!/usr/bin/env bash
set -euo pipefail

engine_directory="$(cd "$(dirname "$0")/.." && pwd)"
nox_command="${NOX:-nox}"

cd "$engine_directory"
"$nox_command" build --release --project . >/dev/null
for game_directory in ../games/*/; do
    [[ -d "$game_directory/content" ]] || continue
    build/lantern bake "${game_directory%/}" >/dev/null
done
