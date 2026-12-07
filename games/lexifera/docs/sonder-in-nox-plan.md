# Sonder in Nox: an engine system with a background job

Status: plan, 2026-12-06. Dean asked for Sonder to move from Nyx to Nox, run partly on a background thread, and stay
callable from the game's Nyx, because performance matters more now that Lexifera is moving to true 3D. This plan builds
on `sonder-performance-ideas.md`, which describes the costs today and the three ideas (rounds owed per area, a per-frame
budget, a Nox job). Decision D-509. Board: epic `sonder-in-nox-with-a-background-job`.

## What moves and where

Sonder becomes an engine system, `lantern:::sonder`, in `engine/src/sonder/`. It is a port of
`games/lexifera/sonder/*.nyx`, not a rewrite: Nyx and Nox share their syntax on purpose, so each file is renamed to
`.nox` and its syntax fixed (owned strings and arrays, `StringMap` for `Dictionary`, explicit `new` and `delete`,
`Result` where Nyx throws). Names, order and logic stay as they are, so a reviewer can read the two side by side and
the rules Dean has tuned don't change.

| Nyx file | Nox file | Notes |
| --- | --- | --- |
| `personality-profile.nyx`, `language-level.nyx`, `conversation-tier.nyx`, `interaction-event.nyx` | same names, `.nox` | plain structs |
| `sonder-calendar.nyx`, `sonder-flags.nyx`, `scheduled-task.nyx` | same | |
| `relationship-edge.nyx`, `edge-mutation.nyx` | same | the edge's event log is an owned array |
| `attraction-profile.nyx` | same | `tag`, not `trait` |
| `sonder-person.nyx` | same | `outgoing` is a `StringMap<RelationshipEdge*!>` |
| `sonder-lives.nyx`, `sonder-world.nyx` | same | the rounds; the world owns every person |

One thing changes shape on the way, because it is what makes Nox fast and its ownership simple: text that only says
who or where (person ids, area ids, language codes, activity tags) is interned once into a number (`SonderNames`), and
the rules compare numbers. Text comes back only at the bridge and in messages. The logic reading those numbers is the
same line for line.

The rules stay content-neutral, as now: nothing in `engine/src/sonder/` names a Lexifera person, place or language.

## How the game's Nyx calls it

Lantern hosts Nyx through the Nyx C API, and every engine system reaches Nyx the same way: host functions and host
types registered from Nox (`engine/src/host/*Api.nox`). Sonder does the same:

- `engine/src/host/SonderApi.nox` registers an object type, `lantern:::sonder:::World`, whose methods are the ones the
  game calls today (`AddPerson`, `EnterArea`, `AdvanceDayParts`, `Fire`, `EdgeBetween`, `PeopleIn`, `PartnerOf` and the
  rest). Nyx holds a handle; the people and their relationships live in Nox, and Nyx never holds a pointer into them.
