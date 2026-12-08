#!/usr/bin/env bash
set -euo pipefail

engine_directory="$(cd "$(dirname "$0")/.." && pwd)"
output_directory="${1:-$engine_directory/../build/test-timings}"
job_count="${NOX_TEST_JOBS:-$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 4)}"
shift || true

export PATH="${LANTERN_PREFIX:-$HOME/.local}/bin:$PATH"
export LANTERN_SHADER_DIRECTORY="$engine_directory/shaders/compiled"
if [[ "$(uname -s)" == Linux && -z "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]]; then
    export SDL_VIDEO_DRIVER="${SDL_VIDEO_DRIVER:-offscreen}"
fi
mkdir -p "$output_directory/programs" "$output_directory/logs"
output_directory="$(cd "$output_directory" && pwd)"

cd "$engine_directory"
"$engine_directory/tools/bake-games.sh"
program_directories=()
if [[ $# -gt 0 ]]; then
    program_directories=("$@")
else
    while IFS= read -r main_file; do
        program_directories+=("$(dirname "$main_file")")
    done < <(find tests -mindepth 3 -maxdepth 3 -name main.nox -not -path 'tests/screenshots/*' -not -path 'tests/support/*' | sort)
fi

time_one_program() {
    local program_directory="$1"
    local suite_name program_name built_program log_file start_time built_time end_time exit_status
    suite_name="$(basename "$(dirname "$program_directory")")"
    program_name="$(basename "$program_directory")"
    built_program="$output_directory/programs/$suite_name--$program_name"
    log_file="$output_directory/logs/$suite_name--$program_name.txt"
    start_time="$(date +%s.%N)"
    local build_flags=()
    grep -qx "build: release" "$program_directory/expected.txt" 2>/dev/null && build_flags+=(--release)
    grep -qx "build: checked" "$program_directory/expected.txt" 2>/dev/null && build_flags+=(--checked)
    local program_sources=(.)
    [[ -f "$program_directory/nox.json" ]] && program_sources=(--project nox.json)
    if ! (cd "$program_directory" && nox build "${build_flags[@]}" "${program_sources[@]}" -o "$built_program" < /dev/null > "$log_file" 2>&1); then
        echo "$suite_name $program_name build-failed 0 0"
        return
    fi
    built_time="$(date +%s.%N)"
    exit_status=0
    "$built_program" < /dev/null >> "$log_file" 2>&1 || exit_status=$?
    end_time="$(date +%s.%N)"
    echo "$suite_name $program_name $exit_status $(awk -v from="$start_time" -v to="$built_time" 'BEGIN { printf "%.6f", to - from }') $(awk -v from="$built_time" -v to="$end_time" 'BEGIN { printf "%.6f", to - from }')"
}
export -f time_one_program
export output_directory

run_start="$(date +%s.%N)"
printf '%s\n' "${program_directories[@]}" \
    | xargs -P "$job_count" -I{} bash -c 'time_one_program "$1"' _ {} \
    | tee "$output_directory/timings.txt"
run_end="$(date +%s.%N)"
echo "wall $(awk -v from="$run_start" -v to="$run_end" 'BEGIN { printf "%.6f", to - from }') s for ${#program_directories[@]} programs on $job_count jobs" | tee -a "$output_directory/timings.txt"
