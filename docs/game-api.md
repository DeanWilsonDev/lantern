# Game API

Everything a Nyx game can call in the engine. This is the whole seam: game code (Nyx, in
`games/<name>/`) reaches engine code (Nox) only through these host types, and the engine reaches
the game only through the hooks below. The registrations are in `engine/src/host/`, one `*Api.nox`
file per group (`MathApi`, `EngineApi`, `InputApi`, `WorldApi`, `AssetsApi`, `PhysicsApi`, `LightsApi`,
`GraphicsApi`, `SkyApi`, `AtmosphereApi`, `ParticlesApi`, `GameUiApi`, `DebugApi`).

The complete list, with every signature, is the "Signature index" at the end of this page. It is
written from `games/platformer/engine-host-surface.json`, the manifest `nyx check` and the language
server read, and a test (`engine/tests/host/the-engine-api-matches-the-committed-host-surface`) fails
when the registrations and the manifest differ. After adding or changing a call, run the tests with
`LANTERN_UPDATE_HOST_SURFACE=1` to rewrite the manifest, then update this page. The tutorial for using
these calls is `adding-a-level-and-a-mechanic.md`.

Every name the engine gives a script is under `lantern:::`, in a lowercase namespace per group:
`lantern:::input:::IsDown(...)`, `lantern:::world:::Spawn(...)`, `lantern:::math:::Vec3`. Types
keep PascalCase. Tables below write the full path the first time a group's call appears.

Rules that hold for every call:

- **Handles are `i64`.** Entities, meshes and textures are generational handles packed into 64
  bits. A script can't hold a dangling pointer: a stale handle throws `Error:::NotFound`.
- **Vectors are `lantern:::math:::Vec3` and `lantern:::math:::Vec2` values.** Build one with
  braces where the type is known (`spot: lantern:::math:::Vec3 = { x: 1.0f, y: 2.0f };`, or
  `{ y: 1.0f }` as an argument or a return value; missing fields are 0). Writing the path before
  the braces (`lantern:::math:::Vec3 { … }`) isn't supported by Nyx yet. Read and write `x`, `y` and `z` as fields, and get a copy at every
  binding, argument and return. Arithmetic is operators with the vector on the left:
  `a + b`, `a - b`, `v * s`, `v / s` and `-v`.
- **Colours are strings**: `"RRGGBB"` or `"RRGGBBAA"`, with or without `#`.
- **Paths are relative to the assets directory** (`game.json`'s `assets`, or `LANTERN_ASSETS`).
- **Everything a game makes is released on reload and on exit**: entities, meshes, textures,
  materials, music, input definitions and the game's debug values.
- A call that can't do what it was asked throws `Error:::NotFound` (a missing file, entity or
  property) or `Error:::Unknown` (anything else). The hook fails, the engine shows the error with
  the Nyx file and line it came from and the calls that led there, keeps running, and F5 reloads
  the game.

## Hooks

The game's entry file (`game.json`'s `entry`) declares a class deriving `Application` (named by
`application_class`) with `Run :: () -> void { }`. The engine calls these methods on it, and
skips any the class doesn't define.

| Hook | When | Typical work |
|---|---|---|
| `OnStart~: () -> void` | once, after loading | define input, load assets, load the world |
| `OnFixedUpdate~: (dt: f32) -> void` | every fixed step (`dt` = 1/60 s) | the simulation: controllers, platforms, rules |
| `OnUpdate~: (frameSeconds: f32) -> void` | once per display frame | menu state, camera look, timers |
| `OnRender~: (alpha: f32, frameSeconds: f32) -> void` | once per drawn frame | camera, menus, HUD text, debug drawing |
| `OnExit~: () -> void` | before unloading (quit or F5) | save, stop music |

`alpha` blends the last two fixed steps (0..1): use `lantern:::world:::InterpolatedPosition` with it.

The engine keeps two keys for itself: **F5** reloads the game from disk, and **F1** (a click of the gamepad's
left stick) toggles the debug HUD.

## Engine

| Call | |
|---|---|
| `lantern:::engine:::Log(text: string) -> void` | info log, target `game` |
| `lantern:::engine:::Warn(text: string) -> void` | warning log |
| `lantern:::engine:::Quit() -> void` | quit after this frame |
| `lantern:::engine:::Flag(name: string) -> bool` | an environment variable that is set, not empty and not `"0"` (tests override it) |
| `lantern:::engine:::Setting(name: string) -> string` | an environment variable's text, `""` when unset (`LANTERN_LEVEL` is the level the world editor's Play button launched) |
| `lantern:::time:::Milliseconds() -> f64` | milliseconds on the engine's monotonic clock, for timing work; only differences between two readings mean anything |

## Input

The game names its actions, binds devices to them, then asks about actions. Edges are latched
for fixed steps: a press is seen by exactly one fixed step even if a frame runs none.

| Call | |
|---|---|
| `lantern:::input:::DefineButton(name) / DefineAxis(name) / DefineVector(name)` | declare an action |
| `lantern:::input:::BindKey(action, key)` | a key to a button |
| `lantern:::input:::BindMouseButton(action, button)` | `Left`, `Right`, `Middle` |
| `lantern:::input:::BindGamepadButton(action, button)` | `South`, `East`, `West`, `North`, `Back`, `Start`, `LeftStick`, `RightStick`, `LeftShoulder`, `RightShoulder`, `DPadUp`, ... |
| `lantern:::input:::BindGamepadAxisButton(action, axis, threshold)` | an axis past a threshold as a button |
| `lantern:::input:::BindKeyAxis(action, negative, positive)` | two keys to an axis |
| `lantern:::input:::BindGamepadAxis(action, axis, scale)` | `LeftX`, `LeftY`, `RightX`, `RightY`, `LeftTrigger`, `RightTrigger` |
| `lantern:::input:::BindKeys(action, up, down, left, right)` | four keys to a vector |
| `lantern:::input:::BindStick(action, stick, scale)` | `Left` or `Right` stick to a vector |
| `lantern:::input:::BindGamepadButtons(action, up, down, left, right)` | four gamepad buttons (the D-pad) to a vector |
| `lantern:::input:::BindMouseMotion(action, scale)` | mouse motion to a vector |
| `lantern:::input:::IsPressed(action) / IsReleased(action) / IsHeld(action) -> bool` | button state |
| `lantern:::input:::Axis(action) -> f32`, `lantern:::input:::Vector(action) -> Vec2` | analogue state |
| `lantern:::input:::UsingGamepad() -> bool` | whether the last button pressed or stick pushed was on a gamepad, for showing gamepad buttons in hints |

Defining an action twice is a script error (`the action 'jump' is defined twice`), and so is a key, button or axis name the engine doesn't know. Keys are `A`..`Z`, `Digit0`..`Digit9`, `Up`, `Down`, `Left`, `Right`, `Space`, `Enter`,
`Escape`, `Tab`, `Backspace`, `LeftShift`, `LeftControl`, `F1`..`F12` and so on: the names
`engine/src/host/DeviceNames.nox` turns into `lantern:::core:::KeyCode`s. An unknown name is a script error.

## World

| Call | |
|---|---|
| `lantern:::world:::Load(path) -> i32` | spawn a world file's entities, meshes and collision; returns the entity count |
| `lantern:::world:::Clear() -> void` | remove every game entity, the world meshes and all collision |
| `scene_instance` and `scene_socket` entities (world file kinds, not calls) | `Load` expands every `scene_instance` (`scene` property: another world file, relative to this one) into rooms and joins matching `scene_socket` openings; see [`level-streaming.md`](level-streaming.md) |
| `lantern:::world:::RoomCount() -> i32` | how many rooms the loaded level has (entities sharing a `room` property); 0 for a level without rooms. Rooms start unspawned, see [`level-streaming.md`](level-streaming.md) |
| `lantern:::world:::LoadedRoomCount() -> i32`, `RoomIsLoaded(name) -> bool` | how many rooms are completely spawned, and whether one is |
| `lantern:::world:::LoadAllRooms() -> void` | spawn every room (the partner's graph is built from the whole static level) |
| `lantern:::world:::AddStreamFocus(point: Vec3) -> void` | add a point rooms are kept alive around, for the next `StreamRooms` |
| `lantern:::world:::StreamRooms(loadDistance, unloadDistance, urgentDistance, budget: i32) -> i32` | unload rooms past `unloadDistance`, finish rooms within `urgentDistance` at once, load the rest within `loadDistance` nearest first with at most `budget` entities; clears the focus points; returns how many entities it spawned |
| `lantern:::world:::LiveEntityCount() -> i32`, `CollisionTriangleCount() -> i32` | what is alive now: game entities, and live static collision triangles |
| `lantern:::world:::Spawn(name, position: Vec3) -> i64` | an empty entity |
| `lantern:::world:::Despawn(entity)` | |
| `lantern:::world:::Find(name) -> i64` | the first entity with that name; throws `NotFound` |
| `lantern:::world:::FindByKind(kind) -> Array<i64>` | world-file entities of a kind (`gem`, `spawn`, ...) |
| `lantern:::world:::FindByProperty(key) -> Array<i64>` | world-file entities that have a property (`silhouette`, ...) |
| `lantern:::world:::Kind(entity) -> string` | |
| `lantern:::world:::HasProperty(entity, key) -> bool` | |
| `lantern:::world:::NumberProperty / TextProperty / VectorProperty(entity, key)` | world-file properties |
| `lantern:::world:::SetMaterial(material, texture: i64)` | the texture world-file pieces with that material use (set before `Load`) |
| `lantern:::world:::SetMaterialLook(material, texture: i64, tint, metallic: f32, roughness: f32, emissive)` | a material's texture (0 for none), tint, metallic, roughness and emissive colour (hex text); `BakedMaterials:::Register()` calls it for each material Silhouette |
| `lantern:::world:::SetMaterialShader(material, folder, shader, texture0: i64, texture1: i64, texture2: i64, texture3: i64, parameters, options)` | draws the material with the compiled fragment shader `<folder>/<shader>.frag.spv` (or `.msl`), with up to four textures (0 for none) at bindings 4 to 7 and its parameters (`name=value;name=value`, in slot order) starting at the values given; the folder is relative to `assets/`. `options` holds `masked` (its shadow is cut by `<shader>.mask.frag`) and `translucent` (it is see-through), separated by a space, or is empty. `BakedMaterials:::Register()` calls it for each material Silhouette with a material graph |
| `lantern:::world:::SetMaterialParameter(material, name, value: f32) -> bool` | changes one of a graph material's parameters (a `mat_param` node, by its name) for every piece with that material; false when the material has no shader or no parameter by that name |
| `lantern:::world:::SetEntityMaterialParameter(entity: i64, name, value: f32) -> bool` | gives one piece its own value for a graph material's parameter; its other parameters are copied from the material as they stand, and the material's later changes no longer reach it; false when the entity has no graph material or no parameter by that name |
| `lantern:::world:::SetMesh(entity, mesh, tint)`, `SetTexturedMesh(entity, mesh, texture, tint)` | |
| `lantern:::world:::SetTint(entity, tint)`, `SetVisible(entity, visible)`, `IsVisible(entity) -> bool` | |
| `lantern:::world:::SetNormalMap(entity, texture, strength)` | fine surface bumps from a normal map, strength 0 to 4; see `normal-maps.md` |
| `lantern:::world:::SetSurface(entity, metallic, roughness, emissive)` | the entity's material: 0 to 1 metallic and roughness, an "RRGGBB" emissive glow; see `lighting-and-shadows.md` |
| `lantern:::world:::SetWetness(entity, wetness, puddles)` | 0 to 1 each: a wet entity is darker and glossier, and the puddles fraction of its upward-facing surface becomes mirrors; see `wet-surfaces.md` |
| `lantern:::world:::SetGlow(entity, color, strength)` | the entity's emissive light as `color` times `strength`; a strength above 1 is brighter than white, so it blooms. Keeps metallic and roughness |
| `lantern:::world:::SetCutaway(entity, cutaway)` | whether the cutaway may take the entity away where it hides the focus (`docs/cutaway.md`); off by default |
| `lantern:::world:::SetInkWeight(entity, weight)` | how heavy the entity's ink outline is when outlines are on (`docs/ink-outlines.md`): 1 usual, 2 for a figure, 0 none; 0 to 4 |
| `lantern:::world:::FadeIn(entity, seconds)` | the entity's mesh dissolves into view over `seconds` instead of appearing at once (D-640), for scenery streamed in near the player |
| `lantern:::world:::SetCastsShadows(entity, castsShadows)` | whether the entity blocks light |
| `lantern:::world:::SetParent(child, parent)` | transforms become relative to the parent |
| `lantern:::world:::Position(entity) -> Vec3` | local position |
| `lantern:::world:::WorldPosition(entity) -> Vec3` | |
| `lantern:::world:::InterpolatedPosition(entity, alpha) -> Vec3` | for `OnRender` |
| `lantern:::world:::SetPosition(entity, position)` | also moves the entity's collision body, carrying riders |
| `lantern:::world:::Teleport(entity, position)` | moves without interpolating from the old place |
| `lantern:::world:::Yaw(entity) -> f32` | the heading the entity faces, in radians, the same convention as `SetYaw` and `FromYaw` |
| `lantern:::world:::SetYaw(entity, radians)`, `SetScale(entity, scale: Vec3)` | |

World files are made by the editor (the format is `engine/src/world/WorldFile.nox`). The engine builds what's in them;
the game decides what a kind means.

## Assets

| Call | |
|---|---|
| `lantern:::textures:::Load(path) -> i64` | a PNG; throws `NotFound` |
| `lantern:::textures:::Checker(size, cells, first, second) -> i64`, `lantern:::textures:::Solid(color) -> i64` | generated |
| `lantern:::textures:::Bumps(size, cells, steepness) -> i64` | a generated normal map of round bumps; see `normal-maps.md` |
| `lantern:::meshes:::Load(path) -> i64` | a glTF/GLB mesh; throws `NotFound` |
| `lantern:::meshes:::Capsule(radius, halfHeight, segments, rings)`, `Sphere(radius, segments, rings)`, `Cube(size)`, `Gem(radius, height)` | generated, `-> i64` |
| `lantern:::meshes:::BeginTerrain(columns, rows, cellSize)`, `SetTerrainVertex(column, row, height, color)`, `SetTerrainRow(row, runs, heightStep)`, `FinishTerrain() -> Array<i64>` | a terrain a game bakes from its own data at run time: `columns` by `rows` vertices (2 to 257 each) `cellSize` metres apart, vertex (0, 0) at the meshes' origin, each vertex with a height and a colour (`"RRGGBB"`, multiplied by the entity's tint). `FinishTerrain` returns one mesh per chunk of 32 by 32 cells, so the renderer leaves out chunks out of view. Every mesh shares the same origin: spawn each chunk at the same position. `SetTerrainRow` sets a whole row from a baked line, the heights in whole `heightStep`s then `|` then the colours, each a space-separated run of `value` or `value*count` (`"0*3 2|5E9A48*4"`), so a game that baked its ground spends one call a row instead of one a vertex |
| `lantern:::files:::ReadText(path) -> string` | a text file in the assets folder, such as the baked `content.json`; throws `NotFound` |
| `lantern:::files:::Fingerprint(text) -> string` | a 64-bit FNV-1a hash of the text as 16 hex digits, so a bake can record which inputs it was made from |

