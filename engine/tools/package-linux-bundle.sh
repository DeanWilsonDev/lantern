#!/usr/bin/env bash
set -euo pipefail

engine_directory="$(cd "$(dirname "$0")/.." && pwd)"
repository_root="$(cd "$engine_directory/.." && pwd)"
game_directory="${1:-$repository_root/games/platformer}"
output_directory="${2:-$engine_directory/build/linux-bundle}"
shift $(( $# > 2 ? 2 : $# ))
launcher_settings=("$@")

[[ "$(uname -s)" == "Linux" ]] || { echo "a Linux bundle is built on Linux" >&2; exit 1; }
[[ -f "$game_directory/game.json" ]] || { echo "no game.json in $game_directory" >&2; exit 1; }
game_directory="$(cd "$game_directory" && pwd)"
game_name="$(basename "$game_directory")"
bundle_name="$game_name-linux-$(uname -m)"
game_title="$(sed -n 's/^ *"title": *"\([^"]*\)".*/\1/p' "$game_directory/game.json" | head -n 1)"
game_title="${game_title:-$game_name}"

packed_directory="$(mktemp -d)"
trap 'rm -rf "$packed_directory"' EXIT
"$engine_directory/tools/package-game.sh" "$game_directory" "$packed_directory"

mkdir -p "$output_directory"
output_directory="$(cd "$output_directory" && pwd)"
bundle_directory="$output_directory/$bundle_name"
rm -rf "$bundle_directory" "$output_directory/$bundle_name.tar.gz"
mkdir -p "$bundle_directory/lib"
cp "$packed_directory/lantern" "$bundle_directory/lantern"
chmod +x "$bundle_directory/lantern"

system_library_pattern='^(linux-vdso|ld-linux[-a-z0-9_]*|libc|libm|libdl|libpthread|librt)\.so'

dynamic_entries() {
    readelf -d "$1" 2>/dev/null | sed -n "s/.*($2).*\[\(.*\)\]/\1/p"
}

library_search_directories=()
add_search_directories_from() {
    local elf_file="$1" origin_directory search_path search_directory
    origin_directory="$(cd "$(dirname "$elf_file")" && pwd)"
    for search_path in $(dynamic_entries "$elf_file" RUNPATH) $(dynamic_entries "$elf_file" RPATH); do
        IFS=: read -ra path_parts <<<"$search_path"
        for search_directory in "${path_parts[@]}"; do
            search_directory="${search_directory//\$ORIGIN/$origin_directory}"
            search_directory="${search_directory//\$\{ORIGIN\}/$origin_directory}"
            [[ -d "$search_directory" ]] && library_search_directories+=("$search_directory")
        done
    done
    return 0
}

find_library() {
    local library_name="$1" search_directory cached_path
    for search_directory in "${library_search_directories[@]}"; do
        [[ -f "$search_directory/$library_name" ]] && { echo "$search_directory/$library_name"; return 0; }
    done
    cached_path="$(ldconfig -p 2>/dev/null | awk -v name="$library_name" '$1 == name && /x86-64/ { print $NF; exit }')"
    [[ -n "$cached_path" && -f "$cached_path" ]] && { echo "$cached_path"; return 0; }
    for search_directory in /lib/x86_64-linux-gnu /usr/lib/x86_64-linux-gnu /lib64 /usr/lib64 /usr/local/lib; do
        [[ -f "$search_directory/$library_name" ]] && { echo "$search_directory/$library_name"; return 0; }
    done
    return 1
}

if [[ -n "${LD_LIBRARY_PATH:-}" ]]; then
    IFS=: read -ra environment_directories <<<"$LD_LIBRARY_PATH"
    for search_directory in "${environment_directories[@]}"; do
        [[ -d "$search_directory" ]] && library_search_directories+=("$search_directory")
    done
fi

pending_files=("$bundle_directory/lantern")
missing_libraries=()
while [[ ${#pending_files[@]} -gt 0 ]]; do
    elf_file="${pending_files[0]}"
    pending_files=("${pending_files[@]:1}")
    add_search_directories_from "$elf_file"
    while read -r library_name; do
        [[ -z "$library_name" || "$library_name" =~ $system_library_pattern ]] && continue
        [[ -f "$bundle_directory/lib/$library_name" ]] && continue
        if library_path="$(find_library "$library_name")"; then
            cp -L "$library_path" "$bundle_directory/lib/$library_name"
            pending_files+=("$bundle_directory/lib/$library_name")
        else
            missing_libraries+=("$library_name")
        fi
    done < <(dynamic_entries "$elf_file" NEEDED)
done
[[ ${#missing_libraries[@]} -eq 0 ]] || { echo "the bundle can't find: ${missing_libraries[*]}" >&2; exit 1; }

needed_glibc="$( { objdump -T "$bundle_directory/lantern" "$bundle_directory"/lib/*.so* 2>/dev/null || true; } | grep -o 'GLIBC_[0-9.]*' | sort -uV | tail -n 1)"

{
    echo '#!/usr/bin/env bash'
    echo 'here="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"'
    echo 'export LD_LIBRARY_PATH="$here/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"'
    echo "export LANTERN_SAVE_DIRECTORY=\"\${LANTERN_SAVE_DIRECTORY:-\${XDG_DATA_HOME:-\$HOME/.local/share}/lantern/$game_name/saves}\""
    for setting in "${launcher_settings[@]}"; do
        setting_name="${setting%%=*}"
        setting_value="${setting#*=}"
        echo "export $setting_name=\"\${$setting_name:-$setting_value}\""
    done
    echo 'exec "$here/lantern" "$@"'
} > "$bundle_directory/$game_name.sh"
chmod +x "$bundle_directory/$game_name.sh"

cat > "$bundle_directory/README.md" <<README
# $game_title for Linux

Start the game with \`./$game_name.sh\`. Everything it needs is in this folder: \`lantern\` is the game
with its data and shaders inside, and \`lib/\` holds the libraries it loads (SDL3, SDL3_ttf, the engine's
native library and the C++ runtime). The first start unpacks the game data to
\`~/.cache/lantern/\`, so later starts are quicker. Saves go in \`~/.local/share/lantern/$game_name/saves/\`, so
a newer build picks up where the last one left off.

It needs a 64-bit Linux with ${needed_glibc:-a recent glibc} or newer and a Vulkan driver. A current SteamOS has
both; \`ldd --version\` in a terminal prints the glibc version.

## On a Steam Deck

1. Switch to Desktop Mode (hold the power button, then Switch to Desktop).
2. Copy \`$bundle_name.tar.gz\` to the Deck (a USB stick, KDE Connect or a download) and extract it,
   for example into \`~/Games/\`. Right-click the archive in Dolphin and choose Extract, Extract
   archive here.
3. Open Steam in Desktop Mode, choose Games, Add a Non-Steam Game to My Library, Browse, pick
   \`~/Games/$bundle_name/$game_name.sh\` (set the file type filter to All Files), and add it.
4. Go back to Gaming Mode. The game is in your library under Non-Steam. It plays on the controller;
   the on-screen hints show the Deck's buttons once you press one.

To check it from a terminal first, run \`~/Games/$bundle_name/$game_name.sh\` in Konsole. Started that way, outside
Steam, the Deck's D-pad and stick reach the game as arrow keys through Steam's desktop layout, and the hints show keys.
Start it from Steam (Gaming Mode, or Play in the library in Desktop Mode) to get the Deck's buttons.
README

(cd "$output_directory" && tar -czf "$bundle_name.tar.gz" "$bundle_name")
echo "bundled $game_name into $bundle_directory and $output_directory/$bundle_name.tar.gz (needs ${needed_glibc:-glibc})"
