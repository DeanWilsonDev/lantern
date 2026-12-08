#!/usr/bin/env bash
# Runs the tests a branch's changes can affect, with Lexifera's smoke set, instead of the whole suite (D-620).
#
#   engine/tools/run-affected-tests.sh                 changes since the branch left origin/nox-proto, plus uncommitted ones
#   engine/tools/run-affected-tests.sh BASE            changes since the branch left BASE
#   engine/tools/run-affected-tests.sh --list [BASE]   print what would run, and why, without running it
#
# A change under games/lexifera/ runs the smoke set (engine/tests/lexifera/smoke.txt) and the Lexifera tests whose names
# share a word with a changed file's name. A change under engine/src/ or engine/native/ runs every suite but lexifera,
# and the smoke set. The test rig, engine/tools/, mist.json or anything the rules don't know runs the whole suite. The
# reviewer runs the whole suite once per merge batch. See docs/cloud-testing.md.
set -euo pipefail

engine_directory="$(cd "$(dirname "$0")/.." && pwd)"
repository_directory="$(cd "$engine_directory/.." && pwd)"
nox_command="${NOX:-nox}"

list_only=0
if [[ "${1:-}" == --list ]]; then
    list_only=1
    shift
fi
base_reference="${1:-origin/nox-proto}"

cd "$repository_directory"
merge_base="$(git merge-base "$base_reference" HEAD)"
changed_files="$(
    {
        git diff --name-only "$merge_base"
        git diff --name-only --cached
        git ls-files --others --exclude-standard
    } | sort -u
)"

declare -A selected_reasons=()
selected_order=()
run_everything=0
everything_reason=""
run_screenshots=0
build_editor=0

select_test() {
    local test_directory="$1" reason="$2"
    [[ -f "$engine_directory/$test_directory/main.nox" || -f "$engine_directory/$test_directory/expected.txt" ]] || return 0
    if [[ -z "${selected_reasons[$test_directory]:-}" ]]; then
        selected_order+=("$test_directory")
        selected_reasons[$test_directory]="$reason"
    fi
}

select_suite() {
    local suite_directory="$1" reason="$2"
    if [[ -z "${selected_reasons[$suite_directory]:-}" ]]; then
        selected_order+=("$suite_directory")
        selected_reasons[$suite_directory]="$reason"
    fi
}

select_suites_but_lexifera() {
    local reason="$1" suite_directory
    for suite_directory in "$engine_directory"/tests/*/; do
        suite_directory="tests/$(basename "$suite_directory")"
        case "$suite_directory" in
            tests/lexifera | tests/screenshots | tests/support) continue ;;
        esac
        select_suite "$suite_directory" "$reason"
    done
}

select_smoke_set() {
    local reason="$1" test_name
    while read -r test_name; do
        [[ -z "$test_name" || "$test_name" == \#* ]] && continue
        select_test "tests/lexifera/$test_name" "$reason"
    done < "$engine_directory/tests/lexifera/smoke.txt"
}

ignored_words=" lexifera game games main content library rules world modes progress settings assets icons pictures audio
contract tools json index pack packs german example docs chaos cosmos nyx sonder area areas scene screen layout "

select_lexifera_tests_named_like() {
    local changed_file="$1" file_name word stem test_directory
    file_name="$(basename "${changed_file%.*}")"
    file_name="$(sed -E 's/([a-z])([A-Z])/\1-\2/g' <<< "$file_name" | tr '[:upper:]_' '[:lower:]-')"
    for word in ${file_name//-/ }; do
        (( ${#word} >= 4 )) || continue
        [[ "$ignored_words" == *" $word "* ]] && continue
        stem="${word%s}"
        for test_directory in "$engine_directory"/tests/lexifera/*/; do
            test_directory="tests/lexifera/$(basename "$test_directory")"
            if [[ "$(basename "$test_directory")" == *"$stem"* ]]; then
                select_test "$test_directory" "named like $changed_file"
            fi
        done
    done
}

