# Scenario tests: one prepared game, a forked child per scenario

Lexifera's game tests used to be one program each, and each program started the game once or more. A scenario suite
loads the game once, then forks a child process per scenario, as many at a time as there are cores. Each child starts
its own game from the loaded one, plays its scenario and exits. D-622 and D-623 record the decision; this page says how
it works and what it costs.

## Running a suite

A suite is an ordinary test program under `engine/tests/lexifera-scenarios/`, so `mist run test` runs it with the
rest. To run one suite, or one scenario of it:

```sh
engine/tools/run-one-test.sh talks
LANTERN_SCENARIO=a-conversation-happens-where-the-other-person-stands engine/tools/run-one-test.sh talks
```

The program prints one line per scenario on standard output, `scenario passed: NAME` or `scenario FAILED: NAME`, in the
order the suite lists them, followed by a failed scenario's own output. Times go to standard error:

```
talks/a-conversation-happens-where-the-other-person-stands: 9.48 s, exit 0
talks: 2 scenarios on 4 jobs in 9.50 s, 15.71 s of scenario time
```

Settings:

- `LANTERN_SCENARIO=NAME` runs only that scenario.
- `LANTERN_SCENARIO_JOBS=N` runs at most N children at once (default: the machine's cores).
- `LANTERN_SCENARIO_DIRECTORY=DIR` keeps each child's output and save folder in `DIR/SUITE/SCENARIO/` (default:
  `/tmp/lantern-scenarios-PID/`).
- `LANTERN_UPDATE_SNAPSHOTS=1` records behaviour snapshots instead of comparing them (below).

## Writing a scenario

A suite's scenarios live in `programs/NAME.nox` beside its `main.nox`, one file per scenario, each in its own namespace
`lantern:::scenarios:::NAME_WITH_UNDERSCORES` with a `Run` function. `Run` takes the runner, the manifest and the
prepared host. It starts the prepared host's game with one of the `BeginLexifera…` helpers in
`engine/tests/support/scenarios/LexiferaScenarioStarts.nox`, then uses the rig's usual helpers (`TapLexiferaKey`,
`RunFrames`, `DebugText`, `ExpectWithState`) on that host:

```nox
Run :: (runner: lantern:::testing:::ScenarioRunner~*, manifest: lantern:::host:::GameManifest*, host: lantern:::host:::GameHost~*) -> void {
    lantern:::testing:::BeginLexiferaWithShowcase(host, true, false, "chat:feldweg:3:12:feldweg-extra-lena");
    ...
}
```

Every `StartLexifera…` helper in `LexiferaRig.nox` keeps its flags and settings in a matching `ConfigureLexifera…`
function, and the `Begin…` helper calls the same one, so a scenario's game is set up exactly like the program's was.
A scenario may still start more games of its own with the `Start…` helpers, after the prepared one has ended: the
process can hold one game's UI at a time, so a helper that begins the prepared game ends it again
(`defer host->EndSession();`) before the scenario goes on.

A scenario's name is the name of the program it replaced, so the history of a test can be followed across the move. A
child that fails an assertion exits with 134, and the runner prints its output.

### Moving programs into a suite

`engine/tools/convert-to-scenarios.py SUITE PROGRAM...` moves Lexifera programs from `engine/tests/lexifera/` into the
suite: it wraps each program's code in its namespace, turns its first start into the matching `Begin…` call (in `main`,
or in the first helper `main` calls), removes the old folder with git, and writes the suite's `main.nox`, `nox.json` and
`expected.txt` again from the files in `programs/`. A program it can't move safely stays where it is, with the reason
printed: one that starts the title menu, starts a game before the prepared one, or starts a second game while the
prepared one is still running. Run it with only the suite's name to write the suite's files again after editing them
by hand.

### Behaviour snapshots

`runner->Snapshot(host, "after the talk with Lena", "Battle/Phase,Lexifera/Screen,Lexifera/View")` records each named
debug value as a `path = value` line under the checkpoint's name. When the child ends, its lines are compared with
`expected/SCENARIO.txt` beside the suite's `main.nox`. A missing or changed snapshot fails the scenario and prints the
lines that differ. Read the difference, then record it again with:

```sh
LANTERN_UPDATE_SNAPSHOTS=1 LANTERN_SCENARIO=NAME engine/tools/run-one-test.sh SUITE
```

Keep explicit `ExpectWithState` checks where a test means one rule; a snapshot is for the state around it.

