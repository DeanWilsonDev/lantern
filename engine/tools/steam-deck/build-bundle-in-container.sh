#!/usr/bin/env bash
set -euo pipefail

source_directory="${1:?usage: build-bundle-in-container.sh SOURCE-DIRECTORY OUTPUT-DIRECTORY}"
output_directory="${2:?usage: build-bundle-in-container.sh SOURCE-DIRECTORY OUTPUT-DIRECTORY}"
workspace_lantern_directory=/home/user/lantern

mkdir -p "$workspace_lantern_directory" "$output_directory"
rsync -a --delete \
    --exclude=.git/ --exclude=build/ --exclude='/apps/world-editor/build*/' --exclude=mist_packages/ \
    --exclude=mist.local.json --exclude=saves/ --exclude=photos/ --exclude=.editor-play* \
    "$source_directory/" "$workspace_lantern_directory/"

export MIST_CACHE_DIR=/root/.mist/steam-deck-cache
"$workspace_lantern_directory/engine/tools/cloud-bootstrap.sh"

cd "$workspace_lantern_directory"
mist run package-collector-deck
cp engine/build/linux-bundle/collector-linux-x86_64.tar.gz "$output_directory/"