while read -r changed_file; do
    [[ -z "$changed_file" ]] && continue
    case "$changed_file" in
        docs/* | *.md | *.png | *.pdf)
            ;;
        engine/tests/screenshots/* | engine/shaders/*)
            run_screenshots=1
            ;;
        engine/tests/support/lexifera/* | engine/tests/support/lexifera-text/*)
            select_suite tests/lexifera "the Lexifera rig changed ($changed_file)"
            ;;
        engine/tests/lexifera/smoke.txt)
            select_smoke_set "the smoke set changed"
            ;;
        engine/tests/support/*)
            run_everything=1
            everything_reason="${everything_reason:-the test rig changed ($changed_file)}"
            ;;
        engine/tests/*/*/*)
            test_directory="$(cut -d/ -f2-4 <<< "$changed_file")"
            select_test "$test_directory" "the test changed"
            ;;
        engine/src/renderer/*)
            run_screenshots=1
            select_suites_but_lexifera "the engine changed ($changed_file)"
            select_smoke_set "the engine changed ($changed_file)"
            ;;
        engine/src/* | engine/native/*)
            select_suites_but_lexifera "the engine changed ($changed_file)"
            select_smoke_set "the engine changed ($changed_file)"
            ;;
        games/lexifera/*)
            select_smoke_set "Lexifera changed ($changed_file)"
            select_lexifera_tests_named_like "$changed_file"
            ;;
        games/*)
            select_suites_but_lexifera "a game changed ($changed_file)"
            ;;
        apps/world-editor/*)
            select_suite tests/editor "the editor changed"
            select_suite tests/editorbackend "the editor changed"
            build_editor=1
            ;;
        *)
            run_everything=1
            everything_reason="${everything_reason:-$changed_file changed, and nothing narrower covers it}"
            ;;
    esac
done <<< "$changed_files"

if [[ "$run_everything" == 1 ]]; then
    echo "affected tests: the whole suite, because $everything_reason"
    [[ "$list_only" == 1 ]] && exit 0
    exec "$engine_directory/tools/run-tests.sh"
fi

tests_to_run=()
for test_directory in "${selected_order[@]}"; do
    suite_directory="$(cut -d/ -f1-2 <<< "$test_directory")"
    if [[ "$suite_directory" != "$test_directory" && -n "${selected_reasons[$suite_directory]:-}" ]]; then
        continue
    fi
    tests_to_run+=("$test_directory")
done

echo "affected tests since $(git rev-parse --short "$merge_base") ($base_reference):"
for test_directory in "${tests_to_run[@]}"; do
    echo "  $test_directory: ${selected_reasons[$test_directory]}"
done
[[ "$run_screenshots" == 1 ]] && echo "  screenshot tests: the renderer, its shaders or the screenshot scenes changed"
[[ "$build_editor" == 1 ]] && echo "  world editor build: the editor changed"
if [[ ${#tests_to_run[@]} -eq 0 && "$run_screenshots" == 0 && "$build_editor" == 0 ]]; then
    echo "  none: only documentation changed"
fi
[[ "$list_only" == 1 ]] && exit 0

cd "$engine_directory"
if [[ "$(uname -s)" == Linux && -z "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]]; then
    export SDL_VIDEO_DRIVER="${SDL_VIDEO_DRIVER:-offscreen}"
fi
export LANTERN_SHADER_DIRECTORY="$engine_directory/shaders/compiled"
if [[ ${#tests_to_run[@]} -gt 0 ]]; then
    "$engine_directory/tools/bake-games.sh"
    "$nox_command" test "${tests_to_run[@]}"
fi
if [[ "$run_screenshots" == 1 ]]; then
    "$engine_directory/tools/run-screenshot-tests.sh"
fi
if [[ "$build_editor" == 1 ]]; then
    editor_check_output="$(mktemp)"
    trap 'rm -f "$editor_check_output"' EXIT
    "$nox_command" build --release --project "$engine_directory" > /dev/null
    "$nox_command" build --release --project "$repository_directory/apps/world-editor/nox" -o "$editor_check_output" > /dev/null
    echo "the world editor builds"
fi
