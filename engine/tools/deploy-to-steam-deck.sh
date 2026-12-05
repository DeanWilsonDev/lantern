#!/usr/bin/env bash
set -euo pipefail

engine_directory="$(cd "$(dirname "$0")/.." && pwd)"
repository_root="$(cd "$engine_directory/.." && pwd)"
deck_host="${LANTERN_DECK_HOST:-deck@steamdeck.local}"
deck_games_directory="${LANTERN_DECK_GAMES_DIRECTORY:-Games}"
output_directory="$engine_directory/build/steam-deck"
bundle_archive="$output_directory/lexifera-linux-x86_64.tar.gz"
docker_image=lantern-steam-deck-builder
docker_volume=lantern-steam-deck-home

build_with_docker() {
    command -v docker >/dev/null || { echo "deck: Docker isn't installed; install Docker Desktop and start it" >&2; exit 1; }
    docker info >/dev/null 2>&1 || { echo "deck: Docker isn't running; start Docker Desktop" >&2; exit 1; }
    if [[ -z "${LANTERN_GITHUB_TOKEN:-}" ]]; then
        LANTERN_GITHUB_TOKEN="$(gh auth token 2>/dev/null || true)"
    fi
    [[ -n "$LANTERN_GITHUB_TOKEN" ]] || { echo "deck: no GitHub token; run 'gh auth login' or set LANTERN_GITHUB_TOKEN" >&2; exit 1; }
    export LANTERN_GITHUB_TOKEN
    docker build --platform linux/amd64 -t "$docker_image" "$engine_directory/tools/steam-deck"
    docker run --rm --platform linux/amd64 \
        -e LANTERN_GITHUB_TOKEN \
        -v "$docker_volume:/root" \
        -v "$repository_root:/source:ro" \
        -v "$output_directory:/output" \
        "$docker_image" bash /source/engine/tools/steam-deck/build-bundle-in-container.sh /source /output
}

mkdir -p "$output_directory"
if [[ "${LANTERN_DECK_SKIP_BUILD:-0}" != 1 ]]; then
    rm -f "$bundle_archive"
    build_with_docker
fi
[[ -f "$bundle_archive" ]] || { echo "deck: no bundle at $bundle_archive" >&2; exit 1; }

echo "deck: sending $(du -h "$bundle_archive" | cut -f1) to $deck_host:~/$deck_games_directory"
old_bundle_found="$(ssh "$deck_host" "if [ -d \"\$HOME/$deck_games_directory/collector-linux-x86_64\" ]; then rm -rf \"\$HOME/$deck_games_directory/collector-linux-x86_64\"; echo yes; fi" < /dev/null)"
ssh "$deck_host" "mkdir -p \"\$HOME/$deck_games_directory\" && rm -rf \"\$HOME/.cache/lantern\" && tar -xzf - -C \"\$HOME/$deck_games_directory\"" < "$bundle_archive"
if [[ "$old_bundle_found" == yes ]]; then
    echo "deck: removed the old collector-linux-x86_64 folder; the game is now ~/$deck_games_directory/lexifera-linux-x86_64/lexifera.sh"
    echo "deck: in Steam (Desktop Mode), remove the old collector.sh shortcut and add lexifera.sh as a Non-Steam Game (docs/steam-deck.md)"
fi
echo "deck: done; start Lexifera from the Steam library (saves are kept)"