### Baked content

A game with a `content/` folder keeps its data there as Calamus files (`@version`, `@type`, an optional `@base` and the
starred values that differ from the base). The game never reads Calamus: whenever the engine starts a game from its
folder, and whenever a file under `content/` changes while it runs, it bakes every Calamus file outside
`content/bases/` into `<assets>/content.json` (D-299), which the game reads with `lantern:::files:::ReadText`:

```json
{"format":1,"files":[
{"path":"packs/example/definitions/emberpup","type":"Definition","version":1,"base":"bases/definition","value":{...}}
]}
```

`path` is the file's path under `content/` without `.calamus`, `type`, `version` and `base` come from its header, and
`value` is the file's value with its whole `@base` chain laid under it, so a file states only what differs. The files
are in name order, and the baked file is written only when it changes. A chain deeper than 16 files is reported as a
loop. Commit the baked file with the game, as the shipped game reads only it.

## Physics

| Call | |
|---|---|
| `lantern:::physics:::Raycast(origin, direction, maxDistance) -> lantern:::physics:::RayHit?` | `hit.Distance()`, `hit.Point()`, `hit.Normal()` |
| `lantern:::physics:::SphereCast(radius, origin, motion) -> f32?` | the fraction of `motion` before contact, or null |
| `new lantern:::physics:::CharacterController(radius, height, feet: Vec3)` | a kinematic capsule: walks, jumps, climbs steps, rides platforms |
| `controller.Step(moveDirection: Vec3, jumpPressed, jumpHeld, dt) -> lantern:::physics:::ControllerStep` | one fixed step; `Jumped()`, `Landed()`, `LandingSpeed()`, `HitCeiling()` |
| `controller.Teleport(feet)`, `FeetPosition()`, `CapsuleCenter()`, `Velocity()`, `GroundNormal()`, `IsGrounded()` | |
| `controller.FindLedge(direction) -> bool`, `LedgeStandPoint()` | a wall ahead with a walkable top between a step and 1.9 m above the feet and room to stand: true, and `LedgeStandPoint()` is where the feet end up (the game hauls the player there; see "Mantling" in gameplay-prototypes.md) |
| `controller.Radius()`, `Height()`, `HalfSegment()` | the capsule's axis is `CapsuleCenter() ± HalfSegment()` in y |
| `controller.SetWalkSpeed(m/s)`, `SetJumpHeight(m)`, `SetGravity(m/s²)`, `SetKeepsPlatformSpeedInAir(bool)` | feel (the last: a jump or walk off a moving platform keeps the platform's sideways speed until landing, off by default); the rest of `ControllerSettings` is engine tuning |

## Navigation

The engine samples the level's static collision into a graph of standable floors, joined by walk links (steps, stairs and
slopes), drop links (walking off a ledge) and jump links (a gap, or a ledge too high to step). There are no climb links,
so a way that needs climbing has no path. Doors, bridges, crumbling slabs and moving platforms are added after the build as features that open and shut. Build it once
the level is loaded; the partner does it when she spawns. `docs/navigation.md` explains how it works.

| Call | |
|---|---|
| `lantern:::navigation:::Build(radius, height, stepHeight, maxDrop, maxJumpUp, maxJumpAcross) -> i32` | samples the loaded level for a body of that size and returns the node count; 0 when there is no level |
| `lantern:::navigation:::FindPath(from, to) -> lantern:::navigation:::Path` | a route; `from` and `to` snap to the nearest floor |
| `lantern:::navigation:::FindRoute(from, to, allowFragile) -> lantern:::navigation:::Path` | a route that goes round shut doors, or through them (the points carry the feature) when there is no other way; fragile ground only when `allowFragile` |
| `lantern:::navigation:::AddGate(center, halfExtents, isOpen) -> i32` | a door: blocks the floor inside the box while shut. Returns the feature |
| `lantern:::navigation:::AddSurface(center, halfExtents, isOpen, isFragile, canBeWaitedFor) -> i32` | floor on top of a box that isn't in the static world (a slab, a bridge) while it is open |
| `lantern:::navigation:::AddRide(from, to, reach) -> i32` | a moving platform's trip between two points on it; the floor within `reach` of each end becomes a landing. -1 when an end has none |
| `lantern:::navigation:::SetFeatureAvailable(feature, isAvailable)`, `IsFeatureAvailable(feature) -> bool`, `Revision() -> i32` | open and shut a feature; `Revision` counts the changes. `Build` forgets every feature |
| `lantern:::navigation:::IsReachable(from, to) -> bool`, `NodeCount() -> i32`, `Clear()` | |
| `path.IsComplete() -> bool` | false when `to` can't be reached: the path then ends at the reachable place nearest it |
| `path.Count() -> i32`, `path.Point(index) -> Vec3`, `path.Link(index) -> i32` | `Link` is how point `index` is reached: 0 walk, 1 drop, 2 jump, 3 ride. Call them through a `~` binding |
| `path.Feature(index) -> i32` | the feature point `index` depends on (the ride it is on, or the shut gate or bridge it is in), else -1 |

A jump point is reached by leaving the point before it with the jump button down. An empty path means `from` is not near
any floor.

## Rendering and screen

| Call | |
|---|---|
| `lantern:::camera:::LookAt(eye, target)` | this frame's camera |
| `lantern:::camera:::SetFieldOfView(degrees)` | the lens, 10 to 120 degrees top to bottom (60 by default); `LookAt` keeps it |
| `lantern:::camera:::SetCutawayFocus(focus, radius, strength, floorHeight)` | cut a hole with an inked edge through cutaway entities between the camera and `focus` (`docs/cutaway.md`): `radius` metres wide at the focus, `strength` 0 (none) to 1 (open), nothing below `floorHeight` cut. `LookAt` clears it, so set it after `LookAt` each frame |
| `lantern:::camera:::SetCutawayInk(ink, paper)` | the colours of the cutaway's edge (`docs/cutaway.md`): the `"RRGGBB"` ink of its pen line and hatching, and the paper its wash fades towards, both linear. Brown ink on cream paper by default; it lasts until set again |
| `lantern:::renderer:::SetClearColor(color)`, `lantern:::renderer:::SetFog(start, end)` | |
| `lantern:::graphics:::SetQuality(level)` | `"low"`, `"medium"` or `"high"`: how much the renderer spends on looks. Low turns bloom, anti-aliasing, ambient occlusion and light shafts off and uses fewer shadow lookups; see `bloom-and-tone-mapping.md` |
| `lantern:::graphics:::SetAntiAliasing(enabled)` | smooth jagged edges with FXAA (on by default); see `anti-aliasing.md` |
| `lantern:::graphics:::SetAmbientOcclusion(enabled, radius, intensity)` | darken creases and contact points from the depth buffer (radius in metres, intensity 0 to 1); see `ambient-occlusion.md` |
| `lantern:::graphics:::SetScreenSpaceReflections(enabled, intensity, maxDistance)` | let glossy and wet surfaces reflect what is on screen, falling back to the sky; see `screen-space-reflections.md` |
| `lantern:::graphics:::AddBlobShadow(center, radius, strength)` | this frame only: a soft dark patch on the surface around `center` (up to eight); see `blob-shadows.md` |
| `lantern:::graphics:::SetBlobShadows(enabled)` | switch the frame's blob shadows on or off |
| `lantern:::graphics:::SetColorGrade(saturation, contrast, tint, vignette)` | the look of the finished picture: saturation 0 to 3, contrast 0.2 to 3, an `"RRGGBB"` tint and a vignette 0 to 1; `1, 1, "FFFFFF", 0` is neutral; see `colour-grade.md` |
| `lantern:::graphics:::SetInkOutlines(enabled, width, ink)` | ink lines round every silhouette and crease, drawn over the finished picture (`ink-outlines.md`): `width` in pixels at 720 pixels high (0.25 to 8), an `"RRGGBB"` ink in linear colour. Off by default |
| `lantern:::graphics:::SetInkedShading(enabled, bands, softness, shadowTint, shadowWarmth)` | light laid down in flat bands with warm shadows (`inked-shading.md`): 2 to 8 `bands`, `softness` of the step 0 to 0.5, an `"RRGGBB"` shadow hue and how far shadows move to it, 0 to 1. Off by default |
| `lantern:::graphics:::SetPenHatching(strength, spacing, ink)` | pen lines across shaded sides, crossed in the deepest shade, when inked shading is on (`inked-shading.md`): `strength` 0 to 1 (0 for none), `spacing` in metres, an `"RRGGBB"` ink |
| `lantern:::graphics:::SetPaperTones(shadows, midtones, highlights, blackPoint, grain)` | the finished picture's split tones, the colour black becomes and the paper's grain 0 to 1 (`paper-tones.md`); `"FFFFFF", "FFFFFF", "FFFFFF", "000000", 0` changes nothing |
| `lantern:::graphics:::SetWetWorld(wetness, puddles)` | rain on the whole scene: the least wetness every surface has and how much wet ground is puddles, 0 to 1 each; see `wet-surfaces.md` |
| `lantern:::graphics:::SetBloom(enabled, strength, threshold)` | the glow around bright things: how much is added back and the brightness where it starts (1 is a white wall in full sun) |
| `lantern:::graphics:::SetExposure(exposure)`, `lantern:::graphics:::SetToneMapper(name)` | a brightness knob applied before the curve, and the curve itself: `"none"`, `"neutral"` or `"aces"` |
| `lantern:::lights:::SetSun(direction, color, skyAmbient, groundAmbient)` | the sun and the ambient light; colours are `"RRGGBB"` |
| `lantern:::lights:::SetSunShadows(enabled)`, `lantern:::lights:::SetShadowQuality(enabled, sunMapSize, localTileSize, distance)` | whether the sun casts shadows; the shadow master switch, map sizes in pixels (256 to 4096) and how far the sun's shadows reach |
| `lantern:::lights:::SetShadowSoftness(softness, samples, blendCascades)` | how soft shadow edges are (filter radius in map texels, 0.5 to 6), how many lookups the filter makes (1 to 32) and whether cascades fade into each other; see `shadow-softness-and-cascade-blending.md` |
| `lantern:::lights:::AddPoint(position, color, strength, range) -> i64` | a point light; the id names it from now on |
| `lantern:::lights:::AddSpot(position, target, color, strength, range, innerDegrees, outerDegrees) -> i64` | a spot light |
| `lantern:::lights:::Move(light, position)`, `Aim(light, target)`, `SetColor(light, color, strength)`, `SetShadows(light, enabled)`, `Remove(light)`, `Count() -> i64` | change a light by id; lights stay until removed or the game reloads |
| `lantern:::screen:::Width() / Height() -> f32` | pixels |
| `lantern:::screen:::UiScale() -> f32` | whole-pixel text scale for the display density |
| `lantern:::screen:::SetMouseCaptured(captured)` | applied after this frame's `OnUpdate` |
| `lantern:::screen:::Capture(path)` | saves the next drawn frame as a PNG at `path` (its folder is created), without the UI or debug HUD |

