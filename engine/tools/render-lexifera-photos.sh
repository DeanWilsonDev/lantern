#!/usr/bin/env bash
set -euo pipefail

engine_directory="$(cd "$(dirname "$0")/.." && pwd)"
game_directory="$engine_directory/../games/lexifera"
shoots_directory="$game_directory/content/packs/german/photos"
photos_directory="$game_directory/pictures/generated/photos"
save_directory="$(mktemp -d)"
export PATH="${LANTERN_PREFIX:-$HOME/.local}/bin:$PATH"
export LANTERN_SHADER_DIRECTORY="$engine_directory/shaders/compiled"
if [[ "$(uname -s)" == Linux && -z "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]]; then
    export SDL_VIDEO_DRIVER="${SDL_VIDEO_DRIVER:-offscreen}"
fi

mkdir -p "$photos_directory"
cd "$engine_directory"
shoot_ids=("$@")
if [[ ${#shoot_ids[@]} -eq 0 ]]; then
    for shoot_file in "$shoots_directory"/*.calamus; do
        shoot_ids+=("$(basename "$shoot_file" .calamus)")
    done
fi
for shoot_id in "${shoot_ids[@]}"; do
    LANTERN_SAVE_DIRECTORY="$save_directory" \
    LANTERN_WINDOW_SIZE=768x520 \
    LANTERN_MAX_FRAMES=90 \
    LEXIFERA_TEST=1 \
    LEXIFERA_NEW_GAME=1 \
    LEXIFERA_SLOT=1 \
    LEXIFERA_PACK=german \
    LEXIFERA_FLAGS="penpal:paulina,player:woman" \
    LEXIFERA_SHOWCASE="photo:$shoot_id" \
    LANTERN_CAPTURE_PATH="$photos_directory/$shoot_id.png" \
        nox run --release -- ../games/lexifera >/dev/null
    echo "rendered photos/$shoot_id"
done