- `games/lexifera/sonder/` shrinks to a thin Nyx facade with today's names (`SonderWorld`, `SonderPerson`,
  `RelationshipEdge` as data), so `game/relationships.nyx` and `game/world-people.nyx` change little. What the game
  reads (an edge, a person's languages) comes back as a Nyx value built from the call's result. What the game writes
  (a person, a restored edge) goes in as arguments.
- `world.people` is the one thing the game reads directly today (about 40 places, all in `relationships.nyx`). The
  facade replaces it with calls (`HasPerson`, `PersonOf`, `PeopleCount`, `PersonIds`), so nothing copies a thousand
  people into Nyx each frame.

Noctis is the other route (Nyx calling Nox functions straight from a Nox module's descriptors), but the C API can't
load a Noctis module yet: that is a `[proto]` card on the Nyx board. Host types are what the rest of the engine uses,
so Sonder starts there and can move to Noctis when the C API grows it.

As built in N3 (2026-12-06):

- The host type passes only numbers, text and arrays of them. A person is described in steps (`BeginPerson`, the
  `Draft...` calls, `FinishPerson`); an edge comes back as an array of numbers plus its event log; kinds are their enum
  index and weekdays and parts of the day are bitmasks. `docs/game-api.md` lists all of it.
- `SonderWorld` keeps `people` as the game added them, which is static data (names, homes, weeks, attraction), so the
  game's reads of it stay. Everything Sonder changes is asked for (`EdgeBetween`, `TierOf`, `GuiltOf`, `SecretsOf`,
  `ProfileOf`, `KnowPlayer()`), and an edge is a copy, so a caller reads it again after the world moves.
- Settings stay fields the game sets. They are sent to the engine before any call whose answer depends on them; sending
  them changes nothing that happened, so the host type lets a `::` method do it and the game's `::` callers keep
  working.
- For question 3, the Nyx rule namespaces (`SonderEdges`, `SonderLives` and the rest) stay for now as the reference the
  rules test compares the port against; nothing in the game runs them. They go in a later, small PR once Dean is happy
  with the switch.

## Rounds owed, and a budget per frame

Today a move of the clock runs the player's area at once, and an away area lives one round when the player comes back.
In Nox:

1. **Rounds owed per area.** Every area keeps a count of the rounds it owes: parts of the day since it last lived,
   capped at a week, so a long absence can't build an endless queue. A move of the clock adds one round to every area
   with people in it.
2. **The player's area first, at once.** The player's area lives its round at the move of the clock, on the main
   thread, as now, so `lifeEvents` and `firstContacts` are there straight away for the game to show.
3. **Away areas a little each frame.** `World.Step(budgetMilliseconds)` is called once a frame from the game's
   `OnUpdate`. It works through the owed rounds, oldest area first, one round of one area at a time, until the budget
   runs out, and carries on next frame. A round is small (a few hundred pair checks at most), so the budget is
   overshot by at most one round.
4. **Arriving somewhere.** An area the player enters lives up to a few of its owed rounds at once (as many as fit in a
   few milliseconds), so the scene is plausible straight away, and the rest join the queue at the front.

As built in N4 (2026-12-06): the clock doesn't move while rounds are owed (moving it lives them first), so a round
lives with the people who are in its area when it runs, caught up first, and rolls its dice for the part of the day it
stands for. Determinism comes from settling rather than from ordering frames: every member of the host type that reads
or changes people lives whatever is still owed first, so `Step` only does the work early, and a test plays the same
days with no budget, a tiny one and a generous one and reads the same. An area that has lived its owed rounds lives no
extra round when the player comes back; the old one-round-on-return stays for time skipped without living through it
(`SetDayPart`, a loaded save). Lexifera calls `Step` with 1 ms a frame (`LexiferaGame.SONDER_MILLISECONDS_PER_FRAME`)
and keeps for the save what the away rounds touched. Point 4 (an area the player enters lives a few rounds and queues
the rest) became simply "entering lives everything owed": 49 towns' rounds took about 1.3 ms.

The clock binding: `lantern:::time:::Milliseconds()` reads the engine's monotonic clock from Nyx, so the game can time
its own work and the timing tests can measure through the bridge. Sonder's own budget is measured inside Nox.

## The background job

Once rounds are small and owed per area, the away areas move off the main thread:

- Each frame, `Step` hands the away rounds it would have run to one Nox job (`submit`), on a copy of the people they
  touch, and waits for it at the start of the next frame's `Step` (`wait`), then merges what changed. The main thread
  keeps the player's area and everything on screen; the job never touches them, so the two never race.
- What a round in one area changes outside it (a betrayed partner's friends taking sides in another town) comes back
  as a list of changes, merged in a fixed order at the frame boundary.
- With the job, the main thread's own cost each frame is the merge, a fraction of a millisecond; the job's budget can
  be larger (it runs while the frame renders).
- `LANTERN_SONDER_THREADS=0` runs the same work inline, for tests and for comparing.

Status (2026-12-06, N5): built. Nox proto 034b59c lets a job hand back an owner moved into it and allows
`Job<R>?`. `ScriptSonderWorld` (engine/src/host/SonderApi.nox) holds the world as `SonderWorld*!?` and the running job
as `Job<SonderWorld*!>?`. `Step` moves the world into a job that lives owed rounds under the budget and returns it;
every other member reaches the world through `World()`, which waits for the job and takes the world back first, so
what happens is the same as on the main thread (the away-areas test checks this). Lexifera calls `Step` last in
`OnUpdate` (`LiveAwayAtFrameEnd`), so the job runs while the engine draws the frame. `SetBackground(false)` or
`LANTERN_SONDER_THREADS=0` runs it inline; the debug value `Lexifera/SonderBackground` shows jobs started and time
waited. Building it needs a nox from proto at or after 034b59c (in `proto-latest` since 2026-12-07).

N5b (2026-12-07): asking who is where, what they are doing and who is in the world no longer lives owed rounds first,
since those rounds can't change it. Lexifera keeps what the player's own area lived when time passes only once the away
rounds are done (`livesPending`, kept at once before time passes again, before a date or a confession clears the events, on a change of area, leaving the slot or quitting; what away rounds lived is kept once they are all done), and its debug values
about how people feel wait for that too. So after time passes the job lives the away rounds over the next frames, with
8 ms a frame (1 ms inline), instead of the main thread living them all at once. Test
sonder-away-rounds-run-on-a-background-job-in-the-running-game checks the job runs and the game ends up as it does
inline.

## Determinism

Sonder has no random numbers today: every roll is a hash of the people, the part of the day and a salt, so the same
start gives the same world. The Nox port keeps that, and adds rules so the job doesn't change it:

- Rounds always run in the same order (oldest area first, then area id), whatever the frame rate.
- An area's rounds run in order, and the job's changes merge in area order.
- A test plays the same days with the job on and off, and with different budgets, and compares every edge.
- While both versions exist (until the bridge lands), a differential test runs the Nyx and Nox versions over the same
  made-up town and compares every edge after each part of the day.

## Timing

Baseline (Nyx, four-core cloud machine): a part of the day in a 300-person town about 4.4 ms; a thousand townsfolk
with twenty in the player's area about 4.5 ms; a day-late arrival about 0.5 ms. Budget 8 ms. The Nox port keeps the
same timing test, with the same budget at first, and prints its numbers next to the old ones in each PR. New tests:

- `Step` with a 1 ms budget never takes longer than the budget plus one round.
- A town left for three days has lived all its owed rounds within a few seconds of frames.
- The job on and off give the same world.

## Slices

Each is a story on the board, a small PR, measured against 4.4 ms.

| Story | What | Game changes |
| --- | --- | --- |
| N0 | This plan, the epic, the stories and the questions | none |
| N1 | The clock binding, and the plain types and rules ported to Nox (calendar, flags, personality, languages, edges, edge mutation, attraction, schedules), with Nox tests | none |
| N2 | `SonderWorld` and `SonderLives` ported (the rounds), a differential test against the Nyx version, and the timing test in Nox | none |
| N3 | The bridge: `SonderApi.nox`, the Nyx facade, the game switched over, Sonder's Nyx tests moved to the bridge (the Nyx rules stay as the port's reference for now) | relationships and world-people use the facade |
| N4 | Rounds owed per area, a capped queue, `Step` with a per-frame budget, several rounds on arrival | `OnUpdate` calls `Step` |
| N5 | The background job for away areas, merging at the frame boundary, job on and off compared | none beyond N4 |
| N6 | Only if measuring says so: people by index instead of by id, cached attraction weights | none |

N1 and N2 add code nothing uses yet, so they are safe to merge while other threads work on the game. N3 is the one
that touches the game, and only `game/relationships.nyx`, `game/world-people.nyx` and the debug line in `main.nyx`.

## Questions for Dean

On the cards, each with a recommendation the build takes provisionally:

1. Sonder as an engine system, `lantern:::sonder` in `engine/src/sonder/`, rather than Nox inside the game folder.
   Recommended: engine, since it is content-neutral and meant to be reused.
2. Host type now, Noctis later (above). Recommended: host type now.
3. The Nyx version goes once the bridge lands (N3), and rules are tuned in Nox from then on. Recommended: remove it, so
   there is one source of truth; the Nox files read almost the same.
4. The cap on owed rounds: one week. Recommended: a week.
5. The main thread's budget per frame for away areas before the job lands: 1 ms. Recommended: 1 ms.
6. Names that only say who or where become interned numbers inside Nox. Recommended: yes.