### Sky, `lantern:::sky`

The sky behind the world and the light it gives (guide: `sky-and-image-based-lighting.md`).

- `SetColors(zenith, horizon, ground)`: three `"RRGGBB"` strings.
- `SetSunDisc(radiusDegrees, strength)`: the sun's disc; a strength above 1 blooms.
- `SetLighting(strength, intensity)`: how much of the ambient light comes from the sky, and how bright it is.
- `SetEnabled(enabled)`: off brings back the clear colour and the flat ambient pair.

### Atmosphere, `lantern:::atmosphere`

Height fog and light shafts (guide: `fog-and-light-shafts.md`).

- `SetHeightFog(enabled, density, heightFalloff, baseHeight)`: fog that thins with height; density is per metre at the base.
- `SetFogColor(color, sunScattering)`: an `"RRGGBB"` string, and how much brighter fog is looking towards the sun.
- `SetLightShafts(enabled, strength, decay)`: streaks of sunlight away from the sun where objects block it.

### Particles, `lantern:::particles`

Dust, sparks and trails (guide: `particles.md`).

- `Emit(position, velocity, color, life, length, gravity)`: one particle; `color` is an `"RRGGBB"` string, `life` is seconds, `length` is the streak's length in seconds of travel and `gravity` is metres per second squared. Dropped when the quality budget is full.
- `Clear()`: removes every particle.
- `Count()`: how many are alive, as an i64.

## UI (Chaos and Cosmos), `lantern:::ui`

The game's menus and HUD are Chaos components (`.chaos`) styled by Cosmos stylesheets
(`.cosmos`), all in the game's `ui/` folder (D-043). Every `.cosmos` file there is loaded at start:
`global.cosmos` as the global sheet, and all the others together as one shared component sheet.
So a rule in `hud.cosmos` can match an element in a menu, `:root` variables from every file share
one namespace, and a class defined in two files isn't reported (the later file, by name, wins).
Keep class names unique across the folder.

| Call | |
|---|---|
| `lantern:::ui:::Mount(file, component) -> i32` | mounts `component` from `file` (relative to the game directory), passing the game's `Application` object as its one argument: `GameScreen :: (game~ Platformer) -> lantern:::ui:::Element`. Call it from `OnStart` or later |
| `lantern:::ui:::Unmount(mount)` | |
| `lantern:::ui:::SetNavigation(previous, next, confirm)` | the input actions (by name) that move focus and press the focused button |
| `lantern:::ui:::SetDirections(up, down, left, right)` | the input actions (by name) that move focus to the nearest button that way, so a grid of buttons moves as it looks; a direction wins over previous and next in the same frame |
| `lantern:::ui:::SetTextScale(scale: f32)` | draws every UI text `scale` times its stylesheet's size (0.75 to 1.5, clamped; 1 as written), from the next UI update; boxes with a fixed size keep it, so a game's text size setting calls it |
| `lantern:::ui:::FocusedButton() -> i32` | where the focused button comes among the buttons, from 0, or -1 |

- **State**: a field marked `@signal` on a game object re-renders every `<slot>` that read it
  when the game writes it. Write only when the value changes, or the slot re-renders every
  frame.
- **Buttons** are elements with `onPress` or `onRelease`. Focus starts on the first one and
  moves in the order they appear; moving calls the new button's `onFocus`, confirming calls
  `onPress` then `onRelease`. Handlers run just before `OnUpdate`, so a handler should record a
  choice for `OnUpdate` to act on.
- **Mouse**: while the mouse isn't captured (`lantern:::screen:::SetMouseCaptured`), moving it over a
  button focuses that button (`onFocus`), pressing the left button on it calls `onPress` and
  draws it `:active`, and releasing on the same button calls `onRelease`; releasing anywhere
  else cancels. A mouse that doesn't move never takes focus from the keyboard.
- **Drawing**: the engine lays the UI out and draws it after `OnRender`, on top of `lantern:::overlay:::`
  drawing. A Cosmos `px` is one window point (`lantern:::screen:::UiScale() / 2` pixels). `font-size`
  snaps to multiples of 8, the 8x8 font's size (a TrueType font is sized to match it). The focused button and its contents use
  their `:hover` style (write `.label:hover`, not a rule nested in `:hover { }`), and `:active`
  while confirmed or held down by the mouse.
- **Supported elements**: `<frame>` and `<text>`. Supported properties: `background-color`,
  `background-gradient-start` and `background-gradient-end` (top to bottom), `border-color`,
  `border-width`, `border-radius`, `box-shadow` (colour and blur), `padding`, `margin`,
  `color`, `font-size`, `opacity`, `display: stack` with `flex-direction`, `gap`,
  `align-items`, `justify-content`, `width`, `height`, `min-width`, `max-width`, `flex-grow`,
  `position: absolute | fixed` with `top`, `right`, `bottom`, `left`, and `z-index`. Lengths are
  px, %, vw or vh. A frame stacks its children in a column unless it says otherwise.
- **Font faces**: `font-family: "Roboto";` draws an element's text, and its children's, in another face of the game's
  font. A game names its faces in `game.json` beside `"font"`, as `"fonts": { "Roboto": "fonts/Roboto-Regular.ttf" }`;
  each face's glyphs are packed into the game font's atlas, so text in any face still draws in one draw call. A name
  the game doesn't have keeps the game font.
- **Text that fits**: text stays on one line as written unless its rule says otherwise. `white-space: normal` wraps it at
  spaces to the width it has, measured in the game's font; `text-overflow: ellipsis` cuts a line that is still too wide
  and ends it with `…`. A row that is too wide for its frame gives less room to the children that hold such text, in
  proportion to their widths, so a long name wraps or is cut instead of pushing its neighbours out. A single word wider
  than its room stays whole unless the rule also cuts it.
- **Overflow check**: `ChaosUi.TextOverflows` (reached from tests through `ScriptSession.UiTextOverflows`) lists every
  text and every box with a background or border drawn past the panel around it, so a test can fail on overflow
  (D-365).
- **Icons**: `<icon icon="coin" />` draws a picture from the game's icons as a square the size of its `font-size`, so
  an icon beside text matches it. The pictures are the PNG files under the game's `icons/` folder, named by their path
  without `.png` (`icons/german/essen.png` is `german/essen`). Running the game bakes them into `assets/icons.png` and
  `assets/icons.json`, which is all the game reads; the engine packs them, blown up four times with hard edges, into
  the overlay's font atlas, so icons draw with the text in one draw call and pixel art stays sharp. An unknown name
  draws nothing. The overflow check covers icons too (D-371).
- **Pictures**: an `<icon>` whose name the icon atlas doesn't have draws the game's baked picture of that name instead,
  as large as fits inside its box (less padding) with its shape kept: `<icon class="sketch" icon="monsters/fox" />` with
  a `width` and `height` in Cosmos. `monsters/fox@ink` draws only its ink lines in grey and `monsters/fox@outline` a
  dotted outline of its shape. Pictures are for large drawings that don't belong in the atlas; see
  [ui-pictures.md](ui-pictures.md) (D-389).
- **Turned frames**: `<frame turn={radians}>` draws its background colour turned about its centre, clockwise on screen.
  Its border, corners and children aren't turned, so it's for a plain bar: a line drawn at an angle, as Lexifera's
  map inks its routes (a frame `length` wide and as tall as the line is thick, placed with `left: attr(left)`) (D-396).
- **Scrolling**: `<scroll keepInView={cursor}>` holds a column taller than itself and shows only the part inside its box,
  with a scroll bar at its right (`scrollbar-color`, `scrollbar-width`). Give it a height or `flex-grow`. The mouse wheel
  scrolls it; `keepInView` scrolls a child into view whenever the number changes, and a focused button inside it is
  brought into view too. Put the scroll inside a `<slot>` so `keepInView` follows a signal (D-372).
- **Flowing text**: `<inline>` lays its children out like words: left to right, `gap` apart, wrapping onto a new line
  (also `gap` below) when the next would pass its width. Use it for a sentence whose words are coloured one by one, each
  its own `<text>`. An `<inline>` holding only text is drawn as a `<text>` (D-374).
- Errors in a component or a handler are reported as `UI: ...` like a failed hook. Stylesheet
  problems are logged as warnings.

## Modes, `lantern:::modes`

A game with several screens (exploring, a dialog, a battle, a menu) can keep them as a stack of modes (D-297). A mode is
a Nyx class that extends `lantern:::modes:::Mode` and overrides any of its hooks:

| Hook | Called |
|---|---|
| `OnEnter~: () -> void` | when it is pushed |
| `OnExit~: () -> void` | when it is popped |
| `OnCovered~: () -> void`, `OnUncovered~: () -> void` | when another mode is pushed on top of it, and when that one is popped |
| `OnFixedUpdate~: (dt: f32) -> void`, `OnUpdate~: (frameSeconds: f32) -> void` | each step and frame, on the top mode only, after the `Application`'s own hook |
| `OnRender~: (alpha: f32, frameSeconds: f32) -> void` | each frame, on every mode from the bottom up, so a battle draws over the world it covers |

| Call | |
|---|---|
| `lantern:::modes:::Push(mode)` | puts a mode on top, made with `new` (a mode's constructor may take arguments) |
| `lantern:::modes:::Pop()` | takes the top mode off; throws `NotFound` when the stack is (or will be) empty |
| `lantern:::modes:::PopAll()` | takes every mode off |
| `lantern:::modes:::Depth() -> i32` | how deep the stack is, counting the changes asked for so far |

A push or pop asked for during a hook happens after that hook returns, so a mode is never entered or left in the middle
of another mode's code: `Pop()` then `Push(next)` in one hook replaces the top mode. A hook a mode doesn't override
isn't called. The stack is emptied, without calling `OnExit`, when the game stops or reloads.

## Saves, `lantern:::save`

The engine writes and reads one file per save slot and knows nothing about what is in it (D-298). The game hands over its
progress as JSON text with its own type name and save format version, and the engine writes one JSON file,
`<slot>.json`, holding `type`, `formatVersion` and `value`, so a game can see a save's version before reading it and
migrate an old one. A value that isn't JSON is refused.

| Call | |
|---|---|
| `lantern:::save:::Write(slot, typeName, formatVersion: i32, valueJson)` | writes the slot, creating the folder |
| `lantern:::save:::Exists(slot) -> bool` | |
| `lantern:::save:::FormatVersion(slot) -> i32` | the file's `formatVersion`; throws `NotFound` when there is no save |
| `lantern:::save:::Read(slot) -> string` | the saved value as JSON; throws `NotFound` when there is no save |
| `lantern:::save:::Delete(slot)` | |

A slot name is 1 to 64 letters, digits, `-` and `_`; any other name is refused. Saves go in `LANTERN_SAVE_DIRECTORY` when
it is set, else in `saves/` beside the game's assets folder (add it to the game's `.gitignore`).

## Overlay

Call these from `OnRender`. The overlay is cleared every frame. Menus and the HUD are Chaos
components (`lantern:::ui`); `lantern:::overlay:::` is for quick text and rectangles.

