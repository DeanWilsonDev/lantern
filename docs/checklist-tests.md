# Checklist tests: one game start for many named checks

Dean (2026-12-08): "can we reduce the tests by having a smaller selection that run a checklist of test cases each so
we are testing multiple things at once rather than a single test case doing a single thing. specifically for e2e
testing gameplay code."

This page is the audit and plan for that, and the guide to writing a checklist. D-629 records the decision. It builds
on the scenario runner (`docs/scenario-tests.md`, D-622/D-623): a scenario still runs in its own forked child, but one
scenario now plays many small cases in turn on the game it started, and reports each check by name.

## Why

Most of a Lexifera gameplay test's time is starting the game: placing the player, loading the pack, mounting the UI
and staging a showcase. The checks themselves take a few frames. Before this, the talks suite started the game about
75 times to make 46 checks, because each case (talk to Lena from the front, from the side, lose on Fassung, repair once,
show the bubble) was its own scenario or its own start inside one.

A checklist starts the game once and plays the cases one after another on it. Each case is a **step**, and each
assertion inside it is a **named check** that passes or fails on its own: a failed check prints its name and the
game's state, and the checklist carries on, so one run shows every check that fails, not only the first.

## What a checklist looks like

```nox
Run :: (runner: lantern:::testing:::ScenarioRunner~*, manifest: lantern:::host:::GameManifest*, gameHost: lantern:::host:::GameHost~*) -> void {
    lantern:::testing:::BeginLexiferaWithShowcase(gameHost, true, false, "area:feldweg:2:13");
    scriptedPlatform: lantern:::testing:::ScriptedPlatform~*! = lantern:::testing:::NewLexiferaPlatform();
    defer delete scriptedPlatform;
    frameLoop~ lantern:::engine:::FrameLoop = ...;

    runner->Step("talking to Lena from in front");
    ...
    runner->Check(gameHost, DebugText(gameHost, "Lexifera/Mode") == "explore", "the talk ends back on the world");

    runner->Step("losing a talk when Fassung runs out");
    lantern:::testing:::RestageLexifera(gameHost, "battle:feldweg-gespraech-lena");
    ...
    runner->CheckNoScriptError(gameHost, "after losing");
}
```

The pieces:

- **`runner->Step(name)`** names the case the following checks belong to.
- **`runner->Check(gameHost, condition, name)`** prints `check passed: STEP: NAME`, or `check FAILED: STEP: NAME`
  followed by every value the game publishes for tests, and goes on either way.
- **`runner->CheckNoScriptError(gameHost, moment)`** checks that no Nyx script error has happened, and prints it if one
  has.
- **`RestageLexifera(gameHost, showcase)`** (`LexiferaScenarioStarts.nox`) stages another showcase in the running game
  through Lexifera's `RestageShowcase` (`games/lexifera/main.nyx`): it closes whatever is on screen, puts the player
  back on the world and stages the showcase again. It is not a new start. Flags, people met, words and the clock carry
  over.
- A checklist with any failed check exits 1, and its summary line says how many passed and failed. The runner prints
  every check line of a passed checklist too, so the suite's `expected.txt` lists every check by name and a check that
  goes missing shows up as a diff.

Assertions written the old way (`assert`, `ExpectWithState`) still work inside a checklist and still stop it. Converting
a test changes them to `Check` so the rest of the list still runs.

## Rules for sharing one start

1. **Only cases with the same start share a checklist.** The start is the `Begin…` helper and its arguments (flags,
   team, words, due reviews). Cases that differ only in their showcase share one; `RestageLexifera` changes the
   showcase.
2. **Every step shares one `ScriptedPlatform` and one `FrameLoop`.** Game time is the platform's frame count times its
   frame length, so a new platform sends the clock back to zero, and a restaged battle then waits forever for a time
   that has already passed.
3. **Order the steps so state carried forward doesn't change a later case.** Once Lena has been talked to, pressing E
   in front of her opens her dialog rather than a talk, so the talks with her come first. Lotte can be met as a
   stranger only once, so her two meetings are in two different checklists.
4. **A case that needs a fresh game goes in a checklist of its own,** or stays a step with its own `Start…` inside a
   checklist. Examples: a brand new Schatten with no leanings, nobody knowing the player yet, a save loaded from disk.
5. **The first step uses the start's own showcase and doesn't restage it.** Restaging a showcase straight after the
   start stages it twice.
6. **Keep every assertion.** A converted test keeps each old assertion as a named check with the same message, so
   coverage can be compared by message.
7. **Keep a checklist to about 15 s on one core.** Its scenario runs in one child, so the slowest checklist sets the
   suite's floor. Split one that grows past that.
