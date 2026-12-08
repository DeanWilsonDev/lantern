#!/usr/bin/env bash
# Runs the smoke scenarios, whose example and German pack scenarios run the whole-pack content check, and fails on any problem. The game skips the
# check at start (D-621), so run this after a content generator writes a pack. See games/lexifera/docs/content-contract.md.
set -euo pipefail

tools_directory="$(cd "$(dirname "$0")" && pwd)"
"$tools_directory/run-one-test.sh" smoke
echo "the Lexifera content check found no problems"