| Call | |
|---|---|
| `lantern:::overlay:::Rect(x, y, width, height, color)` | screen pixels |
| `lantern:::overlay:::Text(text, x, y, scale, color)` | in the game's font: the one `game.json` names as `"font"`, else the built-in 8×8 font; `\n` starts a new line. (Its faces, `"fonts"`, are for UI styles.) |
| `lantern:::overlay:::TextWidth(text, scale) / TextHeight(text, scale) -> f32`, `lantern:::overlay:::GlyphSize() -> f32` | |

## Audio

| Call | |
|---|---|
| `lantern:::audio:::Load(name, path)` | a WAV; a missing file falls back to the generated sound of that name, else it is logged and stays silent |
| `lantern:::audio:::Play(name, volume)` | a flat one-shot on the `sfx` bus |
| `lantern:::audio:::PlayOn(name, bus, volume, pitch)` | a flat one-shot on `music`, `ambience`, `sfx` or `ui`; pitch 1 is normal speed |
| `lantern:::audio:::PlayAt(name, bus, position, volume, pitch, minDistance, maxDistance)` | a one-shot at a point in the world, panned and attenuated against the listener |
| `lantern:::audio:::SetListener(position, forward, up)` | where the camera is; call it every frame |
| `lantern:::audio:::SetBusVolume(bus, volume)`, `BusVolume(bus) -> f32`, `SetBusMuted(bus, muted)` | `master`, `music`, `ambience`, `sfx` or `ui` |
| `lantern:::audio:::StartLayer(layer, sound, bus, volume, level) -> bool` | a named flat loop, starting at `level`; starting one that is playing does nothing |
| `lantern:::audio:::StartEmitter(emitter, sound, bus, position, volume, minDistance, maxDistance) -> bool` | a named looping sound at a point |
| `lantern:::audio:::FadeLayer(layer, level, seconds)`, `MoveEmitter(emitter, position)`, `StopLayer(layer, seconds)` | change or end a named loop; a stop fades out first |
| `lantern:::audio:::LayerLevel(layer) -> f32`, `IsPlaying(layer) -> bool` | read a named loop |
| `lantern:::audio:::StopAllLayers(seconds)` | fade out every named loop; a new game session also stops them |
| `lantern:::audio:::PlayMusic(name)`, `lantern:::audio:::StopMusic()` | one looping track on the `music` bus |

The sounds, the buses and the generated placeholders are in [`audio.md`](audio.md).

## Debug

| Call | |
|---|---|
| `lantern:::debug:::SetValue(path, value: string)` | a debug window line, such as `"Player/Speed"`; its group picks the page |
| `lantern:::debug:::SetPage(group, page: string)` | puts a group of values on a page (see [`debug-window.md`](debug-window.md)) |
| `lantern:::debug:::IsHudVisible() -> bool`, `lantern:::debug:::SetHudVisible(visible)` | |
| `lantern:::debug:::Capsule(center, radius, halfSegment, color)`, `Sphere(center, radius, color)` | wireframes |
| `lantern:::debug:::Arrow(start, vector, color)`, `Line(start, end, color)` | |
| `lantern:::debug:::CollisionNear(center, halfExtent, color)` | the collision triangles in a box |

The engine fills the `Frame`, `Script`, `Renderer`, `World`, `Audio` and `Errors` groups itself.

## Math

| Call | |
|---|---|
| `lantern:::math:::Vec3` `{ x, y, z }`, `lantern:::math:::Vec3:::Zero()`, `Up()`, `Down()`, `FromYaw(radians)` | fields `x`, `y`, `z` |
| `a + b`, `a - b`, `v * s`, `v / s`, `-v` | operators, the vector on the left |
| `v.Cross(other)`, `Dot(other)`, `Normalized()` | |
| `v.Horizontal()`, `WithX / WithY / WithZ`, `ClampLength(max)`, `Lerp(other, t)`, `Clamp(min, max)` | |
| `v.Length()`, `LengthSquared()`, `DistanceTo(other)`, `Yaw()` | |
| `lantern:::math:::Vec2` `{ x, y }`, `lantern:::math:::Vec2:::Zero()`; the same operators; `Length`, `ClampLength`, `Normalized` | fields `x`, `y` |
| `lantern:::angle:::Wrap(radians)` | to -π..π |
| `lantern:::angle:::ToDegrees(radians)` | |

Nyx's own `Math` (`sin`, `cos`, `tan`, `atan2`, `asin`, `acos`, `sqrt`, `min`, `max`, `clamp`,
`TAU`, ...) needs no host.

## Animation, `lantern:::animation`

Skeletal animation (see `docs/animation.md`). Ids are small integers valid until the level's entities are cleared.

| Function | Does |
| --- | --- |
| `MannequinRig() -> i64` | Builds the humanoid rig and its mesh. Make it once, share it. |
| `LoadRig(path, scale, yawDegrees) -> i64` | Loads a skinned, animated character from a glTF file under the assets folder (its first skin, its meshes and every animation as a clip) and returns a rig. `scale` and `yawDegrees` stand the model the way Lantern's characters stand (a model facing +z wants 180). |
| `Spawn(entity, rig, texture, tint) -> i64` | Makes the entity an animated, skinned body and returns its animator. |
| `AddState(animator, state, clip, loops)` | A state that plays one clip. |
| `AddBlendState(animator, state, parameter)` | A state that mixes clips by a float parameter. |
| `AddBlendClip(animator, state, clip, threshold)` | Adds a clip to a blend state at a parameter value. |
| `SetStateSpeed(animator, state, speed)` | Playback speed of a state (1 is normal). |
| `AddTransition(animator, from, to, parameter, condition, threshold, fadeSeconds)` | A rule: `condition` is `greater`, `less`, `finished` or `trigger`; an empty `from` means any state. The first rule that holds wins. |
| `SetFloat(animator, parameter, value)`, `SetBool(...)`, `Trigger(animator, parameter)` | Report facts. A trigger fires one transition. |
| `Play(animator, state, fadeSeconds)` | Force a crossfade into a state. |
| `CurrentState(animator) -> string` | The state playing. |
| `SetLookTarget(animator, target, weight)` | Turn chest, neck and head toward a world point. |
| `SetFootPlacement(animator, enabled)` | Plant the feet on the real ground under them (stairs, slopes) while `enabled`; switch it off in the air. |

## Sonder, `lantern:::sonder:::World`

Sonder is the simulation of the people in a world: how they feel about each other, where they are at each part of the
week, the languages they learn and the lives they live away from the player. It is an engine system written in Nox
(`engine/src/sonder/`), reached from Nyx as one host type: `new lantern:::sonder:::World()` makes an empty world. A game
rarely calls it directly. Lexifera wraps it in `SonderWorld` (`games/lexifera/sonder/sonder-world.nyx`), which keeps the
names and data types the game has always used and turns each call into calls on the engine.

The host type passes only numbers, text and arrays of them, so it follows a few conventions:

- People, areas, languages and tags are text ids. A person is described in steps before it joins: `BeginPerson`, then
  the `Draft...` calls for its personality, languages, week, attraction and conscience, then `FinishPerson`.
- Kinds are numbered as their Nyx enums are declared (`RelationshipKind`, `InteractionKind`, `SonderLifeEventKind`).
  Weekdays and parts of the day in a scheduled task are bitmasks, bit 0 the first; 0 means every one.
- Answers that are records come back as arrays: `Edge` is `[kind, affinity, trust, familiarity, exclusivity,
  firstRealConversationDayPart, significantEventCount]`, empty when the two have never met; `EdgeLogNumbers` and
  `EdgeLogIds` give each remembered event as three numbers and two ids.
- Settings (`SetFlags`, `SetSettings`, `SetCalendar`, the conversation tiers and the player) can be sent before any
  call whose answer depends on them; sending them again changes nothing that has happened.
- Asking how someone feels (`Edge`, `LanguagesNow` and the like) catches that person up to the clock first, as the Nyx
  version did; `StoredEdge` reads a relationship as it was last worked out.
- With people's own lives on, every area away from the player owes a round of them for each part of the day the clock
  moves on, at most a week. `Step(budgetMilliseconds)` lives owed rounds until the budget is spent (at least one), and a
  game calls it once a frame; `OwedRoundCount` says how many are left. Every member that reads or changes how people
  feel, what they know or who they are with lives whatever is still owed first, so the world reads the same whatever the
  budget. Asking who is where and what they are doing (`PeopleIn`, `AreaNow`, `TaskNow`, `TaskNumbersNow`, `IsActive`,
  `PlacedCount`) or who is in the world (`HasPerson`, `PeopleCount`, `PersonIds`) doesn't, since owed rounds can't
  change those; nor do the life event lists. A game that
  leaves its other questions until `OwedRoundCount` is 0 lets the background job do the work. What happens in those rounds is listed
  apart from the player's own (`AwayLifeEventCount`, `AwayLifeEventKind`, `AwayLifeEventIds`, `ClearAwayLifeEvents`).
- `Step` runs on a background job by default: it hands the world to a job, which lives owed rounds while the frame
  goes on, and returns how many rounds the previous step lived (once; a later step with nothing to hand off returns 0).
  The next call to any member except `Background` and `DescribeBackground` waits for the job and takes the world back
  first, so a game calls `Step` last in its frame to give the job the most time. `SetBackground(false)`,
  or `LANTERN_SONDER_THREADS=0`, runs it inline instead; `DescribeBackground` says how many jobs ran and how long
  members waited for them.

- With knowledge on (`SetKnowledge(true)`, D-650), people keep facts: things worth telling that happen in their lives
  (life events) and between them (interactions other than small talk) become facts in one pool, known by those they
  happened to, the player included. A game adds its own with `AddFact` and gives them to people with `Learn`.
  `FactNumbers` is `[kind, detail, salience, sensitivity, isTrue, contradicts, dayPart, minute, holders]` and `FactIds`
  `[subject, other, topic]`; `KnowingNumbers` gives `[fact, heardAt, belief]` for each knowing and `KnowingSources` who
  told them. Each holder keeps at most 48, letting go of the least relevant; at each day's turn knowings older than they
  last are forgotten and facts nobody holds leave the pool. With gossip on as well (`SetGossip(true)`, D-651), people
  keeping company pass on their likeliest facts, sometimes wrong; `Gossip(teller, listener, salt)` makes a meeting tell
  and `TellPlayer(teller)` returns the fact the teller most wants to tell the player (0 for none).
- With relationships on, Sonder keeps how much of the player's time each person has had lately (D-652). A game calls
  `NoteAttention(id, amount)` for each talk, answered text or kept plan; it fades by a fifth at each day's turn.
  `AttentionShare(id)` is that person's share among the five the player gives most time to, and `AttentionDrop(id)` how
  far it fell since the last day's turn. At the turn, someone who likes the player (affinity 0.2 or more) and lost share
  while someone else gained it likes the player, and that someone, a little less: the drop times their attachment times
  how central people are to them, times 0.5. `AttentionIds`, `AttentionOf` and `KeptShare` read it out for a save and
  `RestoreAttention(id, amount, share)` puts it back.
- With moods on (`SetMood(true)`, D-653), `MoodOf(id)` gives `[valence, energy, openness]`: valence from what lately
  lifted or lowered them (gifts, shared times, rescues and commitments up; rows, betrayals and breaches down; life events
  too; small talk neither), fading by 0.6 a day, plus comfort; energy from rest, by the time of day unless the game gives
  it with `SetNeeds(id, comfort, rest)`; openness from sociability, how much they want company and valence. Mood scales
  how much the next event weighs: a kind word lands harder on a bad day for someone anxious, a harsh one hurts more. A
  loss (a break-up, being caught out) and a move (`NewArrival(id)`) make people want company more for a while.
  `MoodIds`, `MoodRecord(id)` (`[good, bad, loss, arrival]`) and `RestoreMood` keep it in a save.