8. **When state carries over, check against what the step found, not against a fresh game.** Coins, scenes built and
   the clock keep counting across steps: read the value when the step starts and check the change (`+40 coins`, no new
   scene since arriving). A case that wants an absolute time of day restages with the number of parts still to go
   (the city week's `RestageAt`), and checks that the checklist hasn't already passed that time.

## The pilot: the talks suite

The talks suite's 16 scenarios became 10: seven checklists that each start the game once, and three whose cases need
fresh games, which keep their own starts but report named checks.

| Checklist | Steps | Was |
| --- | --- | --- |
| `lena-s-talks-on-the-field-lane` | talk from in front, from beside, lose on Fassung, repair once, the speech bubble | 5 scenarios |
| `english-talks-on-the-field-lane` | 7 English talks and the topic talk | 2 scenarios |
| `english-talks-on-the-routes` | 12 route talks and the lost talk with Lotte | 2 scenarios |
| `meeting-people-as-strangers-and-friends` | 8 meetings and the won talk with Lotte | 2 scenarios |
| `nobody-on-the-meadow-path-starts-a-battle` | 2 signs and 11 people | 2 scenarios |
| `nobody-in-the-darkwood-starts-a-battle` | 9 people | 1 scenario |
| `nobody-further-into-the-darkwood-starts-a-battle` | 8 people | 1 scenario |
| `talking-to-people-in-german-brings-them-closer` | 7 cases, own starts (each needs a stranger) | 1 scenario |
| `the-schatten-s-personality-grows-from-how-the-player-talks` | 2 cases, own starts (each needs a new Schatten) | 1 scenario |
| `talking-to-rowan-leads-to-a-spar` | 1 case | 1 scenario |

All 77 distinct assertion messages of the old programs are checks in the new ones.

Measured on the same 4-core cloud box, same tree, `engine/tools/run-one-test.sh talks`:

| | Before | After |
| --- | --- | --- |
| Scenarios | 16 | 10 |
| Game starts | about 75 | about 16 |
| Named checks reported | 46 | 326 |
| Wall time | 39.2 s | 20.3 to 21.6 s |
| Scenario time (CPU) | 130 s | 70 to 71 s |

That is about 46% less CPU and 48% less wall time, with seven times as many checks reported by name. The slowest
checklists are the three "nobody starts a battle" lists (12 s, 9 s and 7 s), because each step restages the area; a
cheaper "put the player here" step would bring them down.

## The audit

Every Lexifera test on 2026-12-08 (the tree of PR #564), by kind. "Start sites" counts the places a test starts a game,
not the starts at run time, which loops multiply.

| Kind | Tests | Start sites | Can share a start? |
| --- | --- | --- | --- |
| Rule tests (bare Nyx runtime, `RunLexiferaChecks`) | 23 | 0 | No start to share; already cheap |
| Rule tests (Sonder runtime) | 3 | 0 | No start to share |
| Build and budget checks | 6 | | No: each measures or builds something of its own |
| Layout sweeps | 2 | | Already one start for many layouts |
| Gameplay programs in `engine/tests/lexifera` | 37 | 142 | Yes, once moved into scenario suites |
| Gameplay scenarios | 146 in 9 suites | 309 | Yes, see below |
| Screenshot tests (`engine/tests/screenshots`) | 8 | | No: each compares one picture on a GPU |

So the work is in the gameplay tests: the 146 scenarios and the 37 programs not yet moved into suites.

### Scenario suites

| Suite | Scenarios | Start sites | Groups that share a start |
| --- | --- | --- | --- |
| city | 13 | 64 | 3 walk-ins with `SETTLED`; 3 street walk-ins; the city week (13 starts of its own), the move (16) and the arrival (8) are each one list of steps |
| menus | 11 | 18 | mostly one start each; the team and collection screens share a team start |
| people | 15 | 46 | 5 showcase cases (stallholder, notice board, café shift, practising, shoemaker); Mia's days (7 starts) as one list |
| phone-and-study | 11 | 18 | the review-app cases share `BeginLexiferaWithDueReviews` with different card sets; merge those with the same set |
| smoke | 14 | 14 | 4 showcase talks; 2 movement cases; 2 region-one walks. Keep smoke small and fast rather than merged |
| talks | 16 | 27 | done in the pilot |
| vault | 10 | 14 | each needs its own due cards; little to share |
| words | 39 | 79 | 4 Schatten-hidden cases on an empty team; 3 showcase cases; 2 bare starts; the compendium and word-effect cases on one team |
| world | 17 | 29 | 5 walk-in cases on the showcase start; 3 on empty flags; the trainer cases |

Starts are where the time goes. A profile of every Lexifera test on nox-proto (2026-12-08, from the thread working
on the full suite) counted 572 game starts at about 2.2 s each, about 70% of Lexifera test time, against little frame
time. The slowest scenario, the city week, makes 14 starts: 31 s of its 40 s. So the number of starts a checklist saves
is what moves the suite.

Most of the saving is in two places:

- **Scenarios with many starts of their own,** such as the move to Sternheim (+16), the city week (+13), the arrival
  (+8), Mia's talks (+7), the class and homework, close friends and partners. These play a story in order and start a
  new game for each day or stage. Restaging the next stage on the running game, rather than starting again, is the same
  change as the pilot's.
- **Scenarios that share a start,** grouped above. Each group becomes one checklist with a step per old scenario.

Cases that need a fresh state stay apart: a new save, a stranger, a first meeting, a new Schatten, a gamepad-only start.

The per-test table is in the appendix below.

## Plan for the rest

Story F3 of the faster-tests feature `f-checklist-scenarios-one-game-start-for-many-checks`. One small PR per suite,
smallest risk first, each keeping every assertion as a named check and recording the suite's times before and after:

1. **people** and **world**: the showcase groups and the multi-start stories (Mia, the walk-ins).
2. **city**: the move, the arrival and the city week as step lists on one start each.
3. **words** and **menus**: the shared-team groups.
4. **phone-and-study** and **vault**: only where the card sets match.
5. **The 37 gameplay programs** in `engine/tests/lexifera`: move each into the suite whose start it shares, as part
   of the suite's PR.
6. **smoke** stays one scenario per case, so a smoke failure names one thing.

A restage that also sets flags would let more cases share a start (for example two city cases that differ in one flag).
It is left out for now: flags change what the game builds at start, and a restage that skips that would test a game no
player can reach.

Expected: the pilot cut its suite's CPU by about half. The suites with many starts of their own should do better than
that, and the ones with one start per scenario (vault, menus) about the same or less.

## Results (F3, 2026-12-08)

Every suite measured on the cloud host as one run of its built binary, before and after, on the same commit otherwise.
Wall time is the suite's binary from start to end; CPU is the user time of all its children.

| Suite | Wall before | Wall after | CPU before | CPU after | What shares a start now |
| --- | --- | --- | --- | --- | --- |
| talks (pilot) | 39 s | 21 s | 130 s | 70 s | 16 scenarios into 10, about 75 starts into 16 |
| people | 32.9 s | 31.0 s | 104.5 s | 98.9 s | Mia's talks over days, the visits, the classmates, the café, the stallholder group |
| city | 63.3 s | 38.4 s | 193 s | 115 s | the city fortnight, the move, the arrival, homework, the Friday test, three walk-ins |
| world | 37.2 s | 29.1 s | not measured | not measured | the every-region walk-ins (32 s into 20 s) |
| words | 74.0 s | 52.7 s | 218 s | 167 s | the 13 minigames, the parked gym and word games, the city's shut ways |
| menus | 10.8 s | 8.8 s | 28.7 s | 23.7 s | the trail job as one story, the battle, table and dialog lines |
| **total** | **257 s** | **181 s** | | | |

Left as they are, on purpose:

- **phone-and-study** and **vault**: each start there carries its own flags, due cards or time of day, so nothing
  shares a start without a restage that sets flags (above).
- **Fresh-state cases** in the converted suites: relationships and branching (job pay, a partner who strays, people
  teaching, close friends, time played), a brand new Schatten, saves, the gamepad hints that start on keys.
- **The 37 gameplay programs** in `engine/tests/lexifera`: each is its own program and process, not a scenario.
  Moving them into the suites is its own piece of work, best done with the "one boot for many scenarios" story.

## Appendix: every Lexifera test

| Suite | Test | Kind | Start sites | Assertion sites |
| --- | --- | --- | --- | --- |
| lexifera | `a-collected-phrase-is-a-memory-card-due-tomorrow` | rule (bare runtime) | 0 | 1 |
| lexifera | `a-course-class-uses-only-german-the-course-has-taught` | rule (bare runtime) | 0 | 1 |
| lexifera | `a-german-line-glosses-only-the-words-still-learning` | gameplay e2e (program) | 1 | 6 |
| lexifera | `a-grammar-word-is-asked-against-its-look-alikes` | rule (bare runtime) | 0 | 1 |
| lexifera | `a-job-and-the-vault-shop-give-clothes` | gameplay e2e (program) | 2 | 9 |
| lexifera | `a-lexicon-word-is-asked-in-its-example-sentence` | rule (bare runtime) | 0 | 1 |
| lexifera | `a-lexifera-start-stays-within-its-time-budget` | build or budget check | 1 | 2 |
| lexifera | `a-long-sitting-brings-new-german-back-in-game` | rule (bare runtime) | 0 | 1 |
| lexifera | `a-new-german-game-starts-with-a-word-scroll` | rule (bare runtime) | 0 | 1 |
| lexifera | `a-save-from-before-the-schatten-starts-a-new-game` | gameplay e2e (program) | 2 | 2 |
| lexifera | `a-save-from-before-the-word-gates-loads-with-its-level-and-experience` | gameplay e2e (program) | 2 | 5 |
| lexifera | `a-sort-by-meaning-takes-only-words-with-one-meaning` | rule (bare runtime) | 0 | 1 |
| lexifera | `a-thorn-bush-is-cut-with-schneiden` | gameplay e2e (program) | 2 | 5 |
| lexifera | `a-verb-is-asked-its-praeteritum` | rule (bare runtime) | 0 | 1 |
| lexifera | `after-a-week-away-the-cards-most-at-risk-come-first` | gameplay e2e (program) | 2 | 4 |
| lexifera | `an-ally-offers-to-help-and-assists-in-battle` | gameplay e2e (program) | 8 | 5 |
| lexifera | `an-older-save-s-word-reviews-load-as-memory-cards` | gameplay e2e (program) | 2 | 3 |
| lexifera | `an-older-saves-lexicon-words-keep-the-best-landings` | rule (bare runtime) | 0 | 1 |
| lexifera | `battles-are-fought-in-front-of-the-place-they-started` | gameplay e2e (program) | 2 | 3 |
| lexifera | `collected-words-and-their-reviews-are-saved` | gameplay e2e (program) | 2 | 5 |
| lexifera | `deep-water-wants-the-swimming-word` | gameplay e2e (program) | 2 | 5 |
| lexifera | `every-area-of-the-home-hub-has-something-to-spend-time-on` | gameplay e2e (program) | 1 | 2 |
| lexifera | `every-german-question-offers-four-answers` | rule (bare runtime) | 0 | 1 |
| lexifera | `lexifera-menus-keep-their-text-inside-their-panels` | layout sweep | 0 | 1 |
| lexifera | `lexifera-text-stays-inside-its-panels` | layout sweep | 0 | 1 |
| lexifera | `people-ask-the-player-out` | gameplay e2e (program) | 2 | 2 |
| lexifera | `people-in-sternheim-chat-in-german-on-what-the-course-has-reached` | gameplay e2e (program) | 4 | 8 |
| lexifera | `people-text-the-player-after-their-talks` | gameplay e2e (program) | 2 | 1 |
| lexifera | `people-try-out-the-phrases-the-player-has-learnt` | gameplay e2e (program) | 1 | 1 |
| lexifera | `people-turn-up-for-the-player-s-move` | gameplay e2e (program) | 1 | 1 |
| lexifera | `progress-is-saved-and-loaded` | gameplay e2e (program) | 2 | 4 |
| lexifera | `region-1-and-sternheim-keep-the-old-design-out-of-reach` | rule (bare runtime) | 0 | 1 |
| lexifera | `region-one-is-one-open-hub-and-a-new-game-wakes-at-home` | gameplay e2e (program) | 2 | 6 |
| lexifera | `region-one-is-seen-through-a-turnable-follow-camera` | gameplay e2e (program) | 3 | 4 |
| lexifera | `sonder-a-day-part-over-hundreds-of-people-stays-within-its-time-budget` | rule (Sonder runtime) | 0 | 5 |
| lexifera | `sonder-attraction-decides-who-meets-and-who-could-fall-for-whom` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-away-areas-live-a-little-each-frame-whatever-the-budget` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-away-rounds-run-on-a-background-job-in-the-running-game` | gameplay e2e (program) | 1 | 4 |
| lexifera | `sonder-classmates-learn-at-their-own-pace` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-everyone-lives-somewhere-and-a-town-moves-on-while-you-are-away` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-how-close-two-people-get-is-capped-by-the-language-they-share` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-in-nox-a-day-part-over-hundreds-of-people-stays-within-its-time-budget` | build or budget check | 0 | 5 |
| lexifera | `sonder-in-nox-the-game-world-lives-as-the-engine-world-does` | rule (Sonder runtime) | 0 | 1 |
| lexifera | `sonder-in-nox-the-rules-match-the-nyx-prototype` | rule (Sonder runtime) | 0 | 2 |
| lexifera | `sonder-partners-can-stray-feel-guilt-and-break-up` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-people-away-from-the-player-sleep-and-catch-up-in-one-step` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-people-feel-an-event-by-who-they-are` | rule (bare runtime) | 0 | 1 |
| lexifera | `sonder-people-follow-their-week-and-stop-for-a-friend` | rule (bare runtime) | 0 | 1 |
| lexifera | `sternheim-people-pitch-their-german-to-the-player-s-cards` | gameplay e2e (program) | 2 | 10 |
| lexifera | `studying-at-the-desk-teaches-tonights-german-and-takes-the-evening` | gameplay e2e (program) | 5 | 2 |
| lexifera | `the-build-bakes-the-content-into-the-game-stores` | build or budget check | 0 | 6 |
| lexifera | `the-committed-baked-icons-match-the-icon-files` | build or budget check | 0 | 8 |
| lexifera | `the-committed-baked-pictures-match-the-picture-files` | build or budget check | 0 | 1 |
| lexifera | `the-committed-baked-worlds-match-the-content` | build or budget check | 1 | 4 |
| lexifera | `the-home-hub-activities-say-what-they-cost-and-fill-needs` | gameplay e2e (program) | 1 | 2 |
| lexifera | `the-home-hub-keeps-the-time-and-the-bedroom-bed-sleeps-until-morning` | gameplay e2e (program) | 2 | 2 |
| lexifera | `the-home-hub-needs-run-down-with-the-day-and-sleep-fills-up` | gameplay e2e (program) | 2 | 1 |
| lexifera | `the-music-and-ambience-follow-the-place-and-the-screen` | gameplay e2e (program) | 3 | 2 |
| lexifera | `the-pen-pal-texts-through-the-day-and-writes-back-in-the-players-german` | gameplay e2e (program) | 3 | 2 |
| lexifera | `the-phrasebook-keeps-the-phrases-said-in-a-talk` | gameplay e2e (program) | 2 | 7 |
| lexifera | `the-residence-permit-leads-to-a-home-in-sternheim` | gameplay e2e (program) | 5 | 3 |
| lexifera | `the-schatten-takes-its-form-from-how-you-play` | rule (bare runtime) | 0 | 1 |
| lexifera | `the-school-changes-experience-and-tips` | gameplay e2e (program) | 2 | 4 |
| lexifera | `the-sentence-index-names-a-word-for-every-token` | rule (bare runtime) | 0 | 1 |
| lexifera | `the-social-app-shows-the-people-the-player-has-met` | gameplay e2e (program) | 3 | 2 |
| lexifera | `the-sound-can-be-turned-off-and-stays-off` | gameplay e2e (program) | 2 | 2 |
| lexifera | `the-title-menu-keeps-three-games-and-asks-before-throwing-one-away` | gameplay e2e (program) | 3 | 9 |
| lexifera | `the-wardrobe-puts-clothes-on-and-the-save-keeps-them` | gameplay e2e (program) | 2 | 14 |
| lexifera | `the-week-goes-by-and-people-follow-their-schedules` | gameplay e2e (program) | 11 | 3 |
| lexifera | `trainers-beaten-before-words-teach-them-when-a-save-loads` | gameplay e2e (program) | 3 | 6 |
| lexifera | `twenty-five-mastered-words-raise-a-topic-rank` | rule (bare runtime) | 0 | 1 |
| city | `a-friday-test-marks-the-unit-and-monday-can-test-out` | gameplay e2e (scenario) | 5 | 3 |
| city | `a-friend-s-photo-is-staged-in-sternheim-for-the-engine-to-render` | gameplay e2e (scenario) | 1 | 3 |
| city | `a-sternheim-city-gate-asks-what-its-region-gate-asks` | gameplay e2e (scenario) | 1 | 4 |
| city | `homework-answers-are-typed-from-the-second-unit` | gameplay e2e (scenario) | 1 | 5 |
| city | `homework-at-the-desk-and-a-task-in-the-city` | gameplay e2e (scenario) | 8 | 4 |
| city | `the-city-week-in-sternheim-has-a-plan-opening-hours-and-needs` | gameplay e2e (scenario) | 14 | 6 |
| city | `the-move-to-sternheim-goes-from-telling-mum-to-the-train` | gameplay e2e (scenario) | 17 | 3 |
| city | `the-sternheim-harbour-and-station-rooms-are-walked-into-with-no-load` | gameplay e2e (scenario) | 2 | 3 |
| city | `the-sternheim-market-shops-are-walked-into-with-no-load` | gameplay e2e (scenario) | 2 | 3 |
| city | `the-sternheim-old-town-is-walked-into-with-no-load` | gameplay e2e (scenario) | 2 | 3 |
| city | `the-sternheim-station-hall-is-walked-into-with-no-load` | gameplay e2e (scenario) | 1 | 2 |
| city | `the-sternheim-wg-is-walked-into-with-no-load` | gameplay e2e (scenario) | 1 | 3 |
| city | `the-train-arrives-in-sternheim-and-the-friend-walks-you-to-the-wg` | gameplay e2e (scenario) | 9 | 4 |
| menus | `a-lexicon-word-mastered-once-is-mastered-for-every-monster` | gameplay e2e (scenario) | 1 | 6 |
| menus | `a-monsters-action-menu-opens-its-summary-words-and-more` | gameplay e2e (scenario) | 1 | 11 |
| menus | `a-trail-job-is-solved-by-finding-who-its-note-points-to` | gameplay e2e (scenario) | 3 | 6 |
| menus | `every-word-of-a-topic-mastered-gives-its-clothes-and-a-title` | gameplay e2e (scenario) | 1 | 1 |
| menus | `region-two-to-four-tables-play-only-the-grammar-taught-so-far` | gameplay e2e (scenario) | 3 | 3 |
| menus | `the-battle-and-the-table-say-each-thing-once` | gameplay e2e (scenario) | 4 | 19 |
| menus | `the-mastery-setting-turns-how-many-uses-master-a-word` | gameplay e2e (scenario) | 1 | 2 |
| menus | `the-notes-page-keeps-every-idea-the-game-taught` | gameplay e2e (scenario) | 1 | 3 |
| menus | `the-phrasebook-page-groups-phrases-by-when-they-are-said` | gameplay e2e (scenario) | 1 | 6 |
| menus | `the-team-screen-chooses-which-words-a-monster-uses` | gameplay e2e (scenario) | 1 | 5 |
| menus | `the-team-screen-lists-every-word-a-monster-learns` | gameplay e2e (scenario) | 1 | 9 |
| people | `a-job-pays-at-two-thirds-and-again-when-every-word-is-mastered` | gameplay e2e (scenario) | 3 | 12 |
| people | `a-market-stallholder-serves-from-the-front-of-the-booth` | gameplay e2e (scenario) | 1 | 4 |
| people | `a-mystery-job-pays-only-once-every-question-about-it-is-right` | gameplay e2e (scenario) | 1 | 7 |
| people | `a-notice-board-job-collects-its-words-when-taken` | gameplay e2e (scenario) | 1 | 11 |
| people | `a-partner-can-stray-and-the-player-forgives-or-ends-it` | gameplay e2e (scenario) | 4 | 2 |
| people | `a-weekday-morning-shift-at-the-cafe-pays-and-takes-the-morning` | gameplay e2e (scenario) | 3 | 7 |
| people | `close-friends-and-partners-teach-their-words` | gameplay e2e (scenario) | 5 | 3 |
| people | `mia-s-talks-come-one-a-day-and-she-hears-about-the-move` | gameplay e2e (scenario) | 8 | 4 |
| people | `nobody-at-home-starts-a-fight-mrs-linden-and-the-inns` | gameplay e2e (scenario) | 4 | 12 |
| people | `not-everyone-falls-for-the-player-and-dates-make-a-couple` | gameplay e2e (scenario) | 6 | 5 |
| people | `people-teach-their-fields-once-you-are-close` | gameplay e2e (scenario) | 5 | 15 |
| people | `practising-a-jobs-words-lands-them` | gameplay e2e (scenario) | 1 | 6 |
| people | `the-home-hub-s-empty-needs-have-mild-effects` | gameplay e2e (scenario) | 2 | 7 |
| people | `the-shoemaker-in-ahornbach-gives-no-shoes-now-anyone-can-run` | gameplay e2e (scenario) | 1 | 4 |
| people | `time-played-counts-only-play` | gameplay e2e (scenario) | 1 | 5 |
| phone-and-study | `a-due-word-landed-in-the-vault-passes-its-review` | gameplay e2e (scenario) | 1 | 13 |
| phone-and-study | `a-mastered-word-comes-back-for-review-on-later-days` | gameplay e2e (scenario) | 1 | 4 |
| phone-and-study | `memory-cards-climb-to-a-review-every-120-days` | gameplay e2e (scenario) | 1 | 4 |
| phone-and-study | `parrying-a-memory-s-word-costs-fokus-but-never-another-review` | gameplay e2e (scenario) | 1 | 10 |
| phone-and-study | `the-friend-gets-texts-back-in-the-german-the-player-studied` | gameplay e2e (scenario) | 3 | 2 |
| phone-and-study | `the-map-travels-and-the-player-card-tells-how-it-is-going` | gameplay e2e (scenario) | 1 | 1 |
| phone-and-study | `the-memory-vault-builds-floors-from-the-due-words` | gameplay e2e (scenario) | 1 | 8 |
| phone-and-study | `the-phone-apps-take-german-names-once-the-player-has-moved` | gameplay e2e (scenario) | 2 | 5 |
| phone-and-study | `the-phone-signs-up-to-the-social-app-and-adds-a-first-friend` | gameplay e2e (scenario) | 5 | 30 |
| phone-and-study | `the-review-app-asks-for-typed-german-from-the-seven-day-review` | gameplay e2e (scenario) | 1 | 14 |
| phone-and-study | `the-review-app-asks-phrases-and-grammar-too` | gameplay e2e (scenario) | 1 | 12 |
| smoke | `a-conversation-is-won-by-working-out-each-new-word` | gameplay e2e (scenario) | 1 | 10 |
| smoke | `an-english-talk-moves-along-without-asking-or-fassung` | gameplay e2e (scenario) | 1 | 12 |
| smoke | `down-in-a-grid-of-buttons-moves-to-the-button-below` | gameplay e2e (scenario) | 1 | 2 |
| smoke | `lexifera-loads-the-example-pack` | gameplay e2e (scenario) | 1 | 7 |
| smoke | `mrs-summer-shows-some-german-inside-an-english-talk` | gameplay e2e (scenario) | 1 | 11 |
| smoke | `people-in-region-one-stroll-their-routes-and-look-at-the-player` | gameplay e2e (scenario) | 1 | 4 |
| smoke | `stairs-climb-and-ledges-block` | gameplay e2e (scenario) | 1 | 4 |
| smoke | `the-baker-on-maplebrook-s-new-square-teaches-ordering` | gameplay e2e (scenario) | 1 | 7 |
| smoke | `the-german-pack-plays-on-the-same-code` | gameplay e2e (scenario) | 1 | 4 |
| smoke | `the-pause-list-opens-the-field-guide-at-the-page-picked` | gameplay e2e (scenario) | 1 | 6 |
| smoke | `the-phone-review-app-brings-back-due-words-for-free` | gameplay e2e (scenario) | 1 | 22 |
| smoke | `the-player-walks-round-a-lamp-post-in-region-one` | gameplay e2e (scenario) | 1 | 2 |
| smoke | `the-road-north-of-the-sonnenfeld-leads-to-sternheim` | gameplay e2e (scenario) | 1 | 2 |
| smoke | `the-sprachhaus-class-is-upstairs-in-the-cafe` | gameplay e2e (scenario) | 1 | 3 |
| talks | `a-conversation-happens-where-the-other-person-stands` | gameplay e2e (scenario) | 3 | 27 |
| talks | `a-conversation-is-lost-when-fassung-runs-out` | gameplay e2e (scenario) | 1 | 8 |
| talks | `a-conversation-repair-asks-again-for-a-little-fassung` | gameplay e2e (scenario) | 1 | 7 |
| talks | `a-conversation-shows-what-was-said-in-a-speech-bubble` | gameplay e2e (scenario) | 1 | 8 |
| talks | `a-person-s-patience-and-closeness-shape-the-talk` | gameplay e2e (scenario) | 2 | 6 |
| talks | `a-talk-with-someone-on-the-map-moves-how-they-feel` | gameplay e2e (scenario) | 2 | 10 |
| talks | `a-topic-talk-answers-the-word-the-player-chose` | gameplay e2e (scenario) | 1 | 7 |
| talks | `region-1-no-longer-talks-about-gyms-or-the-schatten` | gameplay e2e (scenario) | 2 | 4 |
| talks | `talking-to-people-in-german-brings-them-closer` | gameplay e2e (scenario) | 6 | 22 |
| talks | `talking-to-rowan-leads-to-a-spar` | gameplay e2e (scenario) | 1 | 7 |
| talks | `the-meadow-path-and-darkwood-talk-instead-of-battling-further-into-darkwood` | gameplay e2e (scenario) | 0 | 0 |
| talks | `the-meadow-path-and-darkwood-talk-instead-of-battling-in-darkwood` | gameplay e2e (scenario) | 0 | 0 |
| talks | `the-meadow-path-and-darkwood-talk-instead-of-battling-in-their-english-talks` | gameplay e2e (scenario) | 0 | 0 |
| talks | `the-meadow-path-and-darkwood-talk-instead-of-battling` | gameplay e2e (scenario) | 3 | 8 |
| talks | `the-people-on-the-field-lane-talk-instead-of-battling` | gameplay e2e (scenario) | 2 | 8 |
| talks | `the-schatten-s-personality-grows-from-how-the-player-talks` | gameplay e2e (scenario) | 2 | 6 |
| vault | `a-due-word-missed-in-the-vault-drops-a-step-and-comes-back` | gameplay e2e (scenario) | 3 | 14 |
| vault | `a-practice-floor-puts-the-words-of-jobs-under-way-first` | gameplay e2e (scenario) | 1 | 2 |
| vault | `a-save-made-in-the-vault-starts-again-at-its-first-floor` | gameplay e2e (scenario) | 4 | 5 |
| vault | `a-taught-idiom-comes-back-in-the-vault-asked-by-its-missing-word` | gameplay e2e (scenario) | 1 | 6 |
| vault | `a-word-almost-right-in-the-vault-costs-nothing-and-comes-round-again` | gameplay e2e (scenario) | 1 | 7 |
| vault | `losing-all-fokus-in-the-vault-wakes-you-in-the-library` | gameplay e2e (scenario) | 1 | 6 |
| vault | `practice-floors-pay-coins-three-times-a-day` | gameplay e2e (scenario) | 1 | 6 |
| vault | `the-schatten-goes-into-the-vault-against-memories-at-its-level` | gameplay e2e (scenario) | 1 | 6 |
| vault | `the-schelm-teaches-idioms-in-the-vaults-depths` | gameplay e2e (scenario) | 1 | 10 |
| vault | `the-vault-shop-sells-for-keepsakes-and-no-monsters-to-a-schatten` | gameplay e2e (scenario) | 1 | 7 |
| words | `a-class-plays-its-six-steps-and-teaches-its-german` | gameplay e2e (scenario) | 3 | 5 |
| words | `a-locked-gate-says-what-is-missing` | gameplay e2e (scenario) | 1 | 3 |
| words | `a-monster-waits-at-its-evolve-level-until-its-words-are-mastered` | gameplay e2e (scenario) | 4 | 11 |
| words | `a-new-game-applies-to-a-school-and-meets-its-rival` | gameplay e2e (scenario) | 7 | 23 |
| words | `a-new-german-game-starts-with-the-schatten-alone` | gameplay e2e (scenario) | 1 | 7 |
| words | `a-new-player-is-taught-before-they-are-tested` | gameplay e2e (scenario) | 4 | 19 |
| words | `a-quarter-of-a-topic-mastered-pays-a-milestone` | gameplay e2e (scenario) | 3 | 8 |
| words | `a-shadow-milestone-is-faced-alone-and-its-certificate-comes-by-post` | gameplay e2e (scenario) | 2 | 5 |
| words | `a-starter-evolves-once-its-words-are-mastered` | gameplay e2e (scenario) | 1 | 4 |
| words | `a-wild-leerstelle-is-overcome-not-caught` | gameplay e2e (scenario) | 1 | 11 |
| words | `a-word-scroll-teaches-words-of-a-monsters-topic` | gameplay e2e (scenario) | 1 | 4 |
| words | `a-word-with-an-effect-changes-the-fight-instead-of-hitting` | gameplay e2e (scenario) | 1 | 2 |
| words | `bags-on-the-ground-are-picked-up-once` | gameplay e2e (scenario) | 1 | 9 |
| words | `boost-items-make-a-monster-stronger-for-good` | gameplay e2e (scenario) | 1 | 5 |
| words | `choices-that-change-the-game-ask-first` | gameplay e2e (scenario) | 4 | 4 |
| words | `each-turn-offers-a-bonus-word` | gameplay e2e (scenario) | 1 | 4 |
| words | `fliegen-takes-you-to-a-town-you-know` | gameplay e2e (scenario) | 1 | 3 |
| words | `four-word-tiles-sit-in-a-two-by-two-grid` | gameplay e2e (scenario) | 1 | 7 |
| words | `lexifera-plays-on-a-gamepad-alone` | gameplay e2e (scenario) | 5 | 16 |
| words | `monsters-grow-to-level-100-and-evolve-above-the-old-cap` | gameplay e2e (scenario) | 2 | 7 |
| words | `new-words-are-marked-in-the-word-chooser` | gameplay e2e (scenario) | 1 | 2 |
| words | `the-bag-lists-pockets-and-asks-who-an-item-is-for` | gameplay e2e (scenario) | 1 | 11 |
| words | `the-city-has-no-battles-or-random-encounters-after-the-move` | gameplay e2e (scenario) | 4 | 8 |
| words | `the-compendium-lists-monsters-and-words-met-so-far` | gameplay e2e (scenario) | 5 | 42 |
| words | `the-compendium-scrolls-and-folds-what-is-not-met` | gameplay e2e (scenario) | 1 | 13 |
| words | `the-dialog-colours-words-by-what-your-monsters-know` | gameplay e2e (scenario) | 3 | 12 |
| words | `the-german-app-lists-words-and-grammar-with-when-they-come-back` | gameplay e2e (scenario) | 1 | 9 |
| words | `the-german-gym-wants-words-used-right` | gameplay e2e (scenario) | 1 | 3 |
| words | `the-german-minigames-play-to-the-end` | gameplay e2e (scenario) | 2 | 6 |
| words | `the-gym-school-and-word-games-are-parked-while-the-schatten-is-hidden` | gameplay e2e (scenario) | 4 | 8 |
| words | `the-kanalviertel-arrival-is-not-pure-black` | gameplay e2e (scenario) | 1 | 4 |
| words | `the-schatten-carries-words-of-every-topic` | gameplay e2e (scenario) | 3 | 15 |
| words | `the-schatten-fights-alone-and-picks-up-a-word` | gameplay e2e (scenario) | 1 | 6 |
| words | `the-schatten-stays-hidden-while-its-switch-is-off` | gameplay e2e (scenario) | 1 | 4 |
| words | `the-schatten-travels-alone-with-no-inn-storage-or-lead` | gameplay e2e (scenario) | 1 | 3 |
| words | `the-words-page-names-no-schatten-while-it-is-hidden` | gameplay e2e (scenario) | 1 | 3 |
| words | `understanding-a-collected-word-used-on-you-lands-it` | gameplay e2e (scenario) | 1 | 2 |
| words | `walls-and-characters-block-the-way` | gameplay e2e (scenario) | 1 | 2 |
| words | `winning-the-gate-challenge-opens-the-way` | gameplay e2e (scenario) | 1 | 7 |
| world | `a-german-trainer-is-beaten-with-words-used-right` | gameplay e2e (scenario) | 1 | 4 |
| world | `a-room-s-thin-walls-let-you-through-only-at-its-door` | gameplay e2e (scenario) | 2 | 1 |
| world | `a-trainer-fights-as-one-schatten-speaking-its-team-s-words` | gameplay e2e (scenario) | 1 | 6 |
| world | `a-trainer-teaches-words-the-first-time-it-is-beaten` | gameplay e2e (scenario) | 1 | 4 |
| world | `anyone-can-run-and-the-bike-speeds-up-the-walk` | gameplay e2e (scenario) | 2 | 9 |
| world | `every-region-one-room-is-walked-into-with-no-load` | gameplay e2e (scenario) | 3 | 19 |
| world | `everyone-on-the-maps-is-someone-in-sonder` | gameplay e2e (scenario) | 3 | 10 |
| world | `interiors-near-the-player-are-built-a-few-rows-a-frame` | gameplay e2e (scenario) | 1 | 3 |
| world | `maplebrook-s-errands-teach-shopping-the-way-and-the-train` | gameplay e2e (scenario) | 2 | 12 |
| world | `region-one-grass-has-no-random-encounters` | gameplay e2e (scenario) | 1 | 3 |
| world | `region-one-s-world-is-built-near-the-player-and-streams-on` | gameplay e2e (scenario) | 3 | 1 |
| world | `steps-in-tall-grass-roll-encounters` | gameplay e2e (scenario) | 1 | 4 |
| world | `the-map-page-fills-in-as-you-travel` | gameplay e2e (scenario) | 1 | 1 |
| world | `the-road-east-of-uhrenberg-wants-the-third-badge` | gameplay e2e (scenario) | 1 | 4 |
| world | `the-world-shows-only-what-you-can-do-now` | gameplay e2e (scenario) | 1 | 11 |
| world | `walking-from-maplebrook-into-the-field-lane-needs-no-load` | gameplay e2e (scenario) | 2 | 1 |
| world | `walking-into-the-maplebrook-house-needs-no-load` | gameplay e2e (scenario) | 3 | 3 |

Counter({'gameplay e2e (scenario)': 153, 'gameplay e2e (program)': 37, 'rule (bare runtime)': 23, 'build or budget check': 6, 'rule (Sonder runtime)': 3, 'layout sweep': 2})
