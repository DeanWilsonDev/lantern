# Region 1 as one open world

Dean (playtest, 2026-12-06): the first area still moves between scenes. It should be one whole open world, and
Deutschland a new, larger open world of its own.

Why it still loads: the true-3D work (V0 to V4) made each area 3D, with terrain, the orbit camera and free walking, but
the open-world story (V5, D-500) was never built. Stepping on an exit still clears the scene and builds the next map.

Decisions: D-573 to D-575 in `docs/decisions.md`. Board: story V5 under `lexifera-true-3d-world/region-1-in-true-3d`,
tasks V5a to V5e. Interiors are a separate feature (`interiors-in-the-open-world`, D-568 to D-571); this plan owns the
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
| V5a | Maplebrook and the Field Lane in one world, built at once | This PR |
| V5c | Stream scenery by distance with a per-frame budget (D-574) | Next |
| V5b | Lindentown, the Meadow Path, Darkwood and Steinburg join, sparse woods between (D-575) | After V5c |
| V5d | Gentle crossings: look and music blend, the area's name shows | Later |
| V5e | Deutschland as its own, larger world | After Dean signs off region 1 |

## Known limits of the first slice

- Crossing switches the sky, fog and music at once (V5d).
- Lindentown is still behind a load at the Field Lane's north end.
- The world map is built whole each time a scene is built (a load from elsewhere, a storey change); fine for two maps,
  part of V5c's work for six.