- With plans on (`SetPlans(true)`, D-654), `ProposePlan(organiser, invited, area, spot, activity, daysAhead,
  clockMinute, minutes)` arranges a meeting up to six days ahead and returns its id (0 when refused). The one asked
  answers with `AnswerPlan(plan, id, answer)` (1 yes, 2 no, 3 maybe), or `DecidePlan(plan)` lets someone Sonder simulates
  decide by affinity, openness and routine. A yes puts a timed task (`planId` set) first in both people's days. The player
  tells Sonder they are there with `ShowUp(plan, "player")`. When the time is over the plan settles: both there is a shared
  experience (0.6), late arrivals past ten minutes a small breach, a no-show a breach of 0.3 + 0.5 x the waiter's
  attachment; `CancelPlan` stings the other up to 0.25, less the earlier. People in the player's area may plan an evening
  with their favourite person for tomorrow at each day's turn, and at the turn everyone keeps away from low-priority tasks
  where someone they dislike (affinity -0.4 or less) will be. `PlanIds`, `PlanNumbers(plan)` (`[start, minutes,
  proposedAt, organiserAnswer, invitedAnswer, organiserArrived, invitedArrived, outcome, daysAhead, clockMinute]`),
  `PlanNames(plan)` (`[organiser, invited, area, spot, activity]`), `ClearPlans` and `RestorePlan` keep them in a save.
- The conversation library (D-655) is taught to the world by the game: `AddSpeechAct(name)`, `SetActLean(name,
  dimension, lean)` (dimension 0-8 the personality's, in `PersonalityProfile`'s order, then 9 valence, 10 energy, 11
  openness; lean -1 to 1), `AddPairing(after, reply, weight)` for which act can answer which, and `AddLine(id, act, topic,
  voice, tier, mood, channel, needsFact, weight)` for each handwritten line's key (topic and voice `""` for any; tier the
  least closeness, 0 small talk to 3 confessions; mood -1 any, 0 low, 1 level, 2 high; channel 0 either, 1 spoken, 2
  text; needsFact -1 or a fact kind, 0 life event to 5 whereabouts). `PickReplyAct(speaker, listener, after, salt)` picks
  what someone says next, the pairings reweighted by their personality and mood (`ActLeaning(speaker, act)`); `OfferActs(after,
  count)` gives the player's likeliest replies. `PickLine(speaker, listener, act, topic, channel, salt)` picks a line:
  the topic, the speaker's voice (their nearest archetype), their mood and closeness to the listener (`ClosenessBetween`)
  must fit, falling back to any mood, then any voice, then any topic; lines said lately by that speaker count a fifth as
  much. The words stay in the game: Sonder only keeps keys.
- The topic map (D-656) is taught the same way: `AddTopic(topic, minimumTier)`, `SetTopicLean(topic, dimension, lean)`
  (dimensions as for `SetActLean`) and `AddTopicLink(from, to, weight)`; `SetInterests(id, topics)` gives someone the
  short list they care about. `TopicPull(speaker, listener, topic)` is how hard a topic pulls someone's talk: 0.3 x their
  leaning, plus 1 for an interest, plus 1.5 x the most worth telling of what they know on it and the listener doesn't,
  plus open threads (1) and running jokes (0.6) between the two, by weight. `TopicOpen` says whether the two are close
  enough for it (`ClosenessBetween` at least its tier). `NextTopic(speaker, listener, current, salt)` drifts along
  `current`'s links weighted by pull, or stays (half its own pull), only to open topics. `LeadTopics(speaker, listener,
  current, count)` gives open topics the player could lead with, alternating the most and least pulling.
  `StartInterest(speaker, listener)` (0.25 + 0.45 x mood openness + 0.3 x affinity) and `NextInterest(speaker,
  listener, interest, topic)` (less 0.06, less 0.12 x how little it pulls, plus 0.15 x pull share squared; a pull of 1
  or more counts fully) track a hidden interest; `InterestBand` shows it as 0 closing (below 0.15), 1 waning (below
  0.35) or 2 engaged. `OpenThread(first, second, topic, kind, weight)` leaves a topic open (kind 0) or marks a running
  joke (kind 1); threads fade to 0.85 a day and jokes to 0.95, and go below 0.05. `CloseThread`, `ThreadCount`,
  `ThreadNames(index)` (`[first, second, topic]`), `ThreadNumbers(index)` (`[kind, weight, dayPart]`), `ClearThreads`
  and `RestoreThread` keep them in a save.
- Texts (D-657): `TextReplyDelay(speaker, listener, salt)` is how many minutes `speaker` takes to answer a text from
  `listener`, or -1 when they "forget". Keenness is 0.4 x social drive + 0.25 x attachment + 0.15 x mood energy + 0.2 x
  affinity (above 0); the delay is 2 minutes plus (1 - keenness) squared x 238 x (0.5 + a roll). The chance to forget is
  0.02 + 0.4 x selfishness x (1 - affinity) + 0.3 x dislike - 0.2 x relationship priority, at most 0.6. `ReadPatience(id)`
  is how many minutes someone bears being left on read before they follow it up: 30 to 720, shorter for anxious attachment
  and for people who put relationships first. The rolls are repeatable from the clock and `salt`.
- Voices (D-661): `SetVoice(id, voice)` gives a person a voice of their own. A line is looked up under the speaker's own
  voice or their nearest archetype's before lines in any voice; the player has neither, so the player's lines are the
  unvoiced ones.
- Lies (D-660): with lying on (`SetLying(true)`, needs knowledge), `LieLikelihood(liar, listener, fact)` is how likely a
  person is to lie rather than admit a true fact they know: sensitivity x (0.5 x risk tolerance + 0.5 x selfishness),
  plus 0.2 for a freezer (stress response below 0.33), less (1 - selfishness) x their trust in the listener, from 0 to
  1 (0 for the player, who decides). `WouldLie(liar, listener, fact, salt)` rolls against it. `TellLie(liar, listener,
  truth)` makes an untrue copy standing in for the truth, which the listener believes as a retelling; it returns the lie's
  fact. Whenever a listener holds both, they compare truth belief x trust in its teller (1 for what they saw themselves)
  with lie belief x trust in the liar; if the truth weighs as much, they let go of the lie and it is a breach from the
  liar at 0.3 + 0.7 x the truth's sensitivity. `TakeCaught(liar, listener)` takes the oldest caught lie between them and
  gives how the listener takes it by stress response: 0 stews (below 0.33), 1 withdraws (below 0.67), 2 confronts, -1 for
  none. `SecretOf(person, listener)` is the most private true fact (sensitivity 0.3 or more) about their own life the
  listener doesn't know, or 0. `AttentionFact(other)` is the fact that the player gives `other` a lot of time, known to
  both. `LieCount`, `LieNames(index)` (`[liar, listener]`), `LieNumbers(index)` (`[fact, truth, weight, caught]`),
  `ClearLies` and `RestoreLie` keep them in a save; at most 64 are kept, and lies the listener forgot leave daily.

Three free functions go with it. `lantern:::sonder:::Rolls(first, firstSalt, third, count)` gives Sonder's repeatable
rolls from 0 to 1. `lantern:::sonder:::Archetype(name, variance, seed)` gives someone drawn from one of the twelve
archetypes (anchor, drifter, operator, romantic, pragmatist, powder-keg, ghost, connector, loyalist, climber, empath,
free-agent) as the nine personality dimensions in order, each moved from the archetype's base by up to `variance`, the
same for the same seed; an unknown name gives an empty array. `lantern:::sonder:::NearestArchetype(...)` takes the nine
dimensions and names the archetype they sit nearest.

The full list of members is in the signature index below.

## Examples

Each snippet is how the platformer (`games/platformer/`) uses the group; the file is named so you can read it in context.
Names such as `spawnPosition` stand for values the surrounding code has.

**Input** (`settings/input-settings.nyx`, `main.nyx`): name an action, bind devices to it, ask about it each frame.

```nyx
lantern:::input:::DefineVector("move");
lantern:::input:::BindKeys("move", "W", "S", "A", "D");
lantern:::input:::BindStick("move", "Left", 1.0f);

lantern:::input:::DefineButton("jump");
lantern:::input:::BindKey("jump", "Space");
lantern:::input:::BindGamepadButton("jump", "South");

