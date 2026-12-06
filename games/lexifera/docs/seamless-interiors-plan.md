# Interiors in the open world: assessment and plan

Dean (2026-12-06): interiors shouldn't be separate top-down scenes. They should be third person, in the same open-world
scene as the outdoors, and only loaded when the player gets close to the building.

This is the plan for that. Its decisions are D-569 to D-572 in `docs/decisions.md` (provisional). The board feature is
`lexifera-true-3d-world/interiors-in-the-open-world` (stories I0 to I6). Region 1 (Maplebrook) comes first; later regions
may break meanwhile.

## How interiors work today

- **An interior is an area of its own.** Each has an `Area` file and a `TileMap` with `indoors: true` (109 of the pack's
  maps). A house in the outdoor map is a `MapBuilding` box over wall tiles, and its door is an exit tile in front of it.
  Stepping on the exit calls `LexiferaGame.EnterArea`, which clears the whole "area" shape group and builds the other map
  from scratch: a load, a snap of the camera, a new set of people.
- **Interiors don't fit their houses.** Maplebrook's house is 5 by 3 squares from outside, but its kitchen is 10 by 8 and
  the bedroom "upstairs" another 8 by 7. Laid into the world as they are, they would poke out through the walls and into
  the street. Every interior has this problem: they were drawn for an overhead camera, as rooms of whatever size suited.
