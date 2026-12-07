# Faster tests: plan

Status: approved by Dean on 2026-12-07 (17:48 Perth: "please smash out this plan now"), with Q1 to Q3 answered yes.
Decisions D-620 to D-623. Board: epic `faster-tests-a-fast-tier-a-short-start-and-one-boot-for-many-scenarios` in
`docs/kanban/`, one feature per part (`d-two-tiers-of-tests`, `c-a-game-start-under-3-s`,
`a-rule-tests-on-a-bare-nyx-runtime`, `b-one-booted-game-many-scenarios`) and one story per item below.

Who builds what:
- D1 to D3, C1 and the start time-budget test: lantern PR #526, with D-624.
- Part A, part B, and C2 with C3: a thread each.
- C4: the Nyx board, where Dean updates nyx-proto.

## Why

On a 4-core cloud machine a full `mist run test` takes about 15 minutes. Dean (2026-12-07): "15+ mins per PR is no
good" and "our approach to testing is fundamentally broken".

### What was measured (2026-12-07)

- **The tests already run in parallel.** `nox test` runs one program per core (`NOX_TEST_JOBS` overrides it), and each
  build takes about 0.5 s. Cimmerian's shards only apply to C++ test binaries, so they couldn't help here.
- **Lexifera is about 95% of the CPU.**
  - It has 211 test programs, averaging about 50 s each when all four cores are busy.
  - The `host` suite's 58 programs take about 160 s together.
  - Every other suite takes a few seconds.
- **The cost is starting the game.**
  - Each Lexifera test builds a fresh game, and the suite starts the game about 357 times.
  - 18 programs don't start it at all. 123 start it once, and 70 start it two to seventeen times.
  - 57 programs only start the game and read values; 136 also press keys and run frames.
- **Frames are already fast.**
  - Tests use `HeadlessRenderer`, a null audio system and a scripted platform.
  - A frame runs as soon as the last one ends, with no waiting on real time and no GPU.
- **Where a game start went, before PR #526:** about 13 s when all four cores are busy.

  | Step | Time |
  | --- | --- |
  | Whole-pack content check (`ContentCheck:::Problems`) | 7 to 8 s |
  | Region 1's open world (`EnterArea`) | about 2.7 s |
  | Lexifera's Nyx load and analysis | 0.56 s quiet, up to 2 s busy |
  | `relationships.Build` (Sonder people; Sonder itself is Nox) | 0.75 s |
  | `library.Load` (10 MB `content.json`) | 0.64 s |
  | OnStart to the UI mounted | 0.47 s |

  `EnterArea` splits into:
  - stitching the world map (`SceneMapNow`, 0.4 s);
  - `terrain.Load` (0.6 s);
  - `BuildScenery` (1.0 s);
  - `StreamNear` (0.55 s).
- **PR #526 (D-624)** skips the content check in tests unless the test reads it. That takes a game start to about 6 s.

### The target

- **A start under 3 s,** for players as well as tests.
- **A per-PR check under 3 minutes on 4 cores.**
- **The full suite under 6 minutes,** run once per merge batch rather than on every PR.

## The four parts, in the order they'd be built

### Part D: two tiers of tests (build first)

This is the cheapest part and helps straight away.

- **D1. `engine/tools/run-affected-tests.sh [BASE]` and `mist run test-affected`.**
  - The script maps changed files to test programs:
    - a change under `games/lexifera/` runs the `lexifera` suite's programs whose names or sources mention the area,
      together with the smoke set (D2);
    - a change under `engine/src/` or `engine/native/` runs every suite except `lexifera`, plus the smoke set;
    - a change to the test rig or the Nox toolchain runs everything.
  - It prints which tests it picked and why, so a reviewer can see what was left out.
- **D2. A Lexifera smoke set of about 15 programs.**
  - Each test starts the game once and covers a main path: new game, the region 1 walk, a talk, the move, Sternheim
    arrival, a class, the phone and the menus.
  - They're named in `engine/tests/lexifera/smoke.txt`.
- **D3. Who runs what.**
  - Working threads run `mist run test-affected` before every push.
  - The reviewer runs the full `mist run test` once per merge batch, on the stacked tree, before merging the batch.
  - This mostly writes down the 2026-12-06 rule ("affected tests while working, full suite before merging") and gives
    it a script. The change is that the full suite runs per batch, not per PR.

### Part C: cut the start to under 3 s

