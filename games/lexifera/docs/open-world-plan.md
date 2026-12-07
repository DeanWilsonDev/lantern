# Region 1 as one open world

Dean (playtest, 2026-12-06): the first area still moves between scenes. It should be one whole open world, and
Deutschland a new, larger open world of its own.

Why it still loads: the true-3D work (V0 to V4) made each area 3D, with terrain, the orbit camera and free walking, but
the open-world story (V5, D-500) was never built. Stepping on an exit still clears the scene and builds the next map.

Decisions: D-580 to D-582 in `docs/decisions.md`. Board: story V5 under `lexifera-true-3d-world/region-1-in-true-3d`,
tasks V5a to V5e. Interiors are a separate feature (`interiors-in-the-open-world`, D-569 to D-572); this plan owns the
outdoors and builds on it.

## How it works

- An outdoor area names its world (`Area.worldId`, "home" for region 1). Building any area of the world, or an interior
  inside one, builds the whole world as one map.
- `world/world-layout.nyx` places each area's map by the exit pair that joins it to one already placed. Exits between
  areas of the world become path; squares no map covers are woods.
- The area is still where the player stands: the map holding their square (`TileMap.parts`), or an interior inside it.
  Walking over an area's edge changes the area without a load, the way walking through a doorway does.
- Saves, Sonder schedules, showcases (`area:feldweg:9:30`), pickup and cleared flags all keep each area's own squares.

## Region 1's layout

The six outdoor maps chain north from Maplebrook: the Field Lane, Lindentown, the Meadow Path, Darkwood and Steinburg,
each joined by one exit pair whose ground levels agree. Laid out, the world is about 53 by 252 squares with no overlaps.

## Slices

| Task | What | State |
| --- | --- | --- |
| V5a | Maplebrook and the Field Lane in one world, built at once | PR #490 |
| V5c | Stream scenery by distance with a per-frame budget (D-581) | PR #490 |
| V5b | Lindentown, the Meadow Path, Darkwood and Steinburg join, sparse woods between; ground and people stream too (D-581, D-582) | Built, after #490 |
| V5d | Gentle crossings: the look blends over 2.5 s (D-599); music already crossfades, the area's name already shows | PR #490 |
| V5e | Deutschland as its own, larger world | After Dean signs off region 1 |

## Known limits

- A crossing between two areas now costs about 3 ms in CrossInto and about one frame (16 ms) over the whole step on lavapipe, measured after the streaming changes; the 60 to 90 ms seen in V5a is gone.
- Entering region 1 from elsewhere (a new game, a load, a building door that still loads) lays the whole world out again,
  about 0.5 s, and loads its heights, about 1 s; the ground terrain is made once a session.
- While the ground streams in after arriving, a frame costs about 5 ms more on lavapipe, for a few seconds.
- People past 40 squares stand still until the player comes near.

## Baked worlds (faster tests C2, D-624)

Each open world's ground is baked into `assets/worlds/<world id>.bake` (`world/world-bake.nyx`). After changing any map,
area or map extras of a world, or the code that lays out the world or draws its ground, run
`LANTERN_UPDATE_BAKED_CONTENT=1 engine/tools/run-one-test.sh the-committed-baked-worlds-match-the-content` and commit the
new bake. Until then the game ignores the stale bake and works the ground out as before.
