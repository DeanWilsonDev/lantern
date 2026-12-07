#!/usr/bin/env bash
# Runs Lexifera's whole-pack content check on the example and German packs, and fails on any problem. The game skips the
# check at start (D-621), so run this after a content generator writes a pack. See games/lexifera/docs/content-contract.md.
set -euo pipefail

tools_directory="$(cd "$(dirname "$0")" && pwd)"
"$tools_directory/run-one-test.sh" lexifera-loads-the-example-pack
"$tools_directory/run-one-test.sh" the-german-pack-plays-on-the-same-code
echo "the Lexifera content check found no problems"