- **C1. Move the content check to build time** (D-621, built in PR #526).
  - The check's answer is the same for every start of the same pack, but players pay 7 to 8 s for it on every launch
    today.
  - It moves into a step that runs once per content change: `mist run check-content`
    (`engine/tools/check-lexifera-content.sh`, the example and German pack tests), run after a content generator writes
    `content.json`. The suite still runs those tests, and the thirty that read the check ask for it as D-624 says.
  - The game skips it at start unless `LEXIFERA_CONTENT_CHECK` is set, as an environment variable for development.
- **C2. Bake region 1's open world** (about 2 s of the 2.7 s).
  - Bake the stitched world map, the terrain heights and the scenery placement into files the game reads, the way the
    asset rule (2026-11-18) bakes Silhouettes.
  - `EnterArea` then only loads them, and `StreamNear` keeps streaming as now.
  - Measure each piece first: `BuildScenery` (1.0 s) is the biggest.
- **C3. Make loading `content.json` cheaper** (0.64 s).
  - Either split the pack so a start reads only what region 1 and the save need, or bake it to a binary form.
  - Measure first.
- **C4. Nyx's own load and analysis** (0.56 to 2 s).
  - This is on the Nyx board: Dean updates nyx-proto, and Lantern picks it up through `mist update`.
  - `proto-a-host-that-starts-the-same-scripts-in-every-process-parses-and-analyses-them-again-each-time-perf-from-lantern-s-test-speed-card`
    keeps the parse and analysis on disk between processes. It helps every test program and every player launch.
  - `proto-several-runtimes-in-one-process-can-t-share-one-program-s-parse-and-analysis-perf-from-lantern-s-test-speed-card`
    lets a new runtime reuse a loaded one. It's the fallback for part B if `fork` turns out to be unsafe.
- **C5. Check `relationships.Build` (0.75 s) and the UI mount (0.47 s)** once C1 to C3 have landed, when they'll be
  the biggest pieces left.
- **A test that keeps the start honest.**
  - `a-lexifera-start-stays-within-its-time-budget` times a start, prints each step and fails over a generous budget,
    like Sonder's time-budget test.
  - It fails only on a real regression, not on a busy machine: the budget is three times the measured time.

### Part A: rule tests on a bare Nyx runtime

Many Lexifera tests start the whole game only to check a rule: what a word's card says, how a class orders its steps,
whether a talk opens at a level. Sonder's tests already show the cheaper shape: `SonderRig.RunSonderChecks` mounts a
Nyx runtime with no engine and calls a namespace of checks that returns how many failed.

- **A1. `LexiferaRig.RunLexiferaChecks(testDirectory, checksNamespace)`.**
  - A runtime with Lexifera's Nyx and `lantern:::files:::ReadText` (all `ContentLibrary` needs), the pack loaded once,
    and no engine, world, UI or Sonder.
  - The checks are Nyx in the test's folder (`checks.nyx`) and print each failure.
- **A2. Sort the 57 start-and-read programs.**
  - A program that reads only content, rule or text values becomes a bare-runtime check.
  - A program that reads world or UI state stays a game test, and moves to part B.
  - The survey lists each with its verdict.
- **A3. Convert them in slices of about ten, smallest first.**
  - Each slice keeps every assertion: the check reads the same value through the same Nyx function the game uses.
- **Expected:** a bare runtime plus the pack is about 1.2 s (Nyx load and `library.Load`), against 6 s for a game
  start now.

### Part B: one booted game, many scenarios at once

This is Dean's idea: boot the game once, then run many cases from it in parallel, checking behaviour and how screens
look.

- **The shape.**
  - One Nox program per suite (`engine/tests/lexifera-scenarios/`) boots Lexifera once, to the point every scenario
    shares.
  - It then `fork`s a child per scenario, as many at a time as there are cores.
  - Each child applies its scenario's start (flags, save slot, showcase, team), presses keys and runs frames with the
    rig's existing helpers, then checks the result and exits.
  - The parent collects each child's exit status and output, and reports each scenario by name.
  - A scenario is a Nox function registered in a table. The test's folder name becomes the scenario's name, so
    `run-one-test.sh` can still run one scenario.
- **Why `fork`.**
  - The child gets the parent's booted game for free: the loaded Nyx program, the pack, the baked world.
  - It can change anything without touching the next scenario, so no state leaks between cases.
  - With Nyx's load, the pack and the world shared, a scenario pays only for its own frames.
- **B0. A spike to check `fork` is safe, before anything else.**
  - Nyx has no threads of its own.
  - Lantern's are the Sonder job (`LANTERN_SONDER_THREADS=0` keeps it inline) and whatever SDL starts. The headless
    renderer and null audio shouldn't start any, but the spike checks.
  - Save files must go to a folder per child.
  - It runs on Linux and macOS. `fork` is fine there without a GPU context.
  - The spike also counts how many distinct starts the 136 key-pressing programs use, to find the shared boot point.
    It might be after `library.Load` but before a new game, or after a new game in region 1, with scenarios that need
    another start re-entering through the save path.
  - If `fork` is unsafe, the fallback is a fresh runtime per scenario in one process, reusing the loaded program through
    the second Nyx card (C4).
- **B1. The runner and behaviour snapshots.**
  - Each scenario can record a text snapshot, one line per debug value at named checkpoints
    (`Snapshot(gameHost, "after the talk")`), into `expected/<scenario>.txt` beside the test.
  - A changed or missing snapshot fails.
  - `LANTERN_UPDATE_SNAPSHOTS=1 run-one-test.sh NAME` re-records one after you've read the diff, the same habit as the
    host-surface manifest and Cimmerian snapshots.
  - Explicit assertions stay where a test means one rule.
- **B2. Screen snapshots without a GPU.**
  - The Chaos UI tree can be dumped as text: each element's type, class, rectangle and text.
  - That catches text spilling out of panels, a missing button or a wrong screen in milliseconds.
  - "lexifera-text-stays-inside-its-panels" (150 s today) becomes a scenario that snapshots each screen's tree.
- **B3. Pixel snapshots for key screens.**
  - About eight Lexifera screens join the existing lavapipe screenshot suite (`docs/screenshot-tests.md`), with
    references and a diff picture on failure: the walk, a talk, the phone, the field guide, the pause list, a class,
    Sternheim's station and the bedroom.
  - These run in the full tier only.
- **B4. Move the game tests over** in slices by area, deleting each old program when its scenario passes with the same
  assertions.
- **Expected:**
  - Each of about 350 starts at 6 s (about 35 CPU-minutes) becomes one boot per runner plus each scenario's frames.
  - Frame cost is measured in B0. If a scenario's frames average 2 s, the Lexifera suite drops to about 12 CPU-minutes,
    about 3 minutes on 4 cores, before C2 to C4.

## Order and cards

Epic `faster-tests-a-fast-tier-a-short-start-and-one-boot-for-many-scenarios` on Lantern's board, one feature per part.
Each line is a story there:

| Order | Card | Size | Depends on |
| --- | --- | --- | --- |
| 1 | D1 affected-tests script and `mist run test-affected` | S | |
| 2 | D2 Lexifera smoke set | S | |
| 3 | D3 tier rule written into `docs/cloud-testing.md` | XS | Q1 |
| 4 | C1 content check at build time | S | Q2 |
| 5 | Start time-budget test | XS | |
| 6 | A1 Lexifera bare-runtime checks | M | |
| 7 | A2 survey of the 57 start-and-read programs | S | A1 |
| 8 | A3 convert in slices | M | A2 |
| 9 | B0 fork spike and start survey | S | |
| 10 | B1 scenario runner and behaviour snapshots | M | B0 |
| 11 | B2 UI tree snapshots | M | B1 |
| 12 | B4 move game tests over, by area | L | B1 |
| 13 | C2 bake region 1's world | M | |
| 14 | C3 cheaper `content.json` load | S | |
| 15 | B3 pixel snapshots for key screens | S | B1 |
| 16 | C5 next start pieces, if measuring says so | S | C1 to C3 |

The Nyx cards (C4) are on the Nyx board and run in parallel with all of this.

Each card is its own small PR. A, B and C can run in parallel threads once D is in.

## Decisions (D-620 to D-623, in `docs/decisions.md`)

- **D-620:** two test tiers. Affected tests plus a smoke set per PR, and the full suite once per merge batch on the
  reviewer.
- **D-621:** the Lexifera content check runs at build time and in one test, not at every start.
- **D-622:** game scenario tests run as forked children of one booted game per suite.
- **D-623:** scenario tests check behaviour with recorded text snapshots, screens with UI tree text snapshots, and
  key screens with lavapipe pixel snapshots.

## Questions for Dean (all answered yes, 2026-12-07)

- **Q1.** Should the full suite run once per merge batch on the reviewer, instead of on every PR? Recommended: yes. PRs
  run affected tests and the smoke set.
- **Q2.** Should players skip the content check at start, with it moved to build time? Recommended: yes. It's 7 to 8 s
  of every launch today, and its answer only changes when the content does.
- **Q3.** Is it fine for the scenario tests to give up one-program-per-test? A suite becomes one runner, with scenarios
  still named and runnable one at a time. Recommended: yes, it's what makes one boot possible.
