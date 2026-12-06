# Moving Lexifera to true 3D: what breaks, what survives, and a way there

Dean asked (2026-12-06) whether Lexifera can move from its top-down 2.5D tile world to true 3D, swapping tiles for
Lantern's terrain, and whether that breaks more than he expects. This is a feasibility and impact assessment. Nothing in
the game changes with it. The provisional decisions it proposes are D-495 to D-500 in `docs/decisions.md`, and the epic
is `lexifera-true-3d-world` on the lantern board.

## The short answer

Yes, it can move, and the picture side breaks **less** than it sounds: Lexifera already draws a real 3D world. Every
tile is lit, shadowed, inked and cut away by Lantern's renderer; people, monsters, houses and hills are 3D shapes; the
ground already has heights, slopes and stairs. What makes it read as 2.5D is three choices, not the renderer:

1. **The camera** is fixed, high and looking north (`world/follow-camera.nyx`: 11 m up, 8 m back, never turns).
2. **Movement** is locked to the grid: one tile per step, four directions (`world/grid-walker.nyx`).
3. **The world** is built tile by tile from ASCII tile maps (`world/area-scene.nyx` over `contract/tile-map.nyx`).

What breaks **more** than expected is the third and second: the tile is not just how the world looks, it is the
**unit of the whole game's logic and content**. Encounters roll per step, trainers see along a row, you talk to the
tile you face, exits, gates, pickups and swim spots are tiles, people walk tile routes and block tiles, the save stores
a tile, ~1,030 map characters and every Sonder spot are tile positions, 23 of the 129 Lexifera tests walk the player tile
by tile, and the 164 maps are written by Python generators as rows of symbols. Throwing the tiles away means rewriting
most of that. Keeping the tiles as the game's logic and *generating* the 3D world from them avoids almost all of it.

So the recommendation is: **keep the tile map as the source of truth, generate terrain and scenery from it, and move to
true 3D in separable steps (camera, ground, movement), in region 1 only.** Dean's direction (2026-12-06) is to get the
start of the game right first and let later areas break while he settles the design, so every slice below changes the 18
maps of region 1 (Maplebrook to the first Shadow town: `ahornbach`, `feldweg`, `lindenstadt`, `wiesenpfad`, `dunkelwald`,
`steinburg` and their 12 interiors; about 9,900 tiles and 105 characters) and leaves regions 2 to 12 on tiles until he is
happy with region 1.

Three things are genuinely new costs whichever way it goes, and are the real "more than expected":

- **Scale.** The maps are drawn at top-down RPG scale: 1 m tiles, one-tile lanes between hedges, houses three or four
  tiles wide, a whole town about 50 m across. Seen from behind the player's shoulder that reads as a model railway, and a
  follow camera has no room in one-tile lanes or 8 by 10 m rooms. Either the generated world is scaled up (and walks get
  longer and emptier) or the camera stays high in tight places.
- **What you can now see.** Top-down shows about 20 by 15 m. A camera that looks at the horizon sees the whole area and
  the void past its edge: areas need far scenery, fog or streaming between neighbouring areas, and many more entities in
  view, on a Steam Deck too.
- **Art.** Primitive-built trees, houses and people look right from above and toy-like at eye level. True 3D pushes
  towards modelled pieces (Silhouettes), which is the largest open-ended cost and Dean's call.

## Dean's answers so far

- **True 3D** is a turnable camera with free movement, like modern Pokémon or Persona (D-501). So free movement (V3)
  and a new navigation system for NPCs (V4) are in, not a lower camera over grid steps.
- **No random encounters** (D-502): the player talks to people they can see in the overworld. Region 1's tall grass
  stops rolling tables; the encounter costs listed under free movement below shrink to that.
- **Open world**: asked; region 1's outdoor areas joined as one world is the plan (D-500).

## V0: what region 1 measured (2026-12-06)

Scene entities each area builds (`Lexifera/SceneEntities`, one per ground slab, piece, wall run and building part), and
the people standing in it, on the German pack:

| Area | Size (tiles) | Entities | People |
| --- | --- | --- | --- |
| Ahornbach (Maplebrook) | 24 by 20 | 654 | 3 |
| Feldweg | 20 by 40 | 1,622 | 14 |
| Lindenstadt | 40 by 36 | 1,023 | 13 |
| Wiesenpfad | 31 by 54 | 3,732 | 17 |
| Dunkelwald | 48 by 56 | 6,988 | 22 |
| Steinburg | 40 by 36 | 1,403 | 9 |
| The 12 interiors | 8 by 10 to 16 by 11 | 81 to 158 each | 1 to 5 |

