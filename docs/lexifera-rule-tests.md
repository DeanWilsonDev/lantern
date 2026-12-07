# Lexifera rule tests

A Lexifera rule test checks a content value or a game rule without starting the game. It runs a Nyx checks file on a
runtime that has Lexifera's Nyx and the engine's API, loads the pack once, and asks the checks how many failed. A game
start costs 6 to 13 seconds; a rule test's runtime and pack cost about one second.

This is part A of the faster-tests plan (decision D-625) (epic `faster-tests-a-fast-tier-a-short-start-and-one-boot-for-many-scenarios`).

## Writing one

A rule test is a folder under `engine/tests/lexifera/` with four files.

- **`checks.nyx`** holds a namespace with a `Failures :: () -> i32` function. It imports what it checks from
  `games/lexifera` by name, the same functions the game calls, and two shared helpers from
  `engine/tests/support/lexifera-nyx/`:
  - `LexiferaTestPack:::German()` (or `Load(packId)`) loads a pack the way the game does at the start, and
    `LexiferaTestPack:::Random()` gives the random numbers the game uses in a test.
  - `LexiferaCheck` counts failures: `That(holds, expected)`, `Equal(actual, wanted, expected)` and
    `NoProblems(problems, expected)`, each printing what failed.
- **`main.nox`** calls `lantern:::testing:::RunLexiferaChecks(TEST_DIRECTORY, "TheChecksNamespace")`, asserts no check
  failed and prints the test's line.
- **`nox.json`** lists the engine sources and `../../support/lexifera-checks` instead of the game rigs.
- **`expected.txt`** is `exit: 0`, then `stdout:` and the printed line.

`a-course-class-uses-only-german-the-course-has-taught` is a short example.

The runtime (`engine/tests/support/lexifera-checks/LexiferaChecksRig.nox`) registers the engine's whole API on a
headless engine state, so any Lexifera file analyses as it does in the game. Nothing starts: there's no world, UI, Sonder
or frame. A check that calls into the world or the UI gets an engine with nothing loaded, so it belongs in a game test.

The whole-pack content check (`ContentCheck:::Problems`) takes 7 to 8 seconds. A rule test runs the part of it its rule
is about (`CourseCheck:::Problems`, `ContentCheck:::OldDesignProblems`, `ContentCheck:::SentenceProblems`), and the
whole check runs in `the-german-pack-plays-on-the-same-code`.

## Survey: programs that start the game and only read values

On 2026-12-07, 26 Lexifera programs started the game and read debug values without pressing a key or walking (the plan
estimated 57; the rest press keys, walk or play a battle, and belong to part B). Each is sorted by what it reads.

- **Rule test:** it reads only content, rule or text values.
- **Rule test with progress:** it reads the player's progress after a scripted start (a team, due reviews, landed words).
  The rule lives in `progress/` or `game/` and can be checked on a `Progress` the checks build, without the world.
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
| a-collected-phrase-is-a-memory-card-due-tomorrow | rule test with progress | 2 | | |
| a-long-sitting-brings-new-german-back-in-game | rule test with progress | 2 | | |
| twenty-five-mastered-words-raise-a-topic-rank | rule test with progress | 2 | | |
| an-older-saves-lexicon-words-keep-the-best-landings | rule test with progress | 2 | | |
| a-practice-floor-puts-the-words-of-jobs-under-way-first | rule test with progress | 2 | | |
| practice-floors-pay-coins-three-times-a-day | rule test with progress | 2 | | |
| the-memory-vault-builds-floors-from-the-due-words | rule test with progress | 2 | | |
| the-schatten-takes-its-form-from-how-you-play | rule test with progress | 2 | | |
| a-new-german-game-starts-with-a-word-scroll | rule test with progress | 2 | | |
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
add up to CPU time. Slice 1 went from 151 s to 22 s. The four question-audit checks spend about 3 s in the audit itself.

Before slice 1 the old programs also ran the whole content check at every start; PR #526 skips it in tests that don't
read it, which brings an old program's start to about 6 s. The after times don't depend on that.