### Checklists: many cases on one start

A scenario can play several cases in turn on the game it started, each as a `runner->Step(name)` with named
`runner->Check(…)` calls that report pass or fail on their own, and `RestageLexifera` to stage the next showcase without
a new start. `docs/checklist-tests.md` has the rules (D-629). The talks suite is written this way.

## How it works

- `EngineState.startsScriptOnHostCreation` off makes `GameHost`'s constructor load the script (`LoadSession`) without
  calling `OnStart`. `GameHost.BeginSession` calls `OnStart` later, and `GameHost.CallApplicationMethod` calls any
  method of the game's application with no arguments.
- `PrepareLexiferaForScenarios` makes that host for the German pack in test mode and calls Lexifera's
  `PrepareForScenarios`, which defines the input, loads the sounds, sets the scene and loads the pack
  (`LexiferaGame.LoadPack`). `OnStart` then skips those steps and plays the prepared pack, unless the start reads the
  pack another way (as a collector, with the self shown, or with the content check on).
- The runner forks after that. A child redirects its standard output and error to its own file, points
  `LANTERN_SAVE_DIRECTORY` at its own save folder, sets its flags on the shared engine state and calls `BeginSession`.
  Nothing a child does reaches the parent or another child.
- `fork` copies only the thread that calls it, so the game must have one thread when the children fork. Loading the
  script and the pack starts none (the headless renderer, the null audio system and the Nyx runtime start none, and the
  Sonder job only starts on the first frame's step), and before the first fork the runner counts the threads in
  `/proc/self/task` and fails if there is more than one. Each child then runs the Sonder job as a program does. Keeping
  the job inline (`LANTERN_SONDER_THREADS=0`) is not the same game: `the-move-to-sternheim-goes-from-telling-mum-to-the-train`
  fails with it, as a program too.
- It runs on Linux and macOS. Windows has no `fork`; it isn't a test platform for Lantern yet.

## What the B0 spike measured (2026-12-07)

On a 4-core cloud machine, with PR #526 (no content check at a test start), quiet machine unless noted.

- **Fork is safe.** Two scenarios passed in forked children, together and one at a time, with their own save folders
  and output files. The game had one thread at the fork.
- **The shared part of a start is small.** Loading the script takes 0.55 s and `PrepareForScenarios` 1.05 s. What a
  child still pays in `BeginSession` is 5.3 to 6.2 s:

  | Step in a child's start | Time |
  | --- | --- |
  | `relationships.Build` | 0.7 to 1.0 s |
  | First `EnterArea`, into the pack's start area (`ShowWorld`) | about 3.3 s |
  | Second `EnterArea`, from the showcase | about 2 to 3.3 s |
  | The rest (UI mount, the debug settings) | about 0.3 s |

  An `EnterArea` splits into `SceneMapNow` 0.5 s, `terrain.Load` 1.0 s, `BuildScenery` 1.0 s and `StreamNear` 0.6 s.
- **Starts are almost all different.** The 211 Lexifera programs make 363 starts, and 299 of them have different
  arguments (flags, team, showcase, save slot). No later boot point is shared by many tests, so the area a start enters
  can't be built before the fork.
- **The old and new shape of one program.** `a-conversation-happens-where-the-other-person-stands` (two starts) took
  19.6 s as a program and 17.1 s as two scenarios run one at a time; with two at once the suite takes 10.2 s.
- **Frames are about half of the Lexifera suite now.** Twelve programs picked at random took 218 s one at a time; their
  18 starts account for about 100 s of it, and one of them, `lexifera-text-stays-inside-its-panels`, is 65 s of layout
  with no game start.

### What that means

Forking saves about 1.6 s of a 6 to 7 s start and every process launch, and makes the start of a child the only start
cost. It pays off fully once the start itself is cheap, and the cheap start comes from part C:

- The world bake (C2) loads the stitched map, the terrain and the scenery placement once per world. Loaded in
  `PrepareForScenarios`, every child gets them free, so a child's `EnterArea` drops to `StreamNear` and the entity
  building.
- Entering the start area and then the showcase's area builds the world twice in about 250 test starts; C2's thread is
  taking that fix.

With both, a child's start should be about 1.5 s against about 6.5 s for a program's start today. Frames then become the
main cost of the Lexifera suite, and they need their own measuring (which frames, and what a frame spends in Nyx, the UI
and Sonder).