- The six outdoor areas hold about 15,400 entities between them, so an open region 1 (D-500) can't simply build all of
  them: streaming by distance, and merging or instancing the per-tile pieces (Dunkelwald is almost 7,000 trees, tufts and
  slabs), come before it.
- The follow camera sees to the far edge of every outdoor area, so in Dunkelwald and Wiesenpfad most of those entities are
  now on screen at once, where the overhead view showed a few hundred. That is the first place to read frame time.
- Frame time can't be measured here: the cloud renders on lavapipe, a CPU rasteriser, at a few frames a second whatever
  the scene. On a Mac, `LEXIFERA_SHOWCASE=area:dunkelwald:31:51 LANTERN_DEBUG_HUD=1 LANTERN_VSYNC=0 mist run lexifera`
  starts in the worst case with the frame page on the HUD (F1).
- Scale: `LEXIFERA_PREVIEW_WORLD_SCALE=150` or `200` draws the player and people smaller to show the world as if it were
  1.5 or 2 times bigger (screenshots in project files `true-3d/v0-v1/`). At 1 m a tile the houses read as sheds next to the
  player and lanes are one person wide; at 1.5 m the town reads like a village; at 2 m it reads right for a follow camera
  but every walk takes twice as long. Dean's call (D-498).
- Two things the screenshots show that V1 doesn't fix: the void past each area's edge (sky where the next area should be,
  V5), and the camera passing through roofs and trees when turned towards them, where the cutaway opens a large hole
  (camera collision needs the generated ground's colliders, V2/V3).

## How the game uses tiles today

| Area | Where | Tile dependence |
| --- | --- | --- |
| Map data | `contract/tile-map.nyx`, `content/packs/*/maps/*.calamus` | 164 German maps, 111,000 tiles in all, average 677 tiles (about 26 by 26 m), largest 58 by 50. Rows of symbols, a legend (kind, piece, colour, needs), `heights` rows (0.25 m levels), characters with x/z, routes, pickups, signs, buildings with floors, exits with `toX`/`toZ`. |
| Generators | `/mnt/project-files/collector/tools/` (`german_maps.py`, `german_terrain.py`, `german_city.py`, ... 74 files), `tools/lay-out-world-map.py` | Write the maps as tile rows and heights. Not in the repo. |
| Scene build | `world/area-scene.nyx`, `world/shapes.nyx`, `world/terrain.nyx` | Ground slabs per run of tiles, a piece per tile, terrace columns, slope wedges, corner pieces, stair flights, buildings over wall tiles. All in Nyx, all in the "area" group. |
| Movement | `world/grid-walker.nyx`, `modes/explore-mode.nyx` | One tile per step (0.2 s), stick reduced to the stronger axis, `IsWalkable` checks people, terrain step and tile kind. |
| Arrival rules | `ExploreMode.Arrive` | Exits, encounter rolls in tall grass, pickups, field skills (`needs`), trainer checks, all on arriving at a tile. |
| People | `world/people.nyx` | Tile positions, tile routes, occupancy (nobody walks through anyone), trainer sight along a row or column up to a wall. |
| Interaction | `ExploreMode.Interact` | The four neighbouring tiles, the faced one first: people, signs, gates, wells, ramps. |
| Sonder | `sonder/`, `game/world-people.nyx`, `contract/person-task.nyx` | Content-neutral; a person's `spot` is a map character id, whose tile is where they stand. Untouched by geometry. |
| Save | `progress/save-file.nyx` | `tileX`, `tileZ`, `healX`, `healZ`. |
| Camera and cutaway | `world/follow-camera.nyx` | Fixed angle; the cutaway (D-373, D-398) opens a 2 m hole at the player's chest when a marked draw crosses the sight line. |
| Memory vault | `game/memory-vault.nyx` | Builds floor maps at run time as tile rows from templates. |
| Battles and conversations | `world/battle-arena.nyx`, `world/battle-backdrops.nyx`, `modes/battle-mode.nyx` | Their own arena group and backdrop; they read where the fight started, not the grid. |
| Journey map | `game/journey-map.nyx`, `modes/map-mode.nyx` | A laid-out graph of areas, not tiles. |
| Tests | `engine/tests/lexifera/`, `engine/tests/support/lexifera/LexiferaRig.nox` | 23 tests drive the player with `StepOnce`/`StepUntilTile` and read `Lexifera/Tile`; 26 start from a showcase at a tile; one screenshot test (`ground-tiles-show-no-seams-as-the-camera-moves`) is about tile seams. |

## What Lantern already offers

- **Terrain** (`engine/src/world/terrain/`, `docs/terrain.md`): a square heightfield up to 257 by 257 vertices, one smooth
  mesh, static collision, noise, erosion and brushes, sculpting in the editor. It is a world-file entity (`kind:
  terrain`); there is no Nyx call to make one at run time. One mesh per terrain, chunks ready but not used. One material,
  no painted layers.
- **Free movement**: `lantern:::physics:::CharacterController` (walk, run, steps, slopes, ledges), used by the
  platformer's player.
- **Navigation**: a graph of the static collision world with A* (`docs/navigation.md`), used by the platformer's partner.
- **Camera**: the platformer's follow rig, director, volumes and shots (`docs/camera.md`), all Nyx in the platformer.
- **Level streaming** of rooms in a world file (`docs/level-streaming.md`), first slice.
- **Silhouettes**: reusable Calamus entities resolved into world files (`docs/silhouettes.md`). The editor places them
  but doesn't save them yet.
- **Baking**: the engine bakes `content/` Calamus into `assets/content.json`; the shipped game reads only baked data
  (the asset rule, 2026-11-18). A generated terrain has to follow the same rule.

## What breaks, by step

### Camera only (grid kept)

- "Up is north" goes: the stick has to be read relative to the camera and snapped to the nearest grid direction, which
  feels odd at 45 degrees. Every hint that says "north of" stays true but stops matching the screen.
- The cutaway was tuned for a high camera. A low camera hits walls, hedges and roofs constantly; it wants camera
  collision (the platformer's) more than a cut.
- The view reaches the area's edge. Each area needs a skirt of far scenery or fog, and the void outside the map shows.
- Interiors are 8 by 10 m boxes: a low camera doesn't fit. A per-area camera (`look.camera`: overhead or follow) is the
  cheap answer.
- Screenshot tests and every showcase screenshot change.

### Ground (tiles kept as logic, terrain generated)

- Heights are already per tile at 0.25 m, and `terrain.nyx` already raises corners to meet higher neighbours, so a
  heightfield at tile corners is a direct translation. Smooth shading changes the terraced look.
- Cliffs, ledges and stairs are vertical. A heightfield smears them into steep slopes, so cliffs, ledges and stairs stay
  as pieces on top of the terrain, and walls need colliders.
- Terrain has one material: today the ground is tinted per run of tiles (paths, lawns, sand, snow). Painted layers or a
  per-vertex colour are an engine card.
- Water is a flat piece per tile; it stays a piece.
- Baking: terrains have to be made from the maps at bake time (a world file per area, or a baked heights block in
  `content.json`) and drawn with a new runtime call. Either is engine work.

### Free movement (tiles kept as logic)

- `GridWalker` becomes a character controller. The player's tile is the tile under their feet, and every tile rule
  fires on **entering** a tile, so `Arrive` survives nearly whole.
- Encounters per step become per tile entered. Running through grass rolls about as often; standing still never rolls.
- Interaction becomes "the nearest thing within reach in front", with the faced tile as a fallback.
- Blocking: walls, water without the skill, closed gates and ledges become colliders or soft walls rebuilt when a gate
  opens or a skill is learnt. Today `IsWalkable` decides it per step.
- People: either keep them on tiles (they slide between tile centres, which looks fine from a distance) or put them on
  the navigation graph. Occupancy ("nobody walks through anyone") becomes capsule avoidance.
- Trainers' sight along a row becomes a cone and a ray.
- The bike and swimming (riding a monster) need their own controller settings.
- Save: a position and yaw alongside the tile (a save format bump). An old save loads at its tile centre.
- Tests: `StepOnce` presses a key for one tile's worth of time. Free movement makes that inexact, so the rig needs
  "walk to tile" (steer at the tile centre until there) and the 23 walking tests move onto it. Tests that only read
  `Lexifera/Tile` keep working.

### Throwing the tiles away (not recommended)

Everything above plus: the content contract, all 164 maps and the generators, the memory vault's floor builder, people
files and Sonder spots by position, every route, sign, pickup and exit coordinate, the map-review habit of diffing
challenges by tile, and a world editor workflow for Lexifera that doesn't exist yet (maps are generated by Python, not
edited). This is the part that would break far more than expected.

## What survives untouched

- Everything off the field: battles and the coming conversations, the guide (team, bag, words, people, map, notes), the
  vault shop, schools, jobs, pen pals, wardrobe, milestones, introductions, the title menu and save slots.
- All of Sonder (content-neutral, ids not positions), the lexicon, the German content, quests and dialogs.
- The UI and the 2D art: the icon atlas, pictures, field sketches and battle backdrops are UI or backdrop art, never
  world sprites, so nothing in them assumes a top-down view.
- The renderer's illustrated look (ink outlines, banded light, hatching, paper tones) works on any geometry, terrain
  included.
- Audio, music and ambience by place.
- The Steam Deck build pipeline; only its frame budget is at risk.

## Can the world be open?

Yes, and region 1 is laid out for it already. Today every area is its own stage: stepping on an exit clears the "area"
group and builds the next map. But exits are paired (an exit's `toX`/`toZ` lands on the tile next to the matching exit in
the other map) and heights already agree across an exit, so each pair fixes where one map sits relative to the next.
Region 1's six outdoor maps (Ahornbach, Feldweg, Lindenstadt, Wiesenpfad, Dunkelwald, Steinburg) form one chain, and
their exit pairs agree to within the one tile an exit steps you in, so they can be placed in one coordinate frame.

What an open region 1 needs (D-500):

- **A world frame.** A bake step places each outdoor map at an offset worked out from its exit pairs and checks that
  no two overlap. Maps are rectangles, so the gaps between them get generated border ground (woods, hills, fields) so
  the edges don't show. The tile logic keeps working per map: the player's area is the map whose tiles they stand on.
- **Streaming.** The scene is built from Nyx per tile, not from a world file, so Lantern's room streaming doesn't apply
  as it is. The game builds a neighbouring area's scenery when the player is near it and clears it when far, spending a
  budget of tiles per frame, with the current area built at once. Terrain makes this cheaper: one ground mesh per area
  instead of slabs per run of tiles.
- **People.** Only areas in range have bodies; Sonder already lives everyone's lives off-screen, so nothing changes
  there. Arriving in an area (for Sonder's catch-up, music, ambience, the area name) happens on crossing its edge rather
  than on a load.
- **What stays a stage.** Interiors and caves keep doors: open-world games still load a house or a dungeon, and their
  small rooms suit an overhead camera. Battles and conversations stay their own scene.
- **Saves** keep area and tile, which still says exactly where the player is.

Later regions are where it gets harder: a city of four quarters, roads that loop back (the hub city), water and caves.
Exit pairs there may disagree or overlap once laid flat, and the generators would need to place maps in one frame from the
start. That is for after region 1, region by region.

## A way there

Recommended shape (D-495): the tile map stays the game's map. A generator turns each map into its 3D form at bake time:
a terrain from the heights, pieces for cliffs, stairs, water and buildings, and colliders for what blocks. The logic
keeps asking the tile map.

Region 1 first (D-496). Each area says which view it uses (a `view` on its look, or a list of 3D areas), and only
region 1's 18 maps are switched. Regions 2 to 12 keep the tile view as it is today. They are allowed to break while
region 1 settles: where a slice breaks them, the breakage is written on the card that will move them, and a later-region
test that breaks is skipped with that card's key rather than patched. Once Dean is happy with region 1, the same steps
are pushed out region by region, and the old tile drawing goes last.

### Slices

Each slice is small, touches region 1 only, and ends with screenshots in the thread and `mist run test` green. Ahornbach
and its house come first, then Feldweg (tall grass, a trainer), then the rest of the region.

| Slice | What | Why first | Rough size |
| --- | --- | --- | --- |
| V0 | **Measure region 1.** Entities and draws for its 18 areas, frame time of Dunkelwald (56 by 48, the biggest) with the camera pulled back to see all of it, on lavapipe; screenshots of Ahornbach at 1 m, 1.5 m and 2 m a tile. | Answers the performance and scale questions before any build. | Small |
| V1 | **Camera.** A follow camera (the platformer's rig, ported to Lexifera) for region 1's outdoor areas, camera-relative grid steps, interiors staying overhead, camera collision, the cutaway kept for what's still in the way. | Cheapest way for Dean to feel "true 3D" with nothing else changed. | Medium |
| V2 | **Terrain from tiles.** A bake step that writes region 1's heights as terrains (engine card: make a terrain at run time from a baked heights block, plus vertex colour or a splat so tiles keep their tints). Cliffs, stairs and water stay pieces. | The ground Dean asked for, with the logic untouched. | Medium, engine work |
| V3 | **Free movement.** The character controller on the generated colliders in region 1; tile = under the feet; rules on entering a tile; reach-and-face interaction; save position plus tile; test rig "walk to tile". | The largest logic change, done once the look is settled. | Large |
| V4 | **People in 3D.** Region 1's people slide between tiles or walk the navigation graph; sight cones; avoidance. | Needs V3's colliders. | Medium |
| V5 | **Open region 1.** Lay region 1's six outdoor maps out in one world frame from their exit pairs, fill the gaps between their rectangles with generated border ground, and stream neighbouring areas' scenery in and out by distance, so walking from Maplebrook to Steinburg has no loading stop. Interiors and caves stay behind doors. | Needed once the camera sees the horizon, and it is what makes the world open. | Medium to large |
| V6 | **Art.** Modelled pieces as Silhouettes for the pieces region 1 shows most (trees, houses, fences, people), baked into what the game reads. | Open-ended; Dean's call how far. | Open |
| R2..R12 | **Roll out** region by region once Dean signs off region 1, generator changes for scale included; the tile drawing goes after the last. | Only after region 1 is settled. | Mechanical per region |

V1 alone could be in Dean's hands quickly. V0 and V1 together answer most of the open questions below.

## Risks

- **60 fps.** Today the camera sees a few hundred tiles; a horizon camera sees the whole area plus its skirt. Per-tile
  pieces (trees, flowers, tufts) are one entity each, and the largest areas have about 2,900 tiles. Instancing or merging
  per area may be needed. The Steam Deck (1280 by 800, a weaker GPU) is the real budget. The CPU side is already
  pressed: Sonder's day-part work runs in the Nyx interpreter (8 ms budget), and a controller, sight cones and people
  avoidance add per-frame Nyx work. V0 measures this first.
- **Art style.** The illustrated look holds up in 3D, but primitives at eye level look like toys. The camera could stay
  fairly high (a three-quarter view) to keep the board-game charm and hide the gap.
- **Scale.** 1 m tiles are too small for a shoulder camera. Scaling the generated world keeps the logic but makes every
  walk longer; making maps bigger means regenerating content and its review.
- **Tests.** Free movement makes walking tests timing-dependent unless the rig steers to tile centres. Screenshot tests
  need new references.
- **Two views at once.** Region 1 on the new view and the rest on the old one means two code paths in `explore-mode` and
  the scene build until roll-out ends. Breakage in later regions is allowed but has to be written down, or it is
  forgotten by the time they move.
- **Content pipeline.** The generators live in project files, not the repo; the terrain bake has to fit beside them,
  and maps keep being made and changed by other threads while this runs.
- **Terrain gaps.** One mesh and one material per terrain, no runtime creation from Nyx, no painted layers (engine cards
  in `terrain-generate-sculpt-and-walk-on-heightmap-ground`).

## Open questions for Dean

1. What does "true 3D" mean for you: a camera you turn and free analogue movement (a third-person adventure), or a lower,
   turning camera over the same grid movement (a 3D-looking RPG)? The answer decides whether V3 and V4 happen at all.
2. Should the camera be a shoulder camera, a high three-quarter follow, or player-orbited? Fixed or turnable?
3. Is it fine to keep tile maps as the source and generate the 3D world (recommended), or do you want to author areas
   in the world editor with sculpted terrain?
4. Scale: grow the generated world (1.5 to 2 m a tile), redraw the maps bigger, or keep the camera high enough that
   1 m works?
5. Open world: should region 1's outdoor areas become one continuous world (recommended, D-500), and should interiors and caves stay behind doors?
6. Interiors: keep them overhead, or make them true 3D too?
7. How far should the art go: keep primitives with the ink look, or modelled pieces (who makes them)?
8. Is there a hard floor for the Steam Deck (60 fps at 1280 by 800)?
9. In region 1, should the old tile view stay reachable behind a setting for comparison, or go as soon as an area moves?
10. Should tall-grass encounters stay per tile entered once movement is free, or become time or distance in grass?