- **The camera** already follows the player indoors (D-568, PR #483: low walls with a dark cap, the camera tilted higher).
  That is still a separate scene, entered through a load.
- **What names an area:** the save (`currentAreaId`, `tileX`, `tileZ`, `healAreaId`), the pack's `wakeAreaId`, Sonder's
  schedules (a task names an area and a spot), the world people (`ahornbach-home/mama`), social profiles (`areaId`),
  showcases and tests (`area:ahornbach-home:4:5`, `meet:ahornbach-home:3`), music and ambience (indoors plays room tone),
  the time-of-day look (interiors keep their own look), the bike (no riding indoors) and flags such as `cleared:<area>:x:z`.
- **What the tile is the unit of:** walking, walls, signs, people's spots, the desk and the bed are all tiles of one map.

## The approach (D-569): interiors are laid into their host map, and stay areas

Keep every interior as its own area and map file, so authoring, saves, Sonder and tests keep their names, and add one
thing: an interior's area names the area its building stands in, the square its north-west corner goes on, and its storey.

```
* hostAreaId : "ahornbach"
* hostX : 2
* hostZ : 2
* hostFloor : 1
```

- **One scene.** When the game builds the host area, it lays each of its interiors' tiles into the host's grid at (x, z)
  (`world/interior-layout.nyx`). Its legend symbols are renamed so they can't clash, its people, signs, displays and
  pickups move with it, and its floor takes the host's ground level. Doors between the host and its interiors, or between
  two interiors of the same host, stop being exits: they become doorways, ordinary floor.
- **Interiors stay areas.** The area the player is in is the innermost interior whose rectangle holds their square, else
  the host. Crossing a doorway changes it without a load: the game records the new area, tells Sonder they arrived, and
  switches the look, the music and the camera tilt. The save keeps the area and the square *within that area's own map*, so
  old saves, the wake area, Sonder's schedules and every `area:ahornbach-home:x:z` keep meaning what they meant.
- **Entering an interior from elsewhere** (a save, waking up, a showcase, a dialog that moves you) builds its host and puts
  the player at the interior's square inside it.
- **The building outside** is still the `MapBuilding` box. It hides while the player is inside one of its interiors, so the
  rooms show with their low walls (D-568's look). Its door is drawn where the interior's front doorway is.

The other way, joining interiors into the outdoor map files by hand or in the generators, was rejected: every interior
would lose its own file, the editor would have one huge map to work on, and every area name in saves, Sonder and tests
would need rewriting.

## Interiors are redrawn to fit their buildings (D-570)

An interior laid into the world has to be the building's size: its outer walls are the building's walls. So each interior
is redrawn at its building's footprint, and buildings grow where the rooms need it. At the follow view's scale one square is
two metres, so a 3 by 3 square room is about 6 by 6 metres, a fair kitchen. Content check refuses an interior that doesn't
fit its building, or one that overlaps another (except along a shared wall and doorway); that check comes with I3.

## Loading by distance (D-571)

The interior's tiles (walls, floor, people's spots) are always part of the host map: they are cheap, and walking and
Sonder need them. Its *pieces* (furniture, low walls, floor boards, keepsakes) are built into a shape group of their own
when the player comes within `NEAR` squares of its building (6), and cleared when they go beyond `FAR` (10), so a town's
houses don't all hold their furniture at once. Inside the closed building box nothing of it shows anyway. People who are at
home stand there as they do now: Sonder decides who, the scene only draws them.

The first slice builds a nearby interior at once (a house is a few dozen shapes). I2 spends a per-frame budget of tiles
instead, once a town has interiors big enough to hitch.

## Storeys (D-572)

The tile map has one floor per square, so an upstairs can't sit over a downstairs in the same grid. Dean chose (2026-12-06)
to keep the bedroom upstairs, so storeys come in the first slice:

- An upper storey is an interior with `hostFloor` 1 (or more), laid at the same squares as the ground floor below it.
- Only the storey the player is on is laid in. An exit between storeys becomes a staircase square; arriving on it lays
  the other storey over the building's squares (or takes it away), rebuilds that building's rooms and people, and moves
  the area, all without building the scene again.
- The upper storey's squares are raised by a storey's height (`Terrain.Lift`), after the ground terrain is baked, so the
  player, people and furniture stand on the upper floor. Under it, the floor below shows as one solid block, the way a
  cutaway drawing shows the floor you aren't on.
- Maplebrook's house: the kitchen on the ground floor, the bedroom over it, a staircase in the kitchen's corner.

## Doors and walls

- A doorway is a floor square in a wall. The building box hides when you step on it, and shows again when you step out.
  A door that swings open is for I5.
- Walls are whole squares (two metres thick at this scale). It reads as a cutaway drawing with the dark wall caps; thin
  walls along square edges, and doors in them, are I5.

## Camera, roof and walls

- Outside, the building is the closed box with its roof, as now. Inside, the box and roof hide, the room's walls are low
  with a dark cap, and the camera eases to the indoor tilt (D-568's numbers), and back out again on leaving.
- The cutaway that keeps the player visible behind buildings still works on the box outside.

## People and Sonder

Nothing changes in Sonder. Mum is still `ahornbach-home/mama`; her schedule names her area and spot as before. People in
the host and in its interiors are built together, each keyed by the area they stand in, so a person at home is drawn in
their room, and a person out is in the street.

## Saves and flags

Saves keep `currentAreaId` with the square in that area's own map, so no save format change is needed and existing saves
load into the right room. A save made in the old, bigger bedroom may name a square that is now a wall or outside the new
room: `EnterArea` already falls back to the map's spawn square for that.

## Cost and risk

| Part | Cost | Risk |
| --- | --- | --- |
| Laying interiors into the host map, area-by-square tracking, doorways | Small to medium | Code that reads `map.indoors` or `area.id` meaning "the scene" vs "where the player stands"; each use is checked |
| Redrawing interiors to fit their buildings | Small per house, large over 109 maps | Tests that name interior squares change with each redraw |
| Storeys | Medium | The terrain, walker and camera all assume one ground level per square |
| Thin walls and doors | Medium to large | Walls stop being tiles; collision and the cutaway change |
| Sternheim's interiors | Medium | Flats upstairs need storeys first |

## Slices

| Story | What | Size |
| --- | --- | --- |
| I0 | This plan, its decisions and the board. | Docs |
| I1 | **The player's house in Maplebrook.** Interiors laid into a host map; Maplebrook's house grows to 9 by 5; the kitchen and the bedroom upstairs are redrawn to fit, joined by a staircase; doorways; the area follows the square; the house box hides inside; furniture built near the house and cleared when far. Tests that name the house's squares move to the new rooms. | Medium |
| I2 | Loading by distance with a per-frame budget, for towns full of interiors. | Small |
| I3 | Maplebrook's other interiors (the lab, the neighbour's), then region 1's towns. | Medium |
| I4 | Storeys beyond the first slice: several upper floors, flats over shops, the camera and people on stairs. | Medium |
| I5 | Thin walls and doorways. | Medium to large |
| I6 | Sternheim's interiors (WG, platform hall) inside their buildings, after I4. | Medium |
