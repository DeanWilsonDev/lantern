# Sonder performance: ideas for later

Status: ideas only, nothing built. Dean will playtest Sonder as it is (P7 lives of their own, P8 everyone on the maps)
and then decide which of these are needed, and when. Written 2026-12-06 from Dean's suggestions and the measurements
below.

## Where Sonder stands now

- Sonder is Nyx (`games/lexifera/sonder/`), run by the tree-walking interpreter. A check between two people (attraction,
  temptation, contact likelihood) costs roughly 10 to 40 microseconds.
- Only the player's area is simulated when the clock moves (a part of the day): first meetings between strangers, and
  people's own lives (keeping company, straying, confessing, breaking up). Every other area sleeps. A person there is
  caught up in one step when the player arrives: their feelings fade and their languages grow for the time missed, but
  nothing new happens in their life.
- A town the player comes back to after a day or more lives exactly one round of its own lives on arrival (P8). That is
  far too little for Dean's aim: after hours away, a town should have changed a lot.
- Every map character is a Sonder person now (about a thousand), with a starting web of a few people each.
- Measured on a four-core cloud machine, in the timing test
  (`engine/tests/lexifera/sonder-a-day-part-over-hundreds-of-people-stays-within-its-time-budget`):
  - a part of the day in the 300-person town: about 4.4 ms;
  - a part of the day among a thousand townsfolk, twenty where the player is: about 4.5 ms;
  - coming back to a town a day later (one round): about 0.5 ms.
  - Budgets are 8 ms for both parts of the day.
- Each part of the day happens all at once, in the frame where the clock moves (a class, a date, sleeping), so its cost
  lands in a single frame as a hitch.

## The goal: eventual consistency

The world doesn't have to be up to date everywhere at every moment. It has to be up to date wherever the player looks,
and every town has to keep moving, a little at a time, so that a town the player returns to after hours has lived those
hours. Work goes to whoever needs it most (the player's area first), and no single frame pays for all of it.

## Idea 1: chip away at Sonder in a per-frame time budget

Dean's idea: use the spare time in each frame to simulate a little of Sonder, so the work is spread out instead of
landing all at once.

How Lantern's loop works today (`engine/src/engine/loop/GameLoop.nox`):

- `FixedUpdate` runs at 1/60 s steps (zero, one or several per frame), then `FrameUpdate` and `Render` once each.
- The loop never sleeps between steps. With vsync on, the wait is inside the renderer, which blocks until the display
  refreshes. So there is no idle gap the game can step into, and the spare time isn't something the game can see
  directly.

What works instead is a fixed budget per frame:

1. Sonder keeps a queue of work it owes: rounds of people's own lives for each area, catch-ups for people who are
   behind, first meetings in areas the player isn't in.
2. Every frame, the game gives Sonder a slice of time (say 1 to 2 ms, tuned so frames stay under 16.6 ms) and Sonder
   works through the queue until the slice runs out, then stops and carries on next frame.
3. The player's area always comes first. Away areas are worked in order of how long it's been since they last lived
   (oldest first), so every town keeps moving.
4. At 60 fps that's dozens of small rounds a second in the background.

What it needs:

- An engine function so Nyx can read a monotonic clock (Nox has `monotonicNanoseconds()`; it needs a Lantern binding
  for Nyx, something like `lantern:::time:::Milliseconds()`).
- Sonder work split into small resumable steps: one pair weighed, or one person's moment, rather than a whole part of
  the day in one call. The loops in `MeetStrangers` and `LiveTheirLives` already go pair by pair, so they can keep a
  cursor and resume.
- Each area keeps a count of the rounds it owes: the parts of the day since it last lived, capped (say at a week) so a
  very long absence doesn't build an endless queue.
- The clock moving (a class, sleep) only adds to the queue; the work itself happens over the next frames.

Arriving in an area with rounds still owed: play a few at once so the scene is plausible straight away, and let the
queue finish the rest over the next seconds while the player walks about.

## Idea 2: more than one round for a town that was away

Even before the frame budget, catching up an area on arrival could play several rounds instead of one: as many as fit
in a few milliseconds, then the rest through the queue (idea 1). With the per-area count of rounds owed, the number
simply comes from how long the player was gone.

## Idea 3: a background thread, in Nox

Dean's idea: run Sonder on another thread, and move it into Nox once its rules have settled.

- The Nyx interpreter runs on one thread, so a background thread really means Sonder's simulation core written in Nox.
- Nox already has jobs (`submit(job)` and `wait(handle)`), and Nyx can call Nox through Noctis, so the game's Nyx can
  keep calling Sonder as it does now.
- Natively compiled, the same work should be many times faster than in the interpreter, so even without a thread the
  budget in idea 1 would cover far more.
- Safe split: the main thread owns the player's area (what's on screen, what the player talks to); the job works only
  on away areas, on its own copy of their people, and hands back the changes to merge at a frame boundary. Nothing on
  screen is touched by the job, so the two never race.
- Do it once the rules stop changing week to week, so the Nyx version stays the one that's easy to change while Dean
  tunes it.

## Smaller savings already found

These are in place since P8, and are worth remembering when tuning:

- People with no week are listed by home area instead of being placed for every part of the week.
- Each person weighs at most two strangers a part of the day, starting further along each time, so every pair still
  gets its turn.
- Contact likelihood reads each person's task once per part of the day; attraction goes over a person's preferences
  once instead of four times.
- The game's debug values (published every frame) and the People page read only the people who know the player and the
  named people, never everyone: listing all thousand people every frame cost about 90 ms a frame.

Further ones if needed:

- Cache each person's attraction weights (they only change when a partner's taste shifts).
- Skip pairs that can never matter (two children, or people with no shared language) before any arithmetic.
- Weigh first meetings every other part of the day in large areas.

## Suggested order, if the playtest says it's needed

1. Rounds owed per area, and several rounds on arrival (idea 2).
2. The per-frame budget and queue (idea 1), with the engine clock binding.
3. Sonder's core in Nox on a job (idea 3).

The board has a story for this: `p9-towns-keep-living-while-the-player-is-away-a-little-each-frame` under
`a-sonder-slice-for-lexifera-s-people`.