stick: lantern:::math:::Vec2 = lantern:::input:::Vector("move");
jumpPressed: bool = lantern:::input:::IsPressed("jump");
```

**Assets and world** (`game-assets/game-assets.nyx`, `game-scenes/level-scene.nyx`): load assets, tell the world which
texture each material uses, load the level, then find the entities by kind.

```nyx
lantern:::world:::SetMaterial("ground", lantern:::textures:::Load("textures/ground.png"));
gemMesh := lantern:::meshes:::Load("models/gem.glb");
count := lantern:::world:::Load("worlds/course.world.json");
for entity: i64 in lantern:::world:::FindByKind("gem") {
    lantern:::world:::SetMesh(entity, gemMesh, "FFFFFF");
}
```

(`textures:::Load` and `meshes:::Load` throw `Error:::NotFound` when a file is missing; the platformer catches that with
`when` and falls back to a generated texture or mesh, `Solid`, `Checker`, `Gem`.)

**Physics** (`game-entities/player.nyx`, `game-systems/third-person-camera.nyx`): a character controller, and a cast that
keeps the camera out of walls.

```nyx
controller := new lantern:::physics:::CharacterController(radius, height, spawnPosition);
step := controller.Step(moveDirection, jumpPressed, jumpHeld, dt);
if step.Jumped() {
    lantern:::audio:::Play("jump", 1.0f);
}
allowedDistance := when lantern:::physics:::SphereCast(0.2f, pivot, backward * distance) {
    fraction: f32 -> Math:::max(distance * fraction, 0.5f),
    null -> distance
};
```

**Camera and screen** (`game-systems/camera-director.nyx`, `main.nyx`):

```nyx
lantern:::camera:::SetFieldOfView(shown.fieldOfViewDegrees);
lantern:::camera:::LookAt(shown.eye, shown.target);
lantern:::screen:::SetMouseCaptured(true);
```

`third-person-camera.nyx` works out a pose and `camera-director.nyx` is the one place that places the camera; see
[`camera.md`](camera.md).

**Lights** (`game-systems/level-lighting.nyx`): the sun once, lamps as handles you can remove.

```nyx
lantern:::lights:::SetSun(LightingSettings:::SunDirection(), sun, skyAmbient, groundAmbient);
lampId := lantern:::lights:::AddPoint(lampPosition, LightingSettings:::LAMP_COLOR, LightingSettings:::LAMP_STRENGTH, LightingSettings:::LAMP_RANGE);
lantern:::lights:::SetShadows(lampId, true);
lantern:::lights:::Remove(lampId);
```

**Sky, fog and particles** (`settings/chapter-looks.nyx`, `game-systems/dust.nyx`):

```nyx
lantern:::sky:::SetColors(zenith, horizon, ground);
lantern:::renderer:::SetClearColor(horizon);
lantern:::atmosphere:::SetFogColor(horizon, 0.5f);
lantern:::renderer:::SetFog(fogStart, fogEnd);
lantern:::particles:::Emit(at, velocity, "C8B89A", 0.4f, 0.05f, 6.0f);
```

**Graphics** (`game-entities/player.nyx`): a blob shadow under the player each frame. The other graphics calls are in
`quality-settings.md`.

```nyx
lantern:::graphics:::AddBlobShadow(blobCenter, blobRadius, 0.55f);
```

**Audio, UI and debug** (`main.nyx`, `game-state/`, `game-systems/`):

```nyx
lantern:::audio:::Load("jump", "sounds/jump.wav");
lantern:::audio:::PlayMusic("theme");
lantern:::ui:::SetNavigation("menu_up", "menu_down", "menu_confirm");
lantern:::ui:::Mount("ui/game-screen.chaos", "GameScreen");
lantern:::debug:::SetValue("Player/Speed", `${velocity.Horizontal().Length():.2f}`);
```

`lantern:::overlay:::Text` and `Rect` draw quick text and boxes from `OnRender`; the platformer uses Chaos components for
all its text instead.

## Signature index

Every function the engine registers, as `games/platformer/engine-host-surface.json` lists it, in the order they are registered. `lantern:::ui:::Element` is the type a Chaos component returns; `Component` is the base class a game application derives from.


### `lantern:::angle`

| Function | Signature |
| --- | --- |
| `Wrap` | `(radians: f32) -> f32` |
| `ToDegrees` | `(radians: f32) -> f32` |

### `lantern:::engine`

| Function | Signature |
| --- | --- |
| `Log` | `(text: string) -> void` |
| `Warn` | `(text: string) -> void` |
| `Quit` | `() -> void` |
| `Flag` | `(name: string) -> bool` |
| `Setting` | `(name: string) -> string` |

### `lantern:::time`

| Function | Signature |
| --- | --- |
| `Milliseconds` | `() -> f64` |

### `lantern:::input`

| Function | Signature |
| --- | --- |
| `DefineButton` | `(name: string) -> void` |
| `DefineAxis` | `(name: string) -> void` |
| `DefineVector` | `(name: string) -> void` |
| `BindKey` | `(action: string, key: string) -> void` |
| `BindMouseButton` | `(action: string, button: string) -> void` |
| `BindGamepadButton` | `(action: string, button: string) -> void` |
| `BindGamepadAxisButton` | `(action: string, axis: string, threshold: f32) -> void` |
| `BindKeyAxis` | `(action: string, negative: string, positive: string) -> void` |
| `BindGamepadAxis` | `(action: string, axis: string, scale: f32) -> void` |
| `BindKeys` | `(action: string, up: string, down: string, left: string, right: string) -> void` |
| `BindGamepadButtons` | `(action: string, up: string, down: string, left: string, right: string) -> void` |
| `BindStick` | `(action: string, stick: string, scale: f32) -> void` |
| `BindMouseMotion` | `(action: string, scale: f32) -> void` |
| `IsPressed` | `(action: string) -> bool` |
| `IsReleased` | `(action: string) -> bool` |
| `IsHeld` | `(action: string) -> bool` |
| `Axis` | `(action: string) -> f32` |
| `Vector` | `(action: string) -> lantern:::math:::Vec2` |
| `UsingGamepad` | `() -> bool` |

### `lantern:::world`

| Function | Signature |
| --- | --- |
| `Load` | `(path: string) -> i32` |
| `Clear` | `() -> void` |
| `Spawn` | `(name: string, position: lantern:::math:::Vec3) -> i64` |
| `Despawn` | `(entity: i64) -> void` |
| `Find` | `(name: string) -> i64` |
| `FindByKind` | `(kind: string) -> Array<i64>` |
| `Kind` | `(entity: i64) -> string` |
| `HasProperty` | `(entity: i64, key: string) -> bool` |
| `NumberProperty` | `(entity: i64, key: string) -> f32` |
| `TextProperty` | `(entity: i64, key: string) -> string` |
| `VectorProperty` | `(entity: i64, key: string) -> lantern:::math:::Vec3` |
| `SetMaterial` | `(material: string, texture: i64) -> void` |
| `SetMesh` | `(entity: i64, mesh: i64, tint: string) -> void` |
| `SetTexturedMesh` | `(entity: i64, mesh: i64, texture: i64, tint: string) -> void` |
| `SetNormalMap` | `(entity: i64, texture: i64, strength: f32) -> void` |
| `SetTint` | `(entity: i64, tint: string) -> void` |
| `SetSurface` | `(entity: i64, metallic: f32, roughness: f32, emissive: string) -> void` |
| `SetWetness` | `(entity: i64, wetness: f32, puddles: f32) -> void` |
| `SetGlow` | `(entity: i64, color: string, strength: f32) -> void` |
| `SetCutaway` | `(entity: i64, cutaway: bool) -> void` |
| `SetInkWeight` | `(entity: i64, weight: f32) -> void` |
| `FadeIn` | `(entity: i64, seconds: f32) -> void` |
| `SetCastsShadows` | `(entity: i64, castsShadows: bool) -> void` |
| `SetParent` | `(child: i64, parent: i64) -> void` |
| `Position` | `(entity: i64) -> lantern:::math:::Vec3` |
| `WorldPosition` | `(entity: i64) -> lantern:::math:::Vec3` |
| `InterpolatedPosition` | `(entity: i64, alpha: f32) -> lantern:::math:::Vec3` |
| `SetPosition` | `(entity: i64, position: lantern:::math:::Vec3) -> void` |
| `Teleport` | `(entity: i64, position: lantern:::math:::Vec3) -> void` |
| `Yaw` | `(entity: i64) -> f32` |
| `SetYaw` | `(entity: i64, yaw: f32) -> void` |
| `SetScale` | `(entity: i64, scale: lantern:::math:::Vec3) -> void` |
| `IsVisible` | `(entity: i64) -> bool` |
| `SetVisible` | `(entity: i64, visible: bool) -> void` |

### `lantern:::textures`

| Function | Signature |
| --- | --- |
| `Load` | `(path: string) -> i64` |
| `Checker` | `(size: i32, cells: i32, first: string, second: string) -> i64` |
| `Bumps` | `(size: i32, cells: i32, steepness: f32) -> i64` |
| `Solid` | `(color: string) -> i64` |

### `lantern:::meshes`

| Function | Signature |
| --- | --- |
| `Load` | `(path: string) -> i64` |
| `Capsule` | `(radius: f32, halfHeight: f32, segments: i32, rings: i32) -> i64` |
| `Sphere` | `(radius: f32, segments: i32, rings: i32) -> i64` |
| `Cube` | `(size: f32) -> i64` |
| `Gem` | `(radius: f32, height: f32) -> i64` |
| `BeginTerrain` | `(columns: i32, rows: i32, cellSize: f32) -> void` |
| `SetTerrainVertex` | `(column: i32, row: i32, height: f32, color: string) -> void` |
| `SetTerrainRow` | `(row: i32, runs: string, heightStep: f32) -> void` |
| `FinishTerrain` | `() -> Array<i64>` |

### `lantern:::physics`

| Function | Signature |
| --- | --- |
| `Raycast` | `(origin: lantern:::math:::Vec3, direction: lantern:::math:::Vec3, maxDistance: f32) -> lantern:::physics:::RayHit?` |
| `SphereCast` | `(radius: f32, origin: lantern:::math:::Vec3, motion: lantern:::math:::Vec3) -> f32?` |

### `lantern:::navigation`

| Function | Signature |
| --- | --- |
| `Build` | `(radius: f32, height: f32, stepHeight: f32, maxDrop: f32, maxJumpUp: f32, maxJumpAcross: f32) -> i32` |
| `Clear` | `() -> void` |
| `NodeCount` | `() -> i32` |
| `FindPath` | `(from: lantern:::math:::Vec3, to: lantern:::math:::Vec3) -> lantern:::navigation:::Path` |
| `FindRoute` | `(from: lantern:::math:::Vec3, to: lantern:::math:::Vec3, allowFragile: bool) -> lantern:::navigation:::Path` |
| `AddGate` | `(center: lantern:::math:::Vec3, halfExtents: lantern:::math:::Vec3, isOpen: bool) -> i32` |
| `AddSurface` | `(center: lantern:::math:::Vec3, halfExtents: lantern:::math:::Vec3, isOpen: bool, isFragile: bool, canBeWaitedFor: bool) -> i32` |
| `AddRide` | `(from: lantern:::math:::Vec3, to: lantern:::math:::Vec3, reach: f32) -> i32` |
| `SetFeatureAvailable` | `(feature: i32, isAvailable: bool) -> void` |
| `IsFeatureAvailable` | `(feature: i32) -> bool` |
| `Revision` | `() -> i32` |
| `IsReachable` | `(from: lantern:::math:::Vec3, to: lantern:::math:::Vec3) -> bool` |

### `lantern:::camera`

| Function | Signature |
| --- | --- |
| `LookAt` | `(eye: lantern:::math:::Vec3, target: lantern:::math:::Vec3) -> void` |
| `SetFieldOfView` | `(degrees: f32) -> void` |
| `SetCutawayFocus` | `(focus: lantern:::math:::Vec3, radius: f32, strength: f32, floorHeight: f32) -> void` |
| `SetCutawayInk` | `(ink: string, paper: string) -> void` |

### `lantern:::renderer`

| Function | Signature |
| --- | --- |
| `SetClearColor` | `(color: string) -> void` |
| `SetFog` | `(start: f32, end: f32) -> void` |

### `lantern:::screen`

| Function | Signature |
| --- | --- |
| `Width` | `() -> f32` |
| `Height` | `() -> f32` |
| `UiScale` | `() -> f32` |
| `SetMouseCaptured` | `(captured: bool) -> void` |

### `lantern:::lights`

| Function | Signature |
| --- | --- |
| `SetSun` | `(direction: lantern:::math:::Vec3, color: string, skyAmbient: string, groundAmbient: string) -> void` |
| `SetSunShadows` | `(enabled: bool) -> void` |
| `SetShadowQuality` | `(enabled: bool, sunMapSize: i64, localTileSize: i64, distance: f32) -> void` |
| `SetShadowSoftness` | `(softness: f32, samples: i64, blendCascades: bool) -> void` |
| `AddPoint` | `(position: lantern:::math:::Vec3, color: string, strength: f32, range: f32) -> i64` |
| `AddSpot` | `(position: lantern:::math:::Vec3, target: lantern:::math:::Vec3, color: string, strength: f32, range: f32, innerDegrees: f32, outerDegrees: f32) -> i64` |
| `Move` | `(light: i64, position: lantern:::math:::Vec3) -> void` |
| `Aim` | `(light: i64, target: lantern:::math:::Vec3) -> void` |
| `SetColor` | `(light: i64, color: string, strength: f32) -> void` |
| `SetShadows` | `(light: i64, enabled: bool) -> void` |
| `Remove` | `(light: i64) -> void` |
| `Count` | `() -> i64` |

### `lantern:::graphics`

| Function | Signature |
| --- | --- |
| `SetQuality` | `(level: string) -> void` |
| `SetBloom` | `(enabled: bool, strength: f32, threshold: f32) -> void` |
| `SetAntiAliasing` | `(enabled: bool) -> void` |
| `SetAmbientOcclusion` | `(enabled: bool, radius: f32, intensity: f32) -> void` |
| `SetScreenSpaceReflections` | `(enabled: bool, intensity: f32, maxDistance: f32) -> void` |
| `AddBlobShadow` | `(center: lantern:::math:::Vec3, radius: f32, strength: f32) -> void` |
| `SetBlobShadows` | `(enabled: bool) -> void` |
| `SetColorGrade` | `(saturation: f32, contrast: f32, tint: string, vignette: f32) -> void` |
| `SetInkOutlines` | `(enabled: bool, width: f32, ink: string) -> void` |
| `SetInkedShading` | `(enabled: bool, bands: i32, softness: f32, shadowTint: string, shadowWarmth: f32) -> void` |
| `SetPenHatching` | `(strength: f32, spacing: f32, ink: string) -> void` |
| `SetPaperTones` | `(shadows: string, midtones: string, highlights: string, blackPoint: string, grain: f32) -> void` |
| `SetWetWorld` | `(wetness: f32, puddles: f32) -> void` |
| `SetExposure` | `(exposure: f32) -> void` |
| `SetToneMapper` | `(name: string) -> void` |

### `lantern:::sky`

| Function | Signature |
| --- | --- |
| `SetColors` | `(zenith: string, horizon: string, ground: string) -> void` |
| `SetSunDisc` | `(radiusDegrees: f32, strength: f32) -> void` |
| `SetLighting` | `(strength: f32, intensity: f32) -> void` |
| `SetEnabled` | `(enabled: bool) -> void` |

### `lantern:::atmosphere`

| Function | Signature |
| --- | --- |
| `SetHeightFog` | `(enabled: bool, density: f32, heightFalloff: f32, baseHeight: f32) -> void` |
| `SetFogColor` | `(color: string, sunScattering: f32) -> void` |
| `SetLightShafts` | `(enabled: bool, strength: f32, decay: f32) -> void` |

### `lantern:::particles`

| Function | Signature |
| --- | --- |
| `Emit` | `(position: lantern:::math:::Vec3, velocity: lantern:::math:::Vec3, color: string, life: f32, length: f32, gravity: f32) -> void` |
| `Clear` | `() -> void` |
| `Count` | `() -> i64` |

### `lantern:::audio`

| Function | Signature |
| --- | --- |
| `Load` | `(name: string, path: string) -> void` |
| `Play` | `(name: string, volume: f32) -> void` |
| `PlayOn` | `(name: string, bus: string, volume: f32, pitch: f32) -> void` |
| `PlayAt` | `(name: string, bus: string, position: lantern:::math:::Vec3, volume: f32, pitch: f32, minDistance: f32, maxDistance: f32) -> void` |
| `PlayMusic` | `(name: string) -> void` |
| `StopMusic` | `() -> void` |
| `SetListener` | `(position: lantern:::math:::Vec3, forward: lantern:::math:::Vec3, up: lantern:::math:::Vec3) -> void` |
| `SetBusVolume` | `(bus: string, volume: f32) -> void` |
| `BusVolume` | `(bus: string) -> f32` |
| `SetBusMuted` | `(bus: string, muted: bool) -> void` |
| `StartLayer` | `(layer: string, sound: string, bus: string, volume: f32, level: f32) -> bool` |
| `StartEmitter` | `(emitter: string, sound: string, bus: string, position: lantern:::math:::Vec3, volume: f32, minDistance: f32, maxDistance: f32) -> bool` |
| `FadeLayer` | `(layer: string, level: f32, seconds: f32) -> void` |
| `MoveEmitter` | `(emitter: string, position: lantern:::math:::Vec3) -> void` |
| `StopLayer` | `(layer: string, seconds: f32) -> void` |
| `StopAllLayers` | `(seconds: f32) -> void` |
| `LayerLevel` | `(layer: string) -> f32` |
| `IsPlaying` | `(layer: string) -> bool` |

### `lantern:::overlay`

| Function | Signature |
| --- | --- |
| `Rect` | `(x: f32, y: f32, width: f32, height: f32, color: string) -> void` |
| `Text` | `(text: string, x: f32, y: f32, scale: f32, color: string) -> void` |
| `TextWidth` | `(text: string, scale: f32) -> f32` |
| `TextHeight` | `(text: string, scale: f32) -> f32` |
| `GlyphSize` | `() -> f32` |

### `lantern:::ui`

| Function | Signature |
| --- | --- |
| `Mount` | `(file: string, component: string) -> i32` |
| `Unmount` | `(mount: i32) -> void` |
| `SetNavigation` | `(previous: string, next: string, confirm: string) -> void` |
| `SetDirections` | `(up: string, down: string, left: string, right: string) -> void` |
| `SetTextScale` | `(scale: f32) -> void` |
| `FocusedButton` | `() -> i32` |

### `lantern:::files`

| Function | Signature |
| --- | --- |
| `ReadText` | `(path: string) -> string` |
| `Fingerprint` | `(text: string) -> string` |

### `lantern:::modes`

| Function | Signature |
| --- | --- |
| `Push` | `(mode: lantern:::modes:::Mode) -> void` |
| `Pop` | `() -> void` |
| `PopAll` | `() -> void` |
| `Depth` | `() -> i32` |

### `lantern:::save`

| Function | Signature |
| --- | --- |
| `Write` | `(slot: string, typeName: string, formatVersion: i32, valueJson: string) -> void` |
| `Exists` | `(slot: string) -> bool` |
| `FormatVersion` | `(slot: string) -> i32` |
| `Read` | `(slot: string) -> string` |
| `Delete` | `(slot: string) -> void` |

### `lantern:::debug`

| Function | Signature |
| --- | --- |
| `SetValue` | `(path: string, value: string) -> void` |
| `SetPage` | `(group: string, page: string) -> void` |
| `IsHudVisible` | `() -> bool` |
| `SetHudVisible` | `(visible: bool) -> void` |
| `Capsule` | `(center: lantern:::math:::Vec3, radius: f32, halfSegment: f32, color: string) -> void` |
| `Sphere` | `(center: lantern:::math:::Vec3, radius: f32, color: string) -> void` |
| `Arrow` | `(start: lantern:::math:::Vec3, vector: lantern:::math:::Vec3, color: string) -> void` |
| `Line` | `(start: lantern:::math:::Vec3, end: lantern:::math:::Vec3, color: string) -> void` |
| `CollisionNear` | `(center: lantern:::math:::Vec3, halfExtent: f32, color: string) -> void` |

### Types


#### `lantern:::math:::Vec3`

| Member | Signature |
| --- | --- |
| field `x` | `() -> f32` |
| field `y` | `() -> f32` |
| field `z` | `() -> f32` |
| static `Zero` | `() -> lantern:::math:::Vec3` |
| static `Up` | `() -> lantern:::math:::Vec3` |
| static `Down` | `() -> lantern:::math:::Vec3` |
| static `FromYaw` | `(yaw: f32) -> lantern:::math:::Vec3` |
| method `Cross` | `(other: lantern:::math:::Vec3) -> lantern:::math:::Vec3` |
| method `Normalized` | `() -> lantern:::math:::Vec3` |
| method `Horizontal` | `() -> lantern:::math:::Vec3` |
| method `WithX` | `(x: f32) -> lantern:::math:::Vec3` |
| method `WithY` | `(y: f32) -> lantern:::math:::Vec3` |
| method `WithZ` | `(z: f32) -> lantern:::math:::Vec3` |
| method `ClampLength` | `(maximum: f32) -> lantern:::math:::Vec3` |
| method `Lerp` | `(other: lantern:::math:::Vec3, t: f32) -> lantern:::math:::Vec3` |
| method `Clamp` | `(minimum: lantern:::math:::Vec3, maximum: lantern:::math:::Vec3) -> lantern:::math:::Vec3` |
| method `Dot` | `(other: lantern:::math:::Vec3) -> f32` |
| method `Length` | `() -> f32` |
| method `LengthSquared` | `() -> f32` |
| method `DistanceTo` | `(other: lantern:::math:::Vec3) -> f32` |
| method `Yaw` | `() -> f32` |
| operator `+` | `(other: lantern:::math:::Vec3) -> lantern:::math:::Vec3` |
| operator `-` | `(other: lantern:::math:::Vec3) -> lantern:::math:::Vec3` |
| operator `*` | `(scalar: f32) -> lantern:::math:::Vec3` |
| operator `/` | `(scalar: f32) -> lantern:::math:::Vec3` |
| operator `-` | `() -> lantern:::math:::Vec3` |

#### `lantern:::math:::Vec2`

| Member | Signature |
| --- | --- |
| field `x` | `() -> f32` |
| field `y` | `() -> f32` |
| static `Zero` | `() -> lantern:::math:::Vec2` |
| method `Length` | `() -> f32` |
| method `ClampLength` | `(maximum: f32) -> lantern:::math:::Vec2` |
| method `Normalized` | `() -> lantern:::math:::Vec2` |
| operator `-` | `() -> lantern:::math:::Vec2` |
| operator `+` | `(other: lantern:::math:::Vec2) -> lantern:::math:::Vec2` |
| operator `-` | `(other: lantern:::math:::Vec2) -> lantern:::math:::Vec2` |
| operator `*` | `(scalar: f32) -> lantern:::math:::Vec2` |
| operator `/` | `(scalar: f32) -> lantern:::math:::Vec2` |

#### `lantern:::physics:::RayHit`

| Member | Signature |
| --- | --- |
| method `Distance` | `() -> f32` |
| method `Point` | `() -> lantern:::math:::Vec3` |
| method `Normal` | `() -> lantern:::math:::Vec3` |

#### `lantern:::navigation:::Path`

| Member | Signature |
| --- | --- |
| method `Count` | `() -> i32` |
| method `IsComplete` | `() -> bool` |
| method `Point` | `(index: i32) -> lantern:::math:::Vec3` |
| method `Link` | `(index: i32) -> i32` |
| method `Feature` | `(index: i32) -> i32` |

#### `lantern:::physics:::ControllerStep`

| Member | Signature |
| --- | --- |
| method `Jumped` | `() -> bool` |
| method `Landed` | `() -> bool` |
| method `LandingSpeed` | `() -> f32` |
| method `HitCeiling` | `() -> bool` |

#### `lantern:::physics:::CharacterController`

| Member | Signature |
| --- | --- |
| constructor `constructor` | `(radius: f32, height: f32, feet: lantern:::math:::Vec3) -> void` |
| method `Step` | `(moveDirection: lantern:::math:::Vec3, jumpPressed: bool, jumpHeld: bool, dt: f32) -> lantern:::physics:::ControllerStep` |
| method `Teleport` | `(feet: lantern:::math:::Vec3) -> void` |
| method `FindLedge` | `(direction: lantern:::math:::Vec3) -> bool` |
| method `LedgeStandPoint` | `() -> lantern:::math:::Vec3` |
| method `FeetPosition` | `() -> lantern:::math:::Vec3` |
| method `CapsuleCenter` | `() -> lantern:::math:::Vec3` |
| method `Velocity` | `() -> lantern:::math:::Vec3` |
| method `GroundNormal` | `() -> lantern:::math:::Vec3` |
| method `IsGrounded` | `() -> bool` |
| method `Radius` | `() -> f32` |
| method `Height` | `() -> f32` |
| method `HalfSegment` | `() -> f32` |
| method `SetWalkSpeed` | `(metresPerSecond: f32) -> void` |
| method `SetJumpHeight` | `(metres: f32) -> void` |
| method `SetGravity` | `(metresPerSecondSquared: f32) -> void` |
| method `SetKeepsPlatformSpeedInAir` | `(enabled: bool) -> void` |

#### `lantern:::sonder:::World`

The engine's Sonder world (see the Sonder section). Methods marked `~` change the world; the others only read it,
though a read may catch someone up to the clock first, and sending settings counts as a read.

| Member | Signature |
| --- | --- |
| constructor `constructor` | `() -> void` |
| method `SetFlags` | `(personality: bool, relationships: bool, romance: bool, scheduler: bool, attraction: bool, lives: bool) -> void` |
| method `SetSettings` | `(familiarityCeilingWithoutTier: f32, relaxRatePerDayPart: f32, realConversationTier: i32, romanceAttraction: f32, firstContactIntensity: f32, strangersPerPart: i32, preferenceShiftRate: f32) -> void` |
| method `SetCalendar` | `(dayPartNames: Array<string>, weekdayNames: Array<string>) -> void` |
| method `ClearConversationTiers` | `() -> void` |
| method `AddConversationTier` | `(minimumSharedLevel: i32, familiarityCeiling: f32, opensKinds: i32) -> void` |
| method `SetPlayer` | `(id: string, sex: string) -> void` |
| method `SetPlayerProfile` | `(socialDrive: f32, attachmentStyle: f32, stressResponse: f32, decisionBasis: f32, stabilityNeed: f32, riskTolerance: f32, partnerExclusivity: f32, relationshipPriority: f32, selfishness: f32) -> void` |
| method `ClearPlayerLanguages` | `() -> void` |
| method `AddPlayerLanguage` | `(language: string, level: i32) -> void` |
| method `ClearPlayerTraits` | `() -> void` |
| method `AddPlayerTrait` | `(tag: string) -> void` |
| method `BeginPerson`~ | `(id: string, displayName: string, homeAreaId: string, sex: string, speaksOnly: string) -> void` |
| method `DraftPersonality`~ | `(socialDrive: f32, attachmentStyle: f32, stressResponse: f32, decisionBasis: f32, stabilityNeed: f32, riskTolerance: f32, partnerExclusivity: f32, relationshipPriority: f32, selfishness: f32) -> void` |
| method `DraftLanguage`~ | `(language: string, level: i32) -> void` |
| method `DraftGrowth`~ | `(language: string, sessionsPerStep: i32, cap: i32) -> void` |
| method `DraftTask`~ | `(weekdays: i32, dayParts: i32, areaId: string, spot: string, activityTag: string, teaches: string, urgency: f32, importance: f32) -> void` |
| method `DraftTaskTimes`~ | `(startMinute: i32, endMinute: i32) -> void` |
| method `DraftTrait`~ | `(tag: string) -> void` |
| method `DraftPreference`~ | `(tag: string, weight: f32) -> void` |
| method `DraftPersonalityPreference`~ | `(dimension: string, value: f32, weight: f32) -> void` |
| method `DraftReceptivity`~ | `(generalReceptivity: f32) -> void` |
| method `DraftRomanticInterest`~ | `(sex: string) -> void` |
| method `DraftGuilt`~ | `(guilt: f32) -> void` |
| method `DraftSecret`~ | `(otherId: string) -> void` |
| method `FinishPerson`~ | `() -> void` |
| method `ClearSchedule`~ | `(id: string) -> void` |
| method `AddTask`~ | `(id: string, weekdays: i32, dayParts: i32, areaId: string, spot: string, activityTag: string, teaches: string, urgency: f32, importance: f32) -> void` |
| method `AddTaskTimes`~ | `(id: string, startMinute: i32, endMinute: i32) -> void` |
| method `ScheduleChanged`~ | `(id: string) -> void` |
| method `HasPerson` | `(id: string) -> bool` |
| method `PeopleCount` | `() -> i32` |
| method `PlacedCount` | `() -> i32` |
| method `WorkOutWhereabouts`~ | `() -> void` |
| method `PersonIds` | `() -> Array<string>` |
| method `ProfileOf` | `(id: string) -> Array<f64>` |
| method `PersonalityPreferencesOf` | `(id: string) -> Array<f64>` |
| method `GuiltOf` | `(id: string) -> f32` |
| method `SecretsOf` | `(id: string) -> Array<string>` |
| method `RestoreConscience`~ | `(id: string, guilt: f32, partnerExclusivity: f32) -> void` |
| method `AddSecret`~ | `(id: string, otherId: string) -> void` |
| method `PartnerOf` | `(id: string) -> string` |
| method `LanguagesNow` | `(id: string) -> Array<string>` |
| method `LanguageLevelsNow` | `(id: string) -> Array<i64>` |
| method `EnterArea`~ | `(areaId: string) -> void` |
| method `AdvanceDayPart`~ | `() -> void` |
| method `AdvanceDayParts`~ | `(count: i32) -> void` |
| method `AdvanceTo`~ | `(partOfDay: i32) -> void` |
| method `DayPart` | `() -> i64` |
| method `SetPartStart` | `(part: i32, startMinute: i32) -> void` |
| method `MinuteOfPart` | `() -> i32` |
| method `SetMinuteOfPart`~ | `(minute: i32) -> void` |
| method `SetDayPart`~ | `(dayPart: i64) -> void` |
| method `Now` | `() -> string` |
| method `PartOfDay` | `() -> i32` |
| method `Weekday` | `() -> i32` |
| method `PlayerAreaId` | `() -> string` |
| method `ActiveIds` | `() -> Array<string>` |
| method `PeopleIn` | `(areaId: string) -> Array<string>` |
| method `AreaNow` | `(id: string) -> string` |
| method `TaskNow` | `(id: string) -> Array<string>` |
| method `TaskNumbersNow` | `(id: string) -> Array<f64>` |
| method `WillStopFor` | `(id: string, interrupterId: string, priority: f32, social: bool) -> bool` |
| method `Fire`~ | `(instigator: string, target: string, kind: i32, intensity: f32, dayPart: i64) -> bool` |
| method `Edge` | `(fromId: string, toId: string) -> Array<f64>` |
| method `StoredEdge` | `(fromId: string, toId: string) -> Array<f64>` |
| method `EdgeLogNumbers` | `(fromId: string, toId: string) -> Array<f64>` |
| method `EdgeLogIds` | `(fromId: string, toId: string) -> Array<string>` |
| method `OutgoingIds` | `(id: string) -> Array<string>` |
| method `RestoreEdge`~ | `(fromId: string, toId: string, kind: i32, affinity: f32, trust: f32, familiarity: f32, exclusivity: f32, firstRealConversationDayPart: i64) -> bool` |
| method `RememberOnEdge`~ | `(fromId: string, toId: string, instigatorId: string, targetId: string, kind: i32, intensity: f32, dayPart: i64) -> void` |
| method `RelaxEdge`~ | `(fromId: string, toId: string, dayParts: i64) -> void` |
| method `EligibleKinds` | `(fromId: string, toId: string) -> Array<i64>` |
| method `ChangeKind`~ | `(fromId: string, toId: string, kind: i32) -> bool` |
| method `SetKind`~ | `(fromId: string, toId: string, kind: i32) -> bool` |
| method `EndRelationship`~ | `(fromId: string, toId: string) -> void` |
| method `Strayed`~ | `(id: string, loverId: string, salt: i64, index: i64) -> void` |
| method `FoundOut`~ | `(cheaterId: string, partnerId: string, loverIds: Array<string>, confessed: bool) -> void` |
| method `TemptationToward` | `(id: string, otherId: string) -> f32` |
| method `AttractionTo` | `(fromId: string, toId: string) -> f32` |
| method `CouldFallFor` | `(fromId: string, toId: string) -> bool` |
| method `Knows` | `(fromId: string, toId: string) -> bool` |
| method `SharedLevelBetween` | `(firstId: string, secondId: string) -> i32` |
| method `SharedLevelWithPlayer` | `(id: string) -> i32` |
| method `FamiliarityCeiling` | `(sharedLevel: i32) -> f32` |
| method `IsActive` | `(id: string) -> bool` |
| method `LastSimulatedDayPartOf` | `(id: string) -> i64` |
| method `SessionsTowardNextStep` | `(id: string, language: string) -> i32` |
| method `ContactLikelihood` | `(fromId: string, toId: string) -> f32` |
| method `LifeEventCount` | `() -> i32` |
| method `LifeEventKind` | `(index: i32) -> i32` |
| method `LifeEventIds` | `(index: i32) -> Array<string>` |
| method `ClearLifeEvents`~ | `() -> void` |
| method `DescribeLifeEvents` | `() -> string` |
| method `FirstContacts` | `() -> Array<string>` |
| method `Step`~ | `(budgetMilliseconds: f32) -> i32` |
| method `OwedRoundCount` | `() -> i32` |
| method `SetBackground`~ | `(on: bool) -> void` |
| method `Background` | `() -> bool` |
| method `DescribeBackground` | `() -> string` |
| method `SettleOwedRounds`~ | `() -> void` |
| method `AwayLifeEventCount` | `() -> i32` |
| method `AwayLifeEventKind` | `(index: i32) -> i32` |
| method `AwayLifeEventIds` | `(index: i32) -> Array<string>` |
| method `ClearAwayLifeEvents`~ | `() -> void` |
| method `KnowPlayer` | `() -> Array<string>` |
| method `SetKnowledge` | `(on: bool) -> void` |
| method `SetGossip` | `(on: bool) -> void` |
| method `Gossip`~ | `(teller: string, listener: string, salt: i64) -> i32` |
| method `TellPlayer`~ | `(teller: string) -> i64` |
| method `SetMood` | `(on: bool) -> void` |
| method `MoodOf` | `(id: string) -> Array<f64>` |
| method `MoodRecord` | `(id: string) -> Array<f64>` |
| method `MoodIds` | `() -> Array<string>` |
| method `RestoreMood`~ | `(id: string, good: f32, bad: f32, loss: f32, arrival: f32) -> void` |
| method `SetNeeds`~ | `(id: string, comfort: f32, rest: f32) -> void` |
| method `NewArrival`~ | `(id: string) -> void` |
| method `SetPlans` | `(on: bool) -> void` |
| method `ProposePlan`~ | `(organiser: string, invited: string, areaId: string, spot: string, activity: string, daysAhead: i32, clockMinute: i32, minutes: i32) -> i64` |
| method `AnswerPlan`~ | `(plan: i64, id: string, answer: i32) -> bool` |
| method `DecidePlan`~ | `(plan: i64) -> i32` |
| method `CancelPlan`~ | `(plan: i64, id: string) -> bool` |
| method `ShowUp`~ | `(plan: i64, id: string) -> void` |
| method `PlanIds` | `() -> Array<i64>` |
| method `PlanNumbers` | `(plan: i64) -> Array<f64>` |
| method `PlanNames` | `(plan: i64) -> Array<string>` |
| method `ClearPlans`~ | `() -> void` |
| method `RestorePlan`~ | `(plan: i64, organiser: string, invited: string, areaId: string, spot: string, activity: string, start: i64, minutes: i32, proposedAt: i64, organiserAnswer: i32, invitedAnswer: i32, organiserArrived: i64, invitedArrived: i64, outcome: i32) -> void` |
| method `ClearConversationLibrary`~ | `() -> void` |
| method `AddSpeechAct`~ | `(name: string) -> void` |
| method `SetActLean`~ | `(name: string, dimension: i32, lean: f32) -> void` |
| method `AddPairing`~ | `(after: string, reply: string, weight: f32) -> void` |
| method `AddLine`~ | `(id: string, act: string, topic: string, voice: string, tier: i32, mood: i32, channel: i32, needsFact: i32, weight: f32) -> void` |
| method `LineCount` | `() -> i32` |
| method `ActLeaning` | `(speaker: string, act: string) -> f32` |
| method `ClosenessBetween` | `(speaker: string, listener: string) -> i32` |
| method `PickReplyAct` | `(speaker: string, listener: string, after: string, salt: i64) -> string` |
| method `OfferActs` | `(after: string, count: i32) -> Array<string>` |
| method `PickLine`~ | `(speaker: string, listener: string, act: string, topic: string, channel: i32, salt: i64) -> string` |
| method `AddTopic`~ | `(topic: string, minimumTier: i32) -> void` |
| method `SetTopicLean`~ | `(topic: string, dimension: i32, lean: f32) -> void` |
| method `AddTopicLink`~ | `(from: string, to: string, weight: f32) -> void` |
| method `TopicCount` | `() -> i32` |
| method `SetInterests`~ | `(id: string, interests: Array<string>) -> void` |
| method `TopicPull` | `(speaker: string, listener: string, topic: string) -> f32` |
| method `TopicOpen` | `(speaker: string, listener: string, topic: string) -> bool` |
| method `NextTopic` | `(speaker: string, listener: string, current: string, salt: i64) -> string` |
| method `LeadTopics` | `(speaker: string, listener: string, current: string, count: i32) -> Array<string>` |
| method `StartInterest` | `(speaker: string, listener: string) -> f32` |
| method `NextInterest` | `(speaker: string, listener: string, interest: f32, topic: string) -> f32` |
| method `InterestBand` | `(interest: f32) -> i32` |
| method `OpenThread`~ | `(first: string, second: string, topic: string, kind: i32, weight: f32) -> void` |
| method `CloseThread`~ | `(first: string, second: string, topic: string) -> void` |
| method `ThreadCount` | `() -> i32` |
| method `ThreadNames` | `(index: i32) -> Array<string>` |
| method `ThreadNumbers` | `(index: i32) -> Array<f64>` |
| method `ClearThreads`~ | `() -> void` |
| method `RestoreThread`~ | `(first: string, second: string, topic: string, kind: i32, weight: f32, dayPart: i64) -> void` |
| method `TextReplyDelay` | `(speaker: string, listener: string, salt: i64) -> i32` |
| method `ReadPatience` | `(id: string) -> i32` |
| method `SetVoice`~ | `(id: string, voice: string) -> void` |
| method `SetLying` | `(on: bool) -> void` |
| method `LieLikelihood` | `(liar: string, listener: string, fact: i64) -> f32` |
| method `WouldLie` | `(liar: string, listener: string, fact: i64, salt: i64) -> bool` |
| method `TellLie`~ | `(liar: string, listener: string, truth: i64) -> i64` |
| method `TakeCaught`~ | `(liar: string, listener: string) -> i32` |
| method `SecretOf` | `(person: string, listener: string) -> i64` |
| method `AttentionFact`~ | `(other: string) -> i64` |
| method `LieCount` | `() -> i32` |
| method `LieNames` | `(index: i32) -> Array<string>` |
| method `LieNumbers` | `(index: i32) -> Array<f64>` |
| method `ClearLies`~ | `() -> void` |
| method `RestoreLie`~ | `(fact: i64, truth: i64, liar: string, listener: string, weight: f32, caught: bool) -> void` |
| method `NoteAttention`~ | `(id: string, amount: f32) -> void` |
| method `AttentionOf` | `(id: string) -> f32` |
| method `AttentionShare` | `(id: string) -> f32` |
| method `AttentionDrop` | `(id: string) -> f32` |
| method `KeptShare` | `(id: string) -> f32` |
| method `AttentionIds` | `() -> Array<string>` |
| method `RestoreAttention`~ | `(id: string, amount: f32, share: f32) -> void` |
| method `ClearKnowledge`~ | `() -> void` |
| method `AddFact`~ | `(kind: i32, subject: string, other: string, topic: string, detail: i32, salience: f32, sensitivity: f32, isTrue: bool, contradicts: i64) -> i64` |
| method `Learn`~ | `(holder: string, fact: i64, heardFrom: string, belief: f32) -> bool` |
| method `Forget`~ | `(holder: string, fact: i64) -> void` |
| method `BeliefIn` | `(holder: string, fact: i64) -> f32` |
| method `KnowingNumbers` | `(holder: string) -> Array<f64>` |
| method `KnowingSources` | `(holder: string) -> Array<string>` |
| method `FactNumbers` | `(fact: i64) -> Array<f64>` |
| method `FactIds` | `(fact: i64) -> Array<string>` |
| method `FactIdsInPool` | `() -> Array<i64>` |
| method `KnowledgeHolders` | `() -> Array<string>` |
| method `RestoreFact`~ | `(id: i64, kind: i32, subject: string, other: string, topic: string, detail: i32, salience: f32, sensitivity: f32, isTrue: bool, contradicts: i64, dayPart: i64, minute: i32) -> void` |
| method `RestoreKnowing`~ | `(holder: string, fact: i64, heardFrom: string, heardAt: i64, belief: f32) -> void` |

#### `lantern:::ui:::Element`

A handle type with no members of its own; it is only passed around.

