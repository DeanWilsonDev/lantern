# Lexifera rule tests

A Lexifera rule test checks a content value or a game rule without starting the game. It runs a Nyx checks file on a
runtime that has Lexifera's Nyx and the engine's API, loads the pack once, and asks the checks how many failed. A game
start costs 6 to 13 seconds; a rule test's runtime and pack cost about one second.

This is part A of the faster-tests plan (decision D-625) (epic `faster-tests-a-fast-tier-a-short-start-and-one-boot-for-many-scenarios`).

## Writing one

A rule test is a folder under `engine/tests/lexifera/` with four files.

- **`checks.nyx`** holds a namespace with a `Failures :: () -> i32` function. It imports what it checks from
  `games/lexifera` by name, the same functions the game calls, and shared helpers from
  `engine/tests/support/lexifera-nyx/`:
  - `LexiferaTestPack:::German()` (or `Load(packId)`) loads a pack the way the game does at the start, and
    `LexiferaTestPack:::Random()` gives the random numbers the game uses in a test.
  - `LexiferaTestGame:::NewGame(packId, playAsCollector)` starts a game without its world: the pack loaded and a new
    game's progress. Set it up with `games/lexifera/game/test-start.nyx`'s `TestStart` functions (`AddTeam`,
    `AddWordLandings`, `AddPhrases`, `RunCardScript` and the rest, the same ones main.nyx runs for `LEXIFERA_TEAM` and
    the other debug settings), then call `LexiferaTestGame:::Settle(game)`, which ends the start as main.nyx does. Read
    values with `games/lexifera/game/debug-readings.nyx`'s `DebugReadings`, which spells them as the debug values do.
  - `LexiferaCheck` counts failures: `That(holds, expected)`, `Equal(actual, wanted, expected)` and
    `NoProblems(problems, expected)`, each printing what failed.
- **`main.nox`** calls `lantern:::testing:::RunLexiferaChecks(TEST_DIRECTORY, "TheChecksNamespace")`, asserts no check
  failed and prints the test's line.
- **`nox.json`** lists the engine sources and `../../support/lexifera-checks` instead of the game rigs.
- **`expected.txt`** is `exit: 0`, then `stdout:` and the printed line.

`a-course-class-uses-only-german-the-course-has-taught` is a short example.

The runtime (`engine/tests/support/lexifera-checks/LexiferaChecksRig.nox`) registers the engine's whole API on a
headless engine state and starts Chaos, so any Lexifera file analyses as it does in the game. Nothing starts: there's no
world, UI, Sonder or frame. A check that calls into the world or the UI gets an engine with nothing loaded, so it belongs in a game test.

The whole-pack content check (`ContentCheck:::Problems`) takes 7 to 8 seconds. A rule test runs the part of it its rule
is about (`CourseCheck:::Problems`, `ContentCheck:::OldDesignProblems`, `ContentCheck:::SentenceProblems`), and the
whole check runs in `the-german-pack-plays-on-the-same-code`.

## Survey: programs that start the game and only read values

On 2026-12-07, 26 Lexifera programs started the game and read debug values without pressing a key or walking (the plan
estimated 57; the rest press keys, walk or play a battle, and belong to part B). Each is sorted by what it reads:
14 became rule tests in two slices, and 12 stay game tests.

- **Rule test:** it reads only content, rule or text values.
- **Rule test with progress:** it reads the player's progress after a scripted start (a team, landed words, phrases).
  The check starts a game that isn't shown (`LexiferaTestGame`) and sets it up with the same `TestStart` functions
  main.nyx uses for the debug settings.
- **Game test:** it reads world, UI, Sonder or render state, so it stays a game test and moves to part B.

| Program | Verdict | Slice | Before | After |
| --- | --- | --- | --- | --- |
| a-verb-is-asked-its-praeteritum | rule test | 1 | 16.6 s | 4.0 s |
| a-grammar-word-is-asked-against-its-look-alikes | rule test | 1 | 17.2 s | 4.3 s |
| a-lexicon-word-is-asked-in-its-example-sentence | rule test | 1 | 18.0 s | 5.5 s |
| every-german-question-offers-four-answers | rule test | 1 | 17.2 s | 4.3 s |
| the-sentence-index-names-a-word-for-every-token | rule test | 1 | 14.2 s | 1.2 s |
| a-sort-by-meaning-takes-only-words-with-one-meaning | rule test | 1 | 12.9 s | 1.1 s |
| a-course-class-uses-only-german-the-course-has-taught | rule test | 1 | 39.5 s | 1.0 s |
| region-1-and-sternheim-keep-the-old-design-out-of-reach | rule test | 1 | 15.2 s | 1.0 s |
| a-collected-phrase-is-a-memory-card-due-tomorrow | rule test with progress | 2 | 6.2 s | 1.0 s |
| a-long-sitting-brings-new-german-back-in-game | rule test with progress | 2 | 7.6 s | 1.4 s |
| twenty-five-mastered-words-raise-a-topic-rank | rule test with progress | 2 | 5.7 s | 1.6 s |
| an-older-saves-lexicon-words-keep-the-best-landings | rule test with progress | 2 | 5.5 s | 1.5 s |
| a-practice-floor-puts-the-words-of-jobs-under-way-first | game test (floors are built as the vault is entered) | | | |
| practice-floors-pay-coins-three-times-a-day | game test (floors are built as the vault is entered) | | | |
| the-memory-vault-builds-floors-from-the-due-words | game test (the vault area and its floors) | | | |
| the-schatten-takes-its-form-from-how-you-play | rule test with progress (it started the game six times) | 2 | 35.8 s | 2.3 s |
| a-new-german-game-starts-with-a-word-scroll | rule test with progress | 2 | 6.3 s | 2.0 s |
| lexifera-loads-the-example-pack | game test (tile, screen, mode stack) | | | |
| the-words-page-names-no-schatten-while-it-is-hidden | game test (the field guide's UI) | | | |
| a-friend-s-photo-is-staged-in-sternheim-for-the-engine-to-render | game test (area, screen) | | | |
| people-in-region-one-stroll-their-routes-and-look-at-the-player | game test (world, frames) | | | |
| the-schatten-goes-into-the-vault-against-memories-at-its-level | game test (battle screen) | | | |
| the-kanalviertel-arrival-is-not-pure-black | game test (render world's sky and grade) | | | |
| people-text-the-player-after-their-talks | game test (phone UI over days) | | | |
| battles-are-fought-in-front-of-the-place-they-started | game test (battle backdrop) | | | |
| everyone-on-the-maps-is-someone-in-sonder | game test (Sonder, talks, People page) | | | |

Times are the program's own run, after building, one at a time on a quiet 4-core cloud machine (2026-12-07), so they
add up to CPU time. Slice 1 went from 151 s to 22 s, and slice 2 from 67 s to 10 s. The four question-audit checks spend about 3 s in the audit itself.

Slice 1's before times include the whole-pack content check at every start; slice 2's were measured after PR #526,
which skips it in tests that don't read it, so an old program's start there is about 6 s.
