# Decisions log

Dean handed over the decisions for the overnight build on 2026-10-26. Each entry says what was
decided, why, and how to undo it. Newest entries go at the bottom.

## Index

Decisions are numbered in the order they were made, without gaps. A new decision takes the next number, and a pull
request that adds one to a branch that has since gained another renumbers its own. This table lists D-001 to D-073; a
later decision is in the log below and is added here when someone next tidies it. `grep '^## D-' docs/decisions.md` lists
every entry.

| Number | Decision |
| --- | --- |
| D-001 | Work on a branch based on `proto` |
| D-002 | Nyx C ABI comes from the `nyx-capi` pull request branch |
| D-003 | SDL3 through `sdl3-sys`, bundled by default |
| D-004 | Shaders: WGSL compiled to SPIR-V and MSL by naga at build time (superseded: shaders are GLSL, built with `glslangValidator` and `spirv-cross`; see `running.md`) |
| D-005 | Text: embedded 8×8 bitmap font |
| D-006 | Audio: WAV only, mixed on the main thread |
| D-007 | Collision: our own kinematic collision, no physics crate |
| D-008 | Assets are generated and committed |
| D-009 | Windows renders through Vulkan |
| D-010 | One rustfmt configuration for the whole workspace |
| D-011 | The frame loop is a struct driven one frame at a time |
| D-012 | Minimised windows pause the simulation |
| D-013 | Rendering details chosen for M2 |
| D-014 | Scene, assets and audio wiring (M3) |
| D-015 | Collision and character controller (M4) |
| D-016 | Platformer slice details (M5) |
| D-017 | Nyx scripting layer (M6) |
| D-018 | The world file is the seam between the game and the editor |
| D-019 | The game describes itself to the editor with a palette |
| D-020 | The editor's split: Rust logic and viewport, Nyx/Chaos/Cosmos panels |
| D-021 | The viewport renders off-screen and is copied into a Penumbra texture |
| D-022 | The editor links the system SDL3, and the C API's rules |
| D-023 | All game code is Nyx; engine code is Rust (2026-10-27) |
| D-024 | Direct calls replace the snapshot and command queue |
| D-025 | One generic runner: `lantern` and `game.json` |
| D-026 | The level is the editor's world file |
| D-027 | The engine keeps F5 and F1 |
| D-028 | Reload restarts the whole game |
| D-029 | Vectors are host value types |
| D-030 | Nyx gaps go on the Game Engine epic |
| D-031 | The viewport is a Chaos primitive, not a native widget |
| D-032 | Editor UI state lives in one Nyx `Application` |
| D-033 | Menus, popups, tooltips and dialogs are portals built from frames |
| D-034 | Shortcuts are split between Nyx and the viewport |
| D-035 | Preferences are a flat JSON file |
| D-036 | Play in editor runs the real game on a scratch level |
| D-037 | The stack is pinned by branch, overridable per checkout |
| D-038 | Editing operations are editor-core methods with one undo entry each |
| D-039 | Thumbnails and previews are rendered by the backend |
| D-040 | Penumbra's closed dropdown draws its label |
| D-041 | The hosts describe their names to nyx-lsp |
| D-042 | The game code reads as a tutorial |
| D-043 | The game's UI is Chaos and Cosmos |
| D-044 | Mouse in the in-game UI; Ui::: removed; elements are lantern:::ui:::Element |
| D-045 | Every engine name is under lantern::: |
| D-046 | The Nox engine links Nyx and the Chaos bridge as one library |
| D-047 | The Nox game host keeps the game's UI in a GameUiState the session owns |
| D-048 | The Nox editor model keeps the Rust shapes, with sorted arrays for maps |
| D-049 | Nox gizmo handles are a struct, and the viewport build waits for the session |
| D-050 | The Nox editor session takes its drag out of the session while it works on it |
| D-051 | The Nox editor backend is a static library behind the same C header |
| D-052 | The view cube is drawn by the Nox editor into the viewport's overlay |
| D-053 | Clicking the same spot again selects the next entity behind |
| D-054 | Outliner rows reorder by dropping on the line between them |
| D-055 | EditorApplication only sets up the application; behaviour lives in services and components |
| D-056 | The Nox host is the world editor's only host |
| D-057 | The engine is laid out one folder per domain, with SDL behind a facade folder |
| D-058 | Lights are plain data in RenderWorld: one sun, up to eight local lights, a PBR-lite material |
| D-059 | Shadows come from depth maps in two atlases, filtered with PCF |
| D-060 | The platformer grows by slices of the Crimson and Thorn mechanics |
| D-061 | Slice 1 of the Crimson and Thorn mechanics: the streets |
| D-062 | Lights in a world file are ordinary entities, found by kind |
| D-063 | Slice 2 of the Crimson and Thorn mechanics: light, thorns, chapters |
| D-064 | The scene is drawn in high dynamic range, then tone mapped, with bloom as an optional pass |
| D-065 | A procedural sky that lights the scene |
| D-066 | FXAA, not MSAA or TAA |
| D-067 | Screen-space ambient occlusion over the depth buffer |
| D-068 | Height fog and light shafts in the composite pass |
| D-069 | A spiral shadow filter and cascade blending, not contact-hardening shadows |
| D-070 | Blob shadows darken surfaces by distance to a point, in the composite pass |
| D-071 | The colour grade is applied after tone mapping, in the composite pass |
| D-072 | Particles are simulated in the engine and drawn as fading line streaks |
| D-073 | Normal maps use a cotangent frame from screen-space derivatives |

## D-001 Work on a branch based on `proto`

All work is on `claude/project-thread-mxbapl`, branched from `proto` and opened as a pull request
into `proto`. Nothing is merged into `main`. Merge or rebase it into `proto` when happy.

## D-002 Nyx C ABI comes from the `nyx-capi` pull request branch

`nyx-sys` builds `nyx-capi-static` from a sibling `nyx-scripting-language` checkout. The C API
(`include/nyx/nyx.h`) is not on that repository's `proto` branch yet; it lives on
`claude/project-thread-qf7t4j` (PR #7). Lantern was built and tested against that branch at
`f5531fc`, with submodules initialised. Once PR #7 merges into `proto`, nothing changes here.

## D-003 SDL3 through `sdl3-sys`, bundled by default

Raw bindings plus our own thin wrappers keep every `unsafe` block in two crates
(`sdl-facade`, `sdl-gpu`). SDL is built from source and statically linked by default (feature
`bundled-sdl`), which makes a clean checkout build the same way on macOS, Arch and Windows. To use
a system SDL3 instead, build with `--no-default-features --features system-sdl` on the game.

## D-004 Shaders: WGSL compiled to SPIR-V and MSL by naga at build time

**Superseded.** This is the Rust engine's shader workflow. The Nox engine writes shaders in GLSL and builds them with `glslangValidator` and `spirv-cross` (`mist run build-shaders`; see `running.md`). The reasoning below is kept as history.

- One source per shader, readable, and no external SDK needed.
- SPIR-V is used by the Vulkan backend (Linux, Windows) and MSL by Metal (macOS).
- SDL GPU's D3D12 backend needs DXIL/DXBC, which naga cannot produce. Windows therefore runs on
  Vulkan. Adding D3D12 later means adding HLSL output and a DXC step; see `future-work.md`.
- SDL expects one combined image-sampler per texture slot on Vulkan. WGSL has separate textures
  and samplers, so the build script maps both to the same descriptor binding, which Vulkan allows
  for a combined image-sampler descriptor. This was checked on Mesa lavapipe with validation
  layers on and no errors.
- `ADJUST_COORDINATE_SPACE` is turned off because SDL GPU already gives the same clip space on
  every backend (checked: positive NDC y lands at the top of the image).

## D-005 Text: embedded 8×8 bitmap font

The brief allowed bitmap or SDF. A bitmap font needs no font file, no licence question (the
glyphs are the public-domain `font8x8_basic` set) and no rasteriser dependency. Text is drawn at a
whole-number scale chosen from the window's pixel density, so it stays sharp on high-DPI screens.
An SDF or TTF atlas can replace `BitmapFont` without touching the UI code. (D-296 added TrueType fonts; the 8x8 font is
still the default and the fallback.)

## D-006 Audio: WAV only, mixed on the main thread

The mixer is pure Rust and testable without a device. Each display frame the game tops up the
SDL audio stream so about 60 ms of audio is queued. That means no locks and no audio callback.
The trade-off is that a very long frame (over ~60 ms) can underrun; the HUD counts underruns.

## D-007 Collision: our own kinematic collision, no physics crate

Capsule casts use conservative advancement against triangles (the closest distance between the
capsule's segment and a triangle bounds how far it can move safely). It is exact enough for a
platformer, needs no special case per shape pair, and handles boxes (as triangles) and triangle
meshes with the same code. Static geometry is bucketed in a uniform grid.

## D-008 Assets are generated and committed

Sounds (jump, land, pickup, menu move/select, a short looping music track), a checker texture and
a small glTF collectible are generated by `tools/asset-gen` and committed under `assets/`, so the
demo works offline and the files are reproducible. Missing files fall back to generated
primitives and silence, with a logged warning.

## D-009 Windows renders through Vulkan

See D-004. SDL is asked for SPIR-V or MSL shader formats, so it picks Vulkan on Windows and
Linux, and Metal on macOS. `LANTERN_GPU_DRIVER=vulkan|metal` forces a driver for testing.

## D-010 One rustfmt configuration for the whole workspace

`rustfmt.toml` sets `max_width = 120` and `use_small_heuristics = "Max"`, close to the style
the existing nyx crates were written in. `cargo fmt --all` was run once over everything,
including `nyx`, `nyx-sys` and `frame-loop`; those files changed formatting only.

## D-011 The frame loop is a struct driven one frame at a time

`FrameLoop::run_frame` does one display frame. `run` just loops it. Tests drive `run_frame`
with a scripted platform to check quit handling, frame-rate independence, latched jump presses
and minimise behaviour without a window.

## D-012 Minimised windows pause the simulation

While minimised the loop runs no fixed steps, skips rendering and sleeps 16 ms per frame. The
first frame after restoring measures zero elapsed time, so the game does not lurch forward.

## D-013 Rendering details chosen for M2

- One render pass per frame: lit meshes, then debug lines (depth-tested, no depth write), then
  the overlay (no depth test, alpha-blended). Every pipeline declares the depth target so they
  can share the pass.
- The swapchain asks for `SDR_LINEAR` (an sRGB format), so shaders write linear colour and the
  hardware encodes it. Where that composition is unavailable the shaders encode instead (a
  uniform flag), so colours look the same either way.
- Textures upload as `R8G8B8A8_UNORM_SRGB`; linear-filtered textures get a full mip chain from
  `SDL_GenerateMipmapsForGPUTexture`.
- Per-frame geometry (lines, overlay) goes through one reusable buffer each, uploaded with
  `cycle = true` so the CPU never waits on the GPU reading last frame's data.
- Deferred destruction is SDL's: `SDL_Release*` waits until command buffers that use the
  resource have finished. On shutdown the renderer waits for idle first.
- Frustum culling uses each mesh's local bounds transformed by the draw's matrix. Opaque draws
  are sorted by texture, then mesh.
- `GpuRenderer::capture` renders off-screen and reads pixels back; the `render_capture`
  integration test uses it to check a cube, a line and overlay text land where expected. It ran
  on Mesa lavapipe (software Vulkan) under Xvfb with Vulkan validation enabled and reported no
  validation errors.

## D-014 Scene, assets and audio wiring (M3)

- **World and stores.** `lantern_engine::world::World` holds names, transforms, a parent and an
  optional `MeshRenderer`. Game-specific data (player state, gems) lives in the game's own
  structs or `ComponentStore<T>`s keyed by `EntityId`. No ECS: the demo has a handful of entity
  kinds, and plain structs keep every piece of state visible in one place.
- **Scenes are tagged entities.** Each entity records the `SceneId` that spawned it;
  `World::despawn_scene` removes exactly those. The app's `LevelScene` also owns the GPU meshes
  it created and releases them in `unload(self, ...)`, which takes the scene by value so it
  cannot be used afterwards. There is no scene stack because the demo has one
  level; game states (menu, playing, paused) live in the app.
- **The level is code** (`apps/platformer-game/src/level.rs`): boxes and ramps only. The same
  data builds render meshes and, from M4, collision, so the two cannot disagree. A scene file
  format is out of scope per the brief.
- **Asset lookup:** `LANTERN_ASSETS`, then `assets/` beside the executable, then the
  repository's `assets/`, then `./assets`. Every file has a generated fallback; a failure is
  logged once with the path and reason, and the game carries on.
- **Generated assets** come from `tools/asset-gen` and are committed (D-008).
  `cargo run -p asset-gen -- --check` compares the files with fresh output. The synthesiser
  uses `f32` maths (`sin`, `powf`), so the check is exact on one machine but may differ by a
  bit on another platform's libm; that is harmless (re-run the generator) and is why the check
  is not part of the test suite.
- **Audio device behind a trait.** `lantern_platform::AudioSink` (sample rate, queued frames,
  push) is implemented by `lantern_sdl_facade::SdlAudioOutput` (an `SDL_AudioStream` on the
  default playback device, `f32` stereo at 48 kHz, no callback). `lantern_engine::audio::
  AudioSystem` mixes on the main thread each frame and tops the queue up to 60 ms. If no device
  opens, the system runs without a sink and every call is a silent no-op.
- **Headless capture.** `LANTERN_CAPTURE_PATH=out.png LANTERN_MAX_FRAMES=n` saves the last
  frame. This is how the scene was checked in the sandbox (Xvfb + lavapipe).

## D-015 Collision and character controller (M4)

- **Casting** is conservative advancement per triangle, using the fact that the distance
  between a translating convex shape and a triangle is convex in time: Newton steps from the
  start never pass the first contact, and a non-decreasing distance means no contact at all.
  Fast moves cannot tunnel (tested at 1000 m per cast through a 2 cm wall).
- **Skin.** The controller casts a capsule inflated by `skin_width` (1 cm), so stopping at a hit
  leaves exactly that gap and sliding never re-hits the surface it slides on. Earlier versions
  pushed out along the normal after each hit; that jittered in corners and was removed.
- **Ledges and stairs.** A capsule's rounded bottom touching an edge reports a tilted normal
  that looks like a steep slope. For "can I stand here?" the controller also ray-checks the
  face just beside the contact (PhysX's controller uses the touched triangle's normal for the
  same reason). Steps up to `step_height` (0.3 m) are climbed with an up / forward / down probe.
- **Ties.** When a cast touches several surfaces at the same fraction (a capsule resting where
  floor meets wall), the one most opposed to the motion wins, so a downward probe reports the
  floor rather than the wall.
- **Moving platforms** are kinematic bodies: triangles in local space plus a transform the
  game sets once per fixed step after `CollisionWorld::begin_step`. A grounded player is
  carried by the body's step motion before moving itself.
- **Feel numbers** (in `ControllerSettings::default`): 6 m/s walk, 50 m/s² ground and 20 m/s²
  air acceleration, 28 m/s² gravity, 1.5 m jump apex with 2.5× gravity after an early release,
  0.1 s coyote time, 0.12 s jump buffer, 46° walkable limit, 0.3 m step, 0.3 m ground snap.
  These were chosen to make the demo course comfortable and are measured by tests rather than
  tuned by feel; Dean should adjust them after playing.
- **The course test** (`apps/platformer-game/src/course_test.rs`) drives a pilot through the
  real level at 30, 60, 144 and 240 Hz display rates and requires it to reach the goal at each.
  This is the M4 gate.
- **Rules seam.** Game rules (gems, platform path, falling) live behind the `GameRules` trait:
  they read a `RulesView`, return `RuleCommand`s and receive `RuleEvent`s. `NativeRules` is the
  Rust version; M6 adds the Nyx version with identical behaviour.

## D-016 Platformer slice details (M5)

The behaviour below still holds; since D-023 it is written in Nyx (`games/platformer/`), and F1 is
the engine's (D-027).

- **Game states** are an enum in the app (`MainMenu`, `Playing`, `Paused`) with the
  transitions written out in `game.rs`, rather than state objects and a state
  machine. Three states with no shared behaviour do not need a framework. The simulation only
  advances while `Playing`; the menu shows the level behind it with a slowly orbiting camera.
- **Menu input** uses the per-frame snapshot (menus are presentation); gameplay uses the
  per-fixed-step snapshot. A menu choice made while drawing is applied at the start of the next
  frame, where the platform is available for mouse capture.
- **Blob shadow.** The player gets a dark disc on the surface below (one ray per step), which
  shrinks with height. Without real shadows it is the cheapest way to judge jumps, and it is a
  well-known platformer technique. Real shadow mapping stays out of scope (brief).
- **Sounds** are triggered by rules (jump, land above 4 m/s, pickup, reset) and by the menus
  (move, select). The music loop starts at launch.
- **Debug views:** F1 toggles the HUD (frame timing, player state, camera, renderer counters,
  audio queue, rules status and errors), F2 the collision view (nearby triangles, player
  capsule, ground normal, velocity, gem trigger spheres). `LANTERN_DEBUG_HUD=1` and
  `LANTERN_COLLISION_VIEW=1` start with them on.
- **Autoplay** (`LANTERN_AUTOPLAY=1`) skips the menu and runs forward with periodic jumps. It
  exists for headless smoke runs together with `LANTERN_MAX_FRAMES` and `LANTERN_CAPTURE_PATH`.

## D-017 Nyx scripting layer (M6)

Superseded on 2026-10-27 by D-023 to D-030: the snapshot, the commands, the native rules and the
`nyx-scripting` feature are gone, and hook errors now carry their Nyx location (D-029).

- **Snapshot in, commands out.** A script never holds a reference into the engine. Before each
  hook, `ScriptedRules` builds a `ScriptSnapshot` (time, pressed and held actions, entity ids
  by name, entity positions and visibility). The host types the script sees (`Game`, `Input`,
  `Entity`, `Sound`, `Vector`) read from that snapshot and queue `ScriptCommand`s for writes.
  The game applies the commands in order after the hook returns, the same way it applies
  `NativeRules`' commands. This keeps the C ABI boundary free of borrowed engine state and makes
  a script error unable to leave the world half-changed mid-step.
- **The API table** is documented at the top of `crates/scripting/src/lib.rs`. Entity ids cross
  the boundary as `i64` (the generational handle's bits). An unknown or stale id throws
  `Error:::NotFound` in the script instead of being ignored, and stale ids in commands are
  dropped on the Rust side.
- **Hooks** are methods on the script's `Application` class (`OnStart`, `OnFixedUpdate`,
  `OnTriggerEnter`, `OnPlayerFell`, `OnJump`, `OnLand`, `OnResetPressed`, `OnExit`). A hook is
  optional: the host scans the source for `Name~:` or `Name::` to decide whether to call it.
  This is a stopgap until the prototype exposes class reflection through its C ABI.
- **Feature gate and fallback.** Scripting is the `nyx-scripting` feature of the game (on by
  default). Without it, with `LANTERN_RULES=native`, or when the script fails to load, the game
  uses `NativeRules`, so it stays playable. A load error is shown on screen (a two-line banner
  plus the full text in the F1 HUD) and logged. The test `nyx_rules_match_the_native_rules`
  runs both rule sets over the same events and requires identical commands.
- **F5 reloads** the script from disk. If the new source fails analysis, the old rules stay in
  place and the error is shown; otherwise `OnStart` runs again.
- **Known gap: hook errors have no line numbers.** Load-time diagnostics carry file and line
  (for example `NYX0341 --> platformer.nyx:78:9`), but a run-time failure from a hook call only
  reports the error variant and message, because that is all the prototype's call API returns.
  Listed in `future-work.md`.
- **Verified** by the host API tests (`crates/scripting/tests/host_api.rs`), the equivalence
  test above, a headless run with the HUD showing `Nyx: platformer.nyx` and zero errors, and a
  deliberately broken copy of the script (an `i32 += 1.0f`) that shows the diagnostic on screen
  and falls back to the native rules without crashing.

## D-018 The world file is the seam between the game and the editor

- **One JSON file per world** (`assets/worlds/*.world.json`), read and written only through
  `lantern-world-format`. An entity has a stable `u64` id, a name, an optional parent, a `kind`
  string, a transform (position, Euler degrees applied Y then X then Z, scale), an optional
  shape (`Box` or `Ramp`), an optional material, tint and collider, and free-form `properties`
  (bool, number, text or 3-vector).
- **The format doesn't know the game.** `kind` and `properties` are plain strings and values.
  The game decides what `gem` or `period_seconds` means. Nyx scripts read them through the game
  host. The editor only displays and edits them.
- **Saved files are diffable.** Keys keep their order, numeric arrays stay on one line, floats
  print in their shortest form, and saving is atomic (write a temporary file, then rename).
  `cargo run -p lantern-world-format --example format-world` rewrites a file in that form.
- **The demo course was exported** from the old `level.rs` into `course.world.json` (29
  entities), so the game and the editor start from the same data. Switching the game to load it
  belongs to the "move all game code into Nyx" work, not the editor.
- **Additive changes only** while the game host is being moved over: new optional fields get
  defaults, and `format_version` changes for anything else.

## D-019 The game describes itself to the editor with a palette

- `assets/editor/palette.json` lists templates (for the Add buttons), marker styles (how to draw
  a shapeless entity of a given kind: cube, sphere, gem, capsule or plane, with a colour) and
  material names. The editor has no game kinds compiled in.
- A missing or broken palette falls back to generic blocks, ramps and markers, so the editor
  can open any world.
- **Why:** this keeps the editor isolated. A different
  game ships a different palette and uses the same editor binary.

## D-020 The editor's split: Rust logic and viewport, Nyx/Chaos/Cosmos panels

- **`lantern-editor-core`** holds every editing rule (undo history with coalescing and preview,
  selection, picking, gizmos, snapping, inspector fields, outline, input state machine, camera)
  with no window or GPU. It has 25 tests.
- **`lantern-editor-backend`** adds the off-screen renderer and a C API, built as a static
  library.
- **`apps/world-editor`** is a Penumbra application built like Pharos: a short C++ `main`, Nyx
  host functions that wrap the C API one to one, one native widget for the viewport, and the
  toolbar, outliner, inspector and status bar in `.chaos`, `.cosmos` and `.nyx`.
- **Why C++ in the middle:** Penumbra, Chaos's runtime and penumbra-ui-backend are C++, and
  Dean asked for the editor front end in Nyx, Chaos and Cosmos with a Rust backend. A C API is
  the narrowest seam between the two languages, and Lantern already uses one for Nyx (D-017).
- **Polling, not callbacks.** The front end reads `lantern_editor_revision()` every frame and
  refreshes its signals only when it changes. No callback crosses the C boundary, so there is
  no re-entrancy between Rust and Nyx.
- **Isolation:** the editor doesn't link the game, and the game doesn't link the editor. Both
  depend on `lantern-world-format` and the shared assets only.

## D-021 The viewport renders off-screen and is copied into a Penumbra texture

- `GpuRenderer::new_offscreen` opens an SDL GPU device without a window. `render_offscreen`
  draws the `RenderWorld` into a colour and depth target, copies the colour into a transfer
  buffer, waits on a fence and returns RGBA8 sRGB pixels. Targets are reused until the size
  changes.
- `LanternViewportWidget` calls `lantern_editor_render` at the widget's physical size, uploads
  the pixels into a streaming `SDL_Texture` and draws it. Input in logical pixels is scaled to
  physical pixels before it goes to Rust.
- **Why a read-back instead of sharing a GPU texture:** Penumbra draws with `SDL_Renderer`, and
  the editor's 3D view uses SDL GPU. SDL 3 has no supported way to share a texture between the
  two. The copy is about 6 MB a frame for a 1600×900 viewport and needs no changes to Penumbra. Sharing
  the texture is listed as future work if profiling shows the copy matters.
- The renderer is opened lazily on the first frame. If no GPU is available, the panels still
  work and the status bar says why the viewport is blank.

## D-022 The editor links the system SDL3, and the C API's rules

- The backend's default feature is `system-sdl` (pkg-config), unlike the game's bundled SDL
  (D-003). Penumbra links the system SDL3, and two SDL copies in one process would each have
  their own global state.
- The C API's rules are in `ffi.rs` and `docs/editor.md`: one thread, borrowed input strings,
  returned strings valid until the next string call, `int64_t` ids with 0 for none, and no panic
  crosses the boundary (it is caught and shown in the status line).
- **Keyboard:** Penumbra's `InputState` names only a few keys, so the viewport widget reads
  `SDL_GetKeyboardState` while the pointer is over it (or a drag is under way) and sends key
  transitions to Rust. Letters go by physical position, so WASD flying works on any layout.

## D-023 All game code is Nyx; engine code is Rust (2026-10-27)

Dean asked for every line of game code to be Nyx, with a clear seam where engine code (Rust)
begins. Before this, only the rules were Nyx and the game itself (`apps/platformer-game`: the
player, camera, menus, states, level, assets, input map) was Rust.

- **Engine** (Rust, `crates/`): the window, input devices, GPU, collision world, character
  controller, audio mixer, entity store, immediate-mode UI and text, debug HUD, frame loop, and
  `crates/game-host`, which exposes them to Nyx. Nothing in `crates/` names a game concept
  (gem, player, level, menu).
- **Game** (Nyx, `games/platformer/`): what the game is. Its player, camera, rules, menus, HUD,
  states, tuning, input map and the choice of assets.
- **The seam** is `crates/game-host`: host types registered through the `nyx` crate
  (`docs/game-api.md` lists every call) and five hooks on the game's `Application` class
  (`OnStart`, `OnFixedUpdate`, `OnUpdate`, `OnRender`, `OnExit`).
- **The rule for new code**: if a second game would want it unchanged, it is engine; otherwise
  it is game. The character controller is engine (any 3D platformer walks and jumps); its feel
  numbers are game (`settings/player-tuning.nyx` calls `SetWalkSpeed`, `SetJumpHeight`,
  `SetGravity`).
- **Undo**: none expected. A game feature Nyx can't express goes on the Nyx kanban's Game Engine
  epic (D-030), with a host call as the stopgap.

## D-024 Direct calls replace the snapshot and command queue

D-017's snapshot-in, commands-out design suited a script that only made decisions. A script that
is the whole game reads and writes the world many times per step, so host calls now act on the
engine state directly: `World:::SetPosition` moves the entity and its collision body at once.

- The engine state lives in an `Rc<RefCell<EngineState>>` shared by the host closures. Each call
  borrows it only for its own length and never calls back into Nyx, so borrows can't overlap.
- Handles still cross as `i64`, and a stale one still throws `Error:::NotFound`, so a script
  can't reach freed memory.
- A hook that fails part-way leaves its earlier writes in place. That is how any game code
  behaves, and the error is shown on screen.
- `NativeRules`, the Rust copy of the rules, is deleted: there is one implementation of the game.

## D-025 One generic runner: `lantern` and `game.json`

`apps/lantern` runs any game directory (`cargo run -p lantern -- games/platformer`, the default).
`game.json` names the window title, the entry file, the `Application` class and the assets
directory. The runner is the composition root (`lantern_game_host::run`); there is no
game-specific Rust binary. Tests use `GameHost` with a `HeadlessRenderer` and a scripted
platform instead (`crates/game-host/tests/headless_game.rs`).

## D-026 The level is the editor's world file

The course is `assets/worlds/course.world.json` (format: `crates/world-format`, shared with the
world editor). `World:::Load` builds its meshes, static collision and kinematic bodies; the game
finds entities by kind (`spawn`, `kill_plane`, `gem`, `moving_platform`) and reads their
properties (`period_seconds`, `travel`). So the engine knows shapes and colliders, and the game
alone knows what a gem is. Agreed with the editor thread on 2026-10-26.

## D-027 The engine keeps F5 and F1

F5 (reload the game from disk) and F1 or gamepad Back (debug HUD) are engine actions, defined
before the game's own and always working, even when the game failed to load. Everything else,
including F2's collision view, is the game's input map (`settings/input-settings.nyx`).

## D-028 Reload restarts the whole game

F5 calls `OnExit`, drops the Nyx runtime, releases everything the game made (entities, meshes,
textures, materials, music, input definitions, its debug values) and loads the game again from
`OnStart`. A game that fails to load shows the error, and F5 tries again. State is not kept
across a reload: the C ABI has no hot reload yet (Nyx kanban `CABI-F05-T05`). The headless test
`reloading_the_game_releases_what_it_made` reloads three times and checks that nothing leaks.

## D-029 Vectors are host value types

`Vec3` and `Vec2` are value types registered through the C ABI's value layouts
(`register_value_type` in the `nyx` crate): scripts build them with braces, read and write
`x`, `y` and `z` as fields, and get a copy at every boundary. Arithmetic is operators the host
declares (`+`, `-`, `*`, `/` and unary `-`, with the vector on the left), the answer Dean chose
for `GAME-F01-T02`: host value types may declare operators, Nyx types may not (yet). Angles use
Nyx's own `Math:::atan2`. Run-time hook errors carry the Nyx file, line and calling functions,
and optional hooks are found with `Program::defines_method`.

## D-030 Nyx gaps go on the Game Engine epic

The gaps found while porting are cards under the Nyx kanban's `[proto] Game Engine` epic in
fearless-hq (`game-engine`, feature `GAME-F01`), each naming the workaround Lantern uses today.
Two existing C ABI cards that Lantern also needs (`CABI-F05-T03` callables, `CABI-F05-T05` hot
reload) have a comment saying so. Measured script cost (`GAME-F01-T06`,
`cargo run --release -p lantern-game-host --example script_cost`): 0.24 ms of Nyx per frame on
average for the platformer, headless in the cloud container on 2026-10-27, with `OnFixedUpdate`
about 150 µs, `OnUpdate` 40 µs and `OnRender` 50 µs per call.

## D-031 The viewport is a Chaos primitive, not a native widget

The 3D view, the template thumbnails and the turntable preview are all `<viewport renderer="…">`
elements in `.chaos` files. The primitive is new in Penumbra and penumbra-ui-backend; a renderer
is anything that implements the interface library's `IViewportRenderer`: it fills an RGBA
buffer each frame and gets pointer, wheel, key and hover events in its own coordinates. The
editor registers three renderers by name (`level`, `preview`, `thumbnail:<template>`) from
`EditorHost::RegisterViewportRenderers` before the UI runs, and the Chaos tree picks them by
name. The old `LanternViewport` native widget is deleted. Each view is a renderer, named in
the UI, with no widget code per view.

## D-032 Editor UI state lives in one Nyx `Application`

Superseded by D-055.

`EditorApplication.nyx` holds every piece of UI state as `@signal` fields (open menu, context
menu, tooltip, panels, filters, dialogs) and the mirrored editor state (outline rows, inspector
groups, toolbar state, status). `OnUpdate` polls `editorRevision()` and refreshes the mirrors
when it changes, so the Rust session stays the single source of truth and the UI never caches a
stale entity. Every Chaos component reads the application through `EditorUi:::App()` and calls
its methods; no component keeps editing state of its own. The one exception is per-component
hover, which is a Penumbra event.

## D-033 Menus, popups, tooltips and dialogs are portals built from frames

Penumbra has no menu bar, context menu or dialog widget. Rather than add five widgets, the
backend gained one `<portal>` primitive (an absolutely positioned overlay that can dismiss on an
outside click) and the editor builds the menu bar, dropdown menus, the right-click menu,
tooltips, the command palette, the settings dialog, the confirm dialog and the help pages from
frames inside portals. Menus are data (`editor-menus.nyx` returns `MenuEntry` lists with a
command name, a shortcut label, an enabled flag and a check mark), so one `MenuPopup` component
renders them all and one `RunCommand` dispatches every command, whether it came from a menu,
the toolbar, the palette or a shortcut.

## D-034 Shortcuts are split between Nyx and the viewport

Keys reach the editor twice: Penumbra sends them to the root `onKeyDown`, and the viewport
renderer gets them while the pointer is over it. The viewport (Rust, `editor-core`) owns the
editing keys (tools, framing, delete, undo, duplicate, bookmarks, hide, fly). The Nyx
application owns application-level shortcuts (new, open, save, quit, play, palette, settings,
lock, invert selection) and forwards everything else to the viewport through `editorKey`, so a
shortcut works wherever the pointer is. Modifier state is tracked in Nyx from the `Shift`,
`Control` and `Meta` key events; the platform's "shortcut" key is `Shortcut+` in the key names
Penumbra delivers (Cmd on macOS, Ctrl elsewhere).

## D-035 Preferences are a flat JSON file

`~/.config/lantern/world-editor.json` (or `XDG_CONFIG_HOME`, `APPDATA`) holds string values
keyed by name: window size, snapping steps, view options, the camera bookmarks, the bottom
panel that was open and the recent files list. The Rust session reads and writes it
(`EditorPreferences`), the UI reads and sets keys through `editorPreference` and
`editorSetPreference`, and the file is saved on quit and from the settings dialog. A missing
or unreadable file is ignored.

## D-036 Play in editor runs the real game on a scratch level

The Play button saves the level to `.editor-play.world.json` beside the game's worlds and
launches the `lantern` runner on it with `LANTERN_LEVEL` set, so unsaved edits are what plays
and the game's own loader is what loads them. The game reads `LANTERN_LEVEL` through
`Engine:::Setting` and falls back to its configured level. Stop kills the child process. The
editor never links the game.

## D-037 The stack is pinned by branch, overridable per checkout

`apps/world-editor/cmake/Dependencies.cmake` fetches Penumbra, Chaos and Cosmos from `proto`
and penumbra-ui-backend and Cimmerian from `main`. `LANTERN_STACK_BRANCH` overrides all of
them at once and `LANTERN_<DEP>_BRANCH` one at a time, and CMake's own
`FETCHCONTENT_SOURCE_DIR_<DEP>` points one at a local checkout. That is how the editor is
built against unmerged stack branches while their pull requests are open.

## D-038 Editing operations are editor-core methods with one undo entry each

Every operation the UI offers (duplicate along an axis, mirror, align, distribute, group, snap
to ground, revert to or apply to a template, re-parent, rename a property, hide and lock) is a
method on `EditorSession` that records one labelled history entry, and the C API exposes each
as one function. The history panel lists those labels and jumps to any point. Nothing in C++
or Nyx composes edits, so the undo history is the same no matter which panel issued the
command, and a headless test can drive every operation.

## D-039 Thumbnails and previews are rendered by the backend

The asset browser's thumbnails and the turntable preview are real renders of each template
through the same `GpuRenderer` as the viewport (`lantern_editor_thumbnail`,
`lantern_editor_render_preview`), not icons. A thumbnail is rendered once per template at the
size the card asks for; the preview is rendered every frame it is visible, turned by the
elapsed time. Each is its own `IViewportRenderer`, so the UI treats them as viewports.

## D-040 Penumbra's closed dropdown draws its label

`Penumbra::Widgets::Dropdown` drew only an item's leading visual when closed, which left a
text-only dropdown blank. It now draws the selected label and a chevron, and measures its
width from the widest option. This changed Penumbra rather than the backend because every
Penumbra app wants a readable dropdown. Checkbox glyph size comes from the class's
`font-size` for the same reason.

## D-041 The hosts describe their names to nyx-lsp

nyx-lsp and `nyx check` can't load a host, so in an editor every import across the game's folders
and every engine name showed as an error. Each Nyx tree now has a `.nyx.json` (the game's at
`games/platformer/`, the editor's at `apps/world-editor/src/ui/`) naming a host surface manifest
written from the real registrations: the game host's through Nyx's C API
(`nyx_runtime_write_host_surface`, checked by `crates/game-host/tests/host_surface.rs`), the
editor's by `lantern-world-editor --host-surface` after every build. Both are committed, so a fresh
clone's editor is right before anything is built. The engine's debug type is `EngineDebug`, since
Nyx's own built-in `Debug` (`Debug:::describe`) took that name and the host can't register it.

## D-042 The game code reads as a tutorial

Dean asked for the game code to explain itself, above all its maths. Every file in
`games/platformer/` now opens with what it is for and where it sits in the frame (fixed step,
display frame or render), and every calculation says what it computes and why: the two clocks
and `alpha`, the camera's spherical coordinates and forward/right vectors, mouse versus stick
look, turn clamping with angle wrapping, the cosine ease of the platforms, the gem bob, the
capsule-versus-sphere touch test and the blob shadow's sizing. Maths the engine does on the
game's behalf (take-off speed v = √(2gh), acceleration, variable jump height, coyote time and
the jump buffer) is explained from the game's side in `settings/player-tuning.nyx`, with a
pointer to `crates/physics/src/controller.rs`, rather than by adding comments to the Rust.
Comments are plain `//` lines, as before, and no code changed: the files are identical once
comments are stripped. Card: `platformer-game/tutorial-comments-in-the-game-code` on the
lantern board.

## D-043 The game's UI is Chaos and Cosmos

Dean asked whether Chaos and Cosmos, so far run only on Penumbra, work for the game's own UI.
They do: the main menu, pause menu and HUD are now `.chaos` components and `.cosmos`
stylesheets in `games/platformer/ui/`, and the old `Ui:::` menus are gone from the game.
Cards: `platformer-game/in-game-ui-with-chaos-and-cosmos` on the lantern board, gaps on the Nyx
(GAME-F04), Chaos and Cosmos boards (epic `lantern-in-game-ui-gaps`).

- **Backend shape.** Chaos and Cosmos are C++, so a small C++ bridge (`crates/chaos-ui/native`)
  is the Chaos backend: each element is a plain node implementing the interface library's `IWidget`,
  the contract Chaos reconciles against, and `Cosmos::IStyleTarget`. The bridge
  hands Rust a flat snapshot of nodes with resolved styles over a C API; layout, drawing and
  focus are Rust (`lantern-chaos-ui`). That keeps the engine's drawing in one language and the
  C++ surface small. Penumbra isn't used: it is a desktop widget toolkit with its own renderer.
- **One Nyx.** Chaos must run on the game's own runtime so components can read and write game
  objects. One CMake superproject builds Nyx, Chaos, Cosmos and the bridge together (nyx-sys's
  `chaos-ui` feature), and the bridge reaches the C++ runtime behind the C API's handles with
  Nyx's new `nyx-host-interop.hpp` (nyx PR). `NYX_CAPI_PREFIX` can't be used with it.
- **Mounting.** `GameUi:::Mount(file, component)` passes the `Application` object as the
  component's argument, because a host signature can't name a game class or a generic object.
  State is `@signal` fields on a game object (`GameUiModel`); writing one re-renders the
  `<slot>`s that read it.
- **Element type.** Elements are `lantern:::ui:::Element` (`RegisterElementType`), as
  Penumbra's are `Penumbra:::Component`. Dean chose the name (D-044).
- **Layout defaults.** A frame with no `display` stacks its children in a column, like a menu;
  `display: stack` with no `flex-direction` is a row, as in Cosmos. Children stretch across by
  default. A Cosmos `px` is one window point (half of `Screen:::UiScale()` pixels), so a
  1280×720 window and a 2560×1440 window lay out alike. `font-size` snaps to multiples of 8
  because the font is an 8×8 bitmap scaled by whole pixels.
- **Focus.** Elements with `onPress` or `onRelease` are buttons, focused in document order with
  the game's own navigation actions (`GameUi:::SetNavigation`). The focused button and its
  descendants draw with their `:hover` style, and `:active` while confirmed, so Cosmos needs no
  focus state yet (a card asks for `:focus`). The mouse came later (D-044).
- **Frame order.** Navigation and its handlers run just before `OnUpdate`, outside any host call,
  so a handler can call the engine; the UI ticks and is read back after `OnStart` and after
  `OnRender`, then drawn on top of the game's overlay. A choice made in a handler is acted on in
  the same frame's `OnUpdate`.
- **One shared component sheet.** Every `ui/*.cosmos` except `global.cosmos` is merged into
  Cosmos's component layer, so the files act as one sheet rather than each belonging to its own
  component. It is enough while class names are unique; a sheet per component (matched by file
  name) is a card on the lantern board.
- **One UI per process.** Chaos's reactive runtime is a process-wide singleton, so
  `lantern-chaos-ui` allows one `ChaosUi` at a time (a lock, which keeps parallel tests apart).
  A Chaos card asks for a runtime per instance.
- **Gaps found and filed:** a stray `}` hung the Cosmos parser (fixed in cosmos), a rule nested
  in a `:hover { }` block applies always (cosmos card; use `.label:hover`), no `:focus`, no
  text shadow (cosmos cards), the singleton runtime (chaos card), and the C API interop (Nyx
  GAME-F04-T01, done).

## D-044 Mouse in the in-game UI; Ui::: removed; elements are lantern:::ui:::Element

Dean answered the three questions D-043 left open.

- **Mouse: yes.** The platform's mouse events now carry the pointer's window position (from
  SDL's event `x`/`y`), and the game host tracks the left button from them
  (`GameHost::handle_event`). Each frame it hands the UI the pointer in pixels with the
  navigation edges, or none while the game has captured the mouse, since a captured mouse
  steers the camera. `lantern-chaos-ui` hit-tests the boxes it drew last frame, the last
  button in drawing order winning. Moving over a button focuses it (`onFocus`). Pressing on a
  button calls `onPress` and draws it `:active` while the pointer stays on it, releasing on the
  same button calls `onRelease`, and releasing elsewhere cancels, as on the desktop. A pointer
  that hasn't moved never takes focus, so keyboard and gamepad navigation aren't fought by a
  resting mouse. Buttons are hit in node order, not by `z-index`; nothing in the game overlaps.
- **`Ui:::` removed.** The immediate-mode menus (`lantern_renderer_3d::ui` and the `Ui` host
  type) had no users left, so there is one way to build UI. `Overlay:::` stays for quick text
  and rectangles; its registration moved to `api/overlay.rs`.
- **Element type `lantern:::ui:::Element`.** Components return `lantern:::ui:::Element`. The
  name says where an element comes from: a game element is the engine's, and an application
  element is `Penumbra:::Component`, so the two never read alike in one codebase. Engine names
  start with `lantern:::`, and namespaces are lowercase; `Element` is PascalCase as a type. Nyx takes a three-part name as an element type as it is.

Cards: `mouse-hover-and-click-in-the-in-game-ui`, `remove-the-immediate-mode-ui-api` and
`rename-the-element-type-to-lantern-ui-element` under `platformer-game/in-game-ui-with-chaos-and-cosmos`.

## D-045 Every engine name is under lantern:::

Dean asked that every name a script gets from the engine start with `lantern:::`, with lowercase
namespaces and PascalCase types, and that Lantern never name another engine.

- **Functions.** Each API group registers its calls as host functions under one namespace
  (`HostNamespace` in `api/mod.rs`): `Input:::IsDown` is now `lantern:::input:::IsDown`,
  `GameUi:::Mount` is `lantern:::ui:::Mount`, `EngineDebug:::` is `lantern:::debug:::`, and so on,
  one lowercase namespace per old group. They were static methods of empty marker types before,
  which made `Input` a type a script could name.
- **Types.** `Vec3` and `Vec2` are `lantern:::math:::Vec3` and `lantern:::math:::Vec2`;
  `RayHit`, `ControllerStep` and `CharacterController` are under `lantern:::physics:::`; the UI
  element is `lantern:::ui:::Element`.
- **Nyx.** Namespaced host functions and types needed Nyx changes (nyx PR #19, Nyx board
  GAME-F05-T01). Nyx can't yet build a namespaced value type from braces with the path in front
  (`lantern:::math:::Vec3 { y: 1.0f }`, GAME-F05-T02), so the game builds vectors from braces
  where the type is known: a typed local, an argument or a return value.

Card: `naming/lantern-names/move-the-engine-api-under-lantern`.


## D-046 The Nox engine links Nyx and the Chaos bridge as one library

The Nox engine (`engine/`) needs the Chaos UI bridge that `crates/chaos-ui` builds for the Rust
engine. The bridge reaches Nyx's internals through `nyx-host-interop.hpp`, so it has to share one
copy of Nyx with the C API the engine calls.

- **One library.** `engine/native/` builds `liblantern-native`: Nyx's C API (linked whole), Chaos,
  Cosmos and the bridge, exporting only the `nyx_` and `lantern_chaos_ui_` functions. Both
  `generated/nyx.nox` and `generated/chaos-ui.nox` link it, and `libnyx-capi` isn't used any more.
- **Current upstreams.** It builds from nyx-scripting-language, chaos-ui-framework and
  cosmos-styling-language on `proto` beside lantern, so the bridge moved to Chaos's current names
  (`Equinox::IWidget`, `include/chaos`, `include/cosmos`). `crates/chaos-ui` keeps its pinned
  commits and its own copy of the bridge.
- **One call added.** `lantern_chaos_ui_snapshot_node` copies one node of the last snapshot, since
  Nox can't index a C array through a raw pointer.
- **Chaos's target.** The bridge sets `ChaosBuildTarget::GameEngine`, the name Chaos gives a game
  engine's target. `UmbraEngine` stays in Chaos as an alias of it.

Story: `engine-on-nox/l7-game-ui/port-chaos-ui-the-native-library-its-binding-nodes-styles-layout-and-drawing`.

## D-047 The Nox game host keeps the game's UI in a GameUiState the session owns

The Rust host shares its Chaos UI, the game's application value and the navigation actions with the
`lantern:::ui` functions through an `Rc<RefCell<GameUiState>>`. Nox has no shared ownership, so the
Nox `ScriptSession` owns one `GameUiState` and the `lantern:::ui` functions reach it through a raw
pointer captured when they're registered, the way the other APIs reach `EngineState`.

- **Order.** The session deletes the `GameUiState` first (the Chaos UI, then the application value),
  then the program, then the runtime, as the Rust `Drop` does. Every failed load deletes it before
  the runtime too, since Chaos allows one UI per process and a leaked one would stop every reload.
- **Host surface.** `EngineHostSurface` starts Chaos as the Rust one does, so the Nox manifest
  matches all 153 rows of the committed one.
- **Tests.** The Rust `headless_game` tests that play the platformer are `tests/host` programs over
  `tests/support/platformer/`. The scripted platform gives one event per frame, so a click is three
  frames (move, press, release) where Rust queued the press and release together.

Story: `engine-on-nox/l7-game-ui/wire-the-game-ui-into-the-game-host`.

## D-048 The Nox editor model keeps the Rust shapes, with sorted arrays for maps

`engine/src/editor/` ports `editor-core`'s document, palette, preferences, camera and scene geometry
one type for one type. Where the Rust leans on something Nox doesn't have, it does this instead:

- **Maps.** The palette's markers and the preferences are `BTreeMap`s in Rust. In Nox they're two
  arrays kept sorted by key, so they save in the same order.
- **Templates.** An `EntityTemplate` holds its partial entity as a `WorldEntity` with id 0 (its
  `prototype`), so a new entity starts as a copy of it. Reading one reuses the world file's
  `WorldReader`, and writing one reuses the world file's shape and property writers.
- **Equality.** `WorldEntity` gets `Copy` and `SameAs` in place of Rust's derived `Clone` and
  `PartialEq`, which a preview commit uses to leave out entities that didn't change.
- **Tests.** The camera, scene geometry and preferences tests are the Rust ones. `document.rs` and
  `palette.rs` had none, so `the-document-undoes-redoes-coalesces-and-previews` and
  `the-palette-loads-saves-and-falls-back` are new.
- **Saved palettes.** A saved palette holds the same JSON as Rust's, but it's laid out as the world
  file is (`1` and `[1, 0.5, 1]`), where serde's pretty printer writes `1.0` and one array element
  per line. Saved preferences match Rust byte for byte.

Story: `engine-on-nox/l8-editor/port-editor-core-s-model-document-palette-preferences-camera-and-scene-geometry`.

## D-049 Nox gizmo handles are a struct, and the viewport build waits for the session

`engine/src/editor/Gizmo.nox`, `Inspector.nox` and `Viewport.nox` port `gizmo.rs`, `inspector.rs`
and the drawing half of `viewport.rs`.

- **Handles.** Rust's `Handle` enum carries an axis in two of its variants. In Nox it's a `Handle`
  struct with a `HandleKind` and an axis, compared with `Same`, since optionals have no `==`.
- **Gizmo frame.** `GizmoFrame` keeps its three axes as `xAxis`, `yAxis` and `zAxis` fields.
  `EulerDegrees` ports glam's YXZ path: it builds the rotation matrix's columns and takes
  `atan2`s, and when the pitch is within glam's tolerance of ±90° it puts the whole turn into yaw
  and sets roll to 0, as glam does. Degrees use Rust's `to_degrees` constant, `57.29578`.
- **Inspector.** Choices are an array on the `InspectorField`, not a payload on `FieldKind`.
  Numbers parse with Rust's `f32` grammar (sign, digits, an optional point and exponent, or `inf`
  and `nan`) checked before `strtod` reads them, and they're shown as Rust shows them.
  Two known gaps: `strtod` reads to f64 and then rounds to f32, where Rust rounds once, so an
  input very close to an f32 halfway point can land one step away; and above about 10⁶,
  `FormatNumber` can print a different last digit from Rust's shortest form (`1585384.2` against
  `1585384.3`), the same shortest-digits gap the L4 float formatting has.
- **Viewport.** `build_viewport` reads the session's selection, hover, view options and gizmo, so
  it moves with the session in the next story, along with its two tests. This story ports what
  it draws with: `ViewportResources`, marker matrices and bounds, oriented outlines, the grid, the
  plane marker, arrows and the rubber band.

Story: `engine-on-nox/l8-editor/port-editor-core-s-interaction-viewport-picking-gizmos-and-the-inspector`.

## D-050 The Nox editor session takes its drag out of the session while it works on it

`engine/src/editor/SessionTypes.nox` and `Session.nox` port `session.rs`, and `Viewport.nox`
gains `BuildViewport`, the half of `viewport.rs` that reads the session.

- **Drags.** Rust's `Drag` enum carries different fields in each variant. In Nox it's one `Drag`
  class with a `DragKind`, owned by the session as `drag`. While a pointer move or release works on
  a drag, the session moves it out of `drag` and puts it back afterwards, so previewing an edit on
  the document doesn't borrow the session twice. A drag's `originals` (each entity's copy, parent
  matrix and world position) are owned by the drag and freed with it.
- **Keys and buttons.** `EditorKey` is a struct with a kind, a letter and a digit, since Nox enums
  carry no payload. Held letters are a small array of bytes. The pointer button method is
  `SetPointerButton`, because a method can't share its name with the `PointerButton` enum.
- **Scaling.** Rust passes a closure that changes the scale array. Nox passes the factor for each
  component (1 for the axes left alone), which gives the same values, since multiplying by 1 is
  exact.
- **Viewport.** `BuildViewport` takes the session, a `ViewportResources` and a `RenderWorld`, and
  draws the same things in the same order as `build_viewport`.
- **Tests.** `tests/editor/the-session-drives-clicks-drags-keys-and-edits` ports the 19 tests in
  `editor-core/tests/session.rs`, and `the-viewport-draws-the-course-and-follows-view-options`
  ports `viewport.rs`'s two. Both pass on the native and C backends, and the session test runs
  under valgrind with no leaks.

Story: `engine-on-nox/l8-editor/port-editor-core-s-session-and-its-tests`.

## D-051 The Nox editor backend is a static library behind the same C header

`engine/src/editorbackend/` ports `crates/editor-backend` (`lib.rs`, `resources.rs`, `preview.rs`
and `play.rs`), and `engine/editor-backend/` ports its C API (`ffi.rs` and `ffi_tools.rs`).

- **The C header is unchanged.** `engine/editor-backend/include/lantern_editor.h` is the Rust
  crate's header, so `apps/world-editor` needs no change beyond which library it links. Nox exports
  each function from `lantern:::editorapi` (`EditorApi.nox`) as `nox_lantern__editorapi__<Name>`,
  and a small C file (`shim/lantern_editor.c`) implements the header over them. It keeps the last
  returned string NUL-terminated until the next call, and copies pixels into buffers it owns,
  because Nox hands strings over as pointer and length and its arrays can't be lent to C past a
  call. `nox build --static-library` writes the library and its header from
  `engine/editor-backend/nox.json`, which names only the engine directories the editor needs.
- **Rendering off-screen.** `GpuRenderer:::CreateOffscreen` opens the GPU device without a window
  (it initialises SDL's video subsystem itself and quits it when the renderer is destroyed), and
  `RenderOffscreen` draws a `RenderWorld` into a colour target of the requested size, kept per
  size, and reads it back as RGBA rows, top row first, into an array the caller lends it. The
  backend keeps one array for the viewport and one for previews, so a frame of the same size
  reuses its memory, and the report says the frame was presented, as Rust's did.
- **Ownership.** The backend's GPU resources, play session and render worlds are owned by the
  backend. A method that needs two of them at once (the session and the render world, say) moves
  one out of its field while it works and puts it back, as the session does with its drag (D-050),
  because the borrow checker counts every field reached through `this` as one borrow.
- **Shaders.** The game finds its shaders beside its executable. The editor's executable lives
  in a CMake build directory, so the C layer sets `LANTERN_SHADER_DIRECTORY` to
  `engine/shaders/compiled/` when the variable isn't set already.
- **Play in editor** runs the Nox game runner, chosen as before (`LANTERN_RUNNER`, then `lantern`
  beside the editor, then `engine/build/lantern` in the workspace), as
  `lantern games/platformer` through SDL's process API. `LANTERN_LEVEL` and `LANTERN_ASSETS` are
  set on a copy of the editor's environment that only the child gets, so the editor's own
  environment never changes.
- **Matching Rust's edges.** A preview of an unknown template fails with Rust's message before
  the GPU is touched, a preview's size is recorded even when it fails, a preferences path that is a
  directory is ignored, and the viewport's shape cache compares floats by their bits, as Rust's
  derived equality on `f32::to_bits` did.
- **Errors.** Rust caught panics at the C boundary and showed them in the status line. A Nox trap
  ends the process, so the C header's rule now says only that errors show in
  `lantern_editor_status`.
- **Tests.** `engine/editor-backend/tests/lantern_editor_test.c` ports `backend.rs`'s three
  tests through the C API, plus previews and thumbnails, and passes with a real GPU (lavapipe).
  `engine/tests/editorbackend/` ports the preview and workspace tests, and
  `engine/tests/gpu/an-off-screen-renderer-draws-without-a-window` covers the off-screen renderer.
  `-DLANTERN_EDITOR_BACKEND=rust` links the Rust backend instead, for comparison.

Story: `engine-on-nox/l8-editor/port-editor-backend-behind-lantern-editor-h-as-a-nox-static-library`.

## D-052 The view cube is drawn by the Nox editor into the viewport's overlay

The world editor's viewport shows a cube in its top-right corner that turns with the camera.
Clicking a face applies the camera preset that puts the camera on that face's side.

- **In the backend, not the shell.** `engine/src/editor/ViewCube.nox` lays the cube out and hit
  tests it from the orbit camera and the viewport size alone. `BuildViewport` draws it into the
  render world's 2D overlay, and the session handles hover and clicks. So `apps/world-editor` and
  `lantern_editor.h` don't change, and the cube shows in the off-screen frame like everything else.
  The Rust backend, kept only for comparison, has no cube.
- **Rotation only.** Each face's corners are projected with the camera's right and up vectors,
  without perspective, so the cube keeps its size whatever the zoom. A face is drawn when it points
  at the camera. The visible faces of a cube never overlap in this projection, so the hit test takes
  the first visible face that contains the point.
- **Faces are named after their presets.** +Z is front, -Z back, +X right, -X left, +Y top and
  -Y bottom.
- **The left and right presets swap sides.** The front view puts the camera on +Z with +X on the
  screen's right, so the right view now looks from +X and the left view from -X, as Blender, Maya
  and Unity do. Before, as in the Rust editor, "left" looked from +X, which the cube made plain: in
  the default view its right-hand face read LEFT.
- **Labels** use the font atlas, which `ViewportResources` now provides as `FontTexture`. A label is
  shown only on a face turned well towards the camera, so it stays readable.
- **Input.** A left click on a face applies its preset and starts no drag or selection. Hovering
  the cube highlights the face and hovers nothing behind it.

Card: `world-editor/follow-ups-after-the-first-full-pass/clickable-view-cube-in-the-viewport-corner`.

## D-053 Clicking the same spot again selects the next entity behind

A plain click selects the nearest entity under the cursor, as before. Clicking again within the
click slop, while that click's entity is still the whole selection, selects the nearest entity
under the cursor that this run of clicks hasn't reached yet. Past the back of the stack it wraps
to the front.

- **On release, not press.** The press still picks the front entity, so pressing and dragging
  moves what's under the cursor, whatever an earlier click reached.
- **What starts over:** a click elsewhere, a Shift- or Command-click, a click on empty space, any
  change to the camera (orbit, pan, zoom, fly or a preset, since the same pixel then casts another
  ray), a drag, or a selection made any other way (the next click no longer finds its entity selected
  alone). A press on the selection's gizmo is a gizmo drag, as before, and also starts over.
- **Status line.** When more than one entity lies under the cursor, it names the selection and
  its place in the stack: "Selected low_ceiling (1 of 2 under the cursor)". Hidden and locked
  entities, and markers while they're hidden from view, are skipped as they are for a plain click.

Card: `world-editor/follow-ups-after-the-first-full-pass/selection-cycling-through-overlapping-entities-on-repeated-clicks`.

## D-054 Outliner rows reorder by dropping on the line between them

Dragging a row in the outliner now does something: Penumbra gained a drag session (penumbra-ui-engine's
`DragDispatch`) and penumbra-bridge maps Chaos's `dragPayload`, `onDragStart`, `onDragEnd`, `onDragEnter`,
`onDragLeave` and `onDrop` onto it. Before that the rows' drag props were inert.

- **Three drop places.** A row's middle parents the dragged entity under that row, as before. While a drag is
  going, each row shows a thin drop line across its top edge (an absolutely positioned 8px strip, so the rows
  don't move); dropping there moves the entity just before that row, under the row's parent. The empty tail
  under the list moves it to the end of the root.
- **One edit.** `EditorSession::MoveBefore(child, sibling)` removes the entity and inserts it at its new place in
  the world's entity array, so one undo puts it back. A move to another parent keeps the entity where it is in
  the world, as `SetParent` does, and a move in among its own descendants is refused.
- **Order is the array order.** The outline lists siblings in the order the world file holds them, so moving
  in the outline saves as a new order in the file.
- **Highlights.** The application keeps the drag (`outlineDragging`) and the hovered drop place
  (`outlineDropTarget`) as signals. The hovered row gets an accent border and the hovered line turns accent.
- **C++ Penumbra only.** The Nox Penumbra port isn't changed; it's replaced as a later, separate pass.

Card: `world-editor/follow-ups-after-the-first-full-pass/reorder-siblings-by-drag-and-drop-in-the-outliner`.

## D-055 EditorApplication only sets up the application; behaviour lives in services and components

Supersedes D-032. Dean (2026-11-05): `EditorApplication` is the application layer, and component logic in it
gives it more than one responsibility.

- **EditorApplication** sets the window title and size, loads the font for the DPI scale, mounts `App.chaos`,
  calls `TickChaos` each frame and saves preferences on shutdown. Nothing else.
- **Services.** `Editor.nyx` builds one of each and wires them together: `EditorDocument` (polls
  `editorRevision()` and holds what the panels mirror: toolbar, status, history, log, recent files, inspector
  groups, the window title), `EditorCommands` (every command, the save-first confirm and the file dialogs),
  `EditorOverlays` (menus, context menu, palette, settings, help, confirm, and what Escape closes),
  `EditorKeyboard` (shortcuts, modifiers, forwarding keys to the viewport), `EditorSelection` (click-to-select
  with modifiers, the hovered entity, dropping a template on the viewport) and `EditorLayout` (the bottom panel).
  Their state is `@signal` fields, so a slot that reads one re-renders when it changes.
- **How components reach them.** `App.chaos` declares `@provide editor~ Editor = new Editor();` and its
  `OnTick` local calls `editor.Tick`. Every component that needs a service reads `@context editor~ Editor;`,
  Chaos's required context: it takes App's `Editor`, and Chaos reports CHA0620 if a component renders where
  nothing provides one. An earlier version gave each `@context` a default (`= new Editor()`), which isn't
  harmless: a default is evaluated on every render before the provided value replaces it, so every component
  render built a whole `Editor` (about 25 host calls). That needed Nyx to let a decorator assign a deferred
  local (nyx-scripting-language #4) and Chaos's required `@context` (chaos-ui-framework #4). `OutlinerRow` and
  `ConsolePanel` read their panel's `OutlinerState` and `ConsoleFilters` the same way.
  Measured with penumbra-bridge's `nox/tools/measure-editor.sh` (headless, 600 frames, a change every 30):
  host function calls were 9,484 / 36,844 on nox-proto at 29 / 200 entities, 31,665 / 150,168 with the
  defaults, and 9,690 / 38,418 with the required context; a frame after a change took 28 / 101 ms, 34 / 126 ms
  and 29 / 86 ms (means, one run each, noisy).
- **Panel state stays in the panel**, or in a small object it provides to its rows: `OutlinerState`
  (filter, collapsed rows, the drag and its drop target), `ConsoleFilters` (provided by `BottomPanel`, so the
  filters survive switching tabs), the inspector's collapsed groups and new-property name, the asset preview,
  the palette query and the settings tab. The settings dialog now opens on its first tab each time.
- **The window.** Services call penumbra-bridge's `penumbra:::` functions (`mouseX`, `windowWidth`,
  `setWindowTitle`, `requestQuit`, the file dialogs) instead of `Application` methods, so nothing but the
  application holds the application. The C++ host and the C API the Nox editor uses both register them.

Card: `world-editor/follow-ups-after-the-first-full-pass/components-own-their-state-not-editorapplication`.

## D-056 The Nox host is the world editor's only host

The C++ host (`apps/world-editor/src/main.cpp`, `EditorHost.cpp`, `src/native/` and the CMake project with its
`LANTERN_EDITOR_BACKEND` option) is gone. Dean ran the Nox host on his Mac on 2026-11-05, and it does everything the
C++ one did. The editor runs only from `apps/world-editor/nox`.

- **What stays.** `src/ui` (the Chaos, Cosmos and Nyx UI) and `data/fonts` (Inter), which the Nox host loads.
- **The host functions.** `nox/src/EditorFunctions.nox` was generated from `EditorHost.cpp`. It is now the source,
  edited by hand, and its generator is gone.
- **The host surface.** `src/ui/editor-host-surface.json` is written by `lantern-world-editor --host-surface` from
  the Nox host, by hand after a host function changes, rather than after every CMake build. Its function rows now
  name their parameters. It no longer lists C++ Penumbra's own types (`PenumbraWidget`, `WidgetRef`,
  `PenumbraFontBackend`, `PenumbraLifecycleRegistry` and their methods), which nothing in `src/ui` uses.
- **The C API.** `engine/editor-backend`'s `lantern_editor.h`, its C shim and C test stay. Nothing in the editor uses
  them now, since the Nox host imports `lantern:::editorapi` directly, but they're how the Nox and Rust backends are
  compared.

Card: `world-editor-on-nox-penumbra/mac-run-and-retire-the-c-editor-host`.

## D-057 The engine is laid out one folder per domain, with SDL behind a facade folder

Dean asked for the engine to be a clear reference for writing a renderer, with a clean application and game loop,
laid out by domain. `engine/src/` now has a folder per domain (`core`, `platform`, `renderer`, `engine/loop`,
`engine/input`, `engine/entities`, `engine/audio`, ...), everything that calls SDL in `sdl-facade/` split by the domain
it serves, and one composition root in `application/`. `engine-structure.md` has the map; `renderer.md` and
`application-and-game-loop.md` are walkthroughs. Behaviour didn't change: 189 of 189 tests pass and the game, the stub
and the editor run as before.

- **RenderBackend lives with the renderer.** It moved from `lantern:::host` to `lantern:::renderer`, with
  `RenderReport`, `HeadlessRenderer` and `Frustum`. `GpuRenderer` implements it directly, so the `GpuRenderBackend`
  adapter and the duplicate `FrameReport` are gone.
- **GpuRenderer is split by job**: `GpuDevice.nox` (device and swapchain), `GpuUniforms.nox` (the uniform blocks),
  `GpuDrawList.nox` (draw order), and the frame into `DrawMeshes`, `DrawLines` and `DrawOverlay`.
- **One Application.** `Application` starts SDL, opens the window and the platform, hands out the renderer and the
  audio output, runs a `GameLoop` (formerly `FrameLoop`) and shuts down in order. `runner/` and `main.nox`'s copy of
  the same set-up are gone.
- **The application sits above engine/**, because tests build `engine/` without a GPU, the host or SDL.
- **No dependency-injection container**: the application passes each object on, as before. File names stay
  PascalCase, and namespaces kept their names where only the folder moved.
- **Tutorial comments** in the renderer, the application and the loop, as the game code has (D-042).

Card: `engine-follow-ups/engine-structure-and-a-renderer-to-learn-from`.

## D-058 Lights are plain data in RenderWorld: one sun, up to eight local lights, a PBR-lite material

Dean asked for proper lighting and shadows so a full 3D platformer can be built on the engine. The light model stays
data in the `RenderWorld`, like everything else the renderer reads, and nothing above `renderer/` touches the GPU.
(Provisional, 2026-11-16, not yet reviewed by Dean.)

- **One sun plus local lights.** `DirectionalLight` stays the sun and the ambient term. A new `Light` struct covers
  point and spot lights (position, direction, colour times intensity, range, cone angles, a shadow flag).
  `RenderWorld.lights` holds them; the shader takes the eight that matter most to the camera
  (`MAX_LOCAL_LIGHTS`). Many lights would need clustered or deferred shading, which this tutorial renderer leaves out.
- **Forward shading, PBR-lite.** Cook-Torrance with GGX, Smith visibility and Schlick Fresnel, driven by a metallic
  and a roughness value, plus an emissive colour. Chosen over Blinn-Phong because it is a few more lines and
  behaves under any light, and over full PBR because there are no image-based lights, normal maps or clear coat.
- **Material on the draw.** `DrawItem` gets a `Material` (metallic, roughness, emissive) with defaults that look
  like the old matte surfaces, so existing games and tests don't change. The tint stays on the draw.
- **Ambient is a sky and ground colour pair**, blended by the normal's height, instead of one colour times a fixed
  hemisphere factor. The old single `ambient` stays valid and is used for both.
- **Nyx sees it as `lantern:::lights`**, with handles for local lights, so game code sets the sun, adds, moves and
  removes lights and sets a material; the engine remains Nox.

Card: `lighting-and-shadows/light-model-and-materials`.

## D-059 Shadows come from depth maps in two atlases, filtered with PCF

(Provisional, 2026-11-16, not yet reviewed by Dean.)

- **A depth-only pass before the main pass.** Casting draws are rendered from the light into a depth texture that the
  lit shader then samples with a comparison sampler.
- **Atlases, not texture arrays.** Cascades, spot lights and point-light faces are tiles of one depth texture each,
  drawn by setting the viewport per tile inside a single render pass. One texture and one pass per atlas keeps the
  code short and the resource count low.
- **Sun: three cascades** fitted to slices of the camera's view, with texel snapping so edges don't shimmer.
- **Local lights:** the shadowed spot lights use one tile each; a shadowed point light uses six (a cube laid out as
  tiles, face picked by the larger axis of the light-to-pixel vector). The local atlas has 12 tiles (`MAX_LOCAL_SHADOW_TILES`), so a frame shadows at most twelve spot lights, or two point lights.
- **Filtering and bias.** Hardware 2x2 comparison filtering plus a 3x3 PCF loop. Acne is handled by a rasteriser
  constant and slope bias in the shadow pipeline, plus a normal-offset push and a small fixed depth bias in the shader.
- **Opt-out per draw.** `DrawItem.castsShadows` and `ShadowSettings` on the `RenderWorld` (map size, distance, on or off).
- **Left out:** soft shadows from area lights (PCSS), shadow caching, translucent shadows and cascade blending.

Card: `lighting-and-shadows/shadow-maps`.

## D-060 The platformer grows by slices of the Crimson and Thorn mechanics

Dean (2026-11-16) wants the platformer to become a full 3D platformer, starting with mechanics from the Crimson and
Thorn design documents. `crimson-and-thorn-slice.md` maps every mechanic to now, later or not for the demo.

- **Design source only.** The demo takes mechanics and pacing, not story, art or audio, and Lantern's code and docs name
  nothing but Lantern.
- **Slice 1 is the streets**: checkpoints, a scripted companion, the Boost in its solo and cooperative forms, and one
  short level that teaches them in that order. Slice 2 adds the Guide Light, chapter looks and thorns.
- **Never punish.** The design's gentleness is a rule for the demo: no health and no lives. A fall returns the player to
  the latest checkpoint with their gems.
- **The Anchor waits.** Its 3D form is open in the design, so it is a question for Dean on its card, not a guess.
- **The game stays on the seam.** New world kinds are labels the game gives meaning to. A missing engine call is a card
  on `engine-follow-ups` before it is worked around.

Cards: `platformer-game/crimson-and-thorn-slice`.

## D-061 Slice 1 of the Crimson and Thorn mechanics: the streets

The first slice (`crimson-and-thorn-slice.md`) is playable from the main menu's "The streets" button.

- **The Boost is a taller take-off, not a new move.** The controller works the take-off speed out from its jump height
  when the jump starts, so `Player.Move` sets `BOOST_JUMP_HEIGHT` (3.6 m) for the one step that starts a boosted jump and
  puts the normal 1.5 m back. Gravity and the variable-height rule are untouched. 3.6 m is a first guess for Dean to feel:
  the level's ledges (2.2 m with a crate, 3.2 m with the boost) leave 0.4 m of margin.
- **The companion is data and a few lines.** Her route is a list of `companion_stop` entities sorted by `order`. She walks
  when the player is within 4 m along the ground, waits at a `boost` stop until the boost is used, and climbs a stop that is
  straight above the last one at the stop's `speed`. There is no pathfinding, as the design says.
- **A fall costs a walk.** Checkpoints keep gems and send the companion back to the stop the checkpoint names. `R` still
  restarts the whole level.
- **No `boost_spot` kind.** The boost stop already says where she crouches, so a second marker would only repeat it.
- **The autopilot has a script per level.** `LANTERN_AUTOPLAY=1` on the streets plays the level through (it is open-loop,
  a function of the simulation clock), which gives smoke runs and screenshots. The engine test drives the same route
  with the keyboard.
- **The menu picks the level.** `Play` loads the course (or the editor's level), `The streets` loads the streets;
  choosing the one already loaded just resumes.

Cards: `platformer-game/crimson-and-thorn-slice` (checkpoints, companion and the Boost complete).

## D-062 Lights in a world file are ordinary entities, found by kind

(Provisional, 2026-11-16, not yet reviewed by Dean.)

Dean asked for lights that can be placed in the world editor. A light is a world entity of kind `point_light`,
`spot_light` or `sun`, and its colour, strength, range, cone and shadow switch are the entity's properties, so the
file format, the editor's placement, move, rotate, hide and undo tools and its property inspector all work on lights
unchanged.

- **No new format.** The world file already carries a kind and typed properties per entity. A new top-level `lights`
  list would have needed a format version, a second editing path and its own selection rules.
- **Direction is rotation.** A spot light and the sun point straight down with no rotation, and rotating the entity
  turns them, which the editor's rotate gizmo already does. Scale is ignored.
- **One conversion, two users.** `lantern:::world:::LocalLightFromEntity` and `SunFromEntity` turn an entity into the
  renderer's `Light` or `DirectionalLight`. The game's world load and the editor's viewport both call them, so the
  editor shows what the game draws.
- **Load adds, clear removes.** `lantern:::world:::Load` adds the file's lights to the render world and remembers
  their ids, and `lantern:::world:::Clear` removes exactly those, so lights a game adds itself stay. A `sun` entity
  replaces the sun and ambient light; the last one in the file wins. Clearing the world does not put the old sun back, so a game that loads more than one level sets its own sun before each load, as the platformer does.
- **A parent's transform is not applied in the game.** The editor places a light through its parents, the game load
  by the light's own transform. Keep lights unparented until the game load composes parents.
- **Left out:** a light that follows another entity, lights switched on and off by game events from the file alone
  (a script can `FindByKind` the entity and use the `lights` API), and a viewport toggle that turns the editor's
  light preview off.

Card: `lighting-and-shadows/lights-in-the-world-editor`.

## D-063 Slice 2 of the Crimson and Thorn mechanics: light, thorns, chapters

The second slice (`crimson-and-thorn-slice.md`) adds the Guide Light, chapter looks and thorns to the streets.

- **The Guide Light is a point light with a reveal radius.** `GuideLight` adds a light (`lantern:::lights:::AddPoint`),
  moves it with its carrier each step and removes it on reload. Hidden `glow_platform` pieces are lit when they are
  within any light's radius (8 m for the companion, 5 m for the lantern) and stay for 4 s, which covers a player a few
  metres behind the light. The radius is the rule and the light is only how it looks, so the two can be tuned apart.
- **Hiding a platform moves it.** There is no engine call to switch collision off, so a hidden piece is teleported
  1000 m down and its mesh hidden, as the engine card says. A static collider doesn't follow a teleport, so these pieces
  are `kinematic` in the world file. `SetSolid` on the card replaces this.
- **The lantern is what the second gap is for.** The companion's last stop is before it, so only the lantern's light
  shows those plates: her form of the puzzle first, then the player's own.
- **The level says its chapter.** The spawn's `chapter` property picks the sky, fog and sun in `chapter-looks.nyx`.
  Level lamps stay with `LightingSettings`. The streets are chapter 1; `streets-later` is the same geometry as chapter 3,
  which is also when thorns appear (`min_chapter`, default 3).
- **Thorns nudge.** The game remembers the last place the player stood on the ground at least 1.6 m from any thorn and a
  touch sends them there. Gems, checkpoints and the companion are untouched, so it can't end a run.
- **The streets autopilot is companion-aware.** It still is a function of the clock, but it waits where the companion
  needs the player close and walks at 70% speed past the rooftop.

Cards: `platformer-game/crimson-and-thorn-slice` (Guide Light, chapter looks and thorns complete; the Anchor waits for Dean).


## D-064 The scene is drawn in high dynamic range, then tone mapped, with bloom as an optional pass

(Provisional, 2026-11-16, not yet reviewed by Dean.)

Dean asked for the renderer to be improved step by step, starting with emissive gems that glow. A glow needs light
brighter than white, and an 8-bit target throws that away, so the lit pass now draws into a 16-bit float texture and
three more steps turn it into the picture. `bloom-and-tone-mapping.md` is the guide.

- **Pass order.** Shadows, the scene pass (lit meshes into the HDR texture), bloom (nine small full-screen passes),
  the composite pass (glow, exposure, tone map, sRGB into the swapchain image), then a last pass for debug lines and
  the overlay. Lines and overlay stay out of the HDR path, so a HUD colour reaches the screen as written and the
  editor's gizmo colours don't change.
- **The default tone mapper is Khronos PBR Neutral, not ACES.** ACES was tried first and washed the platformer out: its
  curve brightens middle values and desaturates pastels, and the game's colours were tuned for a clamped target. Neutral
  leaves everything below about 0.8 alone. ACES stays one call away (`SetToneMapper("aces")`), and so does "none".
- **Bloom is 13-tap shrink and tent-filter grow**, five levels, with a soft-knee threshold and Karis averaging on the
  first shrink so a single bright pixel can't sparkle. Defaults: threshold 1.5, strength 0.1, so a sunlit wall doesn't
  glow and a gem does.
- **`SetGlow(entity, color, strength)`** lets a material's emissive light exceed 1 (the `"RRGGBB"` string can't). The
  gems glow at 4 times their colour.
- **`lantern:::graphics`** holds the settings and `SetQuality("low" | "medium" | "high")` is the one switch effects join
  as they are added. Low turns bloom off. HDR and tone mapping stay on at every level.
- **A GPU that can't draw into and sample RGBA16F is refused at start-up** with a clear error. SDL GPU's Vulkan and Metal
  devices all support it, so there is no 8-bit fallback to maintain.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU. The cloud renders with lavapipe, a software
  Vulkan driver, so the 60 fps goal needs Dean's Mac.

Card: `renderer-visuals/hdr-rendering-tone-mapping-and-bloom`.

## D-065: A procedural sky that lights the scene

- **The sky is a formula, not a cubemap.** `SkyGradient(direction, zenith, horizon, ground, blur)` in
  `engine/shaders/sky-common.glsl` is shared by the backdrop shader and the lit shader, so what you see behind the world
  is exactly what lights it. No bake step, no texture to load.
- **Image-based lighting is analytic.** Diffuse irradiance is the sky's blurred lookup along the normal; specular is the
  roughness-blurred lookup along the mirror direction times an approximation of the environment BRDF table.
- **The sky colours ride in the existing light uniform block** (now 176 bytes). SDL GPU allows four uniform buffers per
  stage, and a fifth crashed lavapipe, so no new buffer was added.
- **The sky is drawn after the meshes** at the far depth with a less-or-equal test, so it only shades uncovered pixels.
  It is skipped for orthographic cameras.
- **On at every quality level.** It is one fullscreen pass and arithmetic per lit pixel.
- **`lantern:::sky`** sets colours, the sun disc, the lighting strength and intensity, and turns the sky off.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/procedural-sky-and-image-based-lighting`.

## D-066: FXAA, not MSAA or TAA

- **FXAA runs on the tone-mapped picture** as one extra full-screen pass (`fxaa.frag`). The composite writes a texture of
  the screen's size and format and FXAA reads it into the screen image.
- **Not MSAA.** The lines and overlay draw after the composite onto a single-sample image and the lines depth-test against
  the scene's depth, so MSAA would need a depth resolve or lines in the HDR pass (changing their exact colours). It would
  also complicate ambient occlusion, which reads depth next.
- **Not TAA.** It needs motion vectors and history, and ghosts on fast movement.
- **It softens fine texture detail slightly.** Accepted for a game of big shapes. MSAA can be revisited as its own card.
- **Quality:** low turns it off, medium and high turn it on. `SetAntiAliasing(enabled)` overrides it.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/anti-aliasing`.

## D-067: Screen-space ambient occlusion over the depth buffer

- **Twelve hemisphere samples per pixel** read the scene's depth, with a range check, then a depth-aware 4x4 average
  removes the 4x4 sample-turning pattern. Two full-screen passes on one-channel textures.
- **The depth buffer gains the sampler usage.** It was a depth target only; every depth format the renderer picks already
  supports sampling (the shadow maps use them).
- **The composite multiplies the scene by it, before bloom.** A single-pass lit shader can't apply it to ambient light
  alone, so direct light in creases darkens a little too. A depth pre-pass would let AO touch only ambient; not done, to keep
  the renderer small. The multiplier of 1.8 on the blocked fraction is because samples near the surface rarely count.
- **Perspective cameras only.** The editor's orthographic views skip it.
- **Quality:** low off, medium and high on. Defaults: radius 0.6 m, intensity 0.8, bias 0.04 m.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU. This is the most expensive effect so far.

Card: `renderer-visuals/ambient-occlusion`.

## D-068: Height fog and light shafts in the composite pass

- **Both are done in `composite.frag`**, which already reads the scene, so it also reads the depth buffer. Each pixel's
  distance comes from its stored depth and its ray from the camera basis, as the sky does it.
- **Height fog is analytic.** Exponential density with height integrates in closed form along a ray, so there is no
  marching. It adds to the old distance fog, which still hides the far plane; it doesn't replace it.
- **Light shafts are a screen-space radial walk** towards the sun, counting steps that see the far plane. No shadow-map
  marching: it needs only the depth buffer and no extra shadow work, but it can't shaft through geometry the depth buffer
  doesn't contain (so the sun behind the camera, or off one side, gives none).
- **Quality:** Low turns shafts off; height fog stays (it is arithmetic only). Orthographic cameras skip both.
- **Defaults are on, and subtle** (density 0.008, shaft strength 0.35), so the platformer gains some haze without nyx edits.
  A game can set them with `lantern:::atmosphere`; the Crimson and Thorn chapter looks can set their own.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/fog-height-fog-and-sun-light-shafts`.

## D-069: A spiral shadow filter and cascade blending, not contact-hardening shadows

- **The 3x3 filter becomes a spiral of 4, 12 or 20 lookups** over a disc of `softness` texels (default 2), turned by a
  different angle per pixel, so the edge is softer and the banding becomes fine noise. Quality sets the count.
- **Cascades fade into each other** over the last 12% of each one, and the last fades to "no shadow", so the seams between
  cascades and the hard cut at the shadow distance are gone. Snapping the cascades to whole texels was already there.
- **Not done: a penumbra that widens with distance from the caster.** That needs a blocker search over raw depths, and the
  renderer reads its shadow maps through a comparison sampler. It would need a second, plain sampler on the same texture
  and a blocker-search loop; left for a card of its own.
- **The effect is modest.** Edges are softer and smoother, which is clearest on long shadows; contact points stay tight.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/softer-shadows-and-stable-cascades`.

## D-070: Blob shadows darken surfaces by distance to a point, in the composite pass

- **A blob is a point, a radius and a darkness**, and the composite pass darkens each pixel by how near its world position
  (rebuilt from the depth buffer) is to the point, as an ellipse that reaches only a short way above and below it. No mesh,
  no decal projection, and it lies correctly over slopes, steps and walls.
- **They last one frame**, like draws, so a game adds them every frame in `OnRender`. A frame holds eight; a ninth is ignored.
- **The platformer's disc is gone.** Its player keeps the floor point and radius from the per-step raycast it already did and
  hands them to the engine in `OnRender`; the disc entity, its lift off the floor and its hide-and-show are removed.
  `unitSphereMesh` stays in the assets for other uses. The recorded traces in
  `tests/host/the-platformer-matches-the-rust-trace` keep the draw count in their last column, which fell by one wherever the
  disc used to draw, so those two files were re-recorded; every other column is unchanged, so the simulation still matches.
- **Not decals.** Textured decals (scorch marks, paint) need a texture bound to the pass; blobs use none. Decals are left for
  a card of their own.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/surface-detail-normal-maps-decals-and-contact-shadows`.

## D-071: The colour grade is applied after tone mapping, in the composite pass

- **Four controls:** saturation, contrast, tint and vignette, in that order, on the 0 to 1 picture after tone mapping and
  before the sRGB encode, so each number does the same to what the viewer sees whatever the scene's brightness.
- **Neutral by default.** Nothing changes for a game that doesn't call it.
- **The HUD isn't graded.** It is drawn after the composite, as before.
- **No lookup-table grade.** A 3D colour lookup texture is the usual tool for authored looks, but it needs an asset
  pipeline for the tables; four numbers are enough for the chapter looks Crimson and Thorn needs and can be blended by hand
  between chapters. A table is a possible later step.
- **A game calls it when a chapter changes** (or every frame while easing between looks). The platformer's chapter looks are
  the other thread's to choose; this adds the hook only.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/particles-and-a-colour-grade-hook`.

## D-072: Particles are simulated in the engine and drawn as fading line streaks

Date: 2026-11-16.

- **The engine moves them, the game emits them.** `lantern:::particles:::Emit` hands over a start, a velocity, a colour, a
  life, a streak length and a gravity; `RenderWorld.StepParticles` steps and draws them once per frame after `OnRender`. Doing
  it in Nyx would cost an interpreted loop per particle per frame, which the 60 fps target can't spare.
- **Drawn with the existing line pipeline.** It needs no new shader, pipeline or vertex layout, and a streak is the right look
  for sparks and thrown dust. The cost is that particles skip bloom, grading and anti-aliasing and can't be soft or textured.
  A billboard quad pipeline is the later step and is listed in `particles.md`.
- **The quality setting is a budget**, 64, 256 or 512 live particles, rather than a switch: the effect thins out instead of
  disappearing. A hard ceiling of 512 keeps the per-frame line count bounded.
- **Stepped by display time, not fixed steps**, so they are smooth at any refresh rate and can't affect gameplay.
- **Platformer:** dust on every jump and landing only (`game-systems/dust.nyx`), kept small. Trails and sparks are available
  to the game but unused.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/particles-and-a-colour-grade-hook`.

## D-073: Normal maps use a cotangent frame from screen-space derivatives

Date: 2026-11-16.

- **No tangent vertex attribute.** The mesh vertex stays 48 bytes with no tangent; the lit shader derives the tangent frame
  from the change of world position and uv between pixels. This works on every existing mesh, including glTF ones, and
  needs no change to the vertex layout, shadow pipeline or tests. The cost is a frame that is constant per triangle and a
  faint seam where uvs jump; stored tangents are the later step if a game needs perfect maps.
- **A fourth sampler on the lit pipeline** (set 2, binding 3), bound for every draw (the white texture when there is no map),
  with the strength in `material.surface.z`: 0 means "never read it", so a draw without a map pays nothing.
- **One strength control, 0 to 4,** instead of separate scale per axis. 1 is as authored.
- **OpenGL convention** (green up the image), since that is what the generated maps and most authoring tools produce.
- **sRGB re-encode.** Textures upload as sRGB, so the shader encodes the sample back to its stored bytes. A second linear
  texture format would avoid the maths but needs a second texture path; not worth it yet.
- **Normal-mapped draws bind their own sampler** per draw, which the sort by texture doesn't group; fine for the handful of
  detailed surfaces a scene has.
- **Decals are not built.** A projected decal needs the depth buffer read in the lit pass or a separate pass; a flat quad
  drawn just above the surface covers the platformer's ground cases. Contact shadows are the blob shadows of D-070.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/surface-detail-normal-maps-decals-and-contact-shadows`.

## D-074 Slice 3 of the Crimson and Thorn mechanics: the Anchor as a set swing arc

Dean chose a set swing arc for the Anchor, over a physics rope or a grapple (`crimson-and-thorn-slice.md`, slice 3).

- **A fixed arc, driven by the game.** Two posts and a circular arc between them; the player's feet are set along it each
  step while it runs, with no controller movement and no steering. It is deterministic, so it is easy to author in the
  editor and to test, and it can't strand the player. A physics rope can come later as a different kind.
- **A pendulum's timing.** The angle follows `-cos(pi t)` over `seconds`, which gives a slow start, a fast bottom and a
  soft arrival with no velocity to hand back to the controller.
- **Cooperative first, then solo.** The first arc works only with the companion beside its start post
  (`needs_companion`), as the Boost and the Guide Light did, and the second is the player's own.
- **Authored in the world file.** One `swing_arc` entity per swing: its position is the start post and `end` the far one,
  so the editor places the arc with its ordinary tools and no new engine call is needed.
- **Slice 2's review nits.** The guide lights are drawn at the blended positions in `OnRender` while the reveal rule keeps
  the fixed-step ones, a safe spot is never recorded on a glow plate, and the strength comment is corrected.

Cards: `platformer-game/crimson-and-thorn-slice` (the Anchor complete).


## D-075: The editor's quality settings are view options on the session

Date: 2026-11-16.

- **View options, not a new host function.** `quality`, `shadow_quality`, `bloom`, `ambient_occlusion`,
  `anti_aliasing` and `light_shafts` go through `editorSetViewOption` and `editorViewOption` like the grid does, so the
  committed host surface is unchanged and the choices are saved and restored with the other view options.
- **A level is a preset, the checkboxes are overrides.** Setting `quality` sets the four effect toggles and the shadow
  quality the way `SetQuality` does (low turns the four effects off, medium and high turn them on); the toggles and
  `shadow_quality` can then differ from it. Names are listed with `quality` first, so loading preferences applies the
  level before the individual choices.
- **Default medium,** the settings the viewport drew with before, so nothing changes for anyone who doesn't open the tab.
- **Applied every frame in `BuildViewport`** to the viewport's `RenderWorld`, so a change shows on the next frame.
- **A Graphics tab,** not more rows on Viewport: the Viewport tab is about what is drawn, the new one about how well.
- **Not checked in the cloud:** Metal output, and frame times on a real GPU.

Card: `renderer-visuals/editor-quality-settings`.

## D-076: Slice 4 of the Crimson and Thorn mechanics: a goal ends the level and chains to the next

The streets needed an end, and the game needed a loop (`crimson-and-thorn-slice.md`, slice 4).

- **The next level is data.** A `goal` entity's optional `next_level` text property names the world file to load, so a
  chapter progression is authored in the editor and needs no engine call. Without it the game returns to the main menu.
- **A pause, then the hand-over.** Reaching the goal shows the gem tally for 4 s while the player can still move, then
  the level changes. Nothing is saved yet (saving is a later feature), so the gem count starts again with the new level.
- **Tolerate bad authoring.** A `swing_arc` with no usable `end` is skipped and logged, because a world file edited by
  hand should not stop the level loading. This has no host test (the host tests cannot choose a level); the log line
  is the check.
- **Slice 3's review nits.** The `SwingTo` comment sits above the right method, and the missing `end` is the guard above.

Cards: `platformer-game/crimson-and-thorn-slice` (the goal and the swing arc diagnostics complete).

## D-077: Slice 5 of the Crimson and Thorn mechanics: the rooftops, a solo level of moving platforms

The chapter progression had one real level played twice. A second level makes it a progression
(`crimson-and-thorn-slice.md`, slice 5).

- **Solo, with no companion.** The level lists no companion stops, so no companion appears. The design teaches solo
  first, and a level without her shows the other kinds working alone; the Anchor's solo arc is used for the same reason.
- **Moving platforms, not a new kind.** The platforms are the engine's existing `moving_platform`, whose position is a
  function of time. Timing a crossing needs no new input: the player waits for the platform, which the test does
  from the debug overlay's `Platform/N` values.
- **World files are the chain.** streets -> rooftops -> streets-later is two `next_level` properties, so the order is
  edited in the world files and the menu buttons are shortcuts.
- **No autopilot for it.** The scripted pilot plays only the streets; with `LANTERN_AUTOPLAY` the rooftops run the
  course's pilot. The keyboard test is its check.
- **Moving platform order is the level's.** `Platform/0` is the last platform listed in the world file, found by
  `FindByKind`; the test relies on that order.

Cards: `platformer-game/crimson-and-thorn-slice` (the rooftops complete).

## D-078: The editor measures its own frames and honours LANTERN_VSYNC

The editor's status bar read a constant 60 fps on a 120 Hz display with `LANTERN_VSYNC=0`, while the game's HUD read
185 to 234. Two things caused it. The editor window's SDL renderer was always opened with vertical sync on
(`SdlWindow.Open`), and `LANTERN_VSYNC` only reached the off-screen GPU renderer that draws the viewport, which has no
swapchain to sync. And the figure was the time between viewport renders, which in a loop that waits for the display is
the display's rate whatever the work costs.

- The window's loop times itself, from the start of one frame to the start of the next (wait for the display
  included), into the same `FrameStats` ring the game's debug HUD uses, and the status bar shows its average and worst
  milliseconds over 120 frames, the rate the average gives, and whether the window really has vertical sync on. The
  viewport's own render time and draw count sit in a second chip.
- `SdlWindow.SetVerticalSync` and `VerticalSyncEnabled` (penumbra-ui-engine) let the editor set vertical sync at
  start from `LANTERN_VSYNC` and change it from a Vertical sync checkbox in the Graphics tab. The interface asks through
  `editorSetVerticalSync`; the loop makes the window match once a frame and reports what the window says it has, so a
  driver that refuses shows as still on.
- The editor already redraws every frame, so there is no idle mode and no separate redraw toggle: vertical sync is the
  only pacing. If it becomes event-driven later, the status bar should say "idle" between redraws.
- The setting is not saved with the preferences. It is a measuring switch, and starting a benchmark with it left off
  from a previous session would be a surprise. Provisional (2026-11-16): not reviewed by Dean.

Cards: `world-editor/settings-status-bar-and-visual-polish/editor-reports-real-frame-times-and-has-a-vsync-toggle`.
## D-079: The platformer is played at night, and small lights carry the mechanics

Dean's feedback (2026-11-16): with everything fully lit, the companion's glow and the lantern did nothing you could see.
See `night-look.md`.

- **Night is the default look, day is an option.** `ChapterLooks.Apply` reads `LANTERN_LOOK`; `day` gives the old
  daytime table, anything else the night. The day look is a table of a few numbers, so keeping it is cheap, and it
  checks that a level's geometry reads without its lights.
- **The moon is the sun.** The engine has one directional light, so the moon is that light, with a cool dim colour, a
  lower direction (`LightingSettings.MoonDirection`) and a pale, bigger sun disc. Sun shadows stay on, so the moon casts
  the long shadows. No second engine light was added.
- **Ambient comes from the sky.** The sky colours also light the scene (`sky-and-image-based-lighting.md`), so the
  night's sky colours are chosen as a light source, not only as a backdrop: a night too dark to read platform edges is
  fixed by lifting the horizon and zenith, not by adding a flat fill light.
- **Small lights belong to the game, by state.** `NightLights` adds a point light for each street lamp, checkpoint
  post, goal and lantern pickup, and `Update` recolours them from the objects' own state each step, so a restart or a
  respawn needs no extra code. They cast no shadows: a shadowed point light costs six extra shadow renders, and the
  engine has twelve local shadow tiles in all (`ShadowPlan`).
- **Street lamps and lit windows are new world kinds.** They are authored in the editor like any entity (palette
  entries `street_lamp`, `lit_window`), and the game gives them their meshes, so a world file stays a list of
  positions. The towers beside the street are plain `block` entities.
- **Bloom is retuned for night.** Threshold 1.0 and strength 0.35, instead of 1.5 and 0.1, so lamps and windows glow.
  Quality `low` still turns bloom off.
- **Not measured on a real GPU here.** The cloud session renders with a software Vulkan driver, so frame times in
  `night-look.md` are lavapipe's, not a GPU's. Dean's Mac numbers (185 to 234 fps) are the check that matters.

Cards: `platformer-game/night-and-photo-mode` (`night-chapter-looks`).

## D-080: Photo mode is a collectable built from the camera, a raycast and a counter

Dean's feedback (2026-11-16): a photo-taking collectable, of sights together, for more variety in what the character does.
See `photo-mode.md`.

- **Game code only.** The engine already offers the camera, raycasts, the screen size and world properties, so photo mode
  is Nyx in `games/platformer/`. No host function was added.
- **A counted photo, not a file.** A photo counts a sight and the album names it. Saving the picture needs one new engine
  function (a screen capture the game can call); the engine already writes a PNG at the end of a run, so the work is small
  but it is an engine change, left as a follow-up card.
- **First person, body hidden.** The lens is at the player's eyes. Visibility belongs to a mesh in this engine, so
  `Player.SetBodyVisible` hides the body and visor while the camera is up.
- **The framing test is maths in the game.** A pinhole projection of the sight's position decides "in frame", so a sight
  needs a position and nothing else, and no engine support for picking is needed. The field of view (60 degrees) is
  duplicated from the renderer's `Camera`, because the game can't read it back.
- **"Together" means the companion is in the shot and near the sight.** Her chest has to be in the frame and in the
  clear, and within 7 m of the sight, so a photo of her anywhere else doesn't count. A level with no companion ignores the
  property.
- **Optional by construction.** The world keeps running, no door waits on a photo, the shutter always flashes, and a
  photo that doesn't count says why on the line under the frame.
- **The shutter shares Space with the jump.** With the camera raised the player stands still (`Simulate` zeroes the
  move and jump input), so the key is free.
- **Sights hang a marker in the world.** A small glowing diamond shows where a sight is while the camera is down, so
  players find them by looking around; a hidden one is a later option (`photo_sight` with `hidden`).

Cards: `platformer-game/night-and-photo-mode` (`photo-sights-in-world-files`, `photo-mode-camera-and-framing`,
`photo-viewfinder-hud-and-album`).

## Gameplay prototypes and the crossing

- **D-081: she is a character with her own body, not a route.** In the prototype rooms and the crossing she has a
  character controller of her own (radius 0.24 m, so she fits the 0.66 m slot the player cannot), three modes
  (follow, wait, walk to a point) and acts at command points. The scripted route (`companion_stop`) stays for the
  streets, rooftops and `streets-later`, where she leads.
- **D-082: three commands on four keys.** Q calls, E waits, F pulls a lever beside you or else sends her to the nearest
  `command_point` within 24 m in front of the camera. A request she cannot meet is answered with a status line, never
  ignored. On a gamepad the D-pad left and right call and wait, and West is use; the shoulders belong to photo mode.
- **D-083: she follows your trail, not a straight line.** She retraces a breadcrumb of your route (a point every
  metre), so she goes through doors, slots and bridges you used. If she is stuck 2.5 s while following she is put behind
  you; while walking to a point she says "She can't get there". Provisional: a real nav mesh is not worth it yet.
- **D-084: channels, not scripts.** Plates, levers and crystals switch a numbered channel; gates read a channel.
  Plates are momentary or timed (`hold_seconds`), levers latch or time out, a crystal is lit while a light has a
  raycast line of sight to it. A gate never closes on someone standing in it. The same pieces build every puzzle, so a
  new puzzle is a world file.
- **D-085: every puzzle has a solo route.** A timed plate, the lantern, ledges, steps or cover. The solo route is longer,
  riskier or needs more platforming skill, never impossible. Rooms 1, 3 and 5 prove theirs end to end in tests; the
  ledge and step climbs are reasoned from the geometry only.
- **D-086: moving a collider away is a teleport.** The engine cannot switch a collider off, so doors slide (and carry
  anyone riding them, which is wanted) and crumbled slabs are teleported 1000 m down, which drops whoever stood on them.
- **D-087: a bounce launch holds the jump.** A pad asks the controller for a taller jump for one step, and the game
  keeps the jump held until the next landing, because a released jump is cut short.
- **D-088: the watcher resets, it doesn't kill.** Being seen sends the player to the last checkpoint after a 1.5 s
  grace; the lure keeps the beam on her for 6 s.
- **D-089: a full level beside the existing ones.** The crossing is a new chapter 2 level between the rooftops and
  `streets-later`, instead of lengthening three files another thread was editing. It is also entry 7 of the Prototypes
  list. The rooftops' goal now points at it.

Cards: `platformer-game/gameplay-prototypes`.

## Companion leads and swings first

Dean's play-test (2026-11-16): she can't swing the Anchor, and it is easy to get ahead of her because she only walks on
when you are close. Details in `docs/crimson-and-thorn-slice.md`; the route-following companion is the one in the streets
and `streets-later` (the commanded partner of the prototype rooms is unchanged, D-081).

- **D-090: she leads, she doesn't follow.** She walks on when you are within 10 m (was 4) or nearer the next stop than she
  is, in which case she hurries (1.8 times her speed) back in front; a player more than 30 m away counts as elsewhere, not
  ahead. Mid-walk she stops when you fall 16 m behind and goes on again at 11 m, so she can't flicker at the edge. A stop's
  `near` replaces the range and turns hurrying off: the gap-crossing stop uses 4 m so her light never leaves you.
- **D-091: the wave is a hop.** Waiting for a player who is far off, she faces them and hops every 3 s. Walking back to
  fetch them was rejected: her route is straight lines between stops, so going back off-route could cross walls.
  Provisional: not reviewed by Dean.
- **D-092: a swing stop is a first-class leg.** A `companion_stop` with `swing` set makes the leg to the next stop a swing
  along the `swing_arc` whose start post is within 2.5 m, at the arc's own pace; she then walks from the far post to the
  next stop. She sets off when you are within `near` (16 m in the streets), so you see it.
- **D-093: a cooperative arc works with her at either post.** The old rule (beside the start post) can't hold once she swings
  first, so `needs_companion` now means beside either post. After swinging a cooperative arc she stays at the far post
  until you are within 4 m of her, which is also where your own swing lands. Solo arcs are unchanged and never need her,
  so the level stays solvable alone wherever she is. Streets and `streets-later` got stops 7 and 8 for the second arc and
  the goal, and the checkpoints now send her to the stop on their own side of each gap.

Cards: `platformer-game/crimson-and-thorn-slice/the-companion-swings-first` and `.../the-companion-leads-the-way`.

## Gem shadows and the watcher's light

Dean's play-test (2026-11-16): the gems left odd dark specks on the floor, and the watcher's light was barely visible.
Card: `platformer-game/gameplay-prototypes/fix-gem-shadows-and-watcher-light`. Not run on a real GPU or `nox` from the
cloud, so Dean's Mac check is the first look.

- **D-094: gems don't cast shadows.** A gem is a small mesh that spins and bobs, so as a shadow caster it drew a speck
  that shimmered every frame, beside the player's blob shadow. `Gem.Glow` now turns `casts_shadows` off for it. Pillars,
  the player and platforms still shadow as before.
- **D-095: the watcher is readable at night.** The beam is amber (`FFA23C`, strength 140; it was pale yellow at 40),
  the lamp has a glowing housing that blooms, and a glowing floor patch follows the beam, as wide as the catching cone
  at that distance (it hides when the beam hits a wall or pillar). The patch is the danger zone, so what you see is the
  rule. Provisional: the colour, strength and patch glow are first guesses, not reviewed by Dean.

## Grounded adventure prototypes

Dean's play-test (2026-11-16): the game has more action-adventure than puzzle-platformer in it, wants grounded movement and
challenge from places and small games. Details in `docs/grounded-adventure.md`. Numbers D-096 to D-102 were free when this
was written; another thread's decisions may have used some, in which case the reviewer renumbers.

- **D-096: the feel is chosen per level.** A spawn's `movement` property set to `"grounded"` asks for a lower jump, a slower
  walk and momentum; every other level keeps the platformer feel because its gaps need a 1.5 m jump. A global change would
  have made every existing level impossible. Provisional: not reviewed by Dean.
- **D-097: momentum is the game's, not the controller's.** The engine controller reaches speed in 0.12 s and offers no way to
  change its acceleration, so the game eases the direction it hands over (0.4 s on the ground, 1.6 s in the air). This needs no
  engine change and no new host function. If a later controller exposes accelerations, this moves there.
- **D-098: climbing is the game placing the player.** While a surface is held, the controller isn't stepped; the game puts
  the feet where the climb says (`Player.SwingTo`, as the Anchor does). The alternative, a climbing mode in the controller,
  was left until the feel is proven. Provisional.
- **D-099: she never climbs, and every climb has a ground route.** The ground route is linked to the climb by a lever and a
  gate on one channel, so each of them can open the way for the other. Her `team_beat` markers go on the ground route.
- **D-100: a train's danger is a rule, not physics.** A moving platform marked `train` sends a player on the track back to the
  last safe spot, as thorns do. A kinematic block shoving a character controller isn't something the engine promises to
  resolve safely, and a nudge fits "never punish the player". Track positions are never remembered as safe spots.
- **D-101: the small games are rests.** Words and meals are counted in the status line and cost nothing if skipped. Eating
  asks for F held with the stick still, so it is an act of stopping, which is the point of a rest.
- **D-102: romaji until the engine has a font.** The 8x8 bitmap font is ASCII, so the Japanese is written in Latin letters.
  Kana and kanji are an engine card, not a Nyx gap.

## The companion as an equal partner

Dean's play-test (2026-11-16): the player and the companion are equals and a team, so the command model is gone. Nothing in
this section has been compiled or run (the cloud has no `nox` or `mist`); all of it is provisional and not reviewed by Dean.

- **D-103: she works from `team_beat` markers, not commands.** Beats sorted by `order` say where she goes, what she does
  there (walk, stand, crouch, pull, lure) and when she moves on. Q, E and F-to-send were removed; F still pulls levers.
- **D-104: a beat is released by a rule.** `near` the player, `at` a point, a switch `channel` or `seconds`. `at` and
  `channel` make holds mutual: she holds a door until the player reaches the far side, and the player holds a plate for her.
- **D-105: she is safe by construction.** A down ray ahead of each step stops her at edges, a stuck timer retries then
  skips a beat then teleports her to the player's trail, and a fall puts her back. Waypoints (`via`) keep her off pillars.
- **D-106: she hurries and pauses to stay a team.** She speeds up when the player is far behind, waits when too far
  ahead, and follows the player's trail after the last beat.
- **D-107: a goal needs her.** The goal counts only with her within 6 m and 3 m height; alone, the player gets a hint.
  Provisional: both distances are guesses.
- **D-108: crumble slabs take their own timing.** `delay_seconds` and `return_seconds` (negative: never returns) so one
  kind can be a one-way trap she springs for the player.
- **D-109: rooms were reworked, not patched.** Hold the door has a far plate for her; the narrow way and hand-off keep
  their solo routes, harder; hand-off's stairs have low risers she can climb; flow and fragile has no bounce pads and
  crumbling slabs break behind her while the player uses stepping stones; the crossing is rebuilt on the same pieces.
- **D-110: the light gate is a lit-or-dark gem.** The pillar became a wall of shade and the crystal has a smaller range, so
  the gem counts only in her light or the lantern's. If this is still confusing the room is a candidate to drop.
- **D-111: the watcher stays a prototype.** She lures it unprompted; it doesn't fit the game's tone and is kept for the feel
  of tension only.
- **D-112: the climb and station have markers on their ground routes.** Her service stair route and the footbridge, as D-099
  promised.
- **D-113: she pauses further back.** `PAUSE_DISTANCE` 24 m and `RESUME_DISTANCE` 18 m (were 16 and 11). A player holding a plate for her
  stands up to 18 m from the far plate she has to reach, and at 16 m she stopped short and waited for them. Provisional: not reviewed by Dean.
- **D-114: failing room tests print the debug values.** Six host tests use `ExpectWithState`, which prints every debug value before it asserts, so a
  failure shows where she stood and what mode she was in. It prints only on failure.

## Wet surfaces and puddles

Dean (2026-11-17): more renderer work, shaders and materials. Nothing in this section is reviewed by Dean; the streets' wet look is provisional.

- **D-115: wetness is a material property, with a scene-wide minimum.** `Material.wetness` darkens the diffuse colour and pulls roughness
  towards a mirror's; `Material.puddles` says how much of the wet, upward-facing surface is flat standing water. `RenderWorld.worldWetness`
  and `worldPuddles` are a floor every draw shares (the larger value wins), which is how rain works without touching every entity.
- **D-116: no new uniforms.** Wetness rides in the spare `surface.w` and the puddle amount in `emissive.w` of the 48-byte material block, so
  the C-side layout, the Metal translation and every other shader stay as they were.
- **D-117: puddles are a world-space noise mask, not authored decals.** Two octaves of value noise over the ground plane, cut off at a level
  `puddles` sets, only on surfaces whose normal is within about 25 degrees of up. Cheap, texture-free and the same everywhere, but static
  and unrelated to the level's geometry (a puddle can cross the edge of a slab). Authored puddles would be a decal, which is not built.
- **D-118: a puddle mirrors the sky and the lights, not the scene.** Real reflections need screen-space reflections or probes; this
  step shows the sky through the existing image-based lighting and a sharp lamp streak from the lowered roughness. SSR is the next card.
- **D-119: the streets are wet by default.** Chapters 1 and 2 call `SetWetWorld(0.8, 0.55)` after the night look; the rooftops and course
  stay dry, `LANTERN_WET=0` turns it off and `LANTERN_WET=1` rains everywhere. Provisional: Dean picks whether the night streets stay wet.
- **D-120: the navigation graph is a sampled grid of floors, not a triangle navmesh.** The level is boxes and ramps, a grid handles stacked floors (a street under a bridge) as spans, and the first goal is behaviour that is easy to predict and test. 0.4 m cells give about 23,000 nodes for The crossing, built in about 0.4 s when the partner spawns. A triangle mesh with portals is the upgrade if the node count or the zig-zag of grid paths becomes a problem.
- **D-121: the graph holds the static level only.** A door, a lift or a crumbling slab is a moving body and isn't where it was at build time, so paths ignore doors and slabs. The partner falls back to a beat's `via` route when there is no path, and after two stuck checks on a path, which keeps every room test passing. Follow-up card: `navigation-over-moving-platforms-and-gates`.
- **D-122: there is no climb link.** She can't climb in this game (Dean, 2026-11-16), so a way that needs climbing has no path; she helps by taking another route. She can step up 0.3 m, jump up 1.0 m or across 2.2 m (her jump rises 1.2 m) and drop 3 m.
- **D-123: nodes keep a quarter of her radius from walls, and nodes nearer than the whole radius cost three times as much.** With the whole radius, a grid cell can miss a slot only 0.18 m wider than her (the narrow way had no nodes in its slot). Smoothing only cuts straight lines a full-radius capsule can walk. Provisional: she may still scrape a corner; the stuck check catches it.
- **D-124: stuck on a path means plan again, then the `via` route, then the older nets.** The first stuck check is usually a path that was good when planned (the player moved a platform); the second means the graph is wrong here (a closed door).
- **D-125: a path is drawn when the debug HUD is on.** Green walk, orange drop, red jump, from her to the end, so a thread or Dean can see why she went where she did without a screenshot tool.

Dean (2026-11-17): skeletal animation for the player and companion. Nothing in this section is reviewed by Dean; the numbers are provisional.

- **D-126: animation is engine data driven by game facts.** The engine owns skeletons, clips, animators and the blend maths
  (`lantern:::animation`); the game describes states and rules once and afterwards only sets parameters (`SetFloat`, `SetBool`,
  `Trigger`). A game never plays a clip by name from its own code, so a state change can't skip a fade.
- **D-127: skinning on the GPU, in two extra shaders.** `lit-skinned.vert` and `shadow-skinned.vert` take joints and weights from a
  second vertex buffer and a 32-matrix uniform; the fragment stage is shared, so skinned meshes get shadows and every effect for free.
  The alternative, skinning on the CPU and re-uploading vertices every frame, was left out for the cost at 60 fps.
- **D-128: 32 joints, four influences per vertex.** The palette is a fixed uniform block (2 KB) and weights are bytes. A richer
  rig needs a storage buffer, which is not worth it for a humanoid with 17 joints.
- **D-129: the mannequin is built in code.** Importing glTF skins is its own card; a generated humanoid keeps the checkout
  self-contained, and its clips come from formulas (`StrideCycle`) so the tests can check them.
- **D-130: animators work from measured speed.** `CharacterAnimator.Observe` takes a position and works out horizontal speed from the
  last one, so physics, a scripted walk and a swing animate the same way. A step over 20 m/s is a teleport and reads as standing.
  Footsliding is not corrected; the walk and run clips' strides are matched to the blend thresholds by eye (1.8 and 5 m/s).
- **D-131: look-at is a layer on top of the clips.** After the pose is sampled, a smoothed turn toward the target is spread over chest,
  neck and head; a weight of 0 changes nothing, so a character that never looks costs nothing.
- **D-132: the Rust trace test ignores the entity count.** The characters used to be a capsule and a visor (3 entities for the
  player); an animated body is one entity, so the count moved by one while every simulated column still matches.


## The camera: follow, volumes, shots and blends

Dean (2026-11-17): the game is more action-adventure than puzzle platformer, so the camera should follow smoothly, lead,
sit over a shoulder, never clip walls, and be authored by level designers. All of this section is provisional and not
reviewed by Dean; the numbers want playing. Cards: `engine-follow-ups/grounded-camera-and-authored-shots`.

- **D-133: one director owns the camera.** Only `CameraDirector` calls `lantern:::camera`. The follow rig, a shot and the
  photo lens each produce a `CameraPose` (a `data` value) and the director blends and shows one. Photo mode no longer calls
  `LookAt` itself, so raising the camera blends in like any other change.
- **D-134: the follow rig smooths, leads and sits over a shoulder.** The aim point follows the head with half-lives of 0.06 s
  sideways and 0.22 s up and down (a jump lifts the view less than the player), leads the measured speed by 0.45 s up to
  1.2 m (eased with a 0.3 s half-life), and sits 0.55 m over the right shoulder. All easing is by half-life, so it is the same
  at 60 and 144 fps.
- **D-135: collision covers the pivot as well as the boom.** A 0.25 m sphere is swept from the player's real head to the shifted
  pivot, stopping 0.1 m short, then the boom is swept back from the pivot as before. The gap is the fix for a bug the
  camera room's per-frame test found: a pivot left exactly touching a wall made the boom sweep start in contact, report no
  room, and throw the lens in to the 0.6 m minimum in one frame. When a wall is within 55% of the shoulder shift and the
  other side is clear (98%), the camera crosses to the other shoulder, and goes back after the first side has been clear for
  0.8 s so a corner doesn't flicker it.
- **D-136: volumes are axis-aligned boxes and change framing by easing.** Highest `priority` wins, then nearest the centre.
  The settings ease with a half-life of a quarter of `blend`, so the change is done in about `blend` seconds. Boxes are not
  turned by the entity's rotation, because the world API can't read an entity's rotation.
- **D-137: a shot is a tripod, linked to a volume by number.** A `camera_shot` sits at its entity's position and looks at
  `target` or, with `track`, at the follow pivot (already smoothed, so it doesn't twitch with footsteps). The volume's `shot`
  names the shot's `number`, because the world API can't look an entity up by name. Shots are not collision checked.
- **D-138: a change of what is on screen blends the pose, not the settings.** Follow to shot, shot to shot, shot to follow and
  photo up or down blend from the pose on screen to the live new pose over `blend` seconds (`exit_blend` for leaving, which
  defaults to `blend`) with a smooth-step curve. 0 is a cut. A volume can cut in and glide out.
- **D-139: controls hold steady through a cut.** When the shown camera changes while the stick is pushed, the movement
  heading stays what it was until the stick is let go, then follows the shot. Look input is ignored while a shot is showing.
  Dean should judge whether fixed-camera controls (relative to the shot) feel right once the player lets go.
- **D-140: the engine gains `SetFieldOfView`.** `LookAt` builds a new camera each call, so it now keeps the lens last set;
  `SetFieldOfView(degrees)` is clamped to 10 to 120. The photo framing test still assumes 60 degrees and the photo lens sets
  it, so the verdict is the same.
- **D-141: a photo is judged against the lens at rest.** The lens blends in over 0.2 s; the verdict, and so a photo taken in
  that fifth of a second, is judged against where it ends up.
- **D-152: screen-space reflections replace the sky reflection by a difference, so a miss changes nothing.** The lit shader
  still adds the sky reflection. The reflection pass adds `reflected - sky` weighted by a confidence, so a ray that leaves
  the screen or finds nothing leaves the sky in place and the picture is never worse than before.
- **D-153: the surface buffer is a second colour target, not a G-buffer.** Lighting stays forward. Lit, skinned lit and sky
  write octahedral normal, roughness and reflectance; skinned characters therefore reflect and are reflected with no
  extra shader. With reflections off the target's store is DONT_CARE.
- **D-154: low quality turns reflections off; medium is 24 steps and high 48.** `LANTERN_SSR=1` forces them on at medium
  cost, `0` forces them off. The editor Graphics tab has a checkbox and the quality levels set it. Not timed on a real
  GPU: the development machine has only a software driver.
- **D-155: the underside of things is a known limit.** The depth buffer has only the nearest surface, so floating objects
  reflect their visible front only. Hit thickness grows with distance to make thin walls catch, at the price of some
  jitter noise. Dean should look at it on a real GPU before more is spent on it.

- **D-142: the survey found most of the controller already there, so this pass adds only what was missing.** Slopes with
  a walkable limit, step-up, ground snap, coyote time, the jump buffer, platform carry and the grounded feel's momentum
  all existed and have tests. The gaps were what happens when the player leaves a moving platform, and a ledge too high to
  step but within reach of a jump.
- **D-143: leaving a moving platform keeps its sideways speed, behind `keepsPlatformSpeedInAir`.** The platform's
  horizontal speed is added to the player's movement until they land, separately from the stick-driven velocity, so letting
  go of the stick in the air doesn't cancel it. It is off by default because the Rust-trace test pins the old behaviour, and
  the game turns it on for the player in the grounded feel only. The companion's navigation doesn't plan for it.
- **D-144: the engine finds ledges, the game plays the haul.** `CharacterController.FindLedge(direction)` wants a wall
  within `mantleReach` (0.5 m), a walkable top more than a step and at most `mantleMaxHeight` (1.9 m) above the feet, and
  room for the whole body on top; `LedgeStandPoint()` is where the feet end up. Nothing moves the body in the engine.
- **D-145: mantling is the player's, in the grounded feel, in the air.** `MantleSystem` rises beside the wall for 60% of
  the haul and then moves onto the top, with the controller not asked to move the player, as for climbing and the Anchor.
  It starts only when the player pushes toward the ledge and their jump has reached its top (upward speed 1.5 m/s or less).
  The companion never mantles. Platformer levels keep their old feel, so their jump gaps are unchanged.
- **D-146: foot placement is a pass over the finished pose, with the ground read by the host.** After an animator has
  sampled and blended its clips, `FootPlacer` (`FootPlacement.nox`) lowers the hips by the deepest drop under a planted foot,
  moves each planted ankle with two-bone IK (law of cosines, the knee bending toward the character's forward) and tilts the
  foot to the slope. The animation system does not know about physics: `PlaceAnimatedFeet` (`host/FootPlacementHost.nox`)
  casts one ray down from 0.5 m above the character's own ground at each foot's `x` and `z` (reach 0.5 m up and 0.5 m down)
  and hands the hits over. Offsets are relative to the ground under the character's origin, so a flat floor changes nothing.
- **D-147: only planted feet are placed.** A foot's weight fades from 1 at 6 cm above its resting height to 0 at 22 cm, so the
  swing of a stride keeps its arc and a jump pose is left alone. The whole effect has a weight of its own that the game sets
  with `SetFootPlacement`: `CharacterAnimator.Observe` switches it off in the air and on when grounded. Offsets and tilt follow
  the ground at 14 per second, so a step glides instead of popping. Rays hit static geometry and moving bodies alike.
  Provisional (2026-11-17): a moving platform's own motion is not compensated, and a foot with no ground in reach is left as
  the animation has it.
- **D-148: footsliding is corrected by stride matching, not foot locking.** A clip says how fast its feet carry the character
  at playback speed 1 (`AnimationClip.groundSpeed`; the mannequin's walk and run get it from their leg swing and cycle
  time, 1.66 and 3.74 m/s). A blend state then plays at the character's speed over the mixed ground speed of the two clips
  it is mixing, between 0.6 and 1.6, and not at all below 0.2 m/s. Locking feet to the world during stance (IK anchoring)
  would fix more cases but needs a stance detector per clip; it stays a follow-up.
- **D-149: glTF import builds a `Rig` and a skinned mesh from the first skin.** `LoadGltfRig` and `GltfRigFromBytes`
  (`animation-mesh/GltfRig.nox`) read joints, `JOINTS_0` and `WEIGHTS_0`, and translation and rotation channels (linear, step;
  cubic spline is read at its keys without tangents) into a skeleton, a skinned `MeshData` and one `AnimationClip` per animation,
  with translation and rotation keys resampled onto the union of each joint's key times, since `Keyframe` holds both. Scale
  channels, morph targets, textures and non-joint nodes between joints are left out (a gap, stated in `docs/animation.md`).
  More than `MAX_JOINTS` (32) joints is an error that says so, not a truncation.
- **D-150: an imported character is stood up by options, not by the file.** `GltfRigOptions` has a scale, a yaw and a
  feet-on-the-ground shift. They are folded into the root joint (its translation, rotation and scale, and the same on every
  root key) and into the vertices, so the skeleton, the clips and the mesh stay consistent and no entity scale is needed. The
  armature node above the root joints is folded into the root the same way, so a file exported with a rotated or scaled
  armature loads upright. `LoadRig(path, scale, yawDegrees)` in Nyx always puts the feet on the ground. Provisional
  (2026-11-17): a model facing +z, the glTF convention, wants a yaw of 180 to face Lantern's -z; not reviewed by Dean.
- **D-151: the partner wears the animated body.** She is a `CharacterAnimator` on the mannequin rig like the player and the
  companion: walking and running follow her measured speed, she crouches for the boost, waves for her nudge instead of
  hopping, jumps on jump links, and looks at the player within 12 m. The squashed capsule, `HOP_SECONDS`, `HOP_HEIGHT` and
  `CROUCH_SCALE` are gone. Her physics body, her height and her feet are unchanged.

## Doors, lifts and slabs in navigation

- **D-156: the graph's moving parts are features, added after the build.** `Build` still samples only the static world. A game then adds gates (`AddGate`), surfaces (`AddSurface`) and rides (`AddRide`) and opens or shuts each with `SetFeatureAvailable`; `Revision()` counts the changes. `Build` forgets them, so the game registers them again after each build (`game-systems/navigation-dynamics.nyx`). Replaces D-121's "static level only".
- **D-157: a door blocks the nodes it stands on while it is shut.** The static floor under a door is in the graph already (the door is a kinematic body), so a gate only marks those nodes, within the body's radius of the box. A route avoids them; the point of a route inside a shut gate carries the feature, so the walker can wait.
- **D-158: when nothing goes round a shut door the route goes through it and she waits.** `FindRoute` plans with shut gates out; with no complete route it plans again with the waitable shut ones in, at a cost per crossing. A bridge or a stair that a switch raises is a surface and waits the same way; a slab that has broken is not waited for.
- **D-159: slabs and bridges are patches of nodes on the top of the box.** They overlap by 0.1 m at a seam so two slabs share a column of nodes, join the floor next to them by walking, and the edges drop and jump like any edge. The path cost of fragile ground is charged once when a route steps onto it, not per node: a per-node charge made jumping over the slabs cheaper than walking them.
- **D-160: she crosses fragile slabs only as the leader.** `FindRoute(..., allowFragile)`: leading is true, following is false. They break behind her, so a route home over them would strand her. Not modelled: leading across slabs she would then need to come back over.
- **D-161: a ride is a link between the two landings, and she boards by watching the platform.** `AddRide` joins the floor nearest each end of the platform's trip. She waits at the landing until the platform's edge is within 1 m and its top level with the landing, steps on, stands still, and steps off at the far landing once the platform is beside it. Trains are not rides.
- **D-162: a path is kept while the level changes.** A door she waits for opens, a slab breaks behind her. She plans again when she is stuck (D-124) or has no path and something has changed since she looked, not on every change, which restarted her path each time a slab began to shiver.
- **D-163: the streets companion walks a graph route between stops.** `Companion.Spawn` builds the graph; each leg asks `FindRoute` and falls back to the straight line when it doesn't reach the stop. She is still scripted, not a physics body. The rooftops level has no companion.
- **D-164: a twelfth prototype, the lift.** A chasm too wide to jump with one moving platform across it, so the ride has a room to be tested in; no existing level had a lift the partner needed.
- **D-165: five buses, with master over four.** `music`, `ambience`, `sfx` and `ui` each have a volume and a mute, and `master` scales all of them. This replaces the three knobs (master, music, effects). A sound never plays on master. Defaults: master 0.8, music 0.5, ambience 0.6, sfx 0.9, ui 0.9.
- **D-166: a voice's gain ramps across each block.** The mixer works out the gain a voice wants at the end of a block (volume, level, bus, distance, pan) and ramps from where the last block ended, so changing a bus volume, moving an emitter or fading a layer never clicks. A new voice starts at its first gain with no ramp.
- **D-167: positional sources are mono, attenuated by a squared falloff and panned equal-power.** A positional voice mixes its two channels to one. Gain is 1 inside `minDistance`, 0 beyond `maxDistance` and the square of a straight line between; pan is the sideways part of the direction to the source against the listener's right-hand vector, with equal-power gains. Not modelled: height, a darker sound behind the listener, Doppler, occlusion by walls. The defaults are 2 m and 30 m.
- **D-168: a loop has a fading level; layers and emitters are the same thing.** A named loop (`StartLayer` flat, `StartEmitter` at a point) fades its level toward a target at a fixed rate. An ambience crossfade is two `FadeLayer` calls, music stems are layers on the music bus, and stopping fades out and then frees the voice. Stems of one piece are all 8 seconds long and start in the same frame, so they stay in step; nothing re-syncs them.
- **D-169: no recorded audio; every placeholder is generated, and a file replaces it.** `lantern:::synth` builds footsteps for five surfaces, five ambience beds, three music stems and five menu sounds from tones and filtered noise, the same samples every time. `Load(name, path)` reads the WAV, and only when the file is missing falls back to the generated sound of that name, so a real recording is added by putting a file at the path.
- **D-170: audio is tested without a device.** `AudioSystem.Update` with no sink returns before mixing, so tests advance voices by calling `Mixer.Mix` themselves; `Mixer.Mix` is called directly by tests; the SDL output is opened with `SDL_AUDIODRIVER=dummy` in its test. A cloud session has no sound card and none is needed.
- **D-171: one `AudioDirector` decides the ambience and music layers each frame.** `game-systems/audio-director.nyx` sets the listener from the camera, crossfades the ambience beds over 3 s when a level starts, and eases four music stems (`theme` in menus, `calm` in play, `tension` while a watcher beam is on the player, `companion` while the partner is within 6 to 14 m) at a rate per stem. Pausing ducks the music to 0.35. The stems are the same length and start together, so they stay in step.
- **D-172: footsteps are driven by distance walked, not by animation.** The animator has no events, so `FootstepSystem` adds up the distance each walker moves and steps once per stride (1.1 to 1.9 m, longer when faster). A jump of more than 1.5 m in a frame counts as a teleport and adds nothing. The player, the partner and the companion each have a walker.
- **D-173: surfaces are authored, because collision gives none.** A level's spawn takes `surface` and `ambience` properties; a block may take `surface` and `surface_radius` to patch the ground near it. With none, the chapter picks (chapters 2 to 4 are metal, the rest stone), and every fourth step is wet in chapters 1 and 2.
- **D-174: menu and photo sounds are on the `ui` bus, and the generated names replace `menu_move` and `menu_select`.** `ui_move`, `ui_select`, `ui_back`, `ui_error` and `ui_shutter` are loaded from `sounds/<name>.wav` when the file exists and generated otherwise. The old `menu_move` and `menu_select` files are no longer loaded.
- **D-175: a new game session stops every named loop.** `ResetForNewSession` fades none: it stops layers and emitters at once, so a reloaded game doesn't inherit the previous level's beds.
- **D-176: beds and stems are set by loudness, and the limiter leaves quiet mixes alone.** The static was the generated ambience: a bed was scaled so its loudest sample was 0.8, but noise has a low peak for its loudness, so rain sat at an average level (rms) of 0.24 and the streets mix at 0.11, a constant hiss about 19 dB under full scale. Beds now have rms 0.05 and stems 0.07 (`NormaliseLoudness`, with a peak ceiling of 0.5), and the rain bed is darker (500 to 3500 Hz) with more swell. The mixer's cubic `SoftClip` bent everything above 0.5; it now passes anything under 0.8 unchanged and bends only the excess toward 1. The streets mix peaks at 0.16 and sits at rms 0.035. The tuning is by measurement, not by ear; not reviewed by Dean.
- **D-177: a forearm's x angle is positive, a shin's negative.** Facing -z, a positive angle about x swings a hanging limb forwards, so a knee bends with a negative shin angle and an elbow with a positive forearm angle. Every forearm in `MannequinPose` had been written negative, which folded the elbows behind the upper arms and made the arms look on backwards; they are all positive now. `the-mannequin-elbows-bend-forwards-and-knees-backwards` fails if any motion folds a forearm behind its upper arm or a shin in front of its thigh.
- **D-178: the editor is dark neutral grey, in the Unreal style.** The panels are #242424 on a #141414 window with #0E0E0E borders and 3 px corners; the accent stays blue (#0F7BDC). The viewport and the template previews use a flat grey sky (zenith, horizon and ground set in `BuildViewport` and `BuildTemplatePreview`, no sun disc) and neutral grey grid lines, so the colours of the level are the only colour in the picture. Not reviewed by Dean.
- **D-179: noise beds are quieter than hum beds.** After D-176 the ambience was still the audible static (Dean muted each bus in turn with `LANTERN_AUDIO_MUTE`). Noise has no pitch to sit under, so it is heard as hiss at a level where a hum isn't. Rain, wind and market now have rms 0.02 (hums stay at 0.05), and the rain bed is a softer 250 to 1800 Hz rumble with a deeper swell. Tuned by measurement, not by ear; not reviewed by Dean.

## The debug window

- **D-180: the debug HUD is a paged, filterable window with its own focus.** `DebugWindow` replaces `DebugHud`. Values are still `Group/Name`; a group maps to a page (`PageAssignments`), and an unlisted group is a page of its own. F1 shows it, F3 focuses it (F2 is the collision view). Focused, the engine hands the script an empty input snapshot, skips the UI's navigation and frees the mouse, so typing a filter does not move the player; unfocusing restores the capture the game asked for. It is drawn before the game's UI, so the pause menu covers it (the old overlap), and it is capped at 31% of the screen's width to clear the in-game HUD. No new key codes: the filter takes letters, digits and space; Shift+Up/Down is a page. Paging, filtering and scrolling are tested in `engine/tests/debug/`.
- **D-181: the audio page shows the buses.** `Audio/Bus Music`, `Ambience`, `Effects`, `Interface` and `Master` show volume and gain, or `muted`, beside the underrun count, so an audio problem can be bisected by looking.
- **D-182: renaming is an input in the outliner row, opened by F2, the Rename command or a double click.** The row swaps its name for an `<input>` that takes focus with its text selected (`autoFocus`); Enter (`onSubmit`) writes the name with `editorSetField(id, "name", text)` and an empty name keeps the old one; Escape or losing the row cancels. The state is `OutlinerState.renaming`, one entity at a time. It needs the `onDoubleClick`, `onSubmit` and `autoFocus` props, which Chaos, Equinox and penumbra-bridge gained for it. Not reviewed by Dean.
- **D-183: the editor's panels dock like Unreal's.** The outliner and the details panel stack on the right, the content drawer sits under the viewport, and each has its own shown or hidden flag in `EditorLayout`, saved in the preferences. Alt+1, 2 and 3 toggle them, Ctrl+Space, backtick and Alt+4 open the drawer on assets, console and history (the key for the tab already showing hides it), and F11 hides everything and restores what was shown. The editor session ignores Alt with a digit key so the panel shortcuts don't also go to a camera bookmark. Not reviewed by Dean.
- **D-184: the viewport's own settings live in two drop-down menus in its header, not in the toolbar.** The header shows `Perspective` (or `Orthographic`) and `Show`. Camera holds the presets, orthographic and the frame and align commands; Show holds grid, wireframe, colliders, markers, level bounds, hidden entities, statistics, snapping and the grid size. Alt+C and Alt+V open them (`viewportMenu:camera` and `viewportMenu:show`, as commands, so the palette can run them). The main toolbar keeps file, history, tools, snapping, space, pivot, selection actions and play, and the controls hint is one short line pointing at Help. They are `MenuPopup`s driven by `EditorOverlays.viewportMenu`. Not reviewed by Dean.
- **D-185: entities open in document tabs above the viewport.** `EditorTabs` keeps the open entity ids and the active tab (0 is the level). F4, Entity > Edit in Tab and the context menu open a tab and select the entity, Ctrl+W closes the active tab, Ctrl+Tab cycles, and a tab whose entity was deleted closes itself. The outliner and details panel stay docked for every tab and follow the selection, so the tab's page lists the entity's components and the values are edited in Details; the level viewport is rebuilt when its tab is shown again (the camera lives in the engine, so the view is unchanged). Not reviewed by Dean.
- **D-186: an entity tab edits one component at a time.** The page lists the entity's inspector groups as components with their property counts, and the chosen one's fields are shown beside the list with the same `InspectorField` rows the details panel uses, so both edit through the same path and stay in step. A picture of the entity on the page needs a new editor API call and is its own card (`entity-tab-picture-render-one-entity-in-the-entity-page`). Not reviewed by Dean.

## Silhouettes

- **D-187: Silhouettes are folders of Calamus files, resolved by a Nox library over Amanuensis's Calamus C API.** A Silhouette is a folder with `root.calamus`, child files, same-named child folders and an `overrides/` folder of patches named by dotted path. `@base` makes a variant on a root and a nested instance on a child, so a Silhouette can hold Silhouettes; cycles and missing Silhouettes are errors that name them. Scenes are folders of instance files (`@id`, `@base`) that load into an ordinary `WorldFile`. Values cross the C boundary as JSON text, so the C API stays small (parse, load against a base, write, hash). `lantern-native` compiles Amanuensis's current sources into its own static library, because the Chaos and Nyx builds still use the old `Amanuensis::` names and cannot share the `amanuensis` target. Child ids are assigned when a scene loads, after the largest `@id`. See `docs/silhouettes.md`.
- **D-188: The editor places Silhouettes as copies, and a Silhouette replaces a palette template of the same name.** The editor adds a template for every folder under `assets/silhouettes` after reading `palette.json`; the same id replaces the palette entry, and Silhouette templates are never written back to `palette.json`. Placing one inserts the root and its descendants with new ids, parents and unique names as one undo step. `editor.label` and `editor.lift` in a root's values feed the menu and are ignored by the world file. Linked instances (a Calamus scene folder with override states in the inspector) and the blueprint-style Silhouette editor tab are separate, later slices. Provisional: not reviewed by Dean.
- **D-189: the Silhouette tab edits files as text, one change per button, with no save step.** Add, rename and delete write the component's `.calamus` file (or remove it and its same-named folder) the moment the button is pressed, then the Silhouette's palette template is rebuilt, so the tab, the preview and the Add menu show the files as they are. A new child is a minimal file (`@type`, `name`, `transform.position`); rename rewrites only the `name` line; a component with no file of its own (inherited from a base) and the root can't be deleted, and a variant's own names aren't edited yet. This keeps files as the one source of truth and avoids a second in-memory copy with a save command, at the price of no undo for these edits (version control is the undo). Selection in the tab is by position, because two components can share a name. Provisional: not reviewed by Dean.
- **D-190: a new Silhouette is a folder with one root file, and a variant sets only its name and label.** The tab's New Silhouette writes `silhouettes/<name>/root.calamus` holding a block (name, position, `editor.label`); New variant writes a root with the open Silhouette as `@base` and two marked values, `name` and `editor.label`, each with the base's value beside it. Names are lowercase letters, digits and underscores because the name is the folder, the template id and the `@base` path; an existing folder is never overwritten. Provisional: not reviewed by Dean.
- **D-191: a Silhouette value is edited by key and JSON text, and numbers are compared as numbers.** `EditSilhouetteValue` resolves the component's file over its base, replaces (or adds, or for a revert restores or removes) the value at a dotted key, and writes the file through Calamus, so marks stay minimal. The base's resolved values and the edited value are both written the way the editor's JSON writer writes them before they are compared, because Calamus compares numbers by text and `0` against `0.0` would mark every number as the variant's own. Typing JSON is the first slice; typed fields in the inspector's own widgets are a later one. Provisional: not reviewed by Dean.
- **D-192: moving, rebasing and deleting are file moves, with the same checks the library makes.** Moving a component renames its file and its same-named folder into the new parent's folder, so what hangs from it comes along; nothing is moved if the name is taken. Changing a base rewrites the root's `@base` line (and drops the stale `@base_hash`) and puts the old text back if the Silhouette no longer resolves. Deleting a Silhouette scans every other Silhouette's files for its `"silhouettes/<name>"` path and refuses while one names it. Renaming a whole Silhouette is left out because every `@base` that names it would need rewriting. Provisional: not reviewed by Dean.
- **D-193: visual scripting is a graph file that generates Nyx, not a second runtime.** A graph (`*.graph.json`) is a set of typed functions made of execution and data nodes. A generator turns it into ordinary Nyx source, one namespace per graph, which the game mounts like any `.nyx` file. Nyx calls a graph function like any function, and a graph's *Call* and *Nyx* nodes call any Nyx function or hold a snippet of Nyx text, so one function can be part graph and part text. A graph can reach only what Nyx can, which means only the host API, so it sits on Nox exactly as game code does and the engine never learns graphs exist. Rejected: interpreting graphs in Nox (a second language to debug) and compiling them to Nox (game code is Nyx, D-023). The file is strict JSON through `lantern:::json` rather than Calamus because a graph has no inheritance to record. Design: `docs/visual-scripting.md`. Provisional: not reviewed by Dean.

## D-194: generated graph Nyx is committed

The Nyx a game graph generates (`games/<name>/game-graphs/generated/<Name>.nyx`) is committed beside the graph. A game then runs from a plain checkout with no build step, and a diff shows what a graph change did to the Nyx. `mist run graphs` regenerates it, and a test fails when a committed file is stale. Rejected: build-only output, which would make every cloud thread and Dean's Mac run a generator before the game would load.

## D-195: a scripted entity names its graph in two properties

An entity of kind `scripted` carries `graph` and `function` text properties (`function` is `Update` when missing), and the game runs `GraphBehaviours:::Run(graph, function, entity, time)` for it each step. `GraphBehaviours.nyx` is generated beside the graphs because Nyx can't call a function by name. A behaviour function has the fixed shape `(entity: i64, time: f32) -> void`; it keeps no state of its own, so anything that must persist lives in the world through the host API. Rejected: a dotted `behaviour.graph` property (flat properties are what every other entity kind reads), and calling arbitrary graph signatures (the engine can't know the arguments).

## D-196: the editor saves graphs where the game reads them

When `games/platformer/game-graphs/` exists beside the assets, the Graph tab lists, opens and saves graphs there, and Save regenerates `generated/` so the committed Nyx stays current (D-194). Without that folder it falls back to `<assets>/graphs/`. If the Nyx build fails the graph file is still saved and the message names the problem. Rejected: two graph folders, which left editor-made graphs the game never saw.

## D-197: a `when` node is a statement `when` over literal cases

A `when` node has a subject (`a`), any number of cases (a match value and a wire each) and an optional `else`. It generates a statement `when` with block arms, so every arm may run a whole chain, and the arms are literal or computed values, never enum patterns. With no `else` it ends in `_`, which does nothing, so a value that matches no case just continues. Cases are stored as `cases: [{ "match": ..., "do": id }]` rather than parallel fields, so a file reads as what it means. Rejected: enum patterns and bindings (a graph has no types to name them with yet), and value-producing `when` (a data node, later if wanted).

## D-198: a graph error is located by the generated file's own header

When a script error's stack has a frame in a generated graph file, the game's error text adds `graph <name>, node <id>`. The graph is found from the first line of the generated file (`// Generated from <name>.graph.json`) and its folder (the file's `generated` folder's parent), and the node from `NodeAtLine`, so the runtime needs nothing new and no node ids are written into the Nyx. Rejected: writing `//@id` markers into the committed Nyx (noisy diffs) and a runtime hook for the node. Highlighting the node on the editor canvas is left until the editor can show a game's errors.

## D-199: renaming a Silhouette rewrites every `@base` that names it

`RenameSilhouette` moves the folder and rewrites the `"silhouettes/<old>"` path in every file of every other Silhouette (as a base, or as the base of a child), dropping the `@base_hash` of each rewritten file, then resolves each of them and reports the first that no longer loads. A taken or unusable name changes nothing. This closes the gap D-192 left. The editor's palette drops the old template and loads the new one and the variants again. Known gap: a Silhouette that replaced a built-in palette template of the same id (D-188) leaves that id missing from the palette until the editor restarts. Rejected: keeping the old name as an alias (two names for one folder).

## D-200: Silhouette values are edited in typed fields chosen from the value's JSON text

Each resolved value row becomes a field by its shape: `true` or `false` a checkbox, a number an input, a quoted string a text input (quotes added and escaped when written), two to four numbers one input per axis, anything else a raw JSON input. The helpers are plain Nyx (`SilhouetteValues.nyx`) so a Nox test can mount and call them; `SilhouetteValueField.chaos` only lays them out. A field commits on Enter through the same `editorSilhouetteEditValue` path as the typed key and JSON boxes, so marks, hashes and refresh are unchanged. A vector commits one axis at a time. Rejected: a per-key schema (the Silhouette format has none yet), so a number stored as text or an enum looks like a plain text field.

## D-201: The Graph tab reads the graph's revision from the editor's own tick

The Graph page's `OnTick` never ran when the page was mounted inside the workspace's slot, so selecting a node on the canvas, or any change made on it, left the details panel on what it showed before. `EditorDocument.Tick` now reads `editorGraphRevision()` into a `graphRevision` signal, which the page reads when it renders, and selecting or deselecting a node on the canvas bumps the graph's `generation`. Penumbra's `TextInput` and `TextArea` also stopped reporting the pointer as consumed when it is not over them (penumbra-ui-engine #31), which had kept the field rows before the focused one from receiving clicks. Provisional: not reviewed by Dean.

## D-202: A placed Silhouette root remembers its Silhouette, and one command rebuilds every placed instance

The editor still places Silhouettes as copies (D-188). The root's prototype now carries a text property `silhouette` with the Silhouette's name, which the game ignores like any free property. `Session.RefreshSilhouetteInstances` finds every root whose property names a Silhouette in the palette and, as one undo step, replaces the root (keeping id, name, parent and transform), removes its descendants and inserts the Silhouette's descendants with fresh ids, reusing the old descendants' names in order. The Silhouette tab's **Refresh placed instances** button runs it for all of them; a per-Silhouette or per-selection refresh and keeping instance-level overrides are later work. Rejected: refreshing on every Silhouette edit (it would silently discard changes made on instances). Provisional: not reviewed by Dean.

## D-203: `mist run test` also builds the world editor

`nox test` compiles only what each test names, so `engine/editor-backend` and the editor app had no compile check: a syntax error in `EditorApi.nox` (D-202) was merged and only failed when the editor started. `engine/tools/run-tests.sh` now ends by building `apps/world-editor/nox` when it runs the whole suite, so the same command catches it. A single suite named on the command line skips the build. Provisional: not reviewed by Dean.

## D-204: A graph is laid out in columns by execution and value flow, on opening and on Format graph

`ArrangeFunction` gives every node a column from the longest chain of links into it (execution links run from a node to its targets, value links from the node a reference names to the node using it), pulls a value-only node with no inputs next to its first user, orders each column with a few barycentre sweeps, and stacks each column top to bottom. It runs when a function's nodes all sit at one place, and from **Format graph**; saved positions are never moved otherwise. Rejected for now: fractional zoom (the canvas draws with whole-number pixel scales) and routing wires around nodes. Provisional: not reviewed by Dean.

## D-205: Adding a node is a right-click menu, and a wire dropped on empty canvas offers likely nodes first

The "Add a node" palette in the Graph tab's side panel is gone. A right-click on empty canvas, or letting go of a dragged wire on empty canvas, asks the interface for a menu through a counter (`menuRequest`) that the editor tick polls, the same way it polls the graph revision (D-201); the interface opens a popup at the pointer and the pick comes back as `editorGraphAddNodeFromMenu(kind)`, which adds the node at the grid-snapped click position and wires it to the pin it came from. The suggestion lists are fixed per source (execution pin, comparison output, other value output) and not learned. Also fixed: the canvas treated button 1 (middle) as the right button, so right-click on a pin never disconnected in the real editor; the platform numbers buttons 0 left, 1 middle, 2 right. Provisional: not reviewed by Dean.

## D-206: The Graph canvas is anti-aliased and uses a baked Actor, not the 8 by 8 bitmap font

The canvas was blocky next to the editor's own UI. It still draws into a pixel array (no new dependency, same viewport path), but shapes are drawn with coverage: `FillRounded`, `Disc`, `Ring`, `Arrow` and wires collected into a per-wire coverage buffer. Text is Actor baked by `engine/tools/bake-graph-font.py` at 10, 14, 20 and 26 pixels (one per zoom level, 1 to 4) as hex coverage in a generated Nox file of about 100 KB; glyphs are placed at sixteenth-pixel advances, with no kerning or hinting. Rejected: linking SDL_ttf into the canvas path (a new native dependency for one tab) and drawing the nodes as Penumbra widgets (a rewrite of hit testing and wires). The look keeps Lantern's warm selection colour and the per-kind header hues. Provisional: not reviewed by Dean.

## D-207: The editor learns of a game script error through a file the game writes, and marks the graph node

Play starts the game with `LANTERN_ERROR_FILE` naming `worlds/.editor-play.error.txt`. `GameHost.ReportError` writes the error text there (replacing the file; the game already skips a repeated message). The editor reads it while the game runs and once more before noting that it ended, reads the graph and node out of the text (`FailureFromText`), notes the error in the Console and bumps the graph revision, so the Graph tab redraws; `GraphRender` hands the node to the canvas, which draws a red frame and badge. The mark clears when Play starts again. Rejected: reading the game's stderr through a pipe (the game inherits the editor's output so the log stays in one place) and a socket (more than one line of text needs). Also fixed `DescribeHookError`, which built its extra lines with `\n` inside a template string, which Nox doesn't escape, so the "in graph ..., node ..." lines carried a literal backslash-n. Provisional: not reviewed by Dean.

## D-208: Graph zoom is a percentage, anchored at the pointer, and every text size is baked

Zoom was whole steps 1 to 4, so a trackpad (many small wheel events) jumped between the ends. It is now a percentage (`zoom`, 35 to 400, 100 is one pixel per graph unit); every length goes through `Scaled`. A wheel notch changes it by 12 percent and the point under the pointer stays put. `bake-graph-font.py` now bakes Actor at every size from 9 to 28 pixels (about 500 KB of generated source) so text always matches the zoom. Text is dropped below 70 percent, as Blueprint does when zoomed far out. Also: the asset card's thumbnail viewport is `pointer-events: none`, so a click on the picture reaches the card (the viewport used to swallow it). Provisional: not reviewed by Dean.

## D-209: Graph variables are typed locals declared at the top of the function

A variable is `{ name, type, default }` on its function, not a node, so the Variables list is the one place it lives and a `get` or `set` node only names it. The generator emits `name~ type = default;` before the first node and treats the name as declared, so `get` reads it, `set` assigns it (no `type` needed) and Nyx text sees it. Removing a variable also removes its nodes, because a dangling `get` could not generate. Only primitive types have a default (`bool`, `string`, `f32`, `f64`, integers); any other type needs a start value typed in. Pin and wire colours come from `ValueTypeOf`, which follows a reference to its source (literal, input, variable, comparison, operator operands, declared local) up to a depth of 8. Rejected: variables as a node in the graph (Blueprint keeps them in a panel) and per-instance variables shared between functions (needs class-level state, which a graph does not have yet). Provisional: not reviewed by Dean.

## D-210: The Assets panel is a folder browser with search over virtual roots

The panel lists roots (Scripts, Graphs, Silhouettes, Textures, Models, Sounds, Music, Worlds) on the left and the open folder's contents as cards. A folder with a `root.calamus` is a Silhouette and keeps its rendered thumbnail, drag-to-place and Edit; other files get an icon card by extension (script, graph, texture, mesh, sound, world, material), and a graph opens in the Graph tab. The search box searches every root by name, ignoring case, to a depth of six. Roots map to real folders in `engine/src/editorbackend/AssetEntries.nox`, so the browser needs no file watching or new index; material Silhouettes, a separate Silhouettes tab and drag for non-Silhouette assets are still to come. Provisional: not reviewed by Dean.

## D-211: The viewport's Game Lighting option copies the game's chapter one night

Show > Game Lighting (also in Settings > Graphics) gives the editor viewport the sky, fog, moon, ambient light, bloom, exposure and colour grade the game uses for chapter 1 (`ApplyGameLook` in `engine/src/editor/GameLook.nox`). Lights in the level still light it, since they are added after. The values are copied from `games/platformer/settings/chapter-looks.nyx` because the editor backend can't run game Nyx; the test `the-viewport-can-wear-the-games-night-look` reads that file and fails if its chapter one line changes, so the copy can't drift quietly. Rejected: running the game's Nyx look code inside the editor (a large host surface for one function) and a per-level chapter choice for now (the engine doesn't read a level's `chapter` yet). Not yet there: the day look, other chapters, wet streets and the game's authored lights. Provisional: not reviewed by Dean.

## D-212: A material is a Silhouette of type `material`

A folder under `assets/silhouettes` whose `root.calamus` says `@type material` is a material Silhouette, with the properties `texture` (a name in `textures/`, or "" for none), `tint`, `metallic`, `roughness` and `emissive`. An entity's `material` name finds it at `silhouettes/NAME`, then `silhouettes/materials/NAME`; a name with no material Silhouette still means `textures/NAME.png`, so every existing world draws as before. The editor viewport and the template preview draw such an entity through `DrawWithMaterial` with the Silhouette's renderer material and its tint multiplied into the entity's own. The content browser shows these folders as materials, and the Silhouettes tab leaves them out because they aren't placeable. Four starters live in `assets/silhouettes/materials/`: `brushed_steel`, `warm_plaster`, `wet_asphalt`, `neon_sign`. Not done: the game's world loader still resolves a material name as a texture only, so these materials show in the editor now and in the game once that follows. Test: `a-material-silhouette-sets-how-a-surface-looks`.

## D-213: The game gets material Silhouettes as generated Nyx, not as Calamus files

Silhouette files belong to the game project and the editor, not to the built game. `lantern:::silhouette:::GenerateMaterialsNyx` turns every material Silhouette into `games/platformer/game-assets/BakedMaterials.nyx`, a committed generated file in the same way as the graphs' `generated/` Nyx: `BakedMaterials:::Register()` calls the new host function `lantern:::world:::SetMaterialLook(material, texture, tint, metallic, roughness, emissive)` for each. The game's `game-assets.nyx` calls it after its own materials, and `SpawnPiece` multiplies the look's tint into the piece's and gives the renderer its material. The editor rewrites the file when a Silhouette value changes and on level save; `mist run materials` writes it by hand and `the-game-materials-are-built-and-current` fails when it is stale. The game build and its tests need no Calamus. Not done: Silhouettes and assets still live in the repository's `assets/` folder; moving them into the game project folder, and compiling placed Silhouettes into objects with the game's binary, is on the engine follow-ups board.

## D-214: Photos are saved by `lantern:::screen:::Capture(path)`, taken on the next frame without the UI

A shutter press asks the engine to save the next drawn frame as a PNG. The engine leaves the game UI and debug HUD out of that frame, so the viewfinder, flash and counter are not in the picture, creates the folder, and writes the file. The game saves every press, counted or not, as `photos/photo-N.png` relative to the folder it runs in (git-ignored). Provisional: a per-user pictures folder and an album screen are not decided.

## D-215: The Rust workspace is removed; Lantern is Nox, Nyx, Mist and the C libraries they build

Nothing built or ran the Rust engine after the port: `mist run game|editor|test|build-shaders|graphs`, the shell scripts under `engine/tools`, the editor's and `lantern-native`'s CMake builds and the cloud bootstrap never invoked Cargo, and there is no CI. `crates/`, `apps/lantern`, `examples/frame-loop`, `tools/asset-gen`, `Cargo.toml`, `Cargo.lock`, `rustfmt.toml` and the root `shaders/*.wgsl` (superseded by the GLSL in `engine/shaders`) are deleted. The old crates' C++ copies (`crates/chaos-ui/native`, `crates/editor-backend/include`) were older versions of `engine/native` and `engine/editor-backend`, which stay. `docs/architecture.md`, a tour of the Rust crates, is deleted with them; `docs/engine-structure.md` is its replacement.

`tools/asset-gen` was the only thing that regenerated the placeholder textures, sounds and `gem.glb` (D-008). The committed files in `assets/` are now the source of truth; to change one, edit it or write a Nox generator. This is provisional: if reproducible assets matter again, port the generator to Nox. The `rust-*.trace` goldens under `engine/tests` stay as frozen fixtures, and the Rust code is still in git history. To undo: `git revert` the commit that removed them.

## D-216: A game's assets live in its project folder

`assets/` moved to `games/platformer/assets/`, so the Silhouettes, material Silhouettes, textures, models, sounds, music, worlds and editor palette are part of the game project, which is what the editor opens. `game.json`'s `assets` is now `assets`, and the editor finds the checkout from the assets folder by going three folders up to the one with `engine/nox.json`. Nothing about the on-disk formats changed. What the game needs from the Calamus files is still compiled in as generated Nyx (D-213: `BakedMaterials.nyx`); the Calamus files themselves stay with the project. Still to do: compile placed Silhouettes and scenes the same way, so a built game carries objects and not the project's source files.

## D-217: A built game is a package without the project's Calamus files

`mist run package` (`engine/tools/package-game.sh`) builds the release engine and copies the game into `engine/build/package` beside the binary and the compiled shaders, leaving out `assets/silhouettes` (Silhouettes and material Silhouettes), `assets/editor`, every `.calamus` and `.graph.json` file, and the editor's scratch files; it fails if a Calamus file reaches the package. This is possible because a placed Silhouette is already a plain entity in the world file, and the values of the game's material Silhouettes and graphs are generated Nyx (D-213), so the running game never reads a Calamus file. Provisional: the data is still loose files beside the binary, not embedded in it. Packing worlds, textures, sounds and models into the executable itself is not decided.

## D-218: A packaged game is one file: the data is appended to the engine and unpacked on first run

`mist run package` writes `engine/build/package/lantern`. `engine/tools/pack-game` appends an archive of the game folder (without Calamus, graph JSON or editor files) and `shaders/compiled` to the release binary: for each file its path and bytes, then the archive's length and the text `LANTERNPAK1`. At start `lantern:::application:::RunEmbeddedGame` reads its own program (`/proc/self/exe`, else its first argument); with an archive it unpacks (into a private per-user folder since D-224; first version: into) `$LANTERN_CACHE_DIRECTORY`, else `$TMPDIR`, else `/tmp`, in `lantern-<FNV-1a of the archive>`, writes a `.complete` marker last, sets `LANTERN_SHADER_DIRECTORY` and runs the unpacked `game` folder like any game. Provisional: this is a self-extracting file, not a virtual file system. Nyx's file mounts, SDL_image, cgltf and the audio loader all take paths, so serving reads from memory is a larger change; it is not decided. Reading the whole program at every start costs a few milliseconds per megabyte. Not done: Windows (no `/proc`, and `TMPDIR` is unset).

## D-219: The placeholder assets are generated by Nox again

`engine/tools/generate-assets` (`mist run assets`, `--check`) replaces the deleted Rust `asset-gen` (D-008): the checker textures, the six sound effects and the music loop, and `gem.glb`. The sounds are sample for sample what the Rust tool wrote and the textures are pixel for pixel; the PNG is written as stored zlib blocks, so the files are larger than the encoder's (64 KB each, they were small). `gem.glb` differs in the last bit of a few normals and in the generator name. The committed files are the Nox tool's output, and `mist run test` fails when they drift. Only the textures the game ships are generated: `ground` and `platform` (`wall` and `player` are no longer in the project).

## D-220: A game run from its project folder reloads when a Silhouette or graph changes

`lantern:::host:::ContentWatcher` hashes the project's `assets/silhouettes`, `game-graphs` (graph JSON and its generated Nyx) and `game-assets/BakedMaterials.nyx` every half second. On a change it runs `BuildGameMaterials` and `BuildGameGraphs`, which write only files whose text changed, and the game host reloads its scripts as F5 does. A failed generation is logged and the previous Nyx stays. No watcher exists when the game has neither folder, which is every packaged game, and `LANTERN_HOT_RELOAD=0` turns it off. A Silhouette already placed in a world file is a copy (D-217), so it isn't touched; a reload restarts the game, as F5 does. Edits to `.nyx`, `.chaos` and `.cosmos` are not watched.

## D-221: The crossing's cameras and photo sights are authored in the world file

Five photo sights and four camera volumes (three with shots, one a framing change for the watcher hall) were added to `the-crossing.world.json` with the existing `photo_sight`, `camera_volume` and `camera_shot` entities, so no engine or game code changed. Shots sit inside the floor's outline so nothing solid is between them and the player; volumes carry a higher `priority` than the follow framing. The crossing's host test now checks it loads with five sights. Provisional: the shot positions are judged from lavapipe screenshots with the pilot walking, not from play on a Mac. Not reviewed by Dean.

## D-222: Wayland and Windows are checked from the cloud as far as they can be

Provisional (2026-11-19): not reviewed by Dean. `engine/tools/check-wayland.sh` runs the game and the stub window script on Weston's headless backend with lavapipe, and `docs/platform-checks.md` records what that showed, the Windows cross-build result and a checklist for a real machine. `SdlContext` sets `SDL_HINT_APP_ID` to `lantern` so a Wayland compositor can match the window to a desktop entry, and `engine/native/CMakeLists.txt` exports every symbol on Windows. Mist's lack of Windows script support is MIST-29.

## D-223: The help line is a wrapped box in the bottom right corner, and the status line sits at the top right

Provisional (2026-11-19): not reviewed by Dean. The station level showed the status line centred under the debug window, which takes the top left, and a 32 px hint that ran off the screen. The status line is now 16 px at the top right, and the hint (`HintText` in `main.nyx`) goes to its own `GameUiModel.hintRows` signal and draws as one 16 px row per wrapped line, at most 30 characters each, in a small bottom right box (`hud.chaos`, `hud.cosmos`). Rule messages such as "Level complete" keep the large centred message. Chaos UI has no text wrapping, so `HintWrap:::Lines` in `ui/hint-wrap.nyx` wraps in the game; wrapping to the box's width inside the engine is a later card. Checked with a lavapipe screenshot of the station at 1280 by 720, not on a Mac.

## D-224: A packaged game unpacks into a private per-user folder, never straight into /tmp

Provisional (2026-11-20): not reviewed by Dean. D-218 unpacked into `lantern-<fingerprint>` under `$LANTERN_CACHE_DIRECTORY`, else `$TMPDIR`, else `/tmp`. That name is predictable and `/tmp` is shared, so another user could create the folder (or a symbolic link of that name) first and plant scripts or shaders that the next run loads with the player's rights. `lantern:::privatedirectory` (`engine/src/core/PrivateDirectory.nox`) now picks the folder in this order: `$LANTERN_CACHE_DIRECTORY/lantern`; the platform's cache folder, `%LOCALAPPDATA%\lantern` on Windows, `~/Library/Caches/lantern` on macOS, `$XDG_CACHE_HOME/lantern` (absolute paths only) else `~/.cache/lantern` elsewhere; and only when no home is known `$TMPDIR` or `/tmp` under `lantern-<user id>`, which the administrator never uses. Each build unpacks into `<fingerprint>` inside it. `EnsurePrivate` creates that folder and makes it mode 0700. It refuses a symbolic link (`readlink` succeeds), anything that isn't a folder, and a folder another user owns (`chmod` fails for anyone but the owner, which proves ownership without reading `struct stat`, whose layout differs by platform). A folder this user made earlier with a looser mode is tightened, not refused. A start reuses an unpacked build only when `.complete` holds the archive's fingerprint (written last), so a second start writes nothing and a half-written or older folder is unpacked again. Windows skips the mode and link checks, since a folder under `%LOCALAPPDATA%` already has the user's own access list; this is not run on Windows. Not done: the administrator's check is by refusal, so root with no home and no `LANTERN_CACHE_DIRECTORY` can't start a packaged game; and a user who can already write the player's own cache folder is out of scope. The build's own `<fingerprint>` folder gets the same checks as the root before its marker is read. Two limits remain, both open for Dean: (1) the administrator can change any folder's mode, so for them `chmod` proves nothing; root who names a shared folder in `LANTERN_CACHE_DIRECTORY` could reuse one another user pre-created (the default cache folders are under the home folder and aren't affected); (2) in a parent other users can write to without the sticky bit, a checked folder could be renamed and replaced after the check; `/tmp` is sticky and the cache folders sit under home. Closing both needs a descriptor-based owner and identity check (`open` with `O_NOFOLLOW`, then `fstat`), which means per-platform `struct stat` bindings or a native helper. The ownership refusal is checked by hand as `nobody` (the test suite runs as the cloud's root, where `chmod` never fails), not in `tests/core`.

## D-225: The frame-time budget is a page of the debug window, timed only while the window shows

Provisional (2026-11-20): not reviewed by Dean. `FrameBudget` (`engine/src/core/FrameBudget.nox`) keeps seven phase times (update, scripting, physics, animation, overlay, render, audio) and each frame's length for the last 120 frames. The engine brackets phases with `Start` and `Stop`; with `recording` off `Start` doesn't read the clock, so a hidden window costs a few branches a frame. `GameHost` turns `recording` on from the window's visibility each frame and publishes `Budget/` values (removed when it isn't recording) which make the Budget page; `DebugWindow` draws the graph above them. A frame is over budget when it runs more than 1 ms past 1000/60 ms, so the 16.6 and 16.7 ms frames of a 60 Hz display stay green. The frame length is measured from one end of `Render` to the next, so it includes the wait for vsync; the Render phase then fills the slack, which is why `LANTERN_VSYNC=0` shows the real render cost. Physics runs inside script calls, so it is taken out of Scripting. Only the script's physics queries are timed as physics, not navigation queries or the foot ray casts, which stay in Scripting and Animation. A budget of 120 frames, not a configurable one, keeps it the same length as `FrameStats`. `LANTERN_DEBUG_PAGE=Budget` starts the window on a page, for screenshots.

## D-226: A level streams in rooms named by an entity property, and only engine-only scenery streams

Provisional (2026-11-20): not reviewed by Dean. A world entity with a `room` text property belongs to that room, and a room's bounds are the box around its members. Only a `block`, `ramp`, `point_light` or `spot_light` with no parent, no children and a static or absent collider streams; every kind the game wraps in a class stays resident, because those carry state and the game's lists point at them. The alternatives were a separate rooms file (a second thing to keep in step with the world, and the editor would not know it), a `room` entity that draws a volume (membership by containment fails for a block that straddles two), and streaming the game's kinds as well (a plate or gem would need its state saved and restored). `room` needs no format change, so the editor and every existing level are untouched. See `docs/level-streaming.md`.

## D-227: Rooms load by the flat distance to the nearest of the player, partner and companion, with an urgent ring that ignores the budget

Provisional (2026-11-20): not reviewed by Dean. Load at 70 m, unload at 95 m, load at once inside 24 m, at most 12 entities a step otherwise (`streaming-settings.nyx`). Distance ignores height, so a level that stacks floors loads the stack. The partner and the companion are focus points as well as the player, so a floor is there before the partner steps onto it and stays while she is on it. The urgent ring is what makes teleports (respawn, restart, checkpoint) safe without the game saying so. The numbers were chosen by reasoning and lavapipe screenshots, not play on a Mac.

## D-228: Static collision is removed by group with tombstones and compacted when the dead outnumber the live

Provisional (2026-11-20): not reviewed by Dean. `BeginStaticGroup`, `EndStaticGroup` and `RemoveStaticGroup` on `CollisionWorld`; a removed group's triangles are marked dead and skipped by `NearTriangles`, and the arrays and grid are rebuilt once when dead triangles pass 4096 and outnumber the live. The alternative, rebuilding the grid on every unload, makes each unload cost the level; a free list reusing dead slots needs same-size groups. `StaticTriangleCount` now counts live triangles.

## D-229: The partner's graph is still built once, from the whole level, before streaming starts

Provisional (2026-11-20): not reviewed by Dean. `LevelScene.Load` calls `lantern:::world:::LoadAllRooms()` so the graph build sees every floor, then streaming starts and unloads what is far. The graph keeps its nodes for unloaded rooms, so routes cross the whole level and the partner plans long leads as before. This keeps the partner right across boundaries for free and leaves her code alone, at the price that load time still grows with the level. Building the graph per room as rooms load is the follow-up card.

## D-230: A composed scene is a world file placed by an instance entity, and a placed scene is a room

Provisional (2026-11-20): not reviewed by Dean. Dean asked for scene objects that hold objects, can be placed into the world and stitched together, with a low level of detail peek into the neighbouring scene. Instead of a second container concept, a scene is an ordinary world file, a `scene_instance` entity places it, and the loader expands the instance into one room, so room streaming loads and unloads scenes. Openings are `scene_socket` entities, and stitching snaps two sockets together. The peek is a baked low-detail proxy of the neighbour's near geometry drawn through the socket's rectangle, with no collision, lights or entities. Alternatives: scenes as a runtime object tree the game walks (every consumer, the editor included, would need to understand it, and the baked game would read scene sources), and a portal system with full rendering of the neighbour (the cost of the neighbour returns, which is what streaming removes). Split into four cards and PRs: room streaming, instances and sockets, the peek proxy, editor placement. Not built yet: only the design and the cards. See `docs/level-streaming.md`.

## D-231: Play in editor starts the player where the editor is looking

Provisional (2026-11-20): not reviewed by Dean. Play used to start the game from its title screen at the level's spawn. Now the editor writes the scratch level (unsaved edits included) with one extra `play_start` entity, added for the write only so the open level and its undo history are untouched. Its position is the selected entity if something is selected, else the editor camera's position (the point the camera is centred on in an orthographic view), and its `yaw` property is the camera's heading. The game (`LevelScene:::PlaceAtPlayStart`) drops the point to the ground with a downward ray, makes it the level's `spawnPosition` (so restart and respawn return there), puts the partner 1.5 m to the player's right on the ground, sends the route companion to her nearest stop and starts the partner at the team beat nearest the player, then skips the title screen. With no ground below the point it logs that and starts at the level's normal spawn, still skipping the title screen. Because it is just an entity in the world file, a composed or streamed level that is loaded from a world file works the same way. Returning to the editor is closing the game window or pressing Stop: the editor keeps running beside the game, so its camera, selection and undo history are as they were. Starting the partner at the nearest beat is a guess: a lever or plate an earlier beat would have worked is not worked for the player.

## D-232: Player starts are `player_start` entities, and debug starts are picked on purpose

Provisional (2026-11-20): not reviewed by Dean. A level can hold any number of `player_start` entities (palette: "Player start" and "Debug start", drawn as a green capsule with a facing arrow). Position and the entity's rotation about Y say where and which way the player begins. Properties say the rest: `label` (text) names it, `order` picks the level's ordinary start (lowest wins), `debug` (1) keeps it out of ordinary play, `spawns` (text, default `player,partner,companion`) lists who is made so a section can be tested solo, `give_lantern` (1) starts the player with the lantern, and `beat` sets the partner's first team beat (default the nearest). A debug start is used only with `LANTERN_START=<label>`, which also skips the title screen, or by pressing Play in the editor with it selected (the `play_start` marker then carries its `start` label and the game uses the start as authored instead of dropping a point to the ground). A level with no matching start keeps its `spawn`, so existing levels are unchanged. Properties are numbers and text because the game's property readers have no boolean. New host function `lantern:::world:::Yaw(entity)` reads an entity's facing. More debug options (a checkpoint to start from, god mode and the like) can be more properties; none were asked for yet.

## D-233: Placed scenes turn only about the up axis, ids are shifted by the instance, and non-streaming kinds are copied resident

Provisional (2026-11-20): not reviewed by Dean. A `scene_instance` composes its position and yaw into each root entity of the scene: yaw adds exactly to an entity's own YXZ rotation, so no angle extraction is needed, but a pitched or rolled instance and instance scale are not supported (scale is ignored). Ids become `(instance id << 32) | scene id`, which holds while ids stay under 2^32. Entities that can't stream are copied in resident with no room, so a scene placed twice has two gems, which is what a prefab should do. Sockets join when two sockets from different instances lie within 0.3 m and face within 5 degrees of opposite. The expansion runs in the host's Nyx `lantern:::world:::Load`, not in the Nox `Load` that reads a file, so the world editor, which uses the latter, still sees and saves the instance markers unexpanded; the editor PR adds placing and showing them.

## D-234: The peek is a handful of coloured boxes, drawn only for an unloaded room that joins a loaded one

Provisional (2026-11-20): not reviewed by Dean. A room that streaming has not loaded, and that shares an opening with a complete room, shows up to 16 boxes (the largest of its pieces' boxes within 40 m of the opening), each in its piece's colour, from one shared cube mesh. They have no collision, no tag, no light and no shadow. Each step the boxes outside the pyramid from the camera through the opening are hidden; the depth test hides the rest behind the loaded wall. Boxes go when the room loads or has no loaded neighbour. Boxes (not merged, simplified meshes) are the prototype's level of detail; a baked mesh per scene is the next step. The proxy is made from the world file's own pieces at load, so the game binary still reads no Calamus data.

## D-235: The editor snaps a dragged scene instance within 3 m of a socket, reading neighbours' scene files at drag time

Provisional (2026-11-20): not reviewed by Dean. While a translate drag previews a scene instance with no parent, the editor session finds the nearest pair between the instance's scene sockets and every socket in the level (the level's own `scene_socket` entities and the sockets of every other instance's scene, moved by that instance's position and yaw) within 3 m, and moves and turns the preview so the pair lies together facing opposite ways. Neighbours' scene files are read on each preview step, which is fine for small scenes and the first thing to cache if a drag stutters. It is on by default (`SnapSettings.sockets`) and independent of grid snapping.

## D-236: A world file is placed as a scene instance from the asset browser, named relative to the saved level

Provisional (2026-11-20): not reviewed by Dean. Choosing a world file card in the Assets tab and pressing Add scene places a `scene_instance` at the centre of the view (snapped to the grid like any new entity) as one undo step. Its `scene` property is the file's path written from the folder of the level being edited (`RelativePath`), because the loader reads a scene relative to the file that places it (D-233). So the level has to be saved first, and the world file has to sit under the same assets folder as the level; an unsaved level gets a status message and nothing is placed. Dropping a world card into the viewport is not built.

## D-237: Finding Her is built beside the platformer as prototypes, and the genre line is not changed

Provisional (2026-11-21): not reviewed by Dean. Dean's direction doc ([`finding-her.md`](finding-her.md)) leans away from a platformer toward searching as the core mechanic. The prototypes are rooms in the Prototypes menu (entry 13, "Finding her"), made of the game's existing parts, so nothing in the platformer, the crossing or the earlier rooms changes. The genre line in the Crimson and Thorn design and the game design document ("3D narrative puzzle platformer") is left alone, because the doc says that is not decided. Where `gameplay-prototypes.md` and `finding-her.md` disagree about direction, `finding-her.md` wins and the older page says so at the top.

## D-238: A level opts in to the search with a `SearchSite`, and the search moves her instead of her beats

Provisional (2026-11-21): not reviewed by Dean. A level has a search when it holds any of the kinds `crowd_lane`, `vantage_spot`, `her_spot`, `memory_spot` (`SearchSite`, `game-entities/search-site.nyx`). `SearchSystem` (`game-systems/search-system.nyx`) then owns the four beats (together, separated, searching, found) and drives her through the new `Partner.Direct`, which walks her to a target at a speed multiple with the same ground-ahead check and physics body as her beat walk. While a search is active `Partner.Update` does not run, so her beats never fight the search; `Partner` is otherwise unchanged. Her old always-on glow is not turned on in a search level: her light is the call's pulse (D-240). The alternative, a new beat action `search`, was rejected because the search decides where she goes from what the player does, which a list of beats cannot express.

## D-239: The search adds three inputs, Q, E and G, and the hop stays

Provisional (2026-11-21): not reviewed by Dean. Call is Q (gamepad East), look is held E (right trigger), hand-holding is held G (left trigger). F is still the one hold-to-do (the meal). The doc says no free jump; the grounded 0.8 m hop stays because mantling onto a crate or curb needs a jump that ends against the ledge. The festival has no gaps, so the hop is only a step. Removing it from search levels is one line in `Simulate` if Dean prefers.

## D-240: Her answer is a delayed positioned sound and a pulse of light with no shadows

Provisional (2026-11-21): not reviewed by Dean. A call plays `CALL_SOUND` flat; after the chapter's delay (0.35 s in chapter 2, 1.2 s in 3, 2.6 s in 4, never in 5) the answer plays at her position with `PlayAt`, and a point light at her rises to `PULSE_STRENGTH` and fades over 1.6 s. The light casts no shadows, so it shows through crowds and walls, which is how a call finds her behind scenery. Both sounds are the generated `pickup` at two pitches until Cinder. The blue-door ghost answer is not built: it is the chapter 2 answer on a fixed schedule and needs the blue door level first.

## D-241: Look and vantage nudge the shown camera pose; look ducks the ambience bus

Provisional (2026-11-21): not reviewed by Dean. `CameraDirector.SetSearchLens(fieldOfViewOffset, eyeLift)` is applied in `Present` after blending, so it works over any follow shot or authored volume and never feeds back into the blend. Look (held E) narrows the lens by up to 14 degrees, stops the player and ducks the `ambience` bus to 0.45. Standing on a `vantage_spot` raises the camera 1.6 m, widens the lens by 12 degrees and says the distance and side she is on every 5 seconds. A true look-at layer and a mix snapshot are not built; this is the cheap version.

## D-242: The crowd is one entity per figure on lanes, with a step-aside rule

Provisional (2026-11-21): not reviewed by Dean. `crowd_lane` entities have a start, an `end` and a `count`; each `CrowdFigure` walks its lane at a speed, lateral offset and height made from its number (the same every run), fades its scale in and out at the lane ends so none pops, and eases sideways from the player and from her inside 1.7 m. Figures are dark capsules with no collision, so you can walk through one, which is the cheap answer to "the crowd pulls you apart": the surge speeds them up and her hand is gone. They are faceless shadow figures, the doc's leaning for how literal they are. The game API has no mesh instancing, so 68 separate entities is the prototype; instancing is the first thing to add if a bigger crowd costs frame time.

## D-243: The two chapter states are two world files built from one layout

Provisional (2026-11-21): not reviewed by Dean. The doc asks for one world file in two states. The prototype uses `finding-her-festival-chapter-2.world.json` and `finding-her-festival-chapter-5.world.json`, which share the plaza, the lanes, the crates, the bench, the cat and the stall, and differ in four ways: the spawn's `chapter`, her (partner start and hiding place, chapter 2 only), the second stall's meal and the photo sight, and the exit marker (chapter 5). One file with a chapter chosen at start would need the menu to pass a state to the level, which is a bigger change than the prototype needs.

## D-244: A chapter's mood is a walk scale, a body height slump and her answer, in one tuning file

Provisional (2026-11-21): not reviewed by Dean. `FindingHerTuning` holds per chapter the walk scale (1.0, 0.92, 0.85, 0.72 for chapters 2 to 5), the slump (0 to 1) and the answer delay and volume. `Player.SetMood` applies the first two. Posture is the body entity's height scale (up to 5 percent lower) because there is no additive pose layer to bend the spine yet; that layer is the real fix and an engine card. Jogging while she is lost is not built as its own speed: the constant `JOG_SCALE` exists, nothing reads it yet.

## D-245: The doc's four open questions are taken at its leanings and are single switches

Provisional (2026-11-21): not reviewed by Dean. Each is on the board as a question on the Finding Her feature and is one constant in `FindingHerTuning`. (1) The call is a wordless low tone, `CALL_SOUND` and `CALL_PITCH`. (2) Chapter 5 ends when the player has called at least 3 times, visited a place she liked, and then stops calling and stands still for 6 seconds; `CHAPTER_FIVE_ENDS_ON_STILLNESS` false ends it at the exit marker instead, and a level can pick with its spawn's `ends_on`. (3) The crowd is abstract faceless figures with plain human proportions (`FIGURE_TINT`, `FIGURE_WIDTH`). (4) Chapter 2 keeps both the meal and the photo; deleting the `food_stall` or the `photo_sight` from the world file drops one.

## D-246: The vignettes are world files plus spawn properties, not new systems

Provisional (2026-11-21): not reviewed by Dean. The spawn entity's properties tune the search per level: `search_phase`, `her_answers`, `her_glow`, `ends_on`, `ending_line`, `ending_calls` (see `SearchSite`). The rose garden is chapter 4 with `her_answers` 0: she stands past a thorn patch and walks away after the first call, and the level ends when you stand still. The cable car is a rising platform with a `hand_slip` zone: after 9 seconds of held hand she lets go whatever you press, and the level ends at the top. The lantern walk is chapter 5 with a `player_start` that gives the lantern, street lights that fade along the road and an exit marker. The meal is the existing food stall with `shared` (she takes the last piece) or `finish_note`. The photo is the existing `together` photo sight in chapter 2 and a plain sight with no one in it in chapter 5. No seated animation clips were made, so the cable car has the two of you standing.

## D-247: The Finding her rooms have a menu of their own inside the prototype list

Provisional (2026-11-21): not reviewed by Dean. Seventeen buttons would run off a 720 pixel screen, so entry 13 of the prototype list opens a list of the five Finding her rooms (`ui/finding-her-menu-buttons.chaos`, `GameUiModel.isFindingHerOpen`).

## D-248: Light shafts start each pixel's walk at a noise offset, so a blocker leaves grain instead of stacked copies

Provisional (2026-11-21): not reviewed by Dean. Dean's screenshot of a floating slab against the lit sky showed the slab's outline repeated beneath it as translucent stepped copies. Compiling `composite.frag` with the shafts forced off removed them, so the cause was the 24-step walk towards the sun: every pixel sampled at the same spacing, so a blocker was seen only at whole steps. Each pixel now starts a random fraction of a step along (interleaved gradient noise from `gl_FragCoord`), so the stack becomes fine grain. Other options were more steps (the copies get closer but never go away), a blur of the shaft term (a second pass and a texture) and running the walk at half size; none is needed for a prototype, and a temporal filter would take the grain out later. Checked by `engine/tests/gpu/light-shafts-leave-no-stepped-copies-of-a-blocker`, which fails on the old shader. The glow patch under the lit face in the same screenshot was not reproduced and is the same shaft term, so it is expected to be gone or softer; if it is not, it is bloom on a bright lit face.

## D-249: Every in-game line goes in the bottom right box except the level complete card

Provisional (2026-11-21): not reviewed by Dean. Dean found most text still centred at 30% of the screen height while only the help line sat in the bottom right box (the entry above, 2026-11-19). The centred text was `GameUiModel.message`, which every `rules.Announce` and `ShowMessage` wrote (partner notes, words collected, checkpoint, seen, lantern, and the Finding her notes), plus the photo viewfinder's line under its frame. All of those now go through `GameUiModel.hintRows` and the one box in `hud.chaos`. `Platformer.CornerBoxText` picks the line: a rule message first, else the viewfinder's line in photo mode, else the hint for what the player stands near. Only a card stays centred, now `GameUiModel.card` (class `hud-card`): `rules.ShowCard` and `AnnounceCard`, used for "Level complete!" so far. A later ending screen should call `AnnounceCard`. The main menu, pause menu and the album line on the level complete card are unchanged. The status line stays a pill at the top right. Checked with lavapipe screenshots, not on a Mac.

## D-250: A project is one folder that is also a game folder, kept apart from the engine

Provisional (2026-11-21): not reviewed by Dean. Dean wants to build new games with Lantern, each as its own project in a folder separate from the engine's files, made by a New project command. The folder is a game folder as the engine already reads it (`game.json`, the entry Nyx file, `assets/`, the game's own `game-*` and `ui` folders) with two additions: `lantern.project.json` (D-251) and a `mist.json` whose scripts run the project (D-253). So `lantern run <folder>` and `mist run package` keep working unchanged on a project, and the platformer is just one project: `games/platformer` is the sample the platformer template copies (D-254). The project folder owns everything a game is made of, including the Calamus files (Silhouettes, material Silhouettes, graph JSON) under `assets/`, as D-217 requires; the engine folder holds none of a project's content. Rejected: a `game/` subfolder inside the project (two levels of folders for nothing, and every existing path in `game.json` and the editor would shift).

## D-251: `lantern.project.json` records the project's name, template and engine

Provisional (2026-11-21): not reviewed by Dean. `{"format_version": 1, "name": "...", "template": "empty", "engine": "../lantern", "created": "YYYY-MM-DD"}`, one key per line. `name` is what the editor and the recent list show; `game.json`'s `title` is what the window shows, and `rename` changes both. `engine` is a path to a Lantern checkout, relative to the project folder or absolute. The file is separate from `game.json` because `game.json` is the engine's contract with any game, packaged or not, while the project file is only for the tools and is never packaged. A folder without it is still a game the engine can run, but it isn't a project: the editor offers to turn it into one.

## D-252: A project reaches the engine by folder path, not by a Mist dependency

Provisional (2026-11-21): not reviewed by Dean. The engine folder is found, in this order, from `LANTERN_ENGINE`, the project's `engine` field, then the checkout the running `lantern` command lives in. Mist stays the way the engine's own dependencies (SDL3, Penumbra, Nyx, Chaos) are installed, once, in the engine checkout. A path dependency in each project's `mist.json` would make Mist rebuild all of them for every project, and Mist never drives `nox build`. The cost is that a project doesn't pin an engine version: it uses whatever the folder holds, and `relink` changes the folder. Open for Dean: pinning a release tag or commit, and an installed engine for people who never clone the repository (both on the epic as questions).

## D-253: One `lantern` command, a thin wrapper over the engine's `project` commands

Provisional (2026-11-21): not reviewed by Dean. `engine/tools/lantern` is a shell wrapper that finds the engine (D-252) and runs `lantern project new|info|check|templates|rename|relink|duplicate` through the engine program, or `run`, `editor` and `package` in a project folder. `mist run install-cli` links it onto `PATH` (`~/.local/bin/lantern`), and each project's `mist.json` scripts (`game`, `editor`, `package`) call it, so `mist run game` works from inside a project. The project logic is Nox in `engine/src/project/`, so the CLI and the editor's New project dialog run the same code and the same tests cover both.

## D-254: Two templates, `empty` and `platformer`, copied and renamed

Provisional (2026-11-21): not reviewed by Dean. `empty` (`engine/templates/empty/`) is a small game that runs the moment it is made: a floor, a lit sky, a camera you fly with the mouse and keys and a line of text, every file commented as a tutorial. `platformer` is a copy of `games/platformer`, taken from the engine checkout at creation time so it can't drift into a second copy in the repository. Both are copied recursively, leaving out editor scratch files, build output and `lantern.project.json`, which is written fresh with the new name. A template is a folder, so another can be added by dropping one into `engine/templates/`; templates in the user's config folder are not done.

## D-255: Recent projects live in the user's config folder, not in any project

Provisional (2026-11-21): not reviewed by Dean. `recent-projects.json` in `~/Library/Application Support/lantern` on macOS, `$XDG_CONFIG_HOME/lantern` or `~/.config/lantern` on Linux and `%APPDATA%\lantern` on Windows (`LANTERN_CONFIG_DIRECTORY` overrides it). It keeps the last ten project folders, newest first, each with the name it had when it was opened, and drops entries whose folder is gone when the list is read. It is shared by the CLI and the editor.

## D-256: The editor switches project by ending its window loop and starting the editor again

Provisional (2026-11-21): not reviewed by Dean. The editor's `Editor` object is made from an assets folder (and the engine folder, for its interface files, font and shaders), so opening another project means making a new one. The host loop treats "open this project" as a request, ends the window loop, makes the editor again and opens a new window on the new project, so the person never has to restart the program. Unsaved changes get the usual confirmation first.

## D-257: Folder pickers use the file dialog request with the filter name "folder"

Provisional (2026-11-21): not reviewed by Dean. The bridge's window requests carry a file dialog with a filter name but no folder flag. The editor's `FileDialogs.nox` treats the filter name `folder` as a request for SDL's open-folder dialog, so the project dialogs call `penumbra:::showOpenFileDialog("folder", "", start)` and need no bridge change. A real folder field in the bridge is the cleaner end state and would be its own cross-repo card.

## D-258: A material graph generates a shader per material

Dean (2026-11-26) chose a generated shader per material over evaluating the graph into the existing uniform values or
baking it into texture maps. A material graph is an ordinary graph file (`material.graph.json` beside a material
Silhouette's `root.calamus`) with one function, `material`, made of `mat_` nodes, so the visual-scripting canvas, file
format and editing are reused rather than copied. `lantern:::materialgraph:::GenerateMaterialShader` turns it into GLSL,
which the bake compiles; the game ships the compiled shader and never the graph. Parameters are baked in as constants for
now; parameters a game changes at run time are a later card. See `docs/material-graphs.md`.

## D-259: The lit shader is split around a `SurfaceOf` function

`lit.frag` became `lit-common.glsl` (declarations and lighting), a `SurfaceOf(uv)` function giving a `MaterialSurface`
(base colour, metallic, roughness, emissive, tangent normal and its strength) and `lit-main.glsl` (the main). `lit.frag`'s
`SurfaceOf` reads the draw's texture and uniform material as before; a generated material shader writes its own. The
draw's tint and vertex colour still multiply the base colour, and the draw's emissive is added to the surface's, so `tint`
and `SetGlow` keep working on graph materials. Wetness and puddles stay in the main, so they apply to every material.
Provisional: not reviewed by Dean.

## D-260: A material shader is a renderer resource with its own pipelines, chosen per draw

`RenderBackend` gains `CreateMaterialShader` and `RemoveMaterialShader`, alongside meshes and textures, and `DrawItem`
gains an optional `materialShader` handle. The GPU renderer builds a plain and a skinned lit pipeline per material shader
up front, so a frame never compiles anything, and sorts visible draws by shader before texture and mesh so each pipeline
is bound once. The material's textures are part of the shader resource, not the draw, because every draw with that
material samples the same ones; a per-draw texture override is not built. The shadow pipelines are shared by every
material. Provisional: not reviewed by Dean.

## D-261: The material bake compiles each graph's shader beside the baked Nyx, with the engine's own shader tools

`mist run materials` writes each material graph's GLSL and its compiled SPIR-V and MSL into the game's
`game-assets/materials/`, and `BakedMaterials:::Register()` loads them with `SetMaterialShader`, so the game reads only
compiled files (D-213's asset rule). The bake runs `glslangValidator` and `spirv-cross` itself through SDL's process API,
the same tools and flags as `engine/tools/build-shaders.sh`, and compiles only when the GLSL changed or a compiled file
is missing, so a check run (`writeFiles` false, as the staleness test uses) needs neither tool. The `.frag` is kept beside
the compiled files so a change shows in review, and the package leaves it out. Parameters are baked as constants from
the Silhouette's numeric properties; changing one while the game runs is later work. Provisional: not reviewed by Dean.

## D-262: A material graph is edited in the Graph tab, opened by the name `material:<material>`

The editor reuses the script graph canvas for material graphs instead of a second editor: the graph layer knows which
kinds a material graph offers, their pins and titles (`engine/src/graphs/MaterialNodes.nox`), keyed on the function being
called `material`, and the editor backend opens, saves and creates a material's graph by the name `material:<material>`,
reading and writing `material.graph.json` beside the Silhouette. Saving runs the material bake, so a saved material is
ready for the game straight away. Opening a material with no graph writes a starter graph that matches its Silhouette,
so the game looks the same until it is edited. The preview draws the saved shader, not unsaved edits, because a preview
of unsaved edits would compile a shader on every change. Provisional: not reviewed by Dean.

## D-263: The material preview lights a sphere with the sky but hides the sky behind it

The Material Graph tab's preview draws a smooth sphere turning under fixed lights, so a highlight shows the material
rather than moving with it: a warm sun as the key light, a cool point light as the rim and the sky as image-based
light whose bright horizon band is what a metal reflects. `SkySettings` gains `backdropVisible` (on by default): off,
the sky still lights and reflects in the scene but the background is the clear colour, so the preview sits on a dark
studio backdrop. Entity previews reset the sun and sky first, since they share the preview's render world.
Provisional: not reviewed by Dean.

## D-264: Material parameters ride in the per-draw material uniforms; time rides in the camera position's spare component

A material graph's `mat_param` nodes read eight floats added to the end of the per-draw material uniforms
(`material.parameters`) instead of constants, so a game changes them while it runs with
`lantern:::world:::SetMaterialParameter(material, name, value)`. A separate block would have been a fifth fragment
uniform buffer, and SDL's GPU API allows four per stage (a fifth crashed lavapipe). The values live on the renderer's
material shader and are copied into each of its draws' uniforms, 32 more bytes per draw. A parameter is per material, not per placed piece:
per-piece values would need the draw item to carry them and are left for later. The bake passes each parameter's name
and starting value to `SetMaterialShader` as `name=value;…`, and the engine keeps the names. The clock `mat_time`
reads goes in `LightUniforms.camera_position.w`, which nothing read, so time needs no new uniform; it wraps every hour to
keep float precision. A surface carries the coordinate its normal map was sampled at (`normal_uv`) and an opacity mask
that discards below 0.5; shadows ignore the mask and translucency is still not built, because the lit pipeline doesn't
blend. Provisional: not reviewed by Dean.

## D-265: Masked shadows use a second, smaller shader; see-through materials blend after the sky; a piece's values ride on its draw

A graph with an opacity mask bakes a second shader, `<name>.mask.frag`, with the same `SurfaceOf` and only what it reads
(time, parameters, textures from binding 0), and the shadow pass draws that material's pieces with it, so a grate's
shadow has its slats. The shadow pass didn't run any material code before; one shader per masked material keeps every
other material on the plain shadow pipeline. A graph that wires its new `opacity` port is translucent: its lit pipelines
blend by the opacity, test depth without writing it and leave the surface buffer alone, its draws sort after every
opaque draw, farthest origin first, and they are drawn after the sky, since the sky fills only pixels whose depth is
still clear and would cover them. A see-through piece casts no shadow. `SetMaterialShader` takes a ninth argument naming
these (`masked`, `translucent`). A piece's own parameter values ride on its `MeshRenderer` and `DrawItem`
(`overridesParameters` and eight floats) and replace the shader's in that draw's uniforms; the first value copies the
shader's current values, so `SetEntityMaterialParameter` changes only the one named. Provisional: not reviewed by Dean.

## D-266: A terrain is a world entity of kind `terrain`, kept in properties

Provisional (2026-11-26): not reviewed by Dean. A terrain is an ordinary entity, so the world file format, the validator, undo and the outliner need no change. `terrain_columns` and `terrain_cell_size` give its size and `terrain_heights` its heights; the other `terrain_*` numbers remember the generator settings so the editor can show them again. A dedicated field on `WorldEntity` was the other way; it would have needed a format version, reader, writer, copy and compare changes for no gain while a terrain is one entity.

## D-267: Heights are 16-bit centimetres written as hex text

Provisional (2026-11-26): not reviewed by Dean. Each vertex is four lowercase hex digits, centimetres plus 32768, so a terrain holds -327 to +327 metres at 1 cm steps and a 97 by 97 terrain is 38 KB in the file. Text keeps the file plain and diffable, and a stroke's undo step copies one string. Sculpting snaps to the centimetre. A binary side file was the other way; it would need its own saving, copying and baking.

## D-268: Noise is integer-hashed gradient noise sampled at world metres

Provisional (2026-11-26): not reviewed by Dean. The same seed gives the same ground on every machine because the lattice hash uses integer arithmetic only. Noise is read at each vertex's position in metres plus an offset, so two terrains beside each other with offsets that differ by their width join along the shared edge. Erosion is thermal only (material slides down slopes steeper than a talus slope); hydraulic erosion costs a lot and is left for later.

## D-269: One mesh per terrain for now, chunk builders ready

Provisional (2026-11-26): not reviewed by Dean. `BuildPiece` makes one mesh for the whole terrain, up to 257 by 257 vertices (131072 triangles); the sample is 97 by 97. A piece is one entity and one mesh, so chunking needs the piece builder to return several meshes. `BuildChunkMesh` already makes 32 by 32 cell chunks with seamless normals, and the chunked-meshes card uses them for dirty rebuilds and culling.

## D-270: Sculpting is a held brush applied every frame, committed as one preview

Provisional (2026-11-26): not reviewed by Dean. While the Terrain tab's brush is on, a left press on a terrain starts a `Sculpt` drag, and `Update` applies the brush at the pointer each frame, scaled by the frame time, so a held brush works at the same speed at any frame rate. Each frame changes the terrain through `PreviewReplace`, and the release commits them as one undo step, the same way a gizmo drag does. A dab at a time on pointer moves was the other way; it would leave gaps on a fast stroke and do nothing while the pointer is still.

## D-271: The sculpt tool ignores everything that is not a terrain

Provisional (2026-11-26): not reviewed by Dean. With the brush on, picking skips every entity but terrains (and hidden and locked ones), so a marker or a platform over the ground never takes the stroke. Selecting other things means turning the brush off. A brush that only works where the first thing hit is a terrain was the other way; it fails around spawn markers and the kill plane.

## D-272: Terrain tool options are numbers set by name

Provisional (2026-11-26): not reviewed by Dean. The Terrain tab's options (brush, radius, strength, seed, size) go through `editorSetTerrainOption(name, number)` and `editorTerrainOption(name)`, the way the snap steps do, and a value out of range is refused. The tab offers fixed choices in drop-downs, which suits the editor's present widgets; a slider or number box waits for those widgets to exist.

## D-273: Terrain gets its own menu; its settings live on the Terrain page

Provisional (2026-11-26): not reviewed by Dean. The menu bar has a Terrain menu between Entity and Window holding every terrain command: the brush toggle, the brushes, size and strength steps, the actions and the way to the settings. The settings themselves (brush, falloff, generator, size) stay in the Terrain page of the bottom panel, grouped Brush, Generate, Make, and not in the Settings dialog, which holds how the editor behaves rather than what a tool does. The brush toggle sits on the toolbar beside move, rotate and scale because it changes what a left press does, as they do.

## D-274: Ctrl inverts and Shift smooths a stroke, fixed at the press

Provisional (2026-11-26): not reviewed by Dean. As in most sculpting tools, Ctrl (Cmd on a Mac) flips Raise and Lower and digs with Noise, and Shift smooths with any brush. The modifiers are read once when the button goes down and hold for the stroke, since the session only learns modifiers with a button press.

## D-275: Terrain choices are remembered as preference labels

Provisional (2026-11-26): not reviewed by Dean. Each Terrain page choice is saved as `terrain.NAME` with the label of the choice, through the editor's existing preferences, and read back as the editor starts. Labels rather than numbers because Nyx has no text-to-number conversion the interface could use; the seed is not a fixed choice and so is not kept. The brush always starts off, so opening the editor never leaves a left click sculpting.


## D-276: The editor has two modes, Select and Terrain; a Silhouette and the graph stay tabs

Dean (2026-11-26) asked for the editor to work in modes, as Blender and Unreal do, so that only what the job needs is on screen. A mode is what is being done to the level: Select (pick, place and transform) and Terrain (sculpt). He settled on these two after a first proposal also made the graph and the Silhouette editor modes: a graph is part of a Silhouette, and placing a Silhouette is the same job as placing a basic shape. So a Silhouette and the graph stay documents in tabs, and while their tab is up the level's menus and panels hide the same way a mode hides them. `apps/world-editor/src/ui/editor-modes.nyx` holds the rules and `docs/editor-modes.md` the table of what each mode shows. To undo, return every list in `EditorModes` to its full set.

## D-277: Terrain mode is the terrain brush

Provisional (2026-11-26): not reviewed by Dean. Entering Terrain mode turns the brush on and leaving it turns it off, and B, which the editor (Nox) handles, moves between the two modes because the interface follows the brush once a frame. One flag rather than two keeps a mode that says Terrain from ever leaving the brush off, or the other way round. The editor still starts in Select mode with the brush off, as D-275 has it. Shift+1 and Shift+2 enter the modes (Unreal numbers its modes the same way), so the editor's camera bookmarks now ignore a digit with Shift.

## D-278: The Add menu sorts the palette by kind

Provisional (2026-11-26): not reviewed by Dean. The Add menu (toolbar +, the Add title in the menu bar and Shift+A, all in Select mode) has categories (Shapes, Lights, Cameras, Gameplay, Terrain, Silhouettes, Other) worked out from each palette template's kind, so neither the game nor `palette.json` needs a list of its own. A Silhouette made of several parts, or of a kind no category names, goes under Silhouettes. A placed thing goes in front of the camera and is selected, as Add to World does. Right click on the empty viewport stays orbit, so it doesn't open the menu; that is a follow-up card.

## D-279: The tools are in a palette that floats or docks beside the viewport

Dean (2026-11-26) asked for a floating, dockable tool bar like Photoshop's tools panel. The tool palette is a narrow column holding the mode's tools: Add, Move, Rotate and Scale in Select mode, the seven brushes and New Terrain in Terrain mode. They left the top toolbar, which keeps file, undo, the mode switcher, the Select mode toggles and actions, Play and settings. Provisional (2026-11-26): not reviewed by Dean. It starts docked at the viewport's left. Its grip drags it out to float anywhere in the window, and dropping it within 70 pixels of the window's left edge docks it again; the pin button does either at once. Whether it floats and where are kept as preferences, the position as four hex digits per axis because preferences are text and Nyx has no text to number conversion. A floating palette is a `<portal>`, so the editor under any portal now sees the mouse as covered where a portal is (`apps/world-editor/nox/src/main.nox`); before, a click on a menu over the 3D viewport also clicked the viewport. Escape, which closes the topmost portal, would close the palette too, so the palette shows itself again when that happens.

## D-280: The Add menu's Silhouettes are a searchable grid of thumbnails

Dean (2026-11-26) asked for Silhouettes in the Add menu to work like a file browser, searchable and with thumbnails, since a project will gather a great many. Provisional (2026-11-26): not reviewed by Dean. The Silhouettes category shows a search box over a scrolling grid of the drawer's asset cards, three across, and the menu grows to fit it. The grid holds every Silhouette in the project, those that also sit under Shapes or Lights included, so it is the one place to find any of them; the search matches the label or the id. Pressing a card places that Silhouette as the list did. Folders and sorting are left for when projects are big enough to need them.

## D-281: The toolbar holds only the mode switcher, Play and Pause, and the palette and settings

Dean (2026-11-26) asked for the main screen to be cleaned up before the Silhouette editor: he couldn't tell what most of the toolbar's icons did, and the magnet (snap) read as mute audio. New, Open and Save left the toolbar for the File menu, Undo, Redo, Duplicate and Delete for Edit, Frame for View and Group for Entity, where they already were. Play sits in the middle of the window on a button of its own, white while nothing runs and green (as Stop) while the game runs, with Pause beside it that turns orange while paused, as he described. Provisional (2026-11-26): not reviewed by Dean. The mode switcher stays on the toolbar but names its modes, since an icon alone didn't say what it was. Snap, World or Local space and the pivot became named toggles in the viewport's header in Select mode, beside the camera and Show menus, since they change how the viewport's gizmo behaves. There is no mute button: the icon read as one was snap.

## D-282: The editor pauses the game through a file the game's loop watches

Provisional (2026-11-26): not reviewed by Dean. The game runs as its own process, so the editor's Pause has to reach across. The editor creates `.editor-play.paused` beside the scratch level and passes its path as `LANTERN_PAUSE_FILE`; `GameLoop` looks for it every 15 frames and, while it exists, runs no fixed steps and gives `FrameUpdate` no elapsed time, so the world holds still while the window keeps drawing and answering. A file works on every platform with no new dependency, unlike signals (no Windows) or a socket. Pausing in the engine's loop rather than in the game's Nyx means any game pauses the same way and the game's own pause menu stays its own. Audio already queued keeps playing for a moment; muting it while paused is a follow-up if it matters.

## D-283: Everything placeable is in a Silhouettes panel on the viewport's side rail, replacing the Add menu

Dean (2026-11-26) found the Add menu's nested columns hard to navigate, and pointed out that everything in it is really a Silhouette: a terrain, a camera or a light is an entity with its own properties. He asked for Silhouettes to be a pinned side toolbar, just an icon that pops a panel out where the categories can be dug into and searched. The Add menu, its menu-bar title, the palette's + button and the drawer's Silhouettes page on the level are gone. A side rail at the viewport's right edge in Select mode holds the Silhouettes button; the panel pops out beside it as a `<portal>` over the viewport, so the viewport keeps its size. Provisional (2026-11-26): not reviewed by Dean. The panel is a file-browser shape: a search box over a column of categories (All, Shapes, Lights, Cameras, Gameplay, Terrain, Props), picked with a click rather than on hover, and a grid of thumbnail cards three across. Props replaces the old Silhouettes and Other categories, since everything is a Silhouette now. It stays out while things are placed and is put away by its button, its close button or Escape, not by clicks elsewhere, so several things can go down in a row and cards can be dragged into the viewport. Shift+A opens it at the mouse and Alt+5 and Window > Silhouettes open it too. Editing a Silhouette stays with the Assets page's Edit button and the Silhouette tab, which keeps its drawer page. `apps/world-editor/src/ui/silhouette-categories.nyx` holds the sorting and placement rules and `SilhouettesPanel.chaos` the panel.

## D-284: The tool palette's grip shows on hover, and the pin button is gone

Dean (2026-11-26) called the pin button redundant beside the grip and asked for the grip to show only on hover. Provisional (2026-11-26): not reviewed by Dean. The grip's row keeps its height when hidden, so the palette doesn't jump as the mouse arrives. Dragging the grip of a docked palette floats it, and dropping it near the window's left edge docks it, as before; the dock toggle the pin called is removed.

## D-285: The terrain tools appear when a terrain is selected; there is no mode switcher

Dean (2026-11-26) asked for the Select and Terrain buttons to go, with the terrain tools popping up once a terrain is selected. While the primary selection is a terrain, the tool palette in Select mode grows a Terrain group with the seven brushes, and picking one enters Terrain mode with that brush. Provisional (2026-11-26): not reviewed by Dean. Terrain mode keeps its own palette (the brushes, New Terrain and Done) and its menus and drawer page, since sculpting still wants the brush settings at hand. Done, or Escape, leaves it for Select mode with the terrain still selected, so its tools stay in the palette. Escape is handled by the editor's session in Nox, because the viewport takes the key before the interface sees it: while the brush is up, Escape puts it down instead of clearing the selection, and the interface follows the brush as it does for B. Shift+1, Shift+2, B and the Window menu still switch modes. The toolbar's left group stays, empty, so Play stays in the middle of the window.

## D-286: The outliner, details and drawer move by a grip, docking left, right, under the viewport or floating

Dean (2026-11-26) asked for the grip-on-hover to apply to every panel, so everything can be moved where it's wanted. Provisional (2026-11-26): not reviewed by Dean. Each of the three panels has a place, `left`, `right`, `bottom` or `float`, kept as the preference `ui.<panel>Place`, with a floating panel's corner as `ui.<panel>X` and `ui.<panel>Y` in the palette's hex form. A grip along the panel's top edge shows on hover; letting it go within 90 pixels of the window's left or right edge docks the panel in that side's column, within 110 pixels of the bottom docks it under the viewport, and anywhere else floats it as a `<portal>` of a fixed size (the drawer wide and short, the others tall). The sides win in the bottom corners. A blue rectangle previews the drop while dragging, and a floating panel moves live. Panels sharing a place split it with resize handles in a fixed order (outliner, details, drawer); a side with no panel takes no room. The rules are pure Nyx in `apps/world-editor/src/ui/panel-docking.nyx`, the docks are `PanelDock.chaos` (which replaces `RightDock.chaos`) and the grip is `DockablePanel.chaos`. Docking at an edge rather than onto drop targets inside other panels, and no tabbing of two panels into one, keep it small; both are follow-ups if wanted. The viewport stays the fixed centre, and the toolbar and menu bar don't move.

## D-287: Card grids wrap on an `<inline>` and scroll up and down; scrolls stretch their content

Dean (2026-11-26) found the asset browser scrolling sideways in one strip and the Silhouettes panel not scrolling, and outliner rows and details fields staying narrow in a wide panel. The asset browser, the Silhouettes drawer page and the Silhouettes panel put their cards on an `<inline>`, Penumbra's wrapping container, inside a vertical `<scroll>`, so cards fill a row as wide as the panel and then carry on below. Provisional (2026-11-26): not reviewed by Dean. `<grid>` is still a single row in the bridge, so `<inline>` serves without changing Penumbra; rows are spaced by the cards' bottom margin, since Cosmos has no row gap for it. A vertical `<scroll>` sizes its content to its own width only with `align-items: stretch`, which every scroll class in the editor now has; that is what kept rows and fields narrow.

## D-288: The Silhouettes panel and the asset preview are movable panels, and placing is by dragging

Dean (2026-11-26) couldn't move the Silhouettes panel, asked for the asset viewer to be its own movable panel, and asked for things to be placed by dragging them into the scene rather than starting at the origin. Provisional (2026-11-26): not reviewed by Dean. `silhouettes` and `preview` join the movable panels (D-286): Silhouettes starts hidden and docked on the left and belongs to Select mode; the preview starts shown beside the drawer and belongs to every mode. `EditorLayout` keeps each panel's place, corner and shown flag in tables keyed by name, and a dock nests splits for up to all five. Pressing a card now only shows it in the preview (`EditorSelection.previewTemplate`); Add to world and click-to-place are gone, and the command palette's Add entries are the one keyboard way to place. A floating Silhouettes panel opens at the mouse on Shift+A. The editor's loop opens one drag pass around the overlays and the editor beneath, so a card dragged out of a floating panel drops on the viewport.

## D-289: Each open Silhouette is a document in a tab of its own, opened by double-clicking its card

Dean (2026-11-27) asked for a Silhouette to open as a document when it is double-clicked in the asset browser, as a
Blueprint does, the first slice of `docs/silhouette-editor.md`. `EditorTabs` keeps the open Silhouettes in a list beside
the entity tabs, with `silhouette` naming the one shown while `active` is the Silhouette tab, so the Silhouette page and
the editor mode keep reading one name. Every Silhouette card (asset browser, Silhouettes panel, Silhouettes drawer page)
opens on a double-click; a palette template that isn't a Silhouette has no document and ignores it. Provisional
(2026-11-27): not reviewed by Dean.

## D-290: The Silhouette document is a hierarchy, a viewport and an inspector, with the Silhouette's actions in a header

Dean (2026-11-27) asked for the Silhouette editor to have the viewport in the centre, an inspector on the right with
every property and a hierarchy on the left with child Silhouettes and game components, the second slice of
`docs/silhouette-editor.md`. The page keeps calling the same engine functions; what changed is where things sit. The
hierarchy marks a nested Silhouette and greys what it brings, from a new `COMPONENT_ORIGIN` part of
`SilhouetteComponent` (`lantern:::editorbackend:::ComponentOrigin`, which reads whether the component has a file and
that file's `@base`). The inspector groups values by the first part of their key and gives each value a variant sets
itself a revert button. Adding is a menu of game components behind one Add button; deleting is a button, because
the editor's Delete key belongs to the level. Re-parenting by dragging a row is left for later; Move under stays.
Provisional (2026-11-27): not reviewed by Dean.

## D-291: A Silhouette's graph is graph.json in its folder, edited in the document's Event Graph tab

Dean (2026-11-27) asked for the graph to belong to the Silhouette, with a tab inside the Silhouette document that
switches to it, the third slice of `docs/silhouette-editor.md`. A Silhouette's graph is opened by the graph code as
`silhouette:<name>` and stored as `graph.json` beside its `root.calamus` (`lantern:::editorbackend:::SilhouetteGraphFile`),
the way a material's graph already is. Creating one refuses a Silhouette with no folder and never overwrites a file
that is there, and saving it writes only the JSON: it isn't in the graph list and no Nyx is generated for it yet,
because the generated class and the event nodes are the fourth slice. The document's centre has two tabs, Viewport and
Event Graph; Event Graph shows the same canvas as the Graph tab without its list of graphs, or a Create graph button
when the Silhouette has none. Showing a material Silhouette's graph in its document is left for later, since material
Silhouettes aren't in the palette and can't open as documents yet. Provisional (2026-11-27): not reviewed by Dean.

## D-292: Event nodes start a Silhouette's graph, and the graph becomes a behaviour class

Dean (2026-11-27) asked for a Silhouette's graph to have events such as BeginPlay, Update and FixedUpdate to pull pins
off, as Unreal does, the fourth slice of `docs/silhouette-editor.md`. A new Silhouette graph has one function,
`EventGraph`, holding the three event nodes (`kind: "event"`, the event in `name`), placed and unwired; the right-click
menu offers an event the function lacks, and an event appears once. Each event gives `entity` and, for Update and
FixedUpdate, `frameTime` or `fixedStepTime` on value pins of its own. Nodes had one value output each, so a wire from a
named output is written `<node id>.<port>` (`Update.frameTime`); a node id never has a dot. A graph with event nodes
generates a class, `LampPostBehaviour :: class : SilhouetteBehaviour`, with the EventGraph's variables as fields, a
constructor taking the placed entity, and one `override` method per event (`Update~: (frameTime: f32) -> void`); an
event's time used outside that event's chain is refused. `SilhouetteBehaviour` is the game's base class, which the
fifth slice adds with the game running these classes, so building Silhouette graphs into the game and
`GraphBehaviours:::Create` move to that slice too. Provisional (2026-11-27): not reviewed by Dean.

## D-293: The game runs Silhouette graphs, and the scripted kind is retired

Dean (2026-11-27) asked for the graph to belong to the Silhouette, as a Blueprint's does; the fifth slice of
`docs/silhouette-editor.md` makes the game run them. `mist run graphs` (and saving a Silhouette graph in the editor)
builds every `assets/silhouettes/<name>/graph.json` beside the game's graphs into `game-graphs/generated/<Name>Behaviour.nyx`,
and `GraphBehaviours.nyx` now holds `Create(silhouette, entity) -> SilhouetteBehaviour?` instead of `Run`. The game's
`SilhouetteBehaviour` (`game-entities/silhouette-behaviour.nyx`) is the base class with empty `BeginPlay`, `Update` and
`FixedUpdate`. When a level loads, every entity with a `silhouette` property (found with the new
`lantern:::world:::FindByProperty`) whose Silhouette has a graph gets a behaviour, and BeginPlay runs once the level is
in; FixedUpdate runs every fixed step in `Simulate` and Update once a frame while playing. The game reads only the
generated Nyx, never the Silhouette folder. `lamp_pulse` became the `scripted_lamp` Silhouette's Update event, adding the
frame time to an `elapsed` variable in place of the total simulation time it was given; the Silhouette's kind is now
`prop`, `ScriptedEntity` and the `scripted` kind with its `graph` and `function` properties are gone, and so are the
inspector's behaviour graph buttons. The placed lamp in `flow-and-fragile` names its Silhouette in `properties.silhouette`,
as a newly placed copy does. A copy placed before Silhouettes recorded their name gets no behaviour until it names one.
Provisional (2026-11-27): not reviewed by Dean.

## D-294: A material Silhouette opens as a document of its own

Dean (2026-11-27) couldn't open a material Silhouette by double-clicking it. A material card in the asset browser now
opens on double-click, as a Silhouette card does, and the document shown for a material Silhouette is
`MaterialSilhouettePage`, since a material isn't on the palette and has no components to list. Its Viewport tab shows
a Hierarchy with the material as its one root, the material on the turning preview sphere (the preview is given
`material:<name>`) and an Inspector with every value of its root file except the transform it never uses; a committed
value is written to `root.calamus` through `EditSilhouetteValue` and the cached materials are dropped so the previews and
the level redraw with it (`editorMaterialValues`, `editorMaterialEditValue`). Its Material Graph tab is the graph editor
on `material:<name>`, saved beside it as `material.graph.json`, with Create graph for a material without one, so the
Graph tab's list is no longer the only way in. `SilhouetteFolderOf` finds `silhouettes/materials/<name>` when there is
no `silhouettes/<name>`. A material with a graph takes its look from the graph, so its `properties` change only what the
graph doesn't set. Asset search also stops going into the Scripts root's `assets` and `game-graphs` folders, which are
roots of their own, so each Silhouette and graph is found once. Provisional (2026-11-27): not reviewed by Dean.

## D-295: Material graphs have a Parameters panel, a scalar takes a wire, and the drawer starts hidden

Dean (2026-11-27) couldn't plug a variable into the inputs on the left of a material node, and asked for the asset
browser to be hidden by default with Ctrl+Space to show it. A material's variables are its `mat_param` nodes, the numbers
a game can change while it runs, so the column the script Variables panel used to leave empty now lists them
(`editorGraphMaterialParameters`, from `GraphMaterialParameters` in the editor API) with Get to place another node for
one and a name and default box to add a new one. Wiring onto an input that shows a typed value already worked; `mat_scalar`
now accepts a wire from any number node as well as a literal, and refuses a wire of another shape. The content drawer,
and the asset preview when it is docked at the bottom beside it, start hidden on every launch whatever was remembered, and
come up together with Ctrl+Space. On a Mac `Shortcut` is Cmd and Cmd+Space is Spotlight, so Control+Space shows them too.
Provisional (2026-11-27): not reviewed by Dean.

## D-296: Overlay text can use a TrueType font, and the platformer uses Fira Sans

Dean (2026-12-02) wanted a better font than the 8x8 bitmap one (D-005), and German text for the German collector
prototype needs `ä ö ü ß`, which the bitmap font shows as `?`. A game names a `.ttf` or `.otf` file in its `game.json`
(`"font"`, a path inside its assets folder). At start-up `lantern:::sdl:::LoadTrueTypeFont` opens it with SDL3_ttf (already
built by Mist for the editor), draws each glyph white on a transparent surface and hands the coverage to
`lantern:::renderer:::FontBuilder`, which packs the glyphs into a 1024-wide atlas with a white patch for solid shapes. The
overlay owns its `Font` (`Overlay.font`), which `MeasureText`, `PushText`, Chaos layout and `lantern:::overlay:::TextWidth`
all read, so text is still one texture and one draw call and nothing outside the renderer and the SDL facade knows which
kind of font it is. The 8x8 font is a `Font` too (`BitmapFont`), and it stays the default and the fallback: a game with no
`font`, or whose font is missing or broken, logs a warning and keeps it.

Sizing: the font is opened at the point size that makes a capital `H` 7 font pixels tall, the height of the 8x8 font's
capitals, so menus and the HUD laid out for the bitmap font still fit; a line's top is the top of its capitals. It is drawn
at 4 raster pixels per font pixel and linearly filtered with mipmaps, so text at the usual 2 to 4 screen pixels per font
pixel is shown at the atlas's size or shrunk, never blurred. The glyphs covered are printable ASCII, Latin-1, Latin
Extended-A and common punctuation (`„ “ – … €`); anything else shows the font's `?`. Text is decoded as UTF-8 by code
point (`DecodeCodePoint`).

The platformer uses Fira Sans Regular, committed in `games/platformer/assets/fonts/` with its licence, the SIL Open Font
License 1.1, which allows bundling and has no reserved names. Sentient, Dean's first pick, was rejected: its ITF Free Font
License forbids redistributing it, and a public tutorial repository would be redistribution. A game that has a licence for
a font like that can still name it in its own `game.json`. Rejected: baking an atlas offline (a generated file per font and
size, and for fonts like Sentient the bitmap is itself the font under its licence) and SDF text (more shader work than the
overlay needs today). The editor's own UI is Penumbra and already uses Inter, and the viewport's view cube keeps the 8x8
font. Card: `engine-follow-ups/engine-text-can-use-a-truetype-font`. Provisional (2026-12-02): not reviewed by Dean.

## D-297: A game can keep a stack of modes, `lantern:::modes`

Dean's creature-collector brief (2026-12-02) has a game with several screens of play: exploring, a battle, a dialog,
the collection. `lantern:::modes:::Mode` is a host base class (`InheritableType`, new: a host type with only hooks, each
with an empty default, and no host state) that Nyx classes extend, and `lantern:::modes` has `Push`, `Pop`, `PopAll` and
`Depth`. The engine calls the top mode's `OnFixedUpdate` and `OnUpdate` after the application's, and every mode's
`OnRender` from the bottom up, and tells a mode when it is entered, left, covered and uncovered. A push or pop is queued
and applied after the hook that asked for it returns (`ScriptSession.ApplyModeChanges`), so no mode is entered halfway
through another's call; `Depth` counts the queued changes. The stack holds a reference to each mode and lets go of them,
without calling hooks, before the runtime is released. It lives on `GameUiState` for now because every API closure
already captured it; moving it is a card. A game with no modes is unchanged. Rejected: modes as plain Nyx objects the
game manages itself (every game would rewrite the same stack, and the engine couldn't keep input and rendering in order).
Card: `collector-a-content-neutral-creature-collector-prototype/engine-pieces-in-nox`. Provisional (2026-12-02): not
reviewed by Dean.

## D-298: Saves are one JSON file per slot, `lantern:::save`

The brief asks for save and load with one file and a format version. `lantern:::save` has `Write(slot, typeName,
formatVersion, valueJson)`, `Exists`, `FormatVersion`, `Read` and `Delete`. A slot is 1 to 64 letters, digits, `-` and
`_`, and its file is `<slot>.json` in `LANTERN_SAVE_DIRECTORY`, or `saves/` beside the game's assets folder. The file is
one JSON object, `{"type": …, "formatVersion": …, "value": …}`, laid out by the engine's JSON writer. The game hands over
and gets back its progress as JSON text, so the engine knows nothing about what a game saves, and `FormatVersion` reads
the version without the game parsing the value, so a game can refuse or migrate a newer or older save. `Write` refuses a
value that isn't JSON. The first version of this decision wrote saves as Calamus files with the type and version in the
header; Dean (2026-12-02) chose JSON instead, because the shipped game never reads Calamus (the asset rule of 2026-11-18)
and a save, being the player's data written while the game runs, has no build step to bake it. Card:
`collector-a-content-neutral-creature-collector-prototype/engine-gaps-the-collector-found/close-the-gaps-the-collector-recorded/decide-whether-saves-stay-calamus-files-read-at-run-time`.

## D-299: A game's Calamus content folder is baked into `content.json`

The asset rule (Dean, 2026-11-18) keeps Calamus with the project and out of the shipped game. A game with a `content/`
folder now has every `.calamus` file in it baked into `<assets>/content.json` (`lantern:::gamecontent`,
`engine/src/content/ContentBake.nox`): one entry per file with its path without the extension, `@type`, `@version`,
`@base` name and its value with the `@base` chain laid under it (at most 16 deep; deeper is reported as a loop). The
`content/bases/` folder holds shared defaults and isn't listed as content. Files are taken in name order and the file is
written only when its text changes, so the bake runs on every start (`Programs`) and whenever the content watcher sees a
content file change, which then restarts the game. File and `@base` names may not hold quotes, backslashes or control
characters, so names go into the JSON as they are. The game reads the file with the new `lantern:::files:::ReadText`,
which reads a text file under the assets folder. The collector's test `the-committed-baked-content-matches-the-calamus-files`
checks the committed bake (`LANTERN_UPDATE_BAKED_CONTENT=1` rewrites it). Rejected: having the game parse Calamus at run
time (against the asset rule), and a bake per type (a game would have to know the file list). Provisional (2026-12-02):
not reviewed by Dean.

## D-300: The collector prototype, its content contract and its packs; hooks a mode doesn't define are skipped

`games/collector` is Dean's content-neutral creature collector (brief, 2026-12-02): a tile area with a top-down camera,
tall grass that rolls weighted encounters, turn-based battles whose rules are Nyx rule sets (`Begin`,
`AvailableActions`, `Apply`), a gate with a requirement tree and a challenge that opens the next area, and one save file
with a format version. All data is Calamus, every screen is Chaos and Cosmos, and the game is Nyx. Two packs play on the
same code: `example` and `german`, which absorbed the earlier Wortschatz slice (Dean: "Fold in, no separate PR"); the
German letters added to the 8x8 font for Wortschatz were dropped in favour of D-296, and the collector names Fira Sans.
The contract between content and code is `games/collector/docs/content-contract.md`; the gaps it found are on the Nyx,
Nox and Lantern boards and listed in `games/collector/docs/gap-list.md`. Two engine fixes came with it: the engine no
longer calls a mode hook the mode's class doesn't define (it asks `DefinesMethodOn`, since the C API doesn't reach a host
base type's default), and `CallModeHooks` groups its arms as `(A || B) ->`, because `A, B ->` was a bodiless arm `A` that
kept every mode's `OnFixedUpdate` from running. `InheritableType` hands Nyx its hook records with `rawElements`.
Provisional (2026-12-02): not reviewed by Dean.

## D-301: Collector monsters level up and learn moves; actions, items and a type chart are content

Dean (2026-12-02) asked for words as moves: monsters you collect learn different words as they level up, so you catch
and train a team. The contract now holds it for any pack: a Definition has a `type`, a `look`, `attributes` (health,
attack and speed at level 1), a `learnset` of level and Action id, a `catchRate` and an `experience`; an instance keeps
its level, experience, health and the last four actions it learned. `Action` (type, power), `Item` (catch or heal, with a
price) and an optional `TypeChart` are content files. Growth is `progress/growth.nyx`: health grows 20% of base a level,
attack and speed 12.5%, and level L needs 7(L-1)^2 experience. The save format went to 2; a version 1 save starts a new
game. Provisional (2026-12-02): not reviewed by Dean.

## D-302: `monster-battle` is the collector's battle; a pack's move check decides whether a move lands

One rule set, `rules/monster-battle.nyx`, plays every trainer and wild battle: a menu of Fight, Bag, Team and Run, up to
six on a side, switching, catching with a catch item (chance strength x catchRate x (1 - 0.7 x health fraction)),
experience to the monster that fought, and coins. A pack may name a move check (`moveCheckId`): before the player's move
lands it asks the check's question, and a wrong answer misses; before the opponent's lands it asks another, and a right
answer halves the damage. A right answer adds 1 to the instance's `mastery:<actionId>`, which the new `knows`
requirement counts. Dean chose "use it right to land it" on 2026-12-02. The old `stat-and-tag` rule set is gone.

## D-303: Collector worlds are built from shapes: people, monsters, buildings and scenery pieces

Placeholder cubes looked like a step back, so the collector draws everything from a few meshes (cube, sphere, capsule,
and two generated glTF models, a cone and a gable roof): people from six parts, monsters by `look` (round, tall, long,
winged, spiky), buildings over rectangles of wall tiles with a door on any exit doorstep, and a scenery `piece` per legend
symbol. Long hedges, walls, water, fences and the new `forest` are merged into one box per run of a row, so a 40 by 36
town costs a few thousand shapes. People can walk routes, trainers battle when the player crosses their line of sight,
and signs are read with E. The battle has its own arena away from every area. The collector's look is a brighter sun,
the neutral tone mapper and a colour grade with more saturation, and a higher camera. Provisional (2026-12-02): not
reviewed by Dean.

## D-304: The German pack is "Der Weg nach Steinburg", written by a script

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The German pack is a first-gym adventure on the scale of a classic monster game's first gym, but denser: six areas
(Ahornbach, the Feldweg, Lindenstadt, the Wiesenpfad, the Dunkelwald, Steinburg) and twelve interiors, 18 monsters
(three per topic: Essen, Tiere, Natur, Stadt, Zuhause, Menschen), 161 German words as moves, 13 trainers, a school with
three grammar lessons, and Frau Steiner's gym, which wants 20 words used right and every lesson passed. A word asks for its
article (a noun), its ending for a subject (a verb) or the sentence it fits (an adjective). The 315 content files are
written by `generate_german_pack.py`, `german_maps.py` and `german_words.py`, kept in the project files' `collector/tools/`
with `generate_example_pack.py`, which moved the example pack to the new contract and renamed its creatures. All names
are original. Provisional (2026-12-02): not reviewed by Dean.

## D-305: A test can set an engine setting; a group of shapes is cleared newest first

`EngineState.SetSetting` sets a value that `lantern:::engine:::Setting` returns in place of the environment variable, so
a test can start the collector in an area or a battle (`StartCollectorWithShowcase`); there is no way to set an
environment variable from Nox. Clearing a group of shapes despawns its entities newest first: despawning a figure's root
takes its parts with it, and despawning them afterwards logged a warning for each.

## D-306: Collector monsters evolve, and a word's questions open by tier

A definition can name `evolvesTo` and `evolveLevel`, and its `stage` in its line (1, 2 or 3). The monster battle's grow
step turns a fighter that reaches its evolve level into the next definition: same level, experience and per-instance
numbers, the new definition's health (keeping the damage taken) and the moves its learnset has taught by then, with an
evolution page from the move check. The German pack has 33 lines (69 monsters, the three starters in three stages, the
rest in two), and a later stage learns harder words. Provisional (2026-12-02): not reviewed by Dean.

## D-307: Each word has a pool of gap sentences, and words level up on their own

From Dean's playtest (2026-12-02): answers were always the same, so every word now carries a pool of `questions`, each
with a tier (`stage`). Tier 1 holds the word in its example sentence and its translation; tiers 2 and 3 hold plurals,
accusative and dative, Perfekt, modal verbs, imperatives, comparatives and adjective endings. The battle opens tiers up to
the higher of the monster's evolution stage and the word's own level on that monster (level 2 after 3 right answers,
level 3 after 8, from the `mastery:<move>` number), and asks any open question. A harder question landed right does 30%
more damage per tier above 1. Provisional (2026-12-02): Dean asked for the idea; the numbers are not reviewed by him.

## D-308: One move is featured each turn, and the same move twice hits softer

Also from the playtest, to stop one known answer being spammed: when the player opens Fight, one move the monster knows
(not the one it just used) is the bonus word, marked "Bonus:" on its button. Its question is always the hardest it has opened, and landed it does
half as much again. Using the same move two turns running does ×0.6. The battle's expected choice (what the tests and the
showcase pick) weighs both. Provisional (2026-12-02): not reviewed by Dean.

## D-309: Satzbau and Sortieren are generic rule sets

Two minigames join `gap-fill` and `monster-battle`: `sequence` builds a sentence (or any ordered answer) piece by piece,
at most six pieces shown at once, a wrong pick costing a miss and placing the right piece; `sort` puts items into at most
six bins, a random `count` of them each play. Neither knows German. A host character starts one with the dialog effect
`startChallenge`, so a minigame can be played again. The German pack uses them for word order, questions, directions,
the doctor, the café, modal verbs, Perfekt, the station, weil and dass, and time; and for articles, topics, plurals,
haben or sein, separable verbs, case after prepositions and clothes or body. Provisional (2026-12-02): not reviewed by Dean.

## D-310: The German pack is "Der Weg nach Uhrenberg": three regions and three gyms

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The pack grows past Steinburg: a guard holds the road north until Frau Steiner is beaten and his quiz is passed. Region 2
is the Bergpass, Quellbad (baths with three minigames), the Uferweg and Nadelstadt (a school with the accusative, Perfekt
and possessive lessons, a café, a clothes shop and Herr Faden's gym, 45 words and three lessons). Region 3, behind
Wächterin Edda's gate, is Sonnenfeld, Mühlental, Nebelmoor and Uhrenberg (an academy with the dative, modal verbs and
adjective endings, a station with the time quiz, a library and Frau Glocke's gym, 80 words and four lessons). 359 words
in 11 topics (Kleidung, Körper, Freizeit, Arbeit and Zeit are new), 48 maps, 2,401 questions. `mist run collector` plays
it (`COLLECTOR_PACK=example` for the example pack). The generators are still kept in the project files' `collector/tools/`.
Provisional (2026-12-02): not reviewed by Dean.

## D-311: Collector figures face the engine's forward, walking doesn't stop at each tile, and nets catch

> **Superseded (audit 2026-12-06, D-573):** There are no nets, no catching and no random encounters; you talk to the people you can see (D-502). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Three playtest fixes. Figures were built facing +z, but `Vec3.Yaw` turns -z (the engine's forward) towards a direction,
so everyone faced backwards, which showed in battle as the opponent's back and the player's monster's face; figures are
now built facing -z. A step that arrives while a direction is held starts the next one on the same fixed update,
carrying the leftover time, so walking no longer stutters at every tile. A catch is now
`strength × catchRate × (1.15 − 0.95 × health)`, plus 12% for every throw that already failed in the battle, kept between
5% and 95%: a net on a monster at a tenth of its health works about four times in ten, and a near miss says so.
Provisional (2026-12-02): not reviewed by Dean.

## D-312: More battles are placed by the generator, and every word has sentences for the opponent

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The German pack's generator now adds, after the hand-placed world: two trainers in every outdoor area's tall grass
(except Ahornbach, where the player has no team yet), with teams from that area's own wild table a level or more above it
and a small German lesson in their lines; two sparring partners in every inn, a lighter and a harder team that can be
fought again and again for coins; and two minigames in the shops, a colours quiz (with adjective endings) and a shopping
Satzbau. Each place is chosen so every exit, person and sign stays reachable and nobody stands near an entrance. Each
harder question also becomes an example sentence the opponent can use at that stage, so the defence questions grow from
one sentence a word to 1,223 in all. `COLLECTOR_TEAM` ("brotling:32") starts a game owning those monsters, for tests and
screenshots. Provisional (2026-12-02): not reviewed by Dean.

## D-313: A fourth region past Uhrenberg teaches the past, two-way prepositions and feelings

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The German pack grows a fourth region behind a gate east of Uhrenberg (Wächterin Ilka, who wants Frau Glocke's badge and
a five-question quiz): the Fernweg, the Herzsee, the Wolkenhang and the harbour town Möwenhafen, whose gym (Kapitänin
Welle) wants 120 words used right, three school lessons and the harbour master's travel quiz. Two new topics, Reisen and
Gefühle, bring 68 words with full grammar data and six evolution lines that evolve at 33, 35 and 37. The new grammar is
taught as lessons and minigames rather than as word moves: the Präteritum of sein and haben (war, hatte), the nine
two-way prepositions (wo? dative, wohin? accusative), reflexive verbs (sich freuen auf and über), feelings with their
prepositions (Angst vor, stolz auf) and wenn-clauses. Reflexive verbs are not word moves, because a space in a verb form
marks a separable prefix. Region 4's words live in their own generator module, `german_words_reisen.py`, with their
grammar tables, so they can be reused as they are if the game's systems change. Provisional (2026-12-02): not reviewed
by Dean.

## D-314: Every outdoor area gets a word quiz and a word sort from its own monsters' topics

The generator places two more hosts in every outdoor area past Ahornbach: a word quiz of up to twelve questions
(adjective gap sentences, and the German noun or verb for an English word) and a sort (topics, or articles when the area
has one topic). Both are built from the topics of the monsters in that area's tall grass, so what an area teaches
matches what can be caught there. Their ids end in `-gebiet-wortquiz`, `-gebiet-themen` and `-gebiet-artikel`, so they
can't collide with hand-placed games. Placement skips the tiles on any character's walking route. Provisional
(2026-12-02): not reviewed by Dean.

## D-315: The collector's screens are redrawn from structured views, so every screen fits

Every collector screen was a column of pre-formatted text lines, and some ran off the screen (the team list held every
monster at the inn). The modes now hand the UI model small `data` views (`games/collector/ui/ui-views.nyx`) and the
components draw them:

- Battle: a cream health card per side with the name, a level badge, a topic chip and a bar that turns from green to
  yellow to red; the main menu's four choices in a coloured two by two grid beside the prompt; moves and answers in a
  grid under it, each with its number key, a topic chip and a note (word level, "Bonus"); Back drawn small in the corner
  and pressed by Esc. Minigames show what is left and the misses still allowed on the cards (`BattleSession.ShowTally`).
- Team: at most six cards a page (the party, then the inn six at a time, A and D to turn), and the selected monster in
  full beside them: description, health, experience to the next level, when it evolves and the four words it knows.
- Dialog, HUD and shop: a speaker plate, key caps for every hint, the area on its own plate with team, coins and caught
  beside it, and six items a shop (Leave is Esc).

`BattleChoice` gains optional `tag`, `note` and `kind`, and `BattleSession` the health cards' parts; a rule set that
sets none of them still draws as before, with its line as the card's name. Topic colours come from the topic's letters
(`UiLook:::TagTone`), so a pack needs no colour data. Provisional (2026-12-03): not reviewed by Dean.

## D-316: Cosmos colours are sRGB, as in CSS

The overlay draws in linear colour and the window encodes it to sRGB, but Chaos UI colours went in as written, so every
Cosmos colour was encoded twice and came out pale (a dark `#1C2638` panel showed as a light grey). `ColorFromRaw` in
`engine/src/chaosui/Style.nox` now decodes each channel from sRGB first, so a colour in a `.cosmos` file is the colour on
screen. Alpha is unchanged. This darkens and saturates every Chaos UI, the platformer's included, to what its
stylesheets say. Provisional (2026-12-03): not reviewed by Dean.

## D-317: Four chosen words, power from difficulty, word effects and mastery

A monster used to know the last four words its learnset had taught, so a new word silently replaced the oldest. Now:

- An instance fights with up to four words (`knownActionIds`) out of everything it has learned
  (`Definition.LearnedUpTo`). A new word takes a free slot; with four in use the player keeps their choice and swaps
  words on the team screen (W). Evolving keeps the choice the same way. Saves need no change.
- A German word's power comes from how hard it is, not from when a monster learns it: its kind's base, plus a third of
  its length, plus 3 for the advanced words monsters learn after evolving (`generate_german_pack.py`).
- An action's optional `effect` replaces its damage: `boost`, `weaken`, `guard`, `heal` or `daze`
  (`rules/word-effects.nyx`). 41 German adjectives carry one, chosen by meaning (stark boosts, müde weakens, sicher
  guards, gesund heals, überrascht dazes). The bonus word or a harder sentence doubles the stages. Opponents use them
  too, and understanding their word in the defence question stops it.
- Word levels stop at 3 (Max, mastered). Landing a word that isn't mastered earns practice experience
  (`Growth:::WordExperience`), so mastered words pay less than new ones. A monster that has mastered every word it has
  learned is a word master and hits 20% harder, until it learns a new word.

Frau Linde's opening pages explain all of it, the move buttons say what each word does ("Pow 9", "Attack up"), and the
team screen shows each word's level and how many are mastered. Provisional (2026-12-03): the numbers (stage sizes, heal
share, practice experience, the master bonus) are first guesses, not reviewed by Dean.

## D-318: A challenge can award a badge

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** a Challenge has an optional `badge` (its display name). The first win of such a challenge adds a line to
the battle's messages and a toast, the world HUD counts badges once the pack has any, and the team screen's subtitle says
how many of the pack's badges are won. A badge is won when `won:<challenge>` is set, so old saves keep theirs. The toast
clock now runs only while exploring, so a toast set during a battle or dialog is still seen afterwards.

**Why:** winning a gym was only said in the leader's dialog. The framework names no content, so the badge is data on the
challenge, like everything else.

## D-319: The German pack's words grow through a compact lexicon

**Decision:** words beyond the hand-made 427 live in Lexicon files: lists of action values, a few lines each. The
library reads every lexicon word as an Action, and each type's lexicon words are its pool: an instance learns the next
one it's ready for (by the action's new `level` field) on each level it reaches and each word it masters, and keeps
them in `poolActionIds`. The German move check builds a lexicon word's questions from its fields at run time instead of
storing them. Lexicon words are written one line each in `collector/tools/lexicon/<topic>.txt` and expanded by
`german_lexicon.py`.

**Why:** Dean asked for 10,000 to 20,000 words (2026-12-03). An Action file with stored questions is 3 to 4 KB, so that
many would be 40 MB of Calamus. Measured with 20,000 lexicon words: startup about 1 s longer (0.4 s to 1.0 s from the
script loading to the first frame), the bake 0.4 s longer.

## D-320: Region 5 speaks only German, and its monsters learn from the lexicon

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Past the Möwenhafen gate (Wächter Konrad, who needs Kapitänin Welle's badge) the German pack's fifth region,
Gelehrtenpfad, Ratswiese and the town Weisenburg, has no English in what people say. Its lessons (der Genitiv, das
Passiv, der Konjunktiv II, Relativsätze, um ... zu) explain the grammar in simpler German, and each question's hint is a
simpler German sentence with the same meaning instead of a translation. Word glosses and the game's own interface stay
English. The generator marks these maps `german_only`, so the shared extras (route trainers, word quizzes, sparring
partners), whose text is English, leave them alone. The new topics Wissen and Gesellschaft have six monster lines whose
learnsets come straight from lexicon words of levels 1 to 3. Gym 5 is Professorin Weise, with the Feder-Abzeichen.
Every lexicon word stays hand-written: the CC BY-SA word lists are used only to check genders and plurals (Dean,
2026-12-03).

**Why:** Dean (2026-12-03): later gym areas should have NPCs speaking German, since by then the player knows enough, and
high-level German should be explained in simpler, lower-level German.

## D-321: Every area has its own look, weather and scenery, and four caves

**Decision:** a collector map may carry a `look` (`AreaLook` in `contract/tile-map.nyx`): its sky, fog, height fog,
sun, ambient light, exposure, colour grade, wetness, weather and the colours of its leaves, tall grass and water. A
map without one keeps the old default look. `AreaAtmosphere` (`world/area-atmosphere.nyx`) applies it on entering an
area and keeps the weather going around the player as engine particles (rain, snow, leaves, steam, dust, mist and
motes), emitted per second so it doesn't depend on the frame rate, from its own random numbers so it never changes an
encounter roll. A `dark` look turns the sky's light down, turns sun shadows off and gives each torch, crystal and
glowing mushroom a point light (at most 20). The scene gains biome pieces: snow pines, dead trees, autumn trees,
palms, boulders, cliffs, ruins, torches, crystals, stalagmites, boats, reeds, wheat and mushrooms. In the German pack,
`collector/tools/german_biomes.py` gives each outdoor area its look and swaps or adds scenery deterministically (by
tile position, never next to a person, sign or exit), and `german_caves.py` adds four dark caves, one per later region
(Kristallhöhle off Bergpass, Moorgrotte off Nebelmoor, Windhöhle off Wolkenhang, Runengewölbe off Gelehrtenpfad), each
with tougher wild monsters, two trainers, a cave master, a gift and a sentence-building game for the region's hardest
grammar.

**Why:** Dean (2026-12-03) asked for each region to feel different, with caves, biomes and weather, so the game
doesn't look the same everywhere.

## D-322: Monster looks are a body plan plus features

**Decision:** a definition's `look` is a body plan, optionally followed by features joined with "+"
("quadruped+ears+tail"). The plans are `round`, `tall`, `long`, `winged`, `spiky`, `quadruped`, `serpent`, `bird`,
`fish`, `insect`, `plant`, `blob` and `ghost`; the features are `horns`, `ears`, `tail`, `crest`, `spots`,
`antennae`, `shell`, `leaves`, `mane` and `bow`. An unknown plan draws `round` and an unknown feature draws nothing, so
an older pack still loads. The German pack lists every monster's look in `collector/tools/german_looks.py`: a line
keeps a family likeness and its evolutions gain a feature or a bigger plan.

**Why:** Dean (2026-12-03) asked for more varied monster models. Five plans for 93 monsters made many look alike.

## D-323: A steep ramp, and each region's gate examines its grammar

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** in the German pack every wild monster and every opponent gets extra levels by region (none in region 1,
then 2, 4, 7 and 10), on top of the hand-written levels, and trainer rewards follow. A region's gate now wants, besides
the gym badge, the region's sentence-building games (including its cave's) and more words used right in battle (25,
55, 100, 140), and from the second gate on its guard's challenge is a Satzbau exam with only two misses: whole
sentences in the region's grammar (the verb bracket and cases; side clauses and the Plusquamperfekt; relative clauses,
Präteritum and zu, the last one explained in German). The gate's locked message lists what is missing and where to
learn it. Weisenburg's gym also wants the Gelehrtenpfad's and the Runengewölbe's sentences. This lives in
`collector/tools/german_ramp.py`.

**Why:** Dean (2026-12-03) wants difficulty to ramp up fairly steeply, later regions to be hard, players to construct
harder sentences as they learn more structures, and players who don't understand them to be incentivised to go back
and learn them before continuing.

## D-324: Every outdoor area gets three more trainers and its own Satzbau

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** `collector/tools/german_density.py` adds three trainers to every outdoor area with wild monsters, after
the hand-placed and route trainers. Their teams grow with the region (two monsters in region 1, up to five in region
5), and their lines use the region's grammar: main clauses, then the verb bracket, side clauses, relative clauses and
zu, and in region 5 German-only Konjunktiv II, Passiv and Genitiv. Every outdoor area also gets a Satzbau host with
five sentences of its own in the same grammar. That is 57 trainers and 20 sentence games more, 100 hand-written
sentences in all.

**Why:** Dean (2026-12-03) wants a lot to do in each region, so players have enough chances to learn before the next
one.

## D-325: Word games are played at a study table, not in the battle arena

**Decision:** a rule set's session says where it is played (`BattleSession.scene`). `ShowTally`, which every minigame
calls, sets it to "table". The battle mode then plays the game at the study table (`games/collector/world/study-table.nyx`)
on the table screen (`ui/table-screen.chaos`, `table.cosmos`), and keeps the battle arena for monster battles.

- The study is a small lamp-lit room away from every area. It has a chalkboard, a bookshelf, a window lit with the area's
  sky colour, and the host standing behind a wooden table. `AreaAtmosphere.Visit` gives it its own warm light and no
  weather, and `Return` puts the area's look back without dropping its glow lights.
- The host is the map character who offers the challenge, or failing that one with the host's name.
- Pieces put down so far (`BattleSession.placedPieces`) appear as wooden tiles on a paper board, with a gap for the next
  one, and as tiles dropping onto the table in 3D. A finished round (`completedPieces`) turns gold and gives off sparks.
  The host nods at a right pick and shakes their head at a wrong one.
- Rounds and misses show as pips (`tallyDone`, `tallyTotal`, `tallyMissesLeft`, `tallyMissesAllowed`), not health bars.
  The lesson pages are written on a chalkboard, and the host's lines appear in a speech box.
- The debug screen name is "table". A showcase whose picks end in "!" stops on the last pick's messages.

**Why:** Dean (2026-12-03), looking at a Satzbau screenshot: "it's kind of empty yet reads more like a test than a game.
it needs a new vibe. there is not really any battling happening here so we shouldn't use the battle scene."

## D-326: The collector plays on a gamepad, with gamepad buttons in its hints

**Decision:** the collector can be played with a gamepad alone, such as a Steam Deck's controls.

- The engine has a new binding, `Binding:::GamepadVector`, set from a game with
  `lantern:::input:::BindGamepadButtons(action, up, down, left, right)`. It lets four buttons drive a move vector, so the
  D-pad walks as well as the left stick.
- The input router remembers whether the last button pressed or stick pushed was on a gamepad. A stick only counts past
  half its travel, so drift at rest doesn't switch it. A key or a mouse button switches it back. Games read it with
  `lantern:::input:::UsingGamepad()`.
- `lantern:::ui:::FocusedButton()` gives the focused button's position among the buttons, so tests can steer with the
  D-pad.
- In the collector, the D-pad and a flick of the left stick move through every menu, in all four directions. South (A)
  picks and continues, East (B) goes back, North (Y) opens the team, West (X) chooses words, and L1/R1 turn pages.
- The modes still write their hints with keyboard keys. `InputSettings:::ShownKey` swaps each key for the gamepad button
  bound to the same action while a gamepad is in use. The UI model keeps both sets of hints and switches between them
  when the device changes. Number-key hints have no button, so they are hidden then.

**Why:** Dean (2026-12-03): "can we add controller support? i would like to chuck this on my steam deck and just play
it on there".

## D-327: A Linux build is a folder with the packed game, its libraries and a launcher

**Decision:** `engine/tools/package-linux-bundle.sh` (`mist run package-linux`) makes a Linux build that runs with no
tools installed, for a Steam Deck or any other x86-64 Linux.

- It packs the game with `package-game.sh`, then copies every library `ldd` lists for the packed `lantern` into `lib/`,
  except glibc and the dynamic loader, which come from the machine. It fails if a library is still missing with only
  `lib/` on the path.
- The launcher, named after the game, puts `lib/` first on `LD_LIBRARY_PATH` (which wins over the Mist cache paths the
  binary was linked with), sets `LANTERN_SAVE_DIRECTORY` to `~/.local/share/lantern/<game>/saves` so saves outlive the
  unpacked build in the cache, and sets each `NAME=value` given to the script unless it is already set.
- `mist run package-collector-deck` builds the collector with `COLLECTOR_PACK=german`.
- The folder is also written as a `.tar.gz`, with a README that walks through adding it to Steam as a non-Steam game.
- `package-game.sh` now leaves the game folder's `saves/` out of the package, so development saves don't ship.

**Why:** Dean (2026-12-03), after controller support: "make the self contained linux build", to play the collector on
his Steam Deck.

## D-328: A text box colours each word by how well the player's monsters know it

**Decision:** in the collector's dialog box, each word that is a word move is coloured by its status: unknown (coral),
seen (amber), learning (blue) or learnt (green).

- A pack opts in with one WordForms content file: every written form of every action, folded to a plain lower-case key,
  mapped to the action's id, plus the pack language's little words. The German generator writes it
  (`tools/german_word_forms.py`): 21,000 forms over the 11,000 words, from the nouns, plurals, infinitives,
  conjugations, participles, comparatives and superlatives. The game only looks words up in the baked JSON, so building
  it costs nothing at start. A one-word form of a word wins over a word inside a longer one, so "fährt" is fahren's, not
  abfahren's.
- Learnt: a monster the player owns (party or inn) knows the word at the top word level (3). Learning: one knows it below
  that. Seen: no monster knows it but the player has read it in a text box before (`seenWords` in the save, added without
  a new save version). Unknown: met for the first time.
- Only sentences in the pack's language are coloured: at least half of their words must be word forms or little words.
  Words in brackets (the English glosses) and English pages stay plain, so an English "will" or "die" isn't coloured.
- Statuses are worked out when a page opens; then its words count as seen.

**Why:** Dean (2026-12-03): "we should highlight, just with a color, in the text box to show which words are unknown,
seen, learning and learnt, based on their level on your monsters".

## D-329: Twelve regions, one per half CEFR level; German-only speech grows from region 5

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** the German pack is planned as twelve regions, each half a CEFR level (region 1 A1.1 up to region 12
C2.2). Region 5 (B1.1) is no longer entirely German.

- Region 5's people and teachers speak German with an English gloss in brackets (the dialog box leaves the gloss
  uncoloured), and its lessons explain in English with German examples. Four of its people (two children, the
  shopkeeper and the innkeeper) keep speaking only simple German.
- Two German-only wanderers stand in each of regions 1 to 5, speaking a level or two above their region. A player may
  not understand them at first; the word colours show which words they still need, and coming back later they can.
- From region 6 the share of German-only people grows (about 40%, 55%, 70%, 85%, then everyone from region 10), and
  their sentences get harder.
- The generator does this in one pass (`tools/german_speech.py`) after the maps are built, so other generators write
  their lines once and the pass glosses, rewrites or adds people.

**Why:** Dean (2026-12-03): "if we are going by each region being half a level in the CEFR, i think we want about 12
regions. this also means that region 5 is probably a bit too early being entirely german but we should still have a
couple npc's speaking entirely in simple german", "random NPC's spread throughout each region that only speak german",
and "after region 5, the npc's should gradually talk more in german and get more difficult to understand".

## D-330: Region 6 (B1.2) is a winter region whose monsters learn level 3 and 4 lexicon words

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** the German pack's region 6 lies east of Weisenburg, behind Wächterin Frieda's gate (Feder-Abzeichen, a
gap quiz, then a Satzbau exam of region 5's grammar with its three area Satzbau games and 180 words used right).

- Areas: the Frostweg, the Schneehain, the town Hammerstadt (inn, shop, school, workshop, smithy, a house, gym 6) and
  the Eisgrotte cave off the Frostweg. Snow, pines and a frozen lake give it its own look. Levels go up by 14 on top
  of the hand-written ones (`REGION_BUMP`).
- Grammar (B1.2): das Plusquamperfekt with nachdem, das Futur I and guesses with wohl, verbs with fixed prepositions
  (worauf, darauf), two-part connectors and adjective endings. Lessons explain in simple German with English in
  brackets, one step on from region 5's English explanations.
- Speech: about 40% of the region's people speak only German (two more wanderers among them, at B2); the rest put the
  English after their German.
- Monsters: six new lines of existing types (Arbeit and Menschen), not new types, so the type chart doesn't change.
  They learn hand-written lexicon words of levels 3 and 4, hardest first, so no new words were added.
- Gym 6, Meisterin Amboss, wants five lessons, the Frostweg and Eisgrotte Satzbau games, and 200 words used right.

**Why:** Dean (2026-12-03) asked for about twelve regions, one per half CEFR level, with more German and harder German
after region 5, and earlier asked to stop adding words, so later regions reuse the lexicon's harder levels.

## D-331: Region 7 (B2.1) teaches in German only, and its monsters learn level 4 and 5 lexicon words

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** the German pack's region 7 lies north of Hammerstadt, behind Wächter Gerold's gate (Hammer-Abzeichen, a
gap quiz, then a Satzbau exam of region 6's grammar with its three area Satzbau games and 220 words used right).

- Areas: the Rebenhang (vineyard rows), the Auenwald (a river with one crossing), the wine town Kelterburg (inn, shop,
  school, wine cellar, town hall, a house, gym 7) and the Tropfsteinhöhle off the Rebenhang. Levels go up by 18
  (`REGION_BUMP`).
- Grammar (B2.1): der Konjunktiv I for reported speech, the passive with modal verbs and the Zustandspassiv,
  participles as adjectives, indem, sodass, ohne dass, anstatt zu, falls and sofern, and the genitive prepositions
  with nouns made from verbs (beim Lesen, nach seiner Ankunft). Lessons and their hints are German only.
- Speech: about 55% of the region's people speak only German, including two C1 wanderers.
- Monsters: six new lines of the Natur and Gefühle types learn lexicon words of levels 4 and 5, hardest first.
  `LATER_REGION_LINES` in the generator now lists every later region's lines, evolution levels and lexicon levels.
- The cave generator no longer repeats the guide's name in their first line.

**Why:** Dean (2026-12-03): one region per half CEFR level, with NPCs who "gradually talk more in german and get more
difficult to understand" after region 5.

## D-332: Region 8 (B2.2) is the North Sea coast, where about seven in ten people speak only German

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** the German pack's region 8 lies north of Kelterburg, behind Wächterin Helga's gate (Trauben-Abzeichen, a
gap quiz, then a Satzbau exam of region 7's grammar with its three area Satzbau games and 260 words used right).

- Areas: the Dünenweg (the sea along its north edge), the Salzmarsch (tidal channels with their own encounters), the
  lighthouse town Leuchtenburg (inn, shop, school, the old lighthouse, town hall, a house, gym 8) and the Klippenhöhle
  off the Dünenweg. Levels go up by 22 (`REGION_BUMP`).
- Grammar (B2.2): der Konjunktiv II der Vergangenheit with modal verbs, modal verbs for guesses and claims (muss,
  dürfte, soll, will), long participle phrases and zu + Partizip I, the passive's other forms (sein zu, sich lassen,
  -bar) and zumal, es sei denn, wohingegen, je nachdem and geschweige denn. Lessons, hints and the cave are German only.
- Speech: about 70% of the region's people speak only German (42 of 59), including two C1 wanderers.
- Monsters: six new lines of the Tiere and Freizeit types learn lexicon words of levels 4 and 5, hardest first.

**Why:** Dean (2026-12-03): one region per half CEFR level, with NPCs who "gradually talk more in german and get more
difficult to understand" after region 5.

## D-333: Region 9 (C1.1) is inland along the railway, and nearly everyone there speaks only German

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** the German pack's region 9 lies west of Leuchtenburg, behind Wächter Bertram's gate (Leuchtturm-Abzeichen,
a gap quiz, then a Satzbau exam of region 8's grammar with its three area Satzbau games and 300 words used right).

- Areas: the Bahndamm (a fenced railway along its north edge), the Kastanienhain (autumn chestnuts and a mushroom
  ground with its own encounters), the food town Gastheim (inn, delicatessen, school, station, town hall, a house, gym
  9) and the old Bahntunnel off the Bahndamm. Levels go up by 26 (`REGION_BUMP`).
- Grammar (C1.1): Funktionsverbgefüge, das Futur II for the future and for guesses about the past, als ob and als with
  the Konjunktiv II, Modalpartikeln (ja, doch, mal, halt, eben, wohl, denn) and Nominalisierung. Lessons, hints and the
  cave are German only.
- Speech: about 85% of the region's people speak only German (43 of 51), including two C2 wanderers. Region 9's maps are
  marked German only, so the extras with English instructions (word quiz, sorting, inn sparring, extra route trainers)
  stay out, and the density pass's Satzbau host speaks German there.
- From region 6 on, the minigame hosts' plain-English second lines are German with an English gloss.
- Monsters: six new lines of the Essen and Reisen types learn lexicon words of levels 4 and 5, hardest first.

**Why:** Dean (2026-12-03): one region per half CEFR level, with NPCs who "gradually talk more in german and get more
difficult to understand" after region 5. The reviewer asked for the hosts' English lines to become German.

## D-334: Region 10 (C1.2) is the spa country, and everyone there speaks only German

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** the German pack's region 10 lies west of Gastheim, behind Wächterin Brunhilde's gate (Löffel-Abzeichen, a
gap quiz, then a Satzbau exam of region 9's grammar with its three area Satzbau games and 340 words used right).

- Areas: the Kurpark (a fountain, flowerbeds and benches), the Gartenhang (allotments with a compost ground that has
  its own encounters), the spa town Heilbrunn (spa hotel, pharmacy, school, bathhouse, town hall, a house, gym 10) and
  the Quellgrotte south of the Kurpark. Levels go up by 30 (`REGION_BUMP`).
- Grammar (C1.2): indirekte Rede with Konjunktiv II and würde where the Konjunktiv I looks like the indicative,
  Partizipialsätze and fixed phrases (genau genommen, offen gesagt), gleichwohl, nichtsdestotrotz, ungeachtet,
  wenngleich, insofern als and demzufolge, da-words before a dass or zu clause, and the order of the Mittelfeld
  (temporal, kausal, modal, lokal; pronouns first).
- Speech: all 51 of the region's people speak only German, including two C2 wanderers and the children.
- Monsters: six new lines of the Körper and Zuhause types learn lexicon words of levels 4 and 5, hardest first.

**Why:** Dean (2026-12-03): one region per half CEFR level, with NPCs who "gradually talk more in german and get more
difficult to understand" after region 5; from C1.2 on, nobody translates.

## D-335: Region 11 (C2.1) is the lake country and the court town, and everyone there speaks only German

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** the German pack's region 11 lies west of Heilbrunn, behind Wächter Leberecht's gate on Heilbrunn's west
road (Quellen-Abzeichen, a gap quiz, then a Satzbau exam of region 10's grammar with its three area Satzbau games and
380 words used right).

- Areas: the Seenplatte (two lakes with reeds, a research station and benches), the Wacholderheide (a juniper heath at
  dusk with boulders that have their own encounters), the court town Rechtsburg in the rain (inn, bookshop, school,
  debating club, town hall, a house, gym 11) and the Silberstollen, an old silver mine south of the Seenplatte. Levels
  go up by 34 (`REGION_BUMP`).
- Grammar (C2.1): erweiterte Partizipialattribute, the Genitiv prepositions of official German (seitens, zwecks,
  mittels, angesichts, hinsichtlich, bezüglich, infolge, kraft, anlässlich, zugunsten), the double infinitive (hätte
  kommen müssen, dass er hätte kommen müssen, habe reparieren lassen), separable or inseparable prefixes (umfahren,
  übersetzen, durchschauen, wiederholen, übertreten) and idioms.
- Speech: everyone speaks only German, including two wanderers whose German is literary.
- Monsters: six new lines of the Wissen and Gesellschaft types learn lexicon words of levels 4 and 5, hardest first.
  Gym 11 is Oberrichterin Justa (Waage-Abzeichen); it also asks for 400 words used right.

**Why:** Dean (2026-12-03): one region per half CEFR level, about twelve in all, with the German getting steadily harder.

## D-336: Region 12 (C2.2), the last, is the old road and the capital

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** region 12 lies west of Rechtsburg, behind Wächterin Irmentraud's gate on Rechtsburg's west road
(Waage-Abzeichen, a gap quiz, then a Satzbau exam of region 11's grammar with its three area Satzbau games and 420 words
used right).

- Areas: the Zeitenweg (an old road under snow, with ruins and milestones), the Kanalviertel at night (canals and
  cobbled streets), the capital Sternheim under a starry sky (hotel, department store, school, theatre, town hall, a
  house, gym 12 in the observatory) and the Katakomben south of the Zeitenweg. Levels go up by 38.
- Grammar (C2.2): register (salopp, alltäglich, gehoben, Genitiv verbs such as bedürfen and gedenken, old words such
  as alsbald and mitnichten), the Konjunktiv I of wishes and instructions (Man nehme, Es lebe, Möge), zu ... als dass,
  ohne dass and anstatt dass, concessive clauses (so ... auch, wer auch immer, wie dem auch sei) and turning nominal
  style back into verbs.
- Monsters: six new lines of the Stadt and Zeit types learn lexicon words of levels 3 to 5 (Stadt and Zeit have too
  few words of levels 4 and 5 for three lines each). Gym 12 is Astronomin Vesper (Stern-Abzeichen, the twelfth badge,
  five monsters); it asks for 440 words used right.
- Sternheim has no road further on: region 12 is the end of the pack's ramp.

**Why:** Dean (2026-12-03): twelve regions, A1.1 to C2.2.

## D-337: Gym leaders' teams go up with their region too

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** `REGION_BUMP` now also raises the team of each gym leader, found through the gym's gate. The leaders'
hand-set rewards stay. Before, only opponents who stand on a map were raised, so from region 2 on each leader was
weaker than the trainers in their own gym (Kurärztin Salvia's team was level 84 to 86 behind trainers of level 110).

**Why:** D-323's ramp meant every opponent in a region to be harder; the leaders were missed because their battle
hangs off a gate, not a character.

## D-338: Sternheim is the hub city, reached early, with roads into six regions

> **Superseded (audit 2026-12-06, D-573):** Sternheim is Deutschland's hub, reached by train after the move (D-547). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** Sternheim, the capital and the last gym's town, is rebuilt as a big city of four quarters (Mitte with the
gym, the town hall, the theatre and the school; the Marktviertel; the Bahnhofsviertel; the Hafenviertel) and is the
hub of the world. A road runs north from the Sonnenfeld (region 3) into the market quarter with no gate, so the city is
open from the second badge on. Six more roads leave the city, into the Herzsee (region 4), the Ratswiese (5), the
Auenwald (7), the Kastanienhain (9), the Wacholderheide (11) and the Kanalviertel (12). Each passes a city gate that is a
copy of that region's own entrance gate (requirement and challenge), so winning the exam at either one opens both
(`OpenGatesWonBy` opens every gate whose challenge was won). Most people in the city speak only German, at every level,
so a player who comes early understands little and more on every visit; a tourist office, a few visitors and the
Volkshochschule's teachers still put English in brackets. The city has no wild grass and no route trainers, only the
gym, so its levels don't matter to an early visitor. It sells nine new items (three nets, six foods and drinks) across
market stalls, a bakery and a department store with three counters, and teaches station announcements, café orders,
wo and wohin, polite requests, indirect questions, the passive at the office, the Präteritum and subordinate clauses.
The town hall's gift drops from eight master nets to three good nets, since it now comes early. No engine change.

**Why:** Dean, 2026-12-03: "Turn one of the existing region's town and gym into the central city. maybe the final gym.
you probably wont be able to battle the gym until you come back to it later but you should be able to access it way
earlier" and "the design of the map should have all the regions kind of surrounding the city and you can go from the
city to some of the other regions fairly easily directly from the city. make the world feel interconnected so that the
city is the hub". He said fast travel wasn't what he meant. Sharing the entrance exams keeps the CEFR ramp (D-323)
intact: the city is a crossroads, never a shortcut past a region's gate.

**Where:** the pack generator's `german_city.py` (project files `collector/tools/`), hooked into `german_maps.all_maps`
(before the enrichment passes, so density and biomes treat the quarters like any area) and `german_maps.build` (after
the ramp, to copy the gates). It replaces region 12's small `sternheim` map and `sternheim-shop`, and carves each road
into its region's area from the side nearest the city.

Stallholders stand in booths: a new `booth` scenery piece (a back wall with shelves of wares under an awning on two
poles) fills the row behind them, and a counter stands either side of them, so they face the square from a gap with
nothing in front and the player talks to them face to face. The Marktviertel has five booths, the Hafen's fish market
two. The city has its own heights: the market and harbour lie low and flat by the river (about two metres up), the
station quarter a little higher, and Mitte is the upper town on a hill that climbs from every quarter's road to its
gym on a raised square. Dean, 2026-12-03: "redesign the market stalls a little so the people are visible and easy to
talk to. Maybe give them a booth" and "now that we have some vertically, it would be good to make sure that is
represented in the main city too". `german_city.py` adds its road levels and quarter profiles to the terrain pass's
tables itself.
## D-339: Field words open the world, and region 8 is the water region

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

**Decision:** The collector gets a content type for things the player can do out in the world, `FieldSkill`
(`contract/field-skill.nyx`, `skills/` in a pack), and every legend entry a `needs` field naming one. A skill is
`cross` (its tiles can be walked on while its requirement holds: water, dark passages, waterfalls, dive spots), `clear`
(its tiles block until the player uses it with E, then are gone for good: thorn bushes, boulders) or `travel` (F lists
places already visited). The requirement is an ordinary Requirement, so the pack decides what unlocks each.
`CollectorGame.Meets(needs)` answers for a need; the bike from the speed-and-items work shares the same field and
function. The German pack has seven, one per badge, each taught by a teacher in that gym with a short lesson on the
verb's forms, and needing both the badge and the lesson: schneiden, leuchten, schieben, schwimmen, erklimmen, fliegen
and tauchen. Region 8 (the coast) became the water region: swimmable sea, marsh and harbour, a new island sea east of
Leuchtenburg, its cave a flooded sea grotto lit by water instead of torches, and an underwater cave below it.

- Nothing required sits behind a field word. `german_traversal.py` checks every map it changes: without any field word
  everything reachable before still is, and with all of them no exit past a gate becomes reachable.
- Diving is an exit tile that needs the diving skill, so an underwater area is an ordinary area.
- On water and underwater the player rides the first monster of their team (FieldSkill `ride`), sitting on its back.
- Caves and water roll encounters on every open tile, not in grass patches: a zone tile that names a piece draws that
  piece instead of grass (`bare` for a cave floor). The underwater cave has open water and coral, two zones with
  different monsters, the rarer ones in the coral. Every area already has its own zones and tables.

**Why:** Dean (2026-12-03): words that help traverse the world, like the moves a monster game teaches for getting
around, and water that opens areas once the ability is unlocked; one existing region turned water-heavy, to break up
the run of dark caves, maybe with an underwater cave. Then (16:31): ride a monster instead of walking on water, caves
and water behave like grass without grass in them, coral underwater with its own monsters.

## D-341: Ground has heights, and the German world climbs gradually into its mountains

**Decision:** A collector tile map can carry `heights`, one character per tile, in quarter-metre levels
(`games/collector/world/terrain.nyx`). A step climbs or drops one level; stairs tiles take four; anything steeper is a
ledge. Raised ground is drawn as columns of earth under the ground colour, stairs as four steps, and buildings get
`floors`. The German generator (`tools/german_terrain.py` in the project's collector tools) gives every road between two
outdoor areas one altitude, gives each area a profile (base altitude, hills, how steeply its natural sides rise,
summits, a raised gym square), and smooths the ground so a walkable step never climbs more than a level. Bergpass,
Quellbad, Wolkenhang, Frostweg, Schneehain, Hammerstadt, Rebenhang, Gartenhang, Heilbrunn and Zeitenweg are the
mountains; the coast and the moor stay low. Gyms stand on a square a metre above the town; inns, libraries and town halls have a raised floor or gallery inside,
and gym leaders a podium. One-level rises on open ground are drawn as slopes, so a hillside reads as a gentle ramp rather
than a staircase, with corner pieces (one corner raised outside a bend, three inside) where it turns: each
corner of open ground rises when any open tile meeting at it is a level higher, so neighbouring pieces always join. Hills follow long, blurred noise, so the ground forms broad terraces rather than
tile-sized bumps. Stairs are always a single straight flight, one tile deep, climbing one way, and go only where a
path leads in, as wide as the path, with two clear tiles in front of the foot
and a clear landing at the top; a square's edges are moved off any path that runs alongside them, and a square is
only raised if every path crossing its edge gets such a flight, so no path ends at a ledge. Rooms get one flight near
the middle, and counters and tables stay downstairs. Areas the table doesn't know (caves, new maps from other passes) take their roads' levels from
the neighbour they connect to.

**Why:** Dean asked for hills, mountains, stairs and buildings with floors, climbing gradually rather than from plains
straight to a peak, then for slopes where they make sense and stairs that lead somewhere with plenty of room round them. Absolute heights make "gradual" checkable: the content check warns when an exit and its landing
differ, and the generator's smoothing can't produce a walkable step over a quarter metre.

**Provisional** (not reviewed by Dean): a quarter-metre level, a one-level step and a one-metre stairs rise; stairs
flights placed where paths cross a square's edge, two clear tiles in front and a landing behind; storeys of 2.4 m then 1.6 m, so taller buildings don't hide the
player more than they must from the fixed camera.

## D-342: Running shoes, a bike and bags on the ground in the collector

**Decision:** the collector gets two pieces of gear and items lying about the world.

- Items gain an `effect`. Kind `gear` is never used up: `run` (Laufschuhe) lets Shift or X run, a step taking 0.12 s
  instead of 0.2 s, and `ride` (Fahrrad) lets B or R1 get on and off a bike, 0.075 s a step. The bike stays outside:
  entering a building gets off, and leaving gets back on.
- A legend entry can say what a tile `needs`. `bike` is the only need the game knows itself; `CollectorGame.Meets` is
  the hook other needs (field words) join. Ramps and ledges are floor that needs the bike, reaching spots a walker can't.
- Kind `boost` makes one monster stronger for good: `attack` or `health` adds a share (kept in its numbers as
  `boost:attack` and `boost:health`, a quarter at most each), and `level` gives one level. Boosts and heals are used on
  the team screen (I), and battle lists only catch and heal items.
- A map's `pickups` are bags on the ground, taken once by stepping on them (flag `picked:<map>:<id>`). Generated
  content goes in `extras/<map>.calamus` (`MapExtras`: pickups, ramps, ledges and characters), which the library folds
  into the map, so the pickup generator doesn't rewrite the maps other generators own.
- German pack: Herr Leisten the shoemaker in Ahornbach gives the Laufschuhe; Rita in Möwenhafen (region 4) gives the
  Fahrrad. Bags hold nets, food and boosts graded by the area's wild levels, with the best behind bike ramps from
  region 4 on. `german_gear.py` writes them, last in `generate_german_pack.py`.

**Why:** Dean (2026-12-03) asked for running shoes and later an unlockable bike that reaches spots you can't reach
without it, and items scattered around the world, nets too, that buff the monsters.

## D-343: The content watcher looks at file sizes and write times, a few files a frame

D-220's watcher read and hashed every byte it watched every half second, on the main thread. Once the collector's
content was watched too (about 3000 files and a 7 MB `content.json`), that took about 80 ms in a cloud session, so every
2 or 3 tile steps the game stalled for several frames and then caught up, which jolted the player, the people and the
camera together. Dean saw it on his Mac, and `LANTERN_HOT_RELOAD=0` made it go away.

The watcher now folds each file's path, size and last write time into its stamp, one stat each
(`lantern_files_stamp` in `lantern-native`, since Nox's standard library has no modification time yet), and looks at
`CONTENT_ENTRIES_PER_FRAME` (96) files and folders a frame. Entries' hashes are added together, so listing order doesn't
matter and no folder is sorted. A pass over the collector takes 32 frames, the worst under 1.2 ms (listing the
1333-file dialog folder), against 80 ms before; it then rests `CONTENT_POLL_SECONDS` before the next, so an edit reloads
within about a second. An edit that keeps a file's size and lands within the file system's time resolution of the last
write isn't seen, which neither APFS nor ext4 (nanoseconds) makes likely. Whether a game run directly should leave hot
reload off by default is a separate card. Not reviewed by Dean.

## D-344: Collector: a title menu with three save slots

- The collector opens on a title menu (`modes/title-mode.nyx`, `ui/title-screen.chaos`) over the area of the newest
  saved game. Each pack has three slots, saved as `collector-<pack>-<n>`; the tests keep `test-<pack>` and play it
  without the menu, and `COLLECTOR_MENU` gives a test the menu with its own `menutest-<pack>-<n>` slots.
- A slot card shows the area, the team's lead, badges, how many were caught, the play time and when it was saved. The
  save format goes to version 3 for the play time (`playSeconds`) and the time it was saved (`savedAt`); version 2
  saves still load, with neither.
- An empty slot starts a new game at once and saves it. Start over and Delete ask a second time with Keep it focused,
  and copy the save to `<slot>-replaced` first, so the last game replaced in a slot can be brought back by hand.
- The one save from before the slots moves into slot 1 when slot 1 is empty, so a running game carries on.
- Esc while walking saves and goes back to the title menu instead of quitting; Quit is on the menu.
  `COLLECTOR_SLOT=<n>` skips the menu.

**Why:** Dean (2026-12-03) wanted a main menu with about three save slots, to keep a few games going and to start new
ones and overwrite old ones safely.

## D-345: Menu focus moves by direction

- `lantern:::ui:::SetDirections(up, down, left, right)` names the actions that move focus to the nearest button that
  way (`ChaosUi.NearestButton`: past the focused button's centre that way, scored by the distance that way plus twice
  the distance across). The opposite direction goes straight back to where the last one came from, so Down then Up
  always undoes, even between rows of different widths. A direction wins over previous and next in the same frame.
- The collector binds the arrows, the D-pad and the left stick to the four directions and keeps previous and next for
  the screens that move their own cursor (the team screen).

**Why:** Dean (2026-12-03): in the two by two battle menu, Down moved to the next button along, which on the top right
one is the bottom left. Down should go down.

## D-346: Every question offers four answers

Dean (2026-12-03) found battle questions with a single answer, which the player can't get wrong. The opponent's
sentence ("Die Katze springt. What does it mean?") took its wrong answers from 12 random words' example sentences, and
since the lexicon grew to 10,000 words without examples almost every try missed. About 3,900 written questions (lessons,
quizzes, word pools) also had only two or three choices.

- Every multiple-choice question offers four choices, one right. `WordQuestions:::CHOICES` is the target for questions
  built while the game runs; wrong words and sentences are tried at random and then searched in order, so a short list
  is never left short.
- The generator gives written questions their fourth choice (`german_choices.py`, run last by
  `generate_german_pack.py`): a hand-picked one where meanings overlap (modal particles), then the closed family the
  choices come from (articles, haben and sein, prepositions), another ending on the same stem, the answer's stem with
  another ending when the prompt names the word, and other answers on the same grammar point that look like the answer.
  A synonym (by English gloss) is never a wrong choice, and picks that turned out to be right are listed in `REJECTED`.
  The English line under every gap sentence settles the rest.
- `ContentCheck` reports a written question with fewer than four choices, and the test
  `every-german-question-offers-four-answers` asks the word check for attacks and defences over 400 words with
  `COLLECTOR_QUESTION_AUDIT`. Sort bins and sentence building aren't multiple choice and keep their counts.
- The audit found that tier 2 plural questions for lexicon nouns failed (a `substring` length past the end), fixed here.

**Why:** a question with one or two choices is won by guessing, which Dean called game-breaking. Not reviewed by Dean
beyond the ask.

## D-347: The bonus word is purple, apart from the amber selection

- The battle's bonus word button (`.kind-bonus` in `games/collector/ui/panel.cosmos`) is tinted purple (`--bonus`,
  `--bonus-soft` and `--bonus-strong` in `global.cosmos`), not amber. When it has focus it keeps a stronger purple with
  the white focus border, rather than turning amber like every other focused button.
- Purple, because green is the Team button and the health bar and blue is the Run button and the XP bar, so neither
  would stand out as "bonus".

**Why:** the bonus word and the focused answer were both amber, which Dean said looked like two words were selected.

## D-348: Topic sorts ask only what a word's meaning tells

Dean (2026-12-03) was asked by Wortjäger Kai whether "sehen" is a Tiere, Essen or Natur word. Verbs like sehen fit all
three, das Wasser was filed under Essen though it is just as much Natur, and nothing said what was being sorted, so it
looked like a question about monster types, which a player can't know at that point. An audit of the 34 topic sorts
found four verbs per topic in every area sort (laufen as Tiere, kaufen as Essen), and the region 5 to 12 sorts drawing
250 to 1,600 words each straight from the lexicon's topics, many misfiled or too abstract to place (das Monster as
Gesellschaft, der Trick as Wissen).

- A topic sort is a sort by meaning (`sortsByMeaning` in its parameters). Its words come from hand-picked lists in the
  generator (`german_sort_words.py`): nouns that fit one topic and no other, a plainer list for regions 1 to 5 and a
  harder one from region 6. The only verbs are essen, trinken and kochen, and only in Essen.
- Words that fit two topics (das Wasser, der Fisch, die Küche, der Sommer, das Kino and about 70 more) are excluded
  rather than accepted in either bin: a box that takes two answers teaches less, and the miss message would have to
  explain both. The list goes in the pack file as `meaningSortAmbiguous`, with `meaningSortKinds` (`noun`) and
  `meaningSortAlsoAllowed` (the three verbs).
- The intro says the words are sorted by meaning, that the boxes share the monster types' names but this isn't about
  monsters, and names each box in plain words ("Natur (nature: plants, land, sky and weather)"). Regions 1 to 4 say it
  in English, 5 and 6 in German with an English line, 7 on in German. A miss says what the word means and why it
  belongs ("Kuh means the cow: an animal").
- `showMeaning` shows each word's English under it while it waits to be sorted, in regions 1 to 8, so a player who
  hasn't met the word can still sort it. From region 9, where people speak only German, the English comes after the
  pick, as before.
- `MeaningSortCheck` in the content check refuses an item in a sort by meaning that has no `meaning`, isn't a kind the
  pack allows or a text it names, is listed as ambiguous, or goes in another bin in another sort. The test
  `a-sort-by-meaning-takes-only-words-with-one-meaning` shows the pack's sorts pass and a probe sort with each fault is
  refused (`COLLECTOR_MEANING_SORT_PROBE`).
- Kai and the other area sorters now say what they sort ("Help me sort words by what they mean: Tiere (animals),
  Essen (food), Natur (nature)?"). No other minigame asks for a monster type.

**Why:** a minigame the player can't reason about is a guess, and a guess teaches nothing. Not reviewed by Dean beyond
the ask.

## D-349: Ground tops have no sides, so tile edges never show as lines

**Decision:** the collector draws each run of ground as a flat quad at the ground's height (`models/tile-top.glb`, a
square one unit across with no sides) over a box that stops 2 cm below it: a thin one under flat ground, the column of
earth under raised ground. Before, the top was itself a box.

**Why:** Dean (2026-12-03) saw black streaks run across the screen as he walked. A box's front side shares its top edge
with the next row's top, at exactly the same depth. When that edge lands on a row of pixels, which happens at some
camera positions and not others, the row drawn first wins the depth test and its side shows as a one-pixel line across
the whole screen. It isn't a T-junction (splitting runs per tile changed nothing) and isn't shadows, ambient occlusion,
FXAA or reflections. With no side on the top and the box tucked under, nothing meets a neighbour's top on its edge.
`engine/tests/screenshots/ground-tiles-show-no-seams-as-the-camera-moves` renders ground drawn this way over 48 camera
positions and fails on any such line; drawn as boxes, 10 of the 48 show one.

**Provisional** (not reviewed by Dean): the 2 cm gap. A step's face starts 2 cm below the top's edge, which can't be seen
at the collector's camera distance.

## D-350: The team screen lists every word a monster learns

> **Parked (audit 2026-12-06, D-573):** There is no team (D-527). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-03) asked for a list on the monster's summary page of every word it can learn and at what level, with
locked words hidden as ???, so the player can see how far away the next word is and when a monster won't learn any
more.

- The team screen's detail panel adds the monster's attack and speed and a line saying when its next learnset word
  comes ("Next word at Lv 8, 3 levels to go"), that its learnset is done, or that it learns nothing more.
- L (View on a gamepad) swaps the stats for the list: one row per learnset word in level order with a level column,
  learned words by name with their gloss and power, words still to come as ??? with "in 3 levels", "next level" or
  "when it evolves". It opens on the next word to come, Up and Down scroll, A and D (L1 and R1) page, L or Esc closes.
  Learned lexicon words follow as "Extra" rows, and the last row counts the lexicon words of its type it has learned
  ("12 of 646 Essen words") and when the next can come, or says "Learns nothing more".
- `LearnPlans:::Of` (games/collector/progress/learn-plan.nyx) works the plan out from the same rules the battle uses:
  a later form's learnset replaces the old one's from the evolve level, words and evolutions past
  `Growth:::MAXIMUM_LEVEL` are left out because the monster never reaches them, and a word the old form would teach
  after evolving is dropped unless the new form teaches it too.
- Locked lexicon words are counted, never listed: the plan checks the pool once per band and form (at most a dozen
  lookups), and the team screen keeps the plan until the monster's id, form, level or lexicon words change, so a
  10,000-word pack costs nothing per frame.
- Test: `the-team-screen-lists-every-word-a-monster-learns`. `COLLECTOR_SHOWCASE=collection:learns` opens the list.

**Why:** Dean's ask. Hiding locked words keeps the surprise while still showing the level. Not reviewed by Dean beyond
the ask.

## D-351: Lexicon words come only from mastering a word

Dean (2026-12-03) noticed monsters learning words faster than he could level each one up. Counting the German pack: a
learnset holds about 12 words (one every 3 to 4 levels), but every level up and every mastered word also taught a
lexicon word, so a Lv 20 monster had about 8 learnset words and 19 or more lexicon words for its four slots, each
needing 8 landings to master.

- Reaching a level no longer teaches a lexicon word. Mastering a word still does (`MonsterBattle:::LearnFromPool`), so
  new lexicon words come as fast as old ones are learned.
- The learnset still teaches at its levels, and evolving still teaches the new form's words.

**Why:** Dean chose "only on mastering a word" on a decision card, over every third level plus mastery and keeping it
as it was.

Found while counting: player monsters stop at `Growth:::MAXIMUM_LEVEL` (50), but 40 of the 90 evolutions are above
Lv 50, 558 of 2,181 learnset entries (26%) are above it, and opponents go up to Lv 157. That's left for its own change.

## D-352: The collector's compendium: every monster, and a dictionary of the words met

- A compendium (`games/collector/modes/compendium-mode.nyx`, `ui/compendium-*.chaos`, `ui/compendium.cosmos`) opens
  with C (R3, a click of the right stick, on a gamepad, since View opens the team screen's learnset list) from the walk
  and from the team screen. It has two books: **Monsters**, every definition
  in pack order and numbered ("No. 013"), "???" until seen, with seen and caught counts; and **Words**, every action
  from A to Z, listing by default only the words met. A word is unknown until met, then seen, learning or learnt, with
  the colours the text boxes use (D-328). The detail gives a monster's description, evolution line (later forms "???"
  until seen), where it lives (places not visited yet counted, not named) and, once caught, its base numbers and words;
  a word's English, kind, level, other forms, example sentence, which monsters know it at what word level, and where
  it was first met.
- Save format 4: `caught` lists every definition ever owned (an evolved monster keeps its earlier form), and
  `seenWords` maps each word to the area it was first met in. Versions 2 and 3 still load. After every load and every
  battle outcome, every owned monster is seen and caught and every word it has learned is met
  (`Progress.RecordWhatIsOwned`), so a save from before the compendium starts with what the player clearly knows.
- Words are met in text boxes (as before), and now also in a battle's prompt, buttons and pages, a word game's tiles and
  a shop's lines, with the text box's rule (only sentences mostly in the pack's language), and by being learned.
- What the compendium reads is indexed once per pack, the first time it opens (`game/compendium-index.nyx`): about
  a second for the German pack's 10,989 words in a cloud session. Filtering then runs on the index's arrays by
  position, without copying them.

**Why:** Dean asked for a Pokédex-like list of the monsters seen and caught, and the same for words: "like a dictionary
but only for words you have already seen, everything else is unknown until you see it." Not reviewed by Dean beyond
the ask.

## D-353: A pack names its regions and word levels for the compendium

- `pack.calamus` may list `regions` (`name`, `label`, `areaIds`) and `wordLevelNames`. An area belongs to the region
  listing its id, or the longest listed id it starts with plus `-`, as the German generator's `german_ramp.region_of`
  does. The German pack's twelve regions are labelled with their CEFR half-level (A1.1 to C2.2), from
  `german_ramp.REGION_AREAS`.
- The compendium's region filter is where a word was first met, or where a monster lives in the wild. The level filter
  is the word's lexicon `level`, which the German pack names A1, A2, B1, B2 and C1. Provisional: the lexicon's five
  levels were written as "first words" to "hardest", not against a CEFR list, so a word's label is a guide.

**Why:** the compendium was asked to filter by region and CEFR level; the regions already are half a CEFR level each
(collector-cefr-regions), but nothing in the content said so. Not reviewed by Dean.

## D-354: The compendium searches without text input

- The engine has no text input, so `InputSettings` binds each letter key to an action (`letter_a` to `letter_z`) and
  the compendium's search reads them while it has focus; Backspace takes a letter off. On a gamepad, Up and Down pick a
  letter, A adds it and X takes one off.
- A search matches a word's German (with its article) or its English, folded to lower case with ä, ö, ü and ß as a, o,
  u and ss, so "schon" finds "schön". Words not met never match, so a search can't reveal them.
- Keys in the compendium: Up and Down choose, Left and Right or A and D (L1 and R1) turn a page, C (R3) switches book,
  X (X) opens the filters, S (Y) searches, Esc (B) goes back. The gap is in `games/collector/docs/gap-list.md`.

**Why:** a 10,000-word dictionary needs a search, and Dean plays on a gamepad too. Not reviewed by Dean.

## D-356: The word sorter shows the English only after a pick

Dean (2026-12-03) found that the English line under each word in a sort by meaning ("the grass: which one?", D-348)
gives the answer away: the player reads the English instead of working out the German.

- The question card shows only the word and "Which one?". The `showMeaning` sort parameter is gone.
- The English comes after the pick: a right pick says "Richtig! das Gras: Natur. (the grass)", a wrong one "Not Tiere:
  das Gras (the grass) goes in Natur." and then why.
- The intros say the English comes after each pick instead of under each word.
- No other minigame shows the answer's English before the pick: the article, plural and helper sorts show only the
  word, and where a quiz or a Satzbau shows English first, the English is the question (translate it), not the answer.

**Why:** a hint that answers the question teaches nothing. Not reviewed by Dean beyond the ask.

## D-357: Level cap 100, and a monster's words hold its level back

> **Parked (audit 2026-12-06, D-573):** There is no team (D-527). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-03) approved the plan from the learnset-list analysis (D-350, D-351): one level cap for every monster, with
mastery holding levels back, rather than a cap per monster. Player monsters stopped at Lv 50 while the German pack went
to Lv 157, so a quarter of the learnset words were never learned and almost half the evolution lines couldn't evolve.

- `Growth:::MAXIMUM_LEVEL` is 100.
- The German pack's levels are fitted under it by `german_levels.py`, the generator's step before the four-choices
  pass. One rising curve maps every level it writes (learnsets, evolutions, trainers' opponents, wild encounters and
  gifts): up to Lv 30 nothing changes (regions 1 to 3), and above it levels are squeezed in proportion so the old top,
  157, lands on 98. Gym leaders now top out at 13, 26, 33, 39, 45, 51, 58, 63, 70, 76, 82 and 89 across the 12 regions,
  and a monster caught in a region still learns that region's words at that region's levels. 2,014 levels moved.
- A monster still earns experience, but it can't reach the level of its next learnset word until it has mastered
  every learnset word it has (`Growth:::HeldAtLevel`, `Growth:::WordsToMaster`). Lexicon words don't count. Its
  experience fills to the next level's and waits, so mastering the last word takes it to that level at once, where the
  new word holds it again. Experience past that is lost, so a held monster can't bank its way past later words.
- The battle says "Krümelix waits at Lv 7: master trinken, heiß, Brot and backen to reach Lv 8." the first time its
  experience fills and after each knock-out. The team screen's experience line says "XP full: master 4 more words for
  Lv 8", the next-word line names the words, the learn list's gated row says "master 4 more words", and while it can
  still grow the next-word line adds ": master 4 more words first". A Goldbrezel isn't used on a held monster.
- Saves keep their shape (format 3): a monster keeps its level and experience, and the gate applies from then on.
- The content check reports any learnset level, evolve level, opponent or wild level above the cap.
- Debug teams take a level of "7+90" (that much experience on top) and a third part of "*" for its learnset words,
  so "kruemelix:7:*:8" has mastered them.
- Tests: `a-monster-waits-at-its-next-word-until-its-words-are-mastered`,
  `monsters-grow-to-level-100-and-evolve-above-the-old-cap` and
  `a-save-from-before-the-word-gates-loads-with-its-level-and-experience`.

**Why:** Dean's choice. A per-monster cap would feel random and leave small lines behind big ones for good; with
gates every monster can reach 100 but none can skip its words. Not reviewed by Dean: keeping regions 1 to 3 as they
were, the curve's shape, and capping the waiting experience at the next level.

## D-358: Lexicon words are the player's collection

Dean (2026-12-03) agreed to stop lexicon words coming to a monster on their own (D-351 gave one per level, then one per
mastered word). Every monster ended up with a long list it could never work through, and nothing made a word worth
mastering beyond the next one arriving.

- The player collects lexicon words into one collection, kept whichever monsters come and go. A trainer beaten for the
  first time teaches 2 words of its monsters' topics (a gym leader 3), from the easiest band its monsters use. A
  Wortrolle (an item of kind `words`, found in bags from the first region and sold by Netzhändler Olaf in Sternheim)
  teaches 3 words of the chosen monster's topic, up to its band, and is spent only when it teaches one. Minigames and
  people come later.
- A monster uses every collected word of its own topic up to its band (`Growth:::PoolLevel`), so its list holds tens of
  words, not thousands. The list puts words due for review first, then words not yet mastered, then mastered ones.
- Mastery of a lexicon word is the player's: landings count once, whichever monster lands it, and every monster that
  can use the word shares them (`Progress.ShareLexicon`). Learnset words stay each monster's own and keep holding its
  level back (D-357); only learnset words make a word master.
- Save format 5 keeps `collectedWords` (each with where it came from) and `wordLandings`. A version 4 save's monsters'
  lexicon words join the collection, each with the most landings any monster had.
- Rejected: making every lexicon word a learnset word. About 10,500 words at about 12 per monster would need around 875
  monsters, and a learnset works best as a monster's identity.

## D-359: Topic ranks reward mastered lexicon words

Every 25 mastered lexicon words of a topic raise the player's rank in it, up to 10, and each rank makes the player's
monsters of that type hit 2% harder (`Growth:::AttackOf`). The team screen's lexicon row shows the rank. A word due for
review doesn't count until it is landed again. Gates that ask for a number of mastered words of a topic come later.

## D-360: Mastered lexicon words come back for review on real days

Dean (2026-12-03) liked the spaced repetition idea and chose real days over play time. A lexicon word's first review
is set the day it is mastered, one day later; each review passed (landing the word again once it is due) sets the next
after 3, 7, 14 and then every 30 days (`Growth:::ReviewGapDays`). A word due for review shows "Review" on the team
screen, comes first in its monster's list, and doesn't count towards a topic rank until it is landed. Days are counted
from the local date (`Calendar`); `COLLECTOR_TODAY` stands in for it in tests. Save format 5 keeps `wordReviewDue` and
`wordReviewStep`. Real days were chosen because reviews are about the player's memory, which fades while the game is
closed; play time would let a word stay "fresh" for months between sessions.

## D-361: Words hold evolution, not levels

> **Parked (audit 2026-12-06, D-573):** There is no team (D-527). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-03, after playing D-357): a monster held at Lv 4 until it mastered 3 words couldn't keep up with the
first area's Lv 7s. He chose, on a card, to move the gate: a monster now levels freely up to its evolve level whatever
its words, and waits there, neither growing nor evolving, until every learnset word it has is mastered
(`Growth:::GateLevel`, `Growth:::ReadyToEvolve`). A form that doesn't evolve (or is already past its evolve level) waits
at each tenth level (10, 20, ...) the same way. One evolution happens per win: a monster past two evolve levels evolves
once, then masters the new form's words before the next. Lexicon words still don't count. The battle and team screen
say "master ... to evolve" at an evolve level and "to reach Lv N" at a tenth level. This replaces D-357's gate at the
level before each new learnset word. Not chosen for now: a level cap per badge (10 at first, Lv 100 from the tenth
badge).

## D-365: UI text fits its box, and a check fails when it doesn't

Dean (2026-12-03): text was spilling out of the collector's panels. Until now `lantern:::chaosui` drew every `<text>` on one
line and a game wrapped long text into rows itself, by counting characters, which a proportional font (Fira Sans) and
long German compounds kept getting wrong. The engine now does it with the font's real widths, driven by two Cosmos
properties Cosmos already parsed: `white-space: normal` wraps text at spaces to its room, and `text-overflow: ellipsis`
cuts a line that is still too wide with `…` (`TextFit.nox`). Both are opt-in per rule, so text without them (key caps,
chips, badges) and the platformer's UI lay out as before. A row too wide for its frame shrinks the children holding such
text in proportion to their widths, as CSS's `flex-shrink` does, measured the same way in layout and drawing so the two
agree. A frame's children are measured against its width after `max-width`, which a fixed `width` used to skip.

`ChaosUi.TextOverflows` lists every text, and every box with a background or border, drawn past the nearest box around
it (or the screen). The tests `collector-text-stays-inside-its-panels` and `collector-menus-keep-their-text-inside-their-panels`
open 20 screens with the pack's longest names, words, glosses and lines, in the game's own font, at 1280x720 and at
1024x768 (the narrowest window the collector supports), and fail on any. 1280x800 (Steam Deck) and 1920x1080 were
checked too but found nothing those two don't, so they were left out to keep the run short. `LANTERN_WINDOW_SIZE=WxH`
opens the window at another size for screenshots.

Text sizes no longer snap to multiples of 8 points with a TrueType font. The snapping was for the 8x8 bitmap font, whose
pixels smear between whole scales; Fira Sans is rasterised at 4 times its drawn size, so it now scales in quarter steps
(`Font.scaleStep`) and a 20 px rule draws at 20, where it used to draw at 24. The bitmap font still snaps. A row never
shrinks a child below its `min-width`, so a short label beside a long one ("Pow 22" beside a long word) stays whole and
the long one is cut instead; and a line cut down to a lone `…` is left out, since it says nothing.

Not chosen: shrinking the font to fit, which makes one screen's text sizes disagree; and clipping text at its frame's
edge, which hides text without saying so. Paging and scrolling of long lists stay with the components card.

## D-366: How the collector's screens fit their text

The fixes to the overflows the D-365 audit found (`games/collector/docs/ui-audit.md`):

- Names in rows and cards (team cards, word rows, compendium rows, battle buttons, health cards) end with `…` when there
  is no room. The detail pane beside them shows the whole name, wrapped, and cut only when one word is wider than the
  pane.
- Descriptions, the next-word line, compendium detail lines, a word game host's title and the area plate wrap. The modes
  no longer wrap text into rows by character count; they hand the UI the whole text.
- "Master ... to evolve" names up to 8 words. With more it says how many and that L lists them, so the stats don't run
  off the panel (a monster at Lv 60 had 20).
- After Dean looked at the screenshots (2026-12-03: "make some of the text smaller, especially the text in the topic
  chip, we might need to abbreviate some"): topic chips are 14 px, battle word buttons 20 px and wrap to two lines so
  the whole word shows, and a pack can give a topic a short name for chips in rows, cards and buttons
  (`topicShortNames`; the German pack shows "Gesell." for "Gesellschaft"). Detail panes keep the whole name. Names and
  Pow labels in rows keep a minimum width, so the gloss beside them is cut first.
- The team and compendium lists take a share of the panel (49% and 53%) instead of a fixed 560 and 600 points, so the
  detail pane keeps its room in a narrow window.

## D-362: Towns are safe havens

> **Parked (audit 2026-12-06, D-573):** The monster adventure's regions, gyms, badges, trainers and field words are not part of the current game; regions 2 to 12 wait (D-496, D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-03, playtest): trainer battles in towns kept him from resting his monsters. Towns and cities are safe
havens; the battles belong on the routes and in the caves.

- An Area may be a `haven`: a town, or a building in one. The content check reports any character in a haven whose
  challenge uses the pack's battle rule set. Lessons, minigames and the inns' sparring partners (who only fight when
  asked) are fine there, and gyms aren't havens.
- The German generator (`german_havens.py` in the project files' `collector/tools`, run after every pass that adds
  trainers) marks every town, the Sternheim quarters and every building in them except gyms as havens, and moves the 37
  trainers that stood in Lindenstadt, Steinburg, Quellbad, Nadelstadt, Mühlental, Uhrenberg and Möwenhafen onto the
  routes and into the caves of the same region, taken in turn. Regions 5 to 12 had none in town.
- A moved trainer keeps its challenge and dialog ids, so a battle won before stays won (`won:<challengeId>`), and its
  team and region level bump stay as they were. A cave trainer is placed outside the cave's dark tiles.
- A town's plain tall grass becomes lawn, so no wild monster attacks there either. Hidden grass behind a field skill
  (Mühlental's boulder garden) and swimming water stay: the player opts into both.
- The routes that took the trainers are as they were; making them bigger and more varied, more so the further in, is
  the epic's second feature.

**Why:** Dean's call. Moving rather than deleting keeps each region's battle count and difficulty. Not reviewed by
Dean: which route each town's trainers went to. Mowing the town grass was his choice on a decision card.

## D-370: Collected words are easy to find and use

Dean (2026-12-03) couldn't find a way to give his monsters lexicon words. His save beat trainers before D-358, and
trainers teach only on a first win, so it had none; a new game had none until the first trainer; and nothing said where
to equip them. Now a save that loads teaches the words of every challenge it has won and not yet been taught by (the
`taught:<challengeId>` flag, set whenever a trainer teaches), and the arrival toast says how many and "Press Tab, then
W, to give them to a monster." A new German game starts with a Wortrolle beside its two Tees. A trainer's lesson ends
with the same hint, and reading a scroll on the team screen says to press W. In the word chooser a collected word that
isn't in use and has never been landed shows "New" where its level would be. Keys in these hints follow the gamepad
when one is in use.

## D-363: The routes are drawn by hand, and grow more varied further in

After D-362 moved the town trainers out, Dean (2026-12-03) asked for bigger routes that aren't simple plains, and more
interesting the further into the game. The seven routes the trainers moved to are now drawn by hand:

- A route's picture is one string per row in the map's own legend, plus `Z` for a plank bridge (walkable, drawn over
  water with rails on its water sides) and `I` for a cliff, with exits drawn as digits. `german_routes.py` in the
  project files' `collector/tools` lays it down, and the route function names the exits and places its people.
- A route can list terraces: rectangles raised a level after the hills are laid, with stairs wherever a path crosses
  the edge. Nested terraces climb in steps, and a cliff line along an edge leaves the stairs as the only way up.
- A route can list spots for the trainers D-362 moves in, so they stand somewhere chosen rather than wherever fits.
- Region 1: Wiesenpfad (a stream with two bridges, a fenced garden, a terrace) and Dunkelwald (bigger, a river with a
  bridge and a boardwalk, clearings and a hedged nook). Region 2: Bergpass (switchbacks between rock ridges, a stream
  bridge, two terraces; the Kristallhöhle door moved to its east side) and Uferweg (a lake jetty, a brook with two
  bridges, a lookout terrace and a raised meadow). Region 3: Sonnenfeld (a canal with two bridges, fenced fields, an
  orchard terrace and a hay meadow) and Nebelmoor (bog pools crossed by boardwalks, an island, a stone circle on a
  mound; the Moorgrotte door moved). Region 4: Wolkenhang (a cliffside climbed in three steps, a tarn, a stream with two
  bridges and a lookout; the Windhöhle door moved low on the west side).
- The bridge is a new floor piece in `world/area-scene.nyx`.

**Why:** Dean's ask. Hand-drawn pictures make each route's shape a choice rather than a few rectangles, and keep the
regions' looks and weather. Not reviewed by Dean: every layout, where the cave doors went, and that Feldweg, Fernweg and
Herzsee (which took no town trainers) wait for the later stories along with regions 5 to 12.

## D-364: Regions 5 to 8 get hand-drawn routes too

The second step of D-363, on Dean's "keep going" (2026-12-03). The eight routes of regions 5 to 8 are drawn by hand,
each bigger than before (60 to 64 tiles wide) and each with its own idea:

- Region 5: Gelehrtenpfad (a hedge maze with a gardener's prize at its heart, a river with two bridges, an observatory
  on two terraces; the cave door moved) and Ratswiese (a lime avenue, a council mound stepped in three terraces with
  statues, a duck pond with an islet and a footbridge).
- Region 6: Frostweg (a frozen river with a bridge, two cliff terraces climbed by stairs to a mountain hut, the stuck
  lorry by the road; the Eisgrotte door moved to the west end of the cliff path) and Schneehain (a frozen lake whose
  ice is a wild zone drawn as pale blue ground around an open hole, a winter market with stalls and lamps, and a
  sledging hill on two terraces with Frau Holle at the top).
- Region 7: Rebenhang (three vineyard terraces with rows of vines, a switchback path up to the Tropfsteinhöhle, whose
  door moved, and a winery by the low road) and Auenwald (a winding river, a bridge on the main path and a boardwalk
  loop through the reeds past an oxbow lake, a beaver clearing up a side path, and the Sternheim road leaving from the
  boardwalk).
- Region 8: Dünenweg (the sea along the north with a pier and a sandbank only swimmers reach, a cliff headland up to
  the Klippenhöhle, and dunes raised as terraces) and Salzmarsch (a dyke with the main path on top, tidal creeks with a
  bridge, a mudflat walk to a wreck whose grass floods at high tide, and a polder road below the dyke). The flooding
  box in `german_traversal.coast` moved to the new mudflat.
- A zone can name a piece the scene doesn't build (the lake's `ice`), which leaves it as plain ground in the legend's
  colour instead of tall grass.

**Why:** Dean asked for routes that grow more interesting further into the game. Every route keeps its trainers,
hosts, wild monsters, signs and gates; only where they stand changed. Not reviewed by Dean: every layout and the
moved cave doors. Regions 9 to 12, Feldweg, Fernweg, Herzsee and varied cave layouts come next.

## D-367: Regions 9 to 12 get hand-drawn routes too

The third step of D-363, on Dean's "keep going" (2026-12-03). The eight routes of regions 9 to 12 are drawn by hand at
64 by 40 tiles:

- Region 9: Bahndamm (the railway on a raised embankment, fenced off but for one level crossing, a halt, old sidings
  with wagons, allotments and a stream bridge; the Bahntunnel door moved) and Kastanienhain (a gorge lined with cliffs
  and crossed by two bridges, a chestnut hill on two terraces with a hut, and a mushroom glade).
- Region 10: Kurpark (the Kurhaus behind a fountain pond with statues, hedged flower beds, a promenade, the
  Gradierwerk, and a spa trail up two terraces to the Quellgrotte, whose door moved) and Gartenhang (an allotment club
  climbing three terraces: fenced plots along the lower lanes, compost heaps and a pond in the middle, the clubhouse
  on top).
- Region 11: Seenplatte (an isthmus between two lakes, a jetty out to the fisher, the research station on an island
  reached by boardwalks, and the Silberstollen behind a southern rise, whose door moved) and Wacholderheide (a juniper
  heath with a dolmen on a raised hill, a field of erratic boulders with a trainer at the end of its path, a pond and a
  shepherd's pen).
- Region 12: Zeitenweg (a cobbled Roman road past a raised villa ruin, a temple ruin, an aqueduct and a stream bridge
  to the wayside inn, with the Katakomben under a southern rise, whose door moved) and Kanalviertel (canals crossed by
  bridges and a lock, the north bank raised above the water with houses along it, and back courtyards to the south).
- A route with no walled-off pocket gets one (a ring of rocks or hedges), so the bike ramp's prize sits in it rather
  than on a ledge at the map's edge.

**Why:** Dean asked for routes that grow more interesting further into the game. Every route keeps its trainers,
hosts, wild monsters, signs and gates; only where they stand changed. Not reviewed by Dean: every layout and the
moved cave doors. Feldweg, Fernweg, Herzsee and varied cave layouts come next.

## D-368: The caves of regions 9 to 12 are drawn by hand, and Fernweg and Herzsee too

The last step of D-363 (2026-12-03). The early caves keep the shared shape, four chambers on a loop; the four caves of
regions 9 to 12 each get their own (`CAVE_SHAPES` in the generator's `german_caves.py`, a picture with the people's
spots marked in it):

- Alter Bahntunnel: a long bore with workers' niches and a collapsed side cavern, the master on the old platform.
- Quellgrotte: a spring lake crossed on causeways, an island of wild grass, warm pools to either side.
- Silberstollen: zigzag galleries, old workings, and the silver chamber at the deepest point.
- Katakomben: narrow passages lined with burial niches, a crypt hall, and the chapel.

In each, the master's hall is reached only past the dark passage that needs light, as before; the dark tiles come from
the picture instead of fixed positions. Fernweg (60 by 30) forks into a hill path with a viewpoint and a low road over a
stream bridge, with a campsite; Herzsee (48 by 44) rings a heart-shaped lake with a footbridge to an island, a pier and
the hut below the lake's tip. Feldweg stays as it is: it is the first route, and tests walk its tiles.

**Why:** Dean asked for routes that grow more interesting further into the game. Not reviewed by Dean: every layout.

## D-369: A collector area's look sets its colour-grade contrast, and its shade must not crush to black

The reviewer found Kanalviertel's arrival (the east edge, beside a wall of trees) nearly black, with a big shadow over the
player, before and after #305. Two things made it:

- The colour grade's contrast scales each channel away from 0.5 in linear light, after tone mapping and before the
  sRGB encoding, so contrast `c` turns everything darker than `0.5 - 0.5 / c` to pure black. The collector graded every
  area at 1.12, a black point of 0.054 linear (about a quarter of the way up the screen's brightness). Out of the sun an
  outdoor area is lit by its sky alone, and Kanalviertel's sky (`1A1E2A`) lights mid-grey ground to about 0.005: every
  shadow there was exactly (0, 0, 0).
- Its moon sat at `sunHeight` 0.12 (the floor of 0.15 in `AreaAtmosphere`), east of the arrival, so the tree wall cast
  a shadow about 20 tiles long across it.

So `AreaLook` has a `contrast` (default 1.12, what every area had), and the content check (`ShadeProblem` in
`library/content-check.nyx`) reports any outdoor, non-dark area whose sky-lit shade of mid-grey ground (albedo 0.4,
times the exposure) falls under its contrast's black point. Six German areas failed it: Kanalviertel, Sternheim,
Leuchtenburg, Dunkelwald, Hammerstadt and Weisenburg. They now grade at contrast 1.0, and Kanalviertel's moon is at
0.25. The generator's `german_biomes.py` (project files, `collector/tools`) carries the same values. Test:
`engine/tests/collector/the-kanalviertel-arrival-is-not-pure-black`.

**Why:** a game-side fix leaves the engine's grade, and the platformer's night look Dean approved, untouched. Not
reviewed by Dean: whether the engine's contrast should pivot in display space instead (the card
`grade-contrast-in-display-space` in `engine-follow-ups` asks), and the six areas' new contrast.

## D-373: A cone-shaped cutaway with an inked edge keeps the player in view

Dean (2026-12-04): in the collector, buildings, walls and trees often stand between the camera and the player and hide
them; he asked for the cut-away effect of a top-down role-playing game, with an edge that fits the illustrated look.

- The hole is cut in the lit shader, not in a pass of its own: a draw marked `DrawItem.cutaway` discards its pixels inside a
  cone from the camera through `RenderWorld.cutaway.focus`, so the hole is the same size on screen at any depth. It stops a
  little before the focus and never reaches below a floor height. `LightUniforms` grows by four vec4s (240 bytes) and
  `MaterialUniforms` by one (96 bytes, `flags.x` is the mark).
- Only marked draws are cut, rather than everything near the line, so characters and anything a game wants solid stay.
- The edge is a ragged outline from world-space value noise (fixed to the wall, not crawling), a pen stroke of varying
  width, a fainter second stroke with gaps, and a paper wash with screen-space hatching. Colours are settings, brown ink
  and cream paper by default.
- Nyx: `lantern:::world:::SetCutaway(entity, bool)` and `lantern:::camera:::SetCutawayFocus(focus, radius, strength,
  floorHeight)`. `LookAt` clears the cutaway, so a camera placed by another mode (a battle) never carries a stale hole.
- The collector marks every area piece and its follow camera keeps the hole on the player's chest, opening it like an iris
  when an area loads. The platformer doesn't use it yet; its photo mode would set the strength to 0.
- Guide: `docs/cutaway.md`. Tests: `the-cutaway-opens-an-inked-hole-to-the-focus`, `the-cutaway-matches-its-screenshot`.

**Why:** a hole through only what is in the way keeps the town readable, which fading whole buildings or moving the camera
doesn't. Not reviewed by Dean: the radius (2 m at the player), the edge's look and that the whole area is marked.

## D-371: UI icons are pixel-art PNGs in the game project, baked into one picture and drawn from the font atlas

Dean (2026-12-03) asked for icons to carry information the text chips spelled out, and chose little pixel-art PNGs for
them. The engine now draws Chaos's `<icon icon="name" />`:

- **Where they live.** A game's icons are the PNG files under its `icons/` folder, named by their path without `.png`
  (`icons/coin.png` is `coin`, `icons/german/essen.png` is `german/essen`). The collector's are 16 by 16, drawn by hand
  in a script kept in the project files (`collector-ui/icons/tools/`).
- **The bake.** Running a game bakes them, as it bakes Calamus content, into `assets/icons.png` (every icon side by side)
  and `assets/icons.json` (each name and place), writing only what changed (`lantern:::icons:::BakeGameIcons`). The game
  reads only the bake, per the asset rule. The committed bake is checked by
  `the-committed-baked-icons-match-the-icon-files`.
- **Drawing.** At start the engine packs the baked icons into the overlay font's atlas, below the glyphs, each blown up
  four times with hard edges (`lantern:::renderer:::AddIcons`), and keeps them for any font chosen later. The overlay
  stays one texture and one draw call, and the linear filtering the font needs doesn't blur the pixel art at the sizes
  the UI uses. An icon is a square the size of its `font-size`. An unknown name draws nothing. The overflow check
  (D-365) covers icons.
- **The collector.** A pack names each topic's icon (`topicIcons`); a topic chip in a row, card, button or health card
  shows just the icon in the topic's colour, and a detail pane the icon with the name (the team screen's short name,
  the compendium's whole one). The items list shows an icon for heal, words and boost items, and the HUD shows coins,
  caught and badges as icons with their numbers.

Not chosen: a second overlay texture with nearest sampling for icons, which would need a second draw call and pipeline
state; and `<image src>` with a file path, which would read PNGs at run time.

## D-372: Long lists scroll inside a `<scroll>` that keeps the chosen row in view

Dean (2026-12-03) asked for menus that hold more. The engine now draws Chaos's `<scroll>`:

- **Layout.** A scroll is a column whose children keep their own heights; it takes the height its style gives it
  (`height`, or `flex-grow` in a column), or at most the room around it, and keeps room at its right for its bar.
- **Clipping.** The overlay clips what it draws to a rectangle (`Overlay.PushClip`), cutting triangles on the CPU, so it
  stays one draw call. Everything inside a scroll is clipped to it, nested scrolls to their overlap. Rows scrolled out
  of sight don't count as overflowing (D-365), and the mouse can't click them.
- **The bar.** When the children are taller than the scroll, a track and a thumb are drawn at its right, coloured by
  Cosmos's `scrollbar-color` and sized by `scrollbar-width`.
- **What it shows.** The mouse wheel scrolls the innermost scroll under the pointer. `keepInView={index}`, a prop added
  to Chaos's `<scroll>` for this (Dean's choice), scrolls that child into view whenever the number changes, and focus
  moving to a button inside a scroll brings that button into view. In between the wheel moves it freely.
- **The collector.** The team screen's words, learnset and items lists hold every row in a scroll that keeps the cursor
  in view, instead of a window of six or eight rows. The team panel now takes 92% of the window's height so the list
  has room.

Not chosen: following a Cosmos class such as `team-move-selected`, which would tie the engine to a game's class names;
and scrolling only with the mouse and focus, which would leave the keyboard-driven lists paged.

## D-374: Words of different colours flow and wrap inside an `<inline>`

The dialog box coloured each word, so each word was its own `<text>`, and the game split a page into rows by counting
characters (62 to a row, with a margin for wide letters). The engine now draws Chaos's `<inline>`:

- **Layout.** An inline's children go left to right, `gap` apart, and the next one that would pass the inline's width
  starts a new line, `gap` below. A child wider than the inline takes a line to itself. Each child is centred in its
  line's height, so an icon beside words sits in the middle of the line.
- **Text only.** An `<inline>` holding only text, with no elements inside, is drawn as a `<text>`.
- **Shrinking.** In a row that is too narrow, an inline gives up width like wrapping text does (it can shrink).
- **The collector.** The dialog box hands the whole page's words to one `<inline>`, which wraps them at the box's real
  width, so a line is never cut short by the count's safety margin and never runs past the box.

Not chosen: one `<text>` with colour runs inside it, which would need a markup in the text and a change to how Chaos
passes text; and keeping the character count, which can't know how wide a word draws.

## D-375: The collector's screens look like a field guide

Dean (2026-12-04) picked a light, paper-like look for the restyle and liked the field guide idea. Every panel the
collector draws over the world (the team screen, the compendium, battles and the shop, the dialog box, the title menu
and the HUD) is now cream paper with a brown binding, ink-brown text and an ochre accent for what the player does:

- **Tokens.** `global.cosmos` names the palette (`--paper-top`, `--paper-bottom`, `--text`, `--muted`, `--accent`,
  `--raise`, `--line`, `--binding`, `--shadow`, `--card-top`) and the four word colours, darkened so they read on paper.
  Screens use the tokens instead of white-on-dark literals.
- **What is picked.** A selected card or row is a white card with an ochre border, like a marked page; a focused button
  takes a pale ochre wash.
- **Kept.** The topic chips keep their eight tones, the main battle menu its four coloured buttons (now with white
  labels set inside them), and the table screen its wooden host plate, dark speech box and chalkboard, which belong to
  the room rather than the book.

Not chosen: tidying the dark look (Dean's other options were that and a pixel-art frame).


## D-376: A notepad pause list opens the field guide at the page picked, and every menu uses one set of keys

Dean (2026-12-04) found that too many keyboard shortcuts were doing what menus should. He chose a plain pause list
that looks like a notepad: picking a line opens the field guide at that page, and the guide's tabs flip from there.
He didn't want a menu that opens at a fixed page and makes you tab to the one you want, because it is slow.

- **Keys.** Esc or Start opens the notepad (`MENU`). Enter, Space or gamepad South confirms. Esc or gamepad East goes
  back one level everywhere, and from a guide page returns to the notepad. Q and E, or the shoulder buttons, flip the
  guide's tabs (`TAB_PREVIOUS`, `TAB_NEXT`). Pages turn with A and D or the triggers, so the shoulders no longer do two
  jobs. The per-screen "done" keys (W, I, L, X) are gone, and so is the C key that switched the compendium's book.
- **The notepad** (`modes/pause-mode.nyx`) lists Team, Monsters, Words, Save, and Title screen or Quit. Each line says
  how many you have, and the cursor comes back to the line you last used.
- **The field guide** (`modes/guide.nyx`) keeps one page per tab, built once, so opening a page or flipping to it
  builds nothing new. A page asks for a tab change by naming it in `guideRequest` and closing itself; the mode below
  opens the page it names.
- **Shortcuts.** Tab and C still open the Team and Monsters pages from the world. No hint lists them.
- **Engine.** A Chaos button with `autofocus={1}` takes focus when nothing has focus, so the notepad opens with its
  remembered line focused.

Not chosen: a book that opens at its last page with tabs to reach the others, which Dean found slow.

## D-377: The engine eases Cosmos transitions and starts new nodes from `@starting-style`

Dean (2026-12-04) wanted the menus to feel nicer to open and use. The engine now plays Cosmos's `transition` and
`@starting-style`, which Cosmos already resolved:

- **What eases.** Opacity, the offsets (`top`, `left`, `right`, `bottom`, `inset`, in pixels) and the background, border
  and text colours, each over its transition's duration along `ease`, `linear`, `ease-in`, `ease-out` or
  `ease-in-out` (`engine/src/chaosui/Motion.nox`).
- **New nodes.** A node that appears with a `@starting-style` starts from it and eases to its style. A node without
  one appears as it is.
- **Following nodes.** Each node's motion is kept by its id from frame to frame, so a style change (focus moving to a
  row) eases from where the last change had reached. An offset moves the node and everything inside it; it doesn't
  change the layout around it.
- **Input never waits.** Animations only change how a frame is drawn. The collector's menus open in 0.12 to 0.18
  seconds, and the keys work from the first frame.

Not chosen: easing `transform: scale`, which would need scaled text; it can follow.

## D-378: Icons are illustrations, baked at up to 64 px and drawn on the paper

Dean (2026-12-04) moved the icons from 16 px pixel art (D-371) to an illustrated field-guide look, and supplied the
drawings as one atlas picture. It stays in the project files, with the script that slices it
(`collector-ui/illustrated-icons/tools/slice-icon-atlas.py`). The script finds each drawing against the picture's
background, cuts it out and writes a 128 px PNG into `games/collector/icons/` under the icon's existing name.

- **The bake.** A drawing bigger than 64 px is shrunk by the smallest whole number of times that fits, averaging
  colours by alpha so edges don't darken (`lantern:::icons:::ShrunkToFit`). The baked picture is 512 px wide.
- **The atlas.** Icons up to 32 px are pixel art and are still blown up 4 times with hard edges. Bigger ones go in at
  their own size, and the atlas's mip levels shrink them smoothly. Icons were already drawn in their own colours.
- **The collector.** A topic in a row or on a button is its drawing straight on the paper, 32 px, with no coloured
  pill; with its name (a detail pane) it is still a chip in the topic's colour. A compendium status is its drawing
  alone. `german/freizeit`, `item-gear` and `status-caught` keep their pixel icons until Dean has drawings for them.

Not chosen: keeping the coloured pills behind the drawings, which clashed with their own colours.

## D-379: The collector's text is set in Kalam, a handwritten face

Dean (2026-12-04) chose Kalam (Indian Type Foundry, SIL Open Font License 1.1) for the field guide's illustrated look.
`games/collector/assets/fonts/Kalam-Regular.ttf` replaces Fira Sans in the collector's `game.json`, with its licence
beside it as `Kalam-LICENSE.txt`, and the text-fit tests measure in it. It covers `ä ö ü ß`. The platformer keeps Fira
Sans. Only the regular weight is used, since the overlay draws one font.

## D-380: Ink outlines are drawn by the composite from depth, normals and a per-draw weight

Dean (2026-12-04): give the collector an illustrated field-guide look through the renderer, as one setting the collector
turns on and the platformer leaves off, built in four layers (ink outlines, inked shading, paper grain and hatching, a
colour grade). This is the first layer. Card `renderer-visuals/illustrated-field-guide-look`.

- The lines are drawn in the composite pass, not a pass of their own: it already reads the depth buffer, and the surface
  buffer the scene pass writes for reflections already holds every pixel's normal. With outlines on the scene pass stores
  the surface buffer even when reflections are off.
- Silhouettes come from the second difference of one over the distance along four lines through the pixel (more than 2%
  of the pixel's own value), which is zero on any flat surface however steeply it is seen, and is positive only on the
  near side of an edge. Creases come from a normal turn of more than 50 degrees between neighbours at about the same
  distance, at half the line width out.
- The per-draw line weight (`DrawItem.inkWeight`, Nyx `lantern:::world:::SetInkWeight`) travels in the scene texture's alpha,
  which opaque draws never blended. Translucent pipelines now keep the destination's alpha (source factor zero, destination
  one) so the weight behind glass survives. `MaterialUniforms.flags.y` is the weight and `flags.z` marks blending draws.
  `CompositeUniforms` grows by two vec4s to 496 bytes.
- The ink is laid over the picture after the colour grade, as a linear colour defaulting to the cutaway's brown ink, and
  never lightens what is under it, so night areas get a darker line instead of a brown one. Its width is in pixels at 720
  high, scaled with the picture, at least one pixel.
- Nyx: `lantern:::graphics:::SetInkOutlines(enabled, width, ink)`. The collector turns them on at width 1.25 and gives every
  part of a person or monster weight 2.
- Guide: `docs/ink-outlines.md`. Tests: `ink-outlines-follow-silhouettes-at-each-draw-s-weight`,
  `ink-outlines-match-their-screenshot`.

**Why:** the collector has no painted textures, so the line work has to come from the renderer, and a few texture reads in
a pass that already runs keep it well inside 60 fps. Not reviewed by Dean: the width, the thresholds, the darker line at
night and the weight-2 figures.


## D-381: Inked shading and pen hatching are drawn by the lit shader, banding each light separately

Dean (2026-12-04): build the remaining layers of the illustrated look in one go, to judge the whole before tuning. This is
layers two and three's shading half. Cards `inked-shading-flat-light-bands-and-warm-shadows` and
`paper-grain-and-pen-hatching-in-shadows` under `renderer-visuals/illustrated-field-guide-look`.

- Each light's share of a surface (cosine times shadow, and for a local light its falloff and cone) is rounded to one of
  `bands` steps with a soft edge of `softness` of a band (`BandedLight`), and its radiance is scaled so `EvaluateLight`
  gives that band. Rounding rather than flooring keeps the scene's overall brightness. The sun and each local light band
  separately, so lamps make rings. Ambient and sky light aren't banded.
- The shade is one minus the sum of the banded shares. The ambient and sky light move towards the shadow hue by
  `shadowWarmth` times the shade, keeping their brightness: only the hue counts.
- Hatching is drawn in world space on the plane a surface faces most, so it doesn't swim as the camera moves; one set
  below half light, a fainter crossing set in full shade, fading to an even tone where lines would be closer than about
  three pixels. Its ink never lightens the surface, as with the outlines.
- All of it sits in `RenderWorld.inkedShading` (`InkedShading`), off by default. `LightUniforms` grows by three vec4s to
  288 bytes, so every material shader is rebuilt. Nyx: `lantern:::graphics:::SetInkedShading(enabled, bands, softness,
  shadowTint, shadowWarmth)` and `SetPenHatching(strength, spacing, ink)`.
- Guide: `docs/inked-shading.md`. Tests: `inked-shading-bands-the-light-warms-and-hatches-the-shade`,
  `the-illustrated-look-matches-its-screenshot`.

**Why:** the lit shader is the only place that knows how much light each pixel gets, and world-space hatching has to be
drawn where the world position is. Not reviewed by Dean: three bands, the softness, the hue and warmth, the hatching
thresholds and spacing.

## D-382: Paper tones and grain are the composite's last steps, apart from the colour grade

Dean (2026-12-04), as D-381. Cards `field-guide-colour-grade` and `paper-grain-and-pen-hatching-in-shadows`.

- A split-tone grade (shadows, midtones and highlights each multiplied by a colour, weighted by the square root of luma)
  and an ink black point run after `ColorGrade` and before the ink outlines. Grain runs last, over the ink too, as paper
  shows through ink.
- They live in `PostSettings.paperTones` (`PaperTones`), not in `ColorGrade`, so `SetColorGrade` (which the collector calls
  for every area) leaves them alone. The defaults change nothing.
- Grain is value noise fixed to the screen, a fine layer and a coarser one stretched sideways like paper fibres, sized by
  the picture's height, a little stronger on light pixels.
- `CompositeUniforms` grows by four vec4s to 576 bytes. Nyx: `lantern:::graphics:::SetPaperTones(shadows, midtones,
  highlights, blackPoint, grain)`. The collector uses buff shadows, ochre middles, cream highlights, a dark brown black
  point and grain 0.5.
- Guide: `docs/paper-tones.md`. Tests: `paper-tones-tint-lift-and-grain-the-picture`,
  `the-illustrated-look-matches-its-screenshot`.

**Why:** the per-area grades stay a game's tool for each place's mood, and the paper look sits on top of all of them. Not
reviewed by Dean: the tone colours, the black point and the grain strength.

## D-383: The collector's illustrated look is drawn in black ink

Dean (2026-12-04), after comparing all four layers in brown and in black: "the black looks way better". Card
`renderer-visuals/illustrated-field-guide-look`.

- The collector's outlines and hatching use ink `"030303"`, its shadows are neutral (shadow warmth 0) and its paper tones
  neutral with a faint cream in the highlights and a black black point. Grain stays at 0.5.
- The cutaway's edge matches: new Nyx `lantern:::camera:::SetCutawayInk(ink, paper)` sets `Cutaway.ink` and
  `Cutaway.paper`, and the collector sets black ink on near-white paper (`"F5F2EB"`). It lasts until set again; `LookAt`
  doesn't clear it.
- The engine's defaults (brown ink, cream paper) don't change, so the platformer and the reference screenshots are as before.

**Why:** Dean's choice; black is what you write in. Not reviewed by Dean: the paper colour of the cutaway's wash.

## D-384: Walking shows only the world and what E does here

Dean (2026-12-04): "finish everything that was started", the world screen slice of the collector UX plan. Card
`menus-instead-of-shortcuts/.../world-screen-shows-only-what-you-can-do`.

- The controls bar is gone. A **first-time tip** explains a control once per save, in the bottom-left corner for six
  seconds, one at a time: walking, E and the field guide on the first steps, Shift once the running shoes are in the bag,
  B once there is a bike, F once a word takes you places. The save remembers each as a flag (`tip:walk`, `tip:run`,
  `tip:bike`, `tip:travel`).
- The **area plate** shows for three seconds after arriving somewhere new, and the **counters** (team, coins, caught,
  badges) for three seconds after one changes. Both then fade over 0.6 s. They stay mounted while hidden, so the change
  is a class (`hud-faded`) that `hud.cosmos` eases.
- A slow frame counts as at most 0.1 s for these timers, so the first frame after loading an area doesn't use them up.
- Facing a ramp with a bike, the hint says "E  Get on the bike" and E does it. B stays as a quiet shortcut; the Bag page
  will offer the bike too.
- F stays as a quiet shortcut into travel until the Map page offers it.

**Why:** the plan's principle 3: show what the current task needs. Not reviewed by Dean: the timings and which tips
there are.

## D-385: The collector's music is layered stems chosen from the screen and the map, with generated placeholders

Dean (2026-12-04) approved layered audio and paper sounds for the field guide. Card
`collector-layered-audio-field-guide-sounds-and-area-ambience`.

- The engine generates 24 more placeholder sounds (`lantern:::synth`): a second world piece in seven stems, a two-stem
  battle piece, three stingers, five paper sounds and seven ambience beds. All stems are 8 seconds at 120 beats a
  minute, so every stem of a piece stays in step. Nothing recorded or licensed is in the repository; a WAV at
  `games/collector/assets/sounds/<name>.wav` replaces any of them.
- `games/collector/audio/SoundDirector` starts all nine music layers at once, silent, and moves each to a target picked
  from the screen, the battle, the area (haven or not), the map (indoors, dark) and whether an unbeaten trainer is within
  five tiles. The ambience comes from the map's weather and light, so no area or content file names a sound.
- `UiSound` plays the menu and paper sounds; focus moving between buttons on the same screen is a move blip, found by
  watching `lantern:::ui:::FocusedButton`, so no button needs its own handler.

**Why:** the engine already had layers, fades and buses; deriving the sound from what the content already says means
every area has sound now and the packs stay unchanged. Not reviewed by Dean: every placeholder's sound, the layer levels,
the five-tile alert distance, the half-volume duck for the guide, and which weather maps to which bed.

## D-386: A monster's actions are a menu on it, and the team page is short

> **Parked (audit 2026-12-06, D-573):** There is no team (D-527). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-04): "finish everything that was started", the team page slice of the collector UX plan. Card
`menus-instead-of-shortcuts/.../team-page-action-menu-and-summary`.

- **Enter on a monster opens its action menu**, a small notepad over the page titled with its name: Summary, Words,
  Items, What it learns, and Make lead (a party member that isn't first) or Bring along (someone waiting at the inn).
  The lines are buttons, as on the pause list, so the arrows, Enter and the mouse all work; Esc closes it. It reopens on
  the line picked last.
- **The page's right side is short:** health, experience and the words in use. **Summary** adds the description, attack
  and speed, the next word and evolution. Esc goes back from it to the page.
- Enter no longer makes a monster lead straight away. W, I and L stay as quiet shortcuts to Words, Items and What it
  learns, and the hints list only Enter, A/D when there are pages, and Esc.
- The header's seen, caught, words and badges stay until the Player page takes them (the Map and Player slice).

**Why:** the plan's principles 2 and 3: actions live in a menu on the thing you picked, and details sit a step away.
Not reviewed by Dean: the menu sitting in the middle of the page rather than beside the card.

## D-387: The bag is a page of the field guide, and asks who an item is for

Dean (2026-12-04): "finish everything that was started", the Bag slice of the collector UX plan. Card
`menus-instead-of-shortcuts/.../bag-page-with-who-for`.

- The field guide's tabs are Team, Bag, Monsters, Words, and the pause list has a Bag line after Team.
- The page lists everything carried, pocket by pocket (Food, Boosts, Scrolls, Nets, Gear), with the item under the
  cursor on the right: its pocket, how many, its description and what Enter does with it.
- **Enter on food, a boost or a scroll asks "who for?"**: a small notepad (the team page's action menu, now
  `action-menu.chaos`) lists the team with their health, and the monster picked gets the item, with the same rules as
  the team page's Items. Enter on the bike gets on or off it; on a net or the running shoes it says how they're used.
- The battle keeps its own Bag menu for now. Making it the same page is its own card.

**Why:** the plan's principle 2: you have an apple, who needs it. Not reviewed by Dean: the pocket names and order.

## D-388: The compendium scrolls, folds what isn't met, and has one Filter button

Dean (2026-12-04): "finish everything that was started", the compendium slice of the collector UX plan. Card
`menus-instead-of-shortcuts/.../compendium-filter-button-and-collapsed-unseen`.

- **The list scrolls** instead of paging. Only the entries near the cursor are built (up to 60, in steps of 20), so the
  words book, with thousands of entries, opens as fast as a short list. Left and right (A and D) jump ten entries.
- **A run of entries not met yet is one row**: "No. 014–022 ??? not seen yet" for monsters, "??? 278 words not met yet"
  for words. Its detail says how many there are and where to look.
- **The position shows once**, at the top right: "12 of 29", counting rows.
- **One Filter button** above the list says what is filtered ("Filter: Caught, Essen", or "none"). Up from the first
  entry reaches it, Enter opens the panel of filter chips under it, and the panel's last chip is Search: Enter on it
  starts typing, and Esc goes back to the panel. X and S stay as quiet shortcuts.
- The hints are Up/Down and Esc, or Enter and Esc on the Filter button.

**Why:** the plan's principle 3 and its speed rules. Not reviewed by Dean: the window size and folding the words book's
unknown words as well as the monsters.

## D-389: Large UI drawings are pictures, loaded when drawn, not icons

Dean (2026-12-04) wants monster entries in the compendium drawn as field sketches. Card
`illustrated-icons/the-field-guide-draws-its-monsters-and-its-map/engine-draws-baked-pictures-in-the-ui`.

- A game's `pictures/` folder bakes into `assets/pictures/` and `pictures.json` (keyed, cropped, at most 256 px), and
  the game reads only the bake. `pictures/generated/` holds stand-ins that a drawing of the same name replaces.
- An `<icon>` the atlas doesn't have draws the picture of that name, so no new Chaos element was needed. The overlay
  draws each picture as a run with its own texture between the atlas's runs; the engine uploads a picture the first
  time it's drawn and keeps at most 24.
- `name@ink` and `name@outline` draw a picture's ink lines or a dotted outline, made on the CPU when it loads, so one
  drawing serves every stage of a compendium entry.

**Why:** 177 sketches at 256 px don't fit the font atlas, and the guide must open in one frame (the speed rules), so a
picture loads only when shown. Not reviewed by Dean: the suffix spelling, the 24-picture limit, the 256 px size.

## D-390: PNGs the engine writes are compressed

The PNG writer stored rows raw, so a 1280x720 capture was 3.5 MB and 177 sketches would have added 600 MB. It now picks
a filter per row (None, Sub, Up or Paeth, by the smallest sum) and compresses with DEFLATE's fixed Huffman code and
LZ77 matches over a 32 KiB window (`engine/src/renderer/Deflate.nox`). A sketch is now about 35 KB and the collector's
`icons.png` 250 KB.

**Why:** baked pictures and stand-ins are committed. Not reviewed by Dean.

## D-391: Stand-in monster sketches are the monsters' own figures, drawn in the inked look

> **Parked (audit 2026-12-06, D-573):** There is no team (D-527). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Card `bake-a-field-sketch-for-every-monster`. Dean draws the final sketches himself; until then each monster's sketch is
its in-game figure (`Figures:::Monster`, from its `look`) rendered by the sketch studio (`COLLECTOR_SHOWCASE=sketches`,
`mist run collector-sketches`) in the collector's black-ink look, three-quarter view facing left, against a flat green
the bake keys out. The compendium shows a dotted outline before a monster is seen, its ink lines once seen (`@ink`) and
the whole sketch once caught.

**Why:** every monster gets a sketch on day one that matches what the player met, and a hand drawing replaces it with
no code change. Not reviewed by Dean: the camera angle, the stage styles (outline, ink, colour), and showing the
outline of a monster not yet seen.

## D-392: The field guide gets a Map page and a Player page

Dean (2026-12-04): "finish everything that was started", the Map and Player slice of the collector UX plan. Card
`menus-instead-of-shortcuts/.../map-and-player-pages`.

- **Two more tabs**, after the compendium's two books: Team, Bag, Monsters, Words, Map, Player. The pause list gets a
  line for each, before Save and Leave.
- **The map** lists where you are first, then every place a travel word can take you that you have been to, grouped
  by region. The place under the cursor is described on the right. Once you know the travel word, Enter travels there:
  the guide and the pause list both close and you arrive. Without the word, indoors, or on where you are, it says why
  not. F still opens the quick travel list from the walk.
- **The player's card** lists badges, monsters seen and caught, words known and met, coins and time played, with the
  badges won beside them. The team page's header line of counts is gone; the team page now shows "Your team" or
  "Waiting at the inn" under the tabs instead.
- Showcases `map` and `player`, and `COLLECTOR_AREAS` unlocks areas for a screenshot or a test.

**Why:** the plan's principle 1 (one place to look for each thing) and principle 2 (things you can do, not keys). Not
reviewed by Dean: the facts on the card and the crown for "you are here".

## D-393: Anything drawn over the world sits on paper

Dean (2026-12-04): "finish everything that was started", the paper backing card of the illustrated icons story. Card
`illustrated-icons/.../paper-backing-for-icons-over-the-world`.

- The HUD's counters and the walk's controls tip are solid paper now, with the area plate's binding edge and shadow,
  instead of see-through cream, so an icon's cut-out edge never shows the scene through it.
- The word table's key hints, which were bare text over the room, sit on a small paper tag (`.paper-tag` in
  global.cosmos), the class to use for anything else that ends up straight over the world.
- The battle's icons already sat on its paper cards and needed nothing.

**Why:** the illustrated look (D-383): ink drawings belong on paper. Not reviewed by Dean.

## D-394: The pause list and the guide tabs show a drawing beside each name

Dean (2026-12-04): "finish everything that was started", the menu icons card of the illustrated icons story. Card
`illustrated-icons/.../icons-for-menus-and-guide-tabs`.

- Each pause list line has a drawing before its name, from `GuideTab:::Icon`: Team the crown, Bag the first-aid kit,
  Monsters the net, Words the scroll, Player the medal. They come from the atlas Dean already drew; nothing new was
  drawn. Along the guide's tabs only the open one wears its drawing: six would not fit a 1024 wide window.
- Map, Save and Quit have no drawing yet and keep a blank space on the pause list, so the names still line up. They
  wait for Dean's drawings, as do a bag for the Bag tab and a redrawn net.
- The bag's pockets needed nothing: each row already shows its pocket's drawing.

**Why:** the plan's icon pass, so a page can be found by its picture. Not reviewed by Dean: which drawing stands for
each page.

## D-396: The Map page is a journey map drawn from the areas' exits

Dean (2026-12-04) picked a journey map of towns and routes over area floor plans, for the field guide's Map page
(the plan in project files `collector-ui/field-sketches-and-map/plan.md`). It replaces D-392's list of places, keeping
its travel.

- **Where places sit** lives in the pack: `world-map.calamus` (`@type WorldMap`) places each outdoor area in the pixels
  of a 2048 by 1152 drawing, the size of a background Dean may draw. `games/collector/tools/lay-out-world-map.py` wrote
  the first layout from the exits (an exit on an area's east edge puts its neighbour east), relaxed so places don't
  crowd, spread to fill the page and kept 110 pixels apart; after that the file is edited by hand. Rooms aren't placed:
  they show as the town they open off. The content check holds every outdoor area to being placed once.
- **What's drawn** fills in as you travel: a place you've been to gets its mark (a town icon, a ring for a route, a dark
  square for a cave) and a watercolour wash in its region's colour; a route between two such places is inked solid, and
  a route on to somewhere not reached is dashed to a faint unnamed mark. The rest is blank paper. Towns are named; a
  route or cave only under the cursor, so a late game's map stays readable. A red pin marks where you are.
- **Moving and travelling**: the arrows move to the nearest drawn place in that direction. Once you know a travel word,
  the towns it can land in are numbered; Enter on one, or its number, travels and closes the guide, and anywhere else it
  says why not. F opens the same map from the walk, titled "Where to?", in place of the old list (travel-mode.nyx is
  gone).
- **Routes are turned frames**: the engine gained `turn` on a `<frame>` (its background drawn turned about its centre),
  so a route is a few bars rather than a run of dots. Each route bends a little at its middle, as if drawn by hand.

**Why:** it reads as the notebook the rest of the guide is, shows how the world fits together, and needs no art to work.
Dean's background drawing and map marks can replace the plain paper and icons later. Not reviewed by Dean: the layout
itself, the wash colours, and naming routes only under the cursor.

## D-395: Every screen opens, and every focus moves, with a short ease

Dean (2026-12-04): "finish everything that was started"; he wants animations around the menus so they feel nicer, kept
short, and input never waits for them.

- The pause list, the field guide's panel and the action menu already slid and faded in. Now the dialog box rises in
  from the bottom, and the battle and the title screen fade in.
- Focus eases between choice buttons, team cards, compendium rows, word tiles, save slots, title buttons and guide tabs,
  as it already did on the pause list and in the bag.
- Every ease is 0.1 to 0.14 seconds and only changes how things look: the engine eases the style while the mode has
  already acted on the key, so nothing waits for an animation.

**Why:** Dean's note on the menu shape (Hogwarts Legacy's menu felt slow because of its load and transition). Not
reviewed by Dean: the lengths.

## D-397: The battle and the table say each thing once

> **Parked (audit 2026-12-06, D-573):** There are no battles; talks happen in the world (D-486, D-519). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-04): "finish everything that was started", the battle and dialog tidy of the collector UX plan. Card
`menus-instead-of-shortcuts/.../battle-and-dialog-tidy`.

- **Moves:** each button shows the word and its topic drawing. What a move does (Pow, an effect, its word level) shows
  for the focused move only, in the line under "Which move?": "fotografieren: Pow 11". On the bonus word it also says
  why it is special. Before anything is focused the line names the bonus word, as before.
- **No hint line in a battle** while choosing. The Back button stays as the visible way out, and Esc does the same.
  The word table keeps its hints, on their paper tag.
- **The table names its host once**, on the speech box's plate. The top banner holds only the round and the misses.
  During the lesson the plate reads "Besucher · Satzbau: Hauptsätze", and a page that starts with the host's name loses
  it.
- **After six dialog pages** in a session, "Enter continue" becomes a small blinking arrow at the bottom right of the
  box.
- The battle's Bag stays its own menu for now (card `battle-bag-uses-the-bag-page`).

**Why:** the plan's principle 4 (say each thing once, where you are looking). Not reviewed by Dean: six pages, and the
arrow glyph.

## D-398: The cutaway opens only while something marked hides the player, and fades in and out

Dean (2026-12-04): the cutaway was always on. With the player in the open on grass, a large inked hole was cut into the
building beside them. He wants it only when geometry obstructs the player, fading in from there.

- The cone cut everything marked within 2 m of the line to the chest, whether or not anything hid the player, so a wall
  beside them was cut. The shape of the hole stays as D-373 made it; what changes is when it opens.
- Each frame, after the draws are extracted, the game host checks three sight lines from the camera (to the chest, just
  above the feet and the head) against every marked draw's mesh bounds, in the mesh's own space. A crossing counts only
  above the floor height and short of `stopBeforeFocus`, where the cut can't reach anyway. Bounds come from a new
  `RenderBackend.MeshBounds`.
- `Cutaway.opening` moves towards 1 while a line is blocked and towards 0 once none is, over `fadeSeconds` (0.3 s), and
  the shader's strength is the game's strength times `opening` eased with a smoothstep (`Cutaway.OpenStrength`). The hole
  grows and shrinks like an iris; no shader change.
- `SetCutawayFocus` keeps its signature: the game's strength is now the most the hole may open. The collector's follow
  camera is unchanged.
- Guide: `docs/cutaway.md`. Test: `the-cutaway-opens-only-while-something-hides-the-focus`.

**Why:** a hole where nothing is in the way is noise, and cuts the town for no reason. Box bounds are cheap and exact for
the collector's cubes; a roof or tree canopy's box is a little larger than its shape, so the hole may open a moment early
at its edge. Not reviewed by Dean: the three sight lines, the 0.3 s fade, and fading by the iris rather than by alpha.

## D-399: Four word tiles sit two by two

Dean (2026-12-04): with four choices the table screen laid three tiles in a row and the fourth centred under them, so
right from tile 1 went to tile 4, whose centre was nearer than tile 2's. He asked for a 2x2 grid.

- The tile tray takes its columns from the choice count: two when there are four, three otherwise, as before
  (`CollectorUiModel.TableTilesPerRow` and `TablePosition`). Tile numbers still run along each row, so 1 and 2 are on
  top and 3 and 4 below them.
- The arrow keys are unchanged: the engine moves focus to the nearest button that way, which the grid now makes the
  one beside or under it.
- Test: `four-word-tiles-sit-in-a-two-by-two-grid`.

**Why:** a grid the eye reads the same way the keys move. Not reviewed by Dean: other counts (five, seven) keep rows of
three with a centred short last row.

## D-400: Choices that change the game ask first

Dean (2026-12-04): "are you sure" prompts for things that need them, such as choosing the first monster, doing lessons
and saving, so the player has some choice in what they do. Card
`menus-instead-of-shortcuts/ask-before-choices-that-change-the-game-a-partner-a-lesson-saving`.

- **A dialog that takes a monster or starts a challenge asks** after its last page, in the same box: "Take Brotling as
  your partner?" (a starter, whose once flag is `starter-chosen`), "Take X with you?" (any other monster), or "Start
  Gegenteile now?", with the yes and "Not yet" as two buttons in place of the page number. Enter takes the focused
  button, which starts on the yes, so a player pressing Enter through the dialog goes ahead as before. Not yet, or Esc,
  closes the dialog with nothing run and its once flag unset, so the player can come back and choose.
- **Battles the game adds itself don't ask**: a trainer who spots the player still challenges them.
- **The pause list's Save and Title screen (or Quit) ask**: the notepad turns into "Save now" (or "Save and go to the
  title screen") and "Not yet". Esc goes back to the list, on the line picked. Its lines are keyed by what they do, so
  the keyboard lands on the right one each way.
- **Not asked:** shops (each buy is one press per item with its price shown), healing, and gifts of items or coins.
- Test: `choices-that-change-the-game-ask-first`.

**Why:** a starter is for the whole game, and a lesson is a commitment of a few minutes; the player should get to say
no. Not reviewed by Dean: yes focused first, and the list of what asks.

## D-401: Each move button shows its word level as a chip

Dean (2026-12-04): put the level in a chip next to the type icon, with MAX for the max level, so it's easy to see which
words need attention. Card `menus-instead-of-shortcuts/each-move-button-shows-its-word-level-in-a-chip-beside-the-topic-drawing-max-when-mastered`.

- `BattleChoice` and `ChoiceView` get a `level`: "Lv 1", "Lv 2" or "MAX" (word level 3, `Growth:::MAXIMUM_WORD_LEVEL`).
  The move button draws it as a small chip just left of the topic drawing: muted while the word is still being learnt,
  white on the mastered-word green once it is MAX, the same green the dialog uses for a learnt word.
- The level leaves the focused move's line ("süß: Pow 7"), so it is said once (D-397).
- A battle that doesn't check words (no word levels) shows no chip.

**Why:** a glance at the four buttons shows which words still need practice. Not reviewed by Dean: Lv 1 shown on every
fresh word, and the green for MAX.

## D-402: Time played counts only real play

Dean (2026-12-04): track time played on the save, to see how long the game takes to get through. The save already kept
`playSeconds`, and the Player page and the title menu's save slots already show it. What it counted was every frame
while a slot was played, so a paused game, a sleeping laptop or the game left running all added to it.

- A frame counts unless the pause list or the title menu is showing, and at most 0.25 s of it counts, so a hitch or a
  window that slept doesn't add minutes.
- The clock stops once nobody has touched the controls for 60 s (`InputSettings:::AnyUsed`: moving, or holding any of
  the game's buttons), and starts again at the next press. Reading a long page within the minute still counts.
- Test: `time-played-counts-only-play`.

**Why:** the number is for judging how long the game takes, so it should be time spent playing. Not reviewed by Dean:
the 60 s idle limit, and the field guide (team, words, map) counting as play.

## D-403: The pack's onboarding is a schedule of introductions

> **Superseded (audit 2026-12-06, D-573):** The home town teaches through English talks and the bedroom desk (D-520, D-541, D-543). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-04): region 1 dumped everything on the player at once. Spread the mechanics and explanations over the
first regions, assume zero German, and make region 1 very hand-holding; more minigames will come later, so gating has to
be data. Plan: `games/collector/docs/onboarding-design.md`. Epic `collector-onboarding-teach-before-you-test`.

- An Introduction file (`contract/introduction.nyx`, the German pack's `introductions/`) is one idea taught once. It
  lists the keys it opens: `question:<kind>`, `shape:<name>` and `feature:<name>`.
- A key is closed while some introduction lists it and none listing it is open. A key no introduction lists is always
  open, so a pack with no introductions plays as before.
- An introduction opens with the flag `introduced:<id>`: a teacher's dialog effect `introduce` (its card's pages follow
  the teacher's own lines), or on its own when `automatic` and its `opensWhen` holds; then its card shows the next time
  the player is walking.
- Saves from before the schedule open every introduction when loaded, so nobody is sent back to region 1's lessons.
- Battle and minigame seeds count only played flags (`PlayedFlagCount`), so opening introductions never moves a
  battle's dice.

**Why:** the teacher and the moment decide when an idea arrives, and the pack decides what it is; new minigames slot in
by naming a shape. Not reviewed by Dean: the key prefixes and the toast wording.

## D-404: A word's first uses carry their answer, then a tip, then nothing

Same request. A move's question shows its answer ("Tip: ...") while the move's word has never been mastered, a rule tip
(such as the verb ending) until the word reaches level 2, and nothing after. Questions only ask kinds that are open.
Until "sentence-meaning" opens, the opponent's word is a plain meaning question.

**Why:** the player can answer correctly from the very first battle and learns by reading the answer. Not reviewed by
Dean: level 2 as the point the tip fades.

## D-405: Minigames have shapes, and region 1 plays only the simplest

> **Superseded (audit 2026-12-06, D-573):** The home town teaches through English talks and the bedroom desk (D-520, D-541, D-543). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-04): keep every idea simple at the start, repurpose the minigames that don't fit, have A1.1 done by
Dunkelwald, and let harder grammar bring new shapes of minigame in later regions. He clarified that the field-skill
areas and German-only wanderers stay as rewards for coming back; only region 1's word practice stops mattering.

- A sentence table's round, a sort's item and a quiz's question may name a `shape`; it plays only once its shape is
  open. A minigame with nothing open says "Nothing here uses what you have learned yet."
- Region 1 by area: Ahornbach greetings and a practice battle that can't be lost; Feldweg short phrases; Lindenstadt
  articles, sein and haben, opposites; Wiesenpfad subject-verb-object and nicht; Dunkelwald questions, bonus words,
  word effects and topics. Steinburg adds nothing new.
- Regions 2 and 3 open plural subjects, plurals, verb-second, accusative, possessives and perfekt, then comparing,
  commands, separable verbs, dative, modal verbs and adjective endings, each from a gym or school win.
- Region 1's sorts keep 12 early words, listed on the lesson page; its tables are hand-written for their shape.
- The German pack's post-pass `german_onboarding.py` (in the project's tools beside `generate_german_pack.py`) writes
  the introductions and the region 1 rewrite.

**Why:** a returning player finds nothing left to practise in region 1, so its minigames teach the first shape of each
idea and later regions grow them. Not reviewed by Dean: the exact areas each idea opens in, and the practice battle.

## D-406: The continue arrow comes after four page turns

Region 1's dialogs are now two or three pages, so D-397's six pages would keep "Enter continue" up into the third
conversation. Not reviewed by Dean: four.

## D-407: The Steam Deck build opens a 1280x800 window

**Decision:** `mist run package-collector-deck` also sets `LANTERN_WINDOW_SIZE=1280x800` in the collector's launcher, so
the game fills the Deck's 16:10 screen. A 1280x720 window is scaled by gamescope and letterboxed top and bottom. The
launcher sets it only when it isn't already set, so `LANTERN_WINDOW_SIZE=1280x720 ./collector.sh` brings the old size
back. The collector's screens were checked at 1280x800 in the text overflow audit.

The build made in a cloud session (Ubuntu 24.04) needs glibc 2.38; SteamOS 3.8 has 2.41. Not yet tried on a real Deck:
gamescope, Wayland, the Deck's own Vulkan driver and Steam Input's virtual gamepad.

**Why:** Dean (2026-12-04): "Can you please create a Linux build for me so I can try this on my Steam Deck?"

## D-408: The arrow keys walk in the collector

**Decision:** the collector's move action also takes the arrow keys, beside WASD, the left stick and the D-pad.

Started outside Steam, as from Konsole in Desktop Mode, a Steam Deck's controls reach the game through Steam's desktop
layout, which sends the D-pad and the left stick as arrow keys. The menus already took the arrows, so they moved, but
the player didn't walk. Started from Steam, Steam Input hands the game a gamepad and the D-pad and stick work as
gamepad input, as before. Nothing in the overworld used the arrows for anything else.

**Why:** Dean (2026-12-04), on the first Deck build: "I can move the menu with the stick, but I can't seem to move the
player character around with the stick or the D-pad. Ideally, it should work for both."

## D-409: `mist run deck` builds the Deck's folder in Docker on the Mac and copies it over SSH

**Decision:** `engine/tools/deploy-to-steam-deck.sh` (`mist run deck`) builds the collector's Linux folder in an x86-64
Ubuntu 24.04 container (`engine/tools/steam-deck/Dockerfile`) and streams it over SSH into `~/Games/` on the Deck.

- The container copies the checkout into its own workspace, leaving out build folders, `mist_packages/`, saves and
  `mist.local.json`, so the Mac's own builds are untouched. It then runs `cloud-bootstrap.sh` and
  `mist run package-collector-deck`.
- Its tools and Mist cache live in the `lantern-steam-deck-home` volume, with a Mist cache of its own
  (`MIST_CACHE_DIR`), so cached cloud builds of SDL aren't reused.
- The image has the audio, Wayland, X11, libdecor, udev and D-Bus headers, so SDL is built with sound. The cloud image
  lacks the audio ones, so the earlier Deck builds were silent.
- `cloud-bootstrap.sh` takes `LANTERN_GITHUB_TOKEN`: git gets it through `GIT_CONFIG_*` environment variables and curl
  through a header, so it isn't written to disk. The deploy script takes it from `gh auth token`.
- Ubuntu 24.04 keeps the glibc floor at 2.38, under SteamOS 3.8's 2.41.

**Why:** Dean (2026-12-05) wanted "an easy way to push updates of the game to the Steam Deck, preferably with just like
a simple command", and chose one command on the Mac over a public GitHub release the Deck downloads, or building on the
Deck.

## D-410: The collector is called Lexifera

**Decision:** the creature collector is called **Lexifera**, in what a player sees and in the code. The title screen
and the window title (`game.json`) say Lexifera, with the pack's display name as the subtitle under it (the German pack
shows "Deutsch A1: Der Weg zum Meer"), so a later language pack is a sequel under the same name.

- The game moved from `games/collector` to `games/lexifera`, and every name followed: the `Lexifera` application class,
  `LexiferaGame`, `LexiferaUiModel`, the `Lexifera/` debug keys, the `LEXIFERA_*` settings (`LEXIFERA_PACK`,
  `LEXIFERA_SLOT`, `LEXIFERA_SHOWCASE` and the rest), `engine/tests/lexifera/` and its test support, and the Mist
  scripts `lexifera`, `lexifera-sketches` and `package-lexifera-deck`.
- Saves start over: slots are `lexifera-<pack>-<n>.json`, and the Linux and Deck launcher keeps them in
  `~/.local/share/lantern/lexifera/saves/`.
- The Linux and Deck folder is `lexifera-linux-x86_64/lexifera.sh`. `mist run deck` removes the old
  `collector-linux-x86_64` folder on the Deck and says so; the Steam shortcut has to be added again (docs/steam-deck.md).
- Card names on the board and earlier entries in this log keep the old name, as history.

**Why:** Dean (2026-12-05) chose Lexifera, Greek *lexis* (word) and Latin *fera* (wild beast), as a language-neutral
name so later packs can be sequels ("Lexifera: Der Weg zum Meer"), after turning down -mon names as too close to the
games the collector is like. Asked whether to rename the code too, he said "rename everything but don't be too worried
about losing saves", since only he plays it and is in the first area.

## D-411: On a gamepad, B confirms and A backs out

**Decision:** Lexifera's gamepad face buttons follow a Nintendo-style layout. The right button (East: B on a Steam Deck
or an Xbox pad) interacts, continues dialog and confirms in menus, as E and Enter do on the keyboard. The bottom button
(South: A) backs out of menus, as Escape does, and runs while held in the world, as Shift does. Start still opens the
pause list. The hints show B for E, Enter and Space, and A for Esc and Shift. The keyboard is unchanged.

This covers the game started from Steam, where Steam Input hands it a gamepad. Started outside Steam, Steam's desktop
layout sends A as Enter and B as Escape, so there A still confirms and B opens the pause list.

**Why:** Dean (2026-12-05), playing on the Deck: "b - opens start menu, should act as the E; a - works in menus as enter
would, this should be cancel in menus and run in the world".
## D-412: The memory vault builds each floor from the due words

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-04): a dungeon in the hub city that only spawns monsters for the words due for review, different every
time, 24 due words a floor with stairs down to fresh floors ("this place is intentionally a grind"), a missed word
drops a step, open from reaching Sternheim. Design in `games/lexifera/docs/archive/endgame-design.md`, Part 2; cards under
`collector-endgame`.

- **Generated content.** `game/memory-vault.nyx` builds each floor's area, tile map and challenges at run time and puts
  them in `ContentLibrary` (`PutGeneratedArea`, `PutGeneratedChallenge`), which looks there before the baked content.
  The vault's settings (`MemoryVault`) and its eight hand-drawn rooms (`RoomTemplate`) are baked content, written by
  the German pack's generator (`german_vault.py`); the game never reads Calamus.
- **Words.** A floor takes the lapsed due words first, then due words no floor of this visit offered, oldest due
  first, up to 24. With none left it is a practice floor from unmastered words. Words are grouped by topic, one to
  three per memory, three memories a room.
- **Layout.** A random walk on a 5 by 5 grid of rooms from the entry at the bottom, plus a loop on floors of seven rooms
  or more; the stairs go in the room furthest from the entry, then a chest room, a rest room every third floor, and
  battle rooms. Each room is a template turned or mirrored one of eight ways. The look follows the topic most of the
  floor's words belong to, and one of four lights (torches, crystals, lamps, glowing mushrooms) is picked per floor.
- **Memories** stand pale in the rooms and fight with lent words (`monster-battle`'s `memory`): a landed word passes its
  review (`Progress.LandLentWord`), a missed one drops a step and stays due as lapsed (`Progress.ReviewMissed`), and
  comes first on the next floor. The player's own moves do no damage and a memory can't be caught.
- **Defending isn't a review.** A memory's attack uses the lent words too, but answering its defence right lands
  nothing there: in the vault a word's review is passed or failed only by using it, so a missed word stays lapsed.
  Outside the vault, defending against one of your words still counts as practice.
- **Rewards.** Coins per memory (10 plus 4 per band), halved on a day's first three practice floors and none after; a
  chest a floor; a stamp once a day when nothing is due any more (7, 30 and 100 stamps give a Goldbrezel, a Meisternetz
  and a Sternennetz); a well in the first room that heals once a visit.
- **Saves.** Format 6 adds the lapsed words, the stamps, the visit count and the day's paid practice floors. A save made
  in the vault loads on a fresh first floor, since floors aren't saved.

**Why:** building from the progress keeps the vault content-neutral and always about the words due now. Not reviewed
by Dean: the eight room templates, the 15 topic looks and four lights, a lapsed word's next gap being its new step's
(not one day), the stamp needing a day with no due word left, the battle arena staying the usual meadow, and the void
past the vault's edge being black.

## D-413: A practice floor in the vault takes the words of jobs under way first

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-05): a job's words must be reviewable in the vault too, not only at the job's practice. Card
`collector-endgame.../job-words-come-back-in-the-vault-like-any-collected-word`.

- Job words already come back like any collected word: due reviews on a floor, and unmastered words on practice floors.
- A practice floor now fills from the unmastered words of every job taken and not yet finished (`Jobs:::WordsUnderWay`)
  first, shuffled, then from the other unmastered words, so a floor helps finish the jobs the player is on.
- Test: `a-practice-floor-puts-the-words-of-jobs-under-way-first`.

**Why:** the player took the job to learn those words, and finishing it pays. Not reviewed by Dean: job words taking the
whole floor when a job has 24 or more left.

## D-414: The player goes into the memory vault alone, with Fokus

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-05): the vault must not give experience, or a player could over-level the whole game; it should be its own
zone with its own rules, without the player's monsters. Feature
`collector-endgame.../the-vault-plays-by-its-own-rules`, story
`you-go-into-the-vault-alone-with-a-memory-companion-and-fokus`.

- A memory's battle uses the vault's own rule set (`MemoryVault.ruleSetId`, `memory-recall` in the German pack,
  `pack-rules/german/memory-recall.nyx`). The player's side is "You", with no monster: no experience, no health lost,
  no bag and no catching.
- Recall: the memory shows a word's English and the player picks the German (a noun with its article). Right passes
  its review once; wrong fails it once (`lentWordsMissed`), queues it again and costs one Fokus. The memory is won
  when every word is recalled, and pays its coins.
- Parry: between recalls the memory says a word and the player picks its meaning, its article, or its article in the
  accusative or dative. Wrong costs one Fokus; a parry decides no review.
- Fokus (`MemoryVaultSettings.fokus`, 10) is set on entering, carried from battle to battle (`BattleOutcome.fokusLeft`,
  `Progress.vaultFokus`, not saved), refilled by the well and the rest spring. At none the player wakes at the vault's
  exit in the library (`wokeLine`).
- "Step back" leaves a memory on a recall turn, as running did.
- Tests: `a-due-word-landed-in-the-vault-passes-its-review` (team experience unchanged, Fokus 10),
  `a-due-word-missed-in-the-vault-drops-a-step-and-comes-back`, `losing-all-fokus-in-the-vault-wakes-you-in-the-library`.

**Why:** the vault reviews words; leaving the team out keeps levels where the routes put them. Not reviewed by Dean:
Fokus 10, a parry every other turn, waking in the library rather than at the vault's first room, the old memory path in
`monster-battle.nyx` left in place until a cleanup.

## D-415: In the memory vault the player types the word, with an on-screen keyboard

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-05): typing a word teaches more than picking it, but controller players need a keyboard; a noun needs its
article, and in a sentence that wants the accusative or dative, the article in that case. Story
`type-the-word-to-attack-with-an-on-screen-keyboard-for-controllers`.

- A rule set can offer a choice of kind "typed": the battle screen shows the typing panel (`ui/typing-panel.chaos`)
  in place of buttons, and passes what was typed to `Apply` in `BattleChoice.typed`. `BattleSession.expectedTyped`
  is the perfect answer, for tests (debug `Battle/ExpectedTyped`, and `Battle/ExpectedTypedKeys` spelled for keys).
- A keyboard types with its own letters, Space, Backspace and Enter; Enter and Space mean only themselves there, even
  when a key of the on-screen keyboard has the focus. A controller moves over the on-screen keyboard with the D-pad,
  presses a key with B, erases with X and checks with Start. The mouse clicks keys.
- `memory-recall`: a recall is typed (the noun with its article). Case, spaces, and ae/oe/ue/ss for ä/ö/ü/ß don't
  count. The right noun with a wrong article or none, or one letter off in a word of four letters or more, is "almost":
  no Fokus lost, the review not failed, the right form shown, and the word comes round again. A parry that asks the
  article in the accusative or dative is typed; the meaning and plain-article parries stay picked.
- Fixed with it: `WordQuestions:::CaseArticle` marked the first option right whatever the noun's gender, so a die or
  das noun's case question in monster battles took den or dem.
- No automatic introduction opens in the vault (the "four words" one did).
- Tests: `a-word-almost-right-in-the-vault-costs-nothing-and-comes-round-again`, and the vault tests now type.

**Why:** recall is the bigger learning gain, and an almost-right answer is a spelling or gender slip worth showing, not
a lapse. Not reviewed by Dean: the near-miss rules, and that meaning parries stay picked.

## D-416: The memory vault pays keepsakes, spent at its own shop

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-05): the vault earns its own currency, and a shop there sells unique clothing, word packs and some
late-game monsters that start at level 1, fairly expensive. Story `the-vault-pays-its-own-currency-and-has-its-own-shop`.

- A memory pays keepsakes (`BattleOutcome.keepsakesDelta`, `Progress.keepsakes`, saved from format version 7), never
  coins: `MemoryVaultSettings.keepsakesPerMemory` and `keepsakesPerBand` replace the coin fields, at the same amounts.
- The vault's first room has a shopkeeper (`shopkeeper`, "Die Archivarin", on the room's first memory spot); talking to
  them says `shopLine` and opens `VaultShopMode` (dialog effect "vaultShop"), which sells `offers` for keepsakes.
- German offers: Wortrolle 80, Wortpaket 200 (a new item: eight words of a monster's topic), and Laternchen and
  Sanduhrling (1500), Kesseldrache (2500) and Uhrwerkdrache (3500) at level 1, monsters first met at level 70 or later.
  A monster can be bought once (flag `vault-bought:<id>`). A floor of due words pays about 100 to 150.
- Test: `the-vault-shop-sells-for-keepsakes-and-a-monster-only-once`; `a-due-word-landed-in-the-vault-passes-its-review`
  checks keepsakes are paid and coins aren't.

**Why:** the vault rewards coming back without feeding coins or levels into the main game. Not reviewed by Dean: the
currency's name, the prices, which monsters, and clothing waiting for the customisation epic.

## D-417: A memory regains its colour a strand at a time, and the old memory path goes

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Stories `memories-fade-in-strands-one-per-word` and the cleanup D-414 left open.

- `BattleSession.opponentRemembered` becomes `opponentFade` (0 to 1, `Figures:::Faded`). `memory-recall` draws a memory
  `REMEMBERED_FADE` times the share of its words still waiting, so it gets its colour back with each word recalled and
  is whole when cleared; its card reads "1 of 3 strands back".
- `monster-battle` no longer has a memory path (lent words, `memory` parameters, `Fighter.memoryWords`): the vault
  only plays `memory-recall`, now the default `MemoryVault.ruleSetId`, and `MemoryVault.Enter`/`Descend` no longer take
  the pack's battle rule set.
- The content check covers the vault shop's offers (an item or a monster that exists, with a price) and its rule set.

**Why:** the strands make progress through a memory visible in the scene, not only on the card; the dead path could
only mislead. Not reviewed by Dean: the fade curve.

## D-418: Clothing is pack content, owned and worn in the save

Dean (2026-12-05): build the wardrobe, so quests and the memory vault can give clothing as rewards. Epic
`lexifera-character-customisation-and-clothing`, feature `clothing-pieces-and-the-saved-wardrobe`.

- A piece of clothing is a `Garment` (`contract/garment.nyx`), one Calamus file each in a pack's `garments/`: its German
  name, article (or `plural` for a pair), English, slot (`hair`, `head`, `neck`, `top`, `legs`, `feet`), one colour with
  its German colour word, a stand-in `shape`, an `icon` for later art, and `starter`/`wornAtStart`.
- `Progress` keeps `wardrobe` (owned ids, in the order they came), `wardrobeSources` (where each came from) and `outfit`
  (slot to id). The save format goes to 8; an older save gets the pack's starter clothes and wears the `wornAtStart`
  ones (`Wardrobe:::DressNewcomer`), so every old save loads dressed as before.
- `game/wardrobe.nyx` holds the rules: hair, top and legs are never empty; a hat, scarf or shoes can come off.
  `Wardrobe:::ColourPhrase` says a piece's colour with the right ending ("eine grüne Mütze", "grüne Stiefel").
- The German pack has 19 pieces: four hair colours, a red T-shirt and blue trousers to start, and 13 to earn. They come
  from `german_wardrobe.py` in the project files, which the pack generator runs last.
- Tests: `an-older-save-wears-the-clothes-the-player-set-out-in`,
  `the-wardrobe-puts-clothes-on-and-the-save-keeps-them`.

**Why:** clothing is a reward that feeds nothing back into battles, and naming it in German teaches articles, plurals
and adjective endings for free. Not reviewed by Dean: no stats on clothing, one colour per piece (a dye shop later),
and the starter set.

## D-419: The wardrobe is a page of the field guide

Feature `wardrobe-page-in-the-field-guide`.

- `WardrobeMode` is the guide's seventh tab, after the others, and a line in the Esc pause list ("N pieces"). It reads
  only the progress and the library, so it opens at once.
- The left column lists the pieces slot by slot, each with a colour swatch, its article and a "worn" mark; the right
  pane shows the piece with its article in its gender's colour (der blue, die red, das green, plural purple), the
  colour phrase, the English, where it came from and what Enter does. Enter puts a piece on or takes it off.
- The player's figure is dressed again when the page closes, so trying things on costs nothing while it is open.
- Seven tabs fit at 1024 wide with the guide tabs' gap at 4px and their padding trimmed.

**Why:** the field guide is where the player already looks at what they have. Not reviewed by Dean: the article
colours, and the tab's place and missing icon until he draws one.

## D-420: The player's figure is built from the outfit, with stand-in shapes

Feature `clothes-show-on-the-player-in-the-world`.

- `Figures:::DressedPerson` builds a person from an `OutfitLook` (one shape and colour per slot), and `GridWalker`
  builds the player's body from it under the shape group `player body`. `GridWalker.Dress` rebuilds it only when the
  look changed (`Figures:::LookKey`). The bike keeps its seated height.
- Stand-ins per slot: beanie, cap, sun hat, feathered hat; scarf; shirt, jacket, coat; trousers, shorts, skirt;
  trainers, boots. A garment's `icon` is where an illustrated piece replaces its stand-in, one at a time.
- `LEXIFERA_SHOWCASE=outfits` (`OutfitStudioMode`) shows a lookbook of outfits side by side on plain paper, for
  comparing stand-ins now and Dean's art later.

**Why:** the figures are still made of shapes, so the clothes are too, sized to read from the world camera. Not
reviewed by Dean: the shapes and their proportions.

## D-421: Jobs, dialogs and the vault shop give clothing

Feature `quests-and-the-vault-shop-hand-out-clothing`.

- A job's reward has `garmentId`; seven German jobs give a piece when mastered (Familienfest a green beanie,
  Bauernhof a yellow sun hat, Schneiderei a white shirt, Hafen a yellow fisher's jacket, Markt a blue cap, Sterne a grey
  jumper, Bahnhof white trainers). A dialog effect `giveGarment` (`itemId`) gives one too.
- The vault shop sells garments (offer `kind` "garment"), once each: a purple scarf 300, black boots 450 and a brown
  coat 600 keepsakes. The shop shows five offers a page, with "More" to turn it.
- `LexiferaGame.GiveGarment` gives a piece once, marks its name as a word met, and shows "New clothes: …".
- The content check lists a reward, effect or offer naming a garment that doesn't exist, and a garment that breaks the
  contract's rules.
- Test: `a-job-and-the-vault-shop-give-clothes`.

**Why:** clothing rewards give the jobs and the vault something to earn that is not power. Not reviewed by Dean:
which pieces are quest-only and which the vault sells, and the prices.

## D-422: Shops list their wares beside a picture of the one picked

Dean (2026-12-05, on the vault shop's screenshot): a list on the left and an image and description on the right would
be better. Story `shops-list-their-wares-beside-a-picture-and-description`.

- The town shops (`ShopMode`) and the memory vault's shop (`VaultShopMode`) draw one screen, `ui/shop-screen.chaos`, in
  the field guide's look: the keeper's name and the player's money at the top, the wares on the left in a scrolling
  list with their prices, and the one under the cursor on the right. The right side shows a picture, its name, what it
  is, the player's count or what it means, its description, its price, what Enter does, and the shopkeeper's last line.
- The picture is the item's icon, a monster's field sketch (ink until caught, then its colours), or a garment's own
  drawing once it has one and its colour until then.
- The vault groups its offers into Items, Clothes and Monsters. A piece of clothing already owned reads "yours" and a
  monster that has gone with the player reads "gone". The pages and "More" go. A town shop is no longer cut off at six
  items.
- Up and Down choose, Enter buys and Esc leaves, as on the field guide's pages. The number keys and buttons go with
  the old layout.
- The notice board keeps the battle screen's buttons, as its own `Screen:::Board` ("board" in the debug values), so
  "shop" now means only a shop.
- Shared code: `modes/shop-page.nyx` (`ShopPage`). `Wardrobe:::SwatchClass` moved out of the wardrobe page so the shop
  can colour garments.
- Tests: `the-vault-shop-sells-for-keepsakes-and-a-monster-only-once` and `a-job-and-the-vault-shop-give-clothes` walk
  the list, and the notice board tests wait for "board".

**Why:** a shop is where the player decides what to spend on, so seeing what a thing is before buying it matters more
than buying it in one key press. Not reviewed by Dean: dropping the number keys and mouse buttons, and the ink sketch
for monsters not caught yet.

## D-423: Every item, piece of clothing and menu line has its own drawing

Dean (2026-12-05) drew three sheets after the list of everything that needed an image: the 23 bag items, the 19 pieces
of clothing, and 34 menu, map and key drawings. Task `every-bag-item-has-its-own-drawing`, story
`icons-for-each-piece-from-the-illustrated-atlas`, task `icons-for-menus-and-guide-tabs`.

- `Item` gets an `icon` field like `Garment`'s: the atlas name of its own drawing (`items/netz` is
  `games/lexifera/icons/items/netz.png`), and "" keeps its pocket's (`item-catch`). `BagMode:::ItemIcon` picks it, and
  the bag, the town shops, the vault shop and the team screen's items list all use it.
- Each garment names `garments/<id>`. The wardrobe's rows and detail draw it, and keep the colour swatch for a piece
  with no drawing. The figure in the world still wears the stand-in shapes.
- The guide tabs and pause lines are `tab-<id>`; Save and Quit are `menu-save` and `menu-leave`. The HUD's net and bike
  chips are `hud-nets` and `hud-bike`. The player card's Words known, Words met and Played lines get `words-known`,
  `words-met` and `play-time`.
- The journey map names `routeIcon`, `caveIcon` and `pinIcon` beside `townIcon`. A visited route or cave is drawn 24
  points across with its drawing, and the pin stands over the place the player is in.
- Key hints draw a key with a drawing (`UiLook:::KeyIcon`: Enter, Shift, Tab, X, Z, C) as that drawing; Esc and the rest
  keep their boxed names.
- Baked but not drawn anywhere yet: `keepsake`, `stamp`, `fokus`, `job-board`, `shop` and the six `slot-*` drawings.
- The sheets were cut with `lexifera-art/image-list/tools/cut-icon-sheet.py` in the project files (alpha mask, pieces
  found as connected shapes, 128 px squares). The pack generator's `calamus_writer` adds `icon` to an item or garment
  whose drawing exists.

**Why:** every net, food and scroll looked the same as the others in its pocket. Not reviewed by Dean: the map's mark
sizes, the pin's place, and key caps mixing drawings with boxed names.

## D-424: A job can need solving: questions about its reading, or someone to find

Dean (2026-12-05) wants the late game to lead by reading, not markers, and quests that are more than a stack of words:
mysteries, a timetable, a reporter, letters. Story `job-tasks-a-reading-and-questions-a-job-must-be-solved-with-d-424`,
story `spur-jobs-a-reading-points-to-someone-in-the-world-who-solves-the-job`.

- `Job` gets `kind` (shown on the board as `kind: title`), `reading` (pages read with Read it), `tasks` (`JobTask`: a
  prompt, choices, the answer, why, and the job words a right answer lands) and `solvedInWorld`.
- A job with tasks or `solvedInWorld` needs solving, kept as `job:solved:<id>`. It pays only once solved.
- Its practice asks the tasks first, their choices mixed, then its words. Every task answered right in one practice sets
  the flag; a right task lands each of its words.
- A `solvedInWorld` job is solved by a dialog that sets the flag: the reading names a person and a place in German, and
  talking to them there solves it. Nothing on the map points to them.
- The content check wants a reading on a job that needs solving, tasks with a prompt, two choices or more, an answer in
  range and only the job's own words, and a dialog that sets the flag of every `solvedInWorld` job.

**Why:** the reading is the puzzle, so understanding German is what moves the quest on. Not reviewed by Dean: that a
practice with one wrong task must be played again whole.

## D-425: Lexicon words master at 5 landings, and a setting turns it

Dean (2026-12-05, decision card) chose 5 landings for a lexicon word (learnset words stay at 8), and asked for a
setting to turn it up or down. Story `lexicon-words-master-at-5-landings-with-a-setting-dean-2026-12-05`.

- `Growth:::LEXICON_MASTERY` is 5. A lexicon word reaches level 2 at two fifths of it and level 3 at it.
- The pause list gets a Mastery line (before Save): Enter cycles 3, 4, 5, 6, 8 and 10. It is kept in the save's
  settings as `masteryLandings`, and every monster's lexicon words follow it at once.
- Learnset words keep their 8 landings and are not touched by the setting.

**Why:** about 10,500 lexicon words at 8 landings was more than a player can finish; at 5, with jobs counting double, the
whole lexicon is in reach. Not reviewed by Dean: the choices offered and the line's place in the pause list.

## D-426: Keepsakes have their own bag pocket

Late jobs give unique things to keep: a return ticket, a postcard, a press card. An item of kind `keepsake` goes in a
Keepsakes pocket of the bag and can't be used ("A keepsake: yours to keep"). Gastheim's board (region 9) gives the first
three, beside two pieces of clothing (a white chef's apron and a blue conductor's cap).

**Why:** rewards should be unique and worth looking at again, not more coins. Not reviewed by Dean.

## D-427: Grammar that came too late is taught in regions 4 to 6

The 2026-12-05 audit of the German pack found grammar a usual course teaches by B1 arriving late or never: the full
Präteritum only in Sternheim's museum, indirect questions only in Sternheim, temporal clauses with no lesson, zu +
infinitive only as um ... zu, the order of time, manner and place only in region 10, and no n-Deklination. Dean asked
(2026-12-05) for the gaps to be fixed. Story `lessons-for-the-late-grammar-in-regions-4-to-6`.

- Region 4 (A2.2), Möwenhafen's school: Herr Ordnung's lesson on wann – warum – wie – wo, and Schüler Paul's six
  sentences to build in that order. Explained in English, as region 4's lessons are.
- Region 5 (B1.1), Weisenburg's school: Herr Damals (regular, irregular, mixed and modal Präteritum forms), Herr Versuch
  (zu + infinitive after verbs and phrases, where it is left out, and separable verbs) and Frau Kunde (the
  n-Deklination, with Herr → Herrn and Name → Namens). In the library, Märchenerzähler Jakob's fairy tale in six
  Präteritum sentences.
- Region 6 (B1.2), Hammerstadt's school: Frau Sobald (als, wenn, bevor, nachdem, während, seit, bis, sobald, and wann as
  a question word), Herr Ob (indirect questions with ob and question words) and Frau Lass (lassen in its meanings, and
  werden as a verb of its own). In the Werkhalle, Vorarbeiterin Greta's five sentences with temporal clauses.
- Every lesson has twelve gap-fill questions with four written choices and a grammar tag of its own, so the choice
  padder adds nothing to them. German with English in brackets, as in regions 5 and 6.
- New people stand on the free side spots of the existing rooms; no map is redrawn and no id changes, so old saves load.
  Sternheim's Präteritum and indirect-question lessons stay as later reviews.
- Written by `german_grammar_gaps.py` in the project files' `collector/tools`, hooked into `german_maps.all_maps` after
  `german_density`.

**Why:** these are A2 and B1 topics, and the late regions' German leans on them (every story and newspaper is in the
Präteritum). Not reviewed by Dean: which region each topic sits in, the teachers' names, and leaving Präteritum forms off
lexicon verbs, which would need a new pack field (left on the feature).

## D-428: Lexicon words get example sentences, most common first, asked with a gap

Dean (2026-12-05) asked to fix the gaps the German content audit found; only about 40 of the 10,562 lexicon words had an
example. Feature `example-sentences-for-the-most-common-lexicon-words`, stories
`example-sentences-reach-every-place-a-word-is-shown-or-asked` and `examples-for-the-most-common-words-ranks-1-to-1-500`.

- Examples are written by hand in the generator's `lexicon/examples/band-NN.txt` (project files `collector/tools`),
  one line per word: `id | German with the word's form in [brackets] = English`. They sit beside the topic files, so
  threads adding words don't touch them. `german_lexicon.load()` merges them, so a full regeneration keeps them, and
  `apply_lexicon_examples.py` writes them into the pack's lexicon files in place.
- Words are taken in frequency order: the rank of the headword's most common single-word form (noun, plural, infinitive,
  an unseparated verb's present forms, participle, adjective) in the hermitdave `de_50k` subtitle list
  (`lexifera-examples/tools/rank_lexicon.py`). Band 1 is ranks 1 to 1,500 (607 words), band 2 1,501 to 3,000 (611),
  band 3 3,001 to 5,000 (876). The 2026-12-05 frequency list's lemma ranks were not used: its lemmatiser folded
  common forms into rare words (war into Ware, an into anhaben).
- A sentence uses the word in the sense the lexicon glosses, at the band's level (band 1 A1 to A2), in a typical
  context, with cases varied. `german_lexicon_examples.py` refuses an unknown or repeated id, a gap that isn't a form
  of the word, a determiner that can't go with the noun's gender in any case, and a missing full stop. Verb forms it
  can't derive (Präteritum, some imperatives) go in `checked-by-hand.list` after a look.
- The example gets `gap` and `blanked`. `WordQuestions:::InSentence` asks the blanked sentence under its English, with
  three other words' gaps of the same kind as wrong choices (capitalised to match when the gap starts the sentence), as
  kind `example`, so it waits for the "words in sentences" introduction like the hand-written words' example questions.
  The opponent's sentence-meaning defence already read `example`.
- The word chooser shows the picked word's example above the list, the words book already showed it, and the vault
  adds "In a sentence: ..." after a word is recalled or missed.

**Why:** a word met only on its own is hard to keep; seeing it in a sentence, and having to pick it by meaning from a
sentence, ties it to use. Not reviewed by Dean: the sentences themselves (a sample is in the PR), the frequency bands,
and the wrong choices coming from other words' gaps, which don't always fit the sentence's grammar.

## D-430: Regions 5 to 8 get two boards a town, and help fades region by region

Dean (2026-12-05) asked for the audit's learning gaps to be closed. Regions 5 to 8 had about 45 activities each and no
jobs, so each town gets two notice boards of seven jobs: the Schwarzes Brett outside and one in a building that fits the
town (Weisenburg's library, Hammerstadt's Werkhalle, Kelterburg's Weinkeller, Leuchtenburg's lighthouse). That is 56
jobs and 820 words, about 200 a region, common words first.

- Kinds mix: word stacks, and jobs with a reading and questions (D-424): Besorgung (an errand list), Fundbüro (lost and
  found), Schicht (a shift's orders), Rezept, Dolmetschen (between a tourist and a local), Fahrplan, Brief and Aushang.
- Help fades: region 5 glosses every line in English; region 6 keeps English only in the givers' story lines; regions 7
  and 8 are German only, and a question's line under it and its explanation say hard words in simpler German.
- Stories cross towns: Lina writes once a region as the player's pen pal; Jonas, the apprentice from Uhrenberg, builds
  Kelterburg's festival tent; Anton and Greta's 1925 love letter in Weisenburg's library turns up again on a wine label
  and in the lighthouse logbook; Kalle and Oma Hilde finally meet at Leuchtenburg's lighthouse.
- Rewards: 18 keepsakes (postcards, a pocket watch, recipe cards, a ferry ticket, amber, a message in a bottle) and six
  new garments (scholar's scarf, mountain boots, bobble hat, work jacket, sailor's jumper, captain's cap). The three
  festival garments that were waiting for a quest (Lederhose, red skirt, green Trachtenhut) are Kelterburg's.
- Bands: regions 5 and 6 use words up to band 3, regions 7 and 8 up to band 4.

**Why:** the lexicon is about 10,500 words but a run practised about 1,300; the middle regions are where vocabulary has to
grow from A2 toward B2. Not reviewed by Dean: the texts, the pay (320 to 520 coins) and which garments go where.

## D-431: The middle and late boards split the lexicon by level

The regions 5 to 8 boards and the regions 9 to 12 boards are written by two generators
(`german_job_boards_middle.py`, `german_job_boards_late.py`, beside `german_jobs.py`). So that no word is in two jobs:
levels 1 to 3 of every topic go to the middle boards first, and the late boards take what they leave; level 4 of Arbeit,
Menschen, Natur, Gefühle, Tiere and Freizeit is the middle boards'; the rest of level 4 and all of level 5 are the late
boards'. The late generator reads the middle file and drops any word it uses.

**Why:** two threads wrote the boards at once, and the content check refuses a word in two jobs. Not reviewed by Dean.

## D-432: Paulina's letters are jobs on the next badge town's board

> **Superseded (audit 2026-12-06, D-573):** The pen-pal agency became the phone's social app, and the first friend texts (D-529, D-534). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The pen pal from the quest plan is Paulina from Sternheim. After each badge a letter from her is posted on the board of
the town the player reaches next, as a `Brief` job (order 100 plus its number, `opensWhen` the badge's
`won:gym-<id>`), so it waits there like any other job. Its words are picked with the late boards' and never repeat a
word of another job. Letters 1, 2, 3 and 8 to 12 are in; letters 4 to 7 wait for the regions 5 to 8 boards, which they
are posted on. The last letter's mastered reward is a keepsake, Paulina's bundle of letters.

- A letter's band is its board's, except the first, which is held to band 2 so the player can read it in Nadelstadt.
- Sternheim's board (region 12, about 200 words) has the last two letters, beside its own eight jobs: the landmarks,
  the Bürgeramt, the station diversion, the town hall clock, Pjotr the violinist's lost music book (a trail to Geigerin
  Johanna in the Kanalviertel), the Zeitenweg, Lena's front page and the premiere at the theatre, which opens after it.

**Why:** a letter that arrives after every badge, harder each time, shows the player how far they have come, and a board
is where the player already looks for work. Not reviewed by Dean: the letters' boards, that letter 1 is held to band 2,
and that the replies are the job's practice rather than a written answer.

## D-429: Regions 5 to 12 get as much to do as their German needs, and region 12's own areas teach

The 2026-12-05 content audit counted about 70 activities in each of regions 1 to 4, about 45 in regions 5 to 8 and
about 35 in regions 9 to 11, and no lessons in region 12's Zeitenweg, Kanalviertel and Katakomben (their lessons were
all in Sternheim). `german_extras` skips German-only maps, so regions 9 to 12 had no route trainers, word quizzes,
sorts or sparring at all. Feature `fill-out-regions-9-to-12` (now "Fill out regions 5 to 12"), stories
`lessons-in-region-12-s-own-areas`, `more-trainers-sparring-word-quizzes-and-sorts-in-regions-5-to-12` and
`sentence-tables-in-the-late-caves`.

- The generator's new `german_late_content.py` (project files, run by `german_maps.all_maps()` after
  `german_density`) adds, in each region's own language (German with English glosses in regions 5 and 6, German only
  from region 7): two route trainers on every outdoor area with wild monsters in regions 5 to 8 and three in regions 9
  to 12; two trainers and a sentence table in every cave, placed in front of its dark tiles so the darkness still
  hides only the cave's master; two sparring partners in every inn; a word quiz on lexicon words of the area's monster
  topics at the region's word levels (bands 2 to 3 in regions 5 and 6, 3 to 4 in 7 and 8, 4 to 5 from 9) on every
  outdoor area with wild monsters, with a meaning sort beside it from region 9; and an article sort on lexicon nouns
  in every town.
- Region 12's own areas get five C2.2 lessons and a sentence table on them: claims with sollen and wollen (with laut
  and zufolge), conditions without wenn, word building, the old Konjunktiv II forms (käme, gäbe, stünde, hülfe) and zu
  with the past infinitive (plus sein and haben with zu).
- In all: 72 trainer battles, 16 word quizzes, 16 sorts, 5 lessons and 9 sentence tables. Regions 9 to 11 go from about
  35 activities each to 51, and regions 5 to 8 from about 45 to 55 to 62.
- Every person and challenge is new, with a new id; nothing existing changes except where the generator moves
  bushes, boulders and items lying about to make room. Old saves load.

**Why:** each region is half a CEFR level, and the step from B1 to C2 is bigger than from A1 to A2, so the late game
should not be the thinnest part. Not reviewed by Dean: the counts per area, the word levels the quizzes draw from, and
the region 12 topics. The grammar the audit found late in regions 4 to 6 is a separate change.

## D-433: Every lexicon word has a job, and mastering a topic pays at each quarter

Dean (2026-12-05): a player should be able to master the whole lexicon, about 10,500 words, and it should be rewarding.

- **Wörterbuch jobs.** After the last badge (`won:gym-vesper`) every town board posts jobs for Das Große Sternheimer
  Wörterbuch, from the lexicon words no other job uses (about 8,400). Each topic belongs to the town that fits it
  (Kleidung and Zuhause in Nadelstadt, Zeit in Uhrenberg, Essen in Gastheim, Wissen and Stadt in Sternheim, ...). A
  stack is about 30 words, common words first (the frequency list), and a town's topics take turns, so its board's six
  shown jobs mix them. Jobs are generated (`collector/tools/german_lexicon_rest.py`) and their stacks frozen, so they
  don't move when other boards change.
- **Milestones.** A pack type `Milestone` (topic, share, lines, title, reward) and the flag `milestone:<id>`. A word
  counts once its landings reached mastery, so a review coming due doesn't take a milestone back. Back in the world, a
  milestone reached is announced in a dialog and paid: 25% coins and Goldbrezeln, 50% a Meisternetz, 75% a keepsake
  page of the dictionary, 100% a piece of clothing and a title ("Meisterbrief: Tiere"). The whole lexicon has its own
  four, the last a Sternenmantel and the title "Großer Meisterbrief des Wortschatzes"; its flag
  (`milestone:lexikon-100`) is what the word-building mythic can wait for.
- The player card shows how much of the lexicon is mastered and the best title earned (the whole lexicon's before a
  topic's).

**Why:** with every word in some job and a reward at each quarter of a topic, the whole lexicon is always in reach and
progress shows. Not reviewed by Dean: the town for each topic, stacks of 30, the rewards and the titles, and that the
Wörterbuch jobs wait for the last badge.

## D-434: Every verb carries its Präteritum, asked once Weisenburg teaches it

The 2026-12-05 audit found the lexicon stores only a verb's Perfekt participle, so the Präteritum that every story and
newspaper uses from B1 could be taught in Herr Damals's lesson (D-427) but never practised word by word. Dean asked
(2026-12-05) for the gap to be filled. Story `praeteritum-forms-on-every-verb-asked-in-play`.

- **Data.** Every verb, the 1,418 in the lexicon and the 124 hand-made word moves, has a `praeteritum` table (`ich` to
  `sie`) beside its `perfekt`, a separable prefix at the end (`fuhr ab`). `german_praeteritum.py` in the project files'
  `collector/tools` writes it: strong and mixed verbs from a table of about 200 roots matched on the verb's end with its
  prefix taken off (verstehen → stehen → stand → verstand), every other verb weak (-te, -ete after d, t and a consonant
  before m or n). The stored participle decides strong or weak, so gehängt gives hängte and gehangen hing.
- **Asked.** A new tier-2 question kind `praeteritum`: "wir ___ (gehen)" for a random subject, the wrong choices the
  present form, the -te form a weak verb would have (gehten) and other subjects' forms; the answer shows the table. It
  is closed until the introduction `praeteritum` opens, when `won:weisenburg-praeteritum` is set (region 5). Battles
  ask it for lexicon and hand-made verbs alike; job practice asks it in its third shape; a vault memory's parry asks it
  in turn, the fourth time typed.
- **Shown.** The words book's Forms line gives "Präteritum er ging, wir gingen; Perfekt ist gegangen".
- **Fixed on the way.** wiederholen and durchsuchen took a wrong ge- (now wiederholt, durchsucht), wiederkäuen is
  separable (käut wieder, wiedergekäut), frönen had a stray -e- (frönt, gefrönt), and Oberst's plural is Obersten.
  Fixed in the source lists and in place by `german_lexicon_fixes.py`. The Präteritum script's `--check` lists verbs
  whose participle breaks the rules; what's left on it is correct (erben, beten, bekannt and the like).

**Why:** the Präteritum is B1 and the late regions read in it, so a learner needs it per verb, not only in one lesson.
Not reviewed by Dean: waiting for the Weisenburg lesson, the question's shape and wrong choices, and a few forms
German allows two ways, where the generator picks one (wandte for wenden and anwenden, verwendete, sendete, backte,
haute ab).

## D-435: Grammar words are collectable, and asked against their look-alikes

The audit found the words in every sentence (jemand, niemand, alle, welcher, warum, the object pronouns, ordinals,
werden) only in lessons, never collected, mastered or reviewed. Dean asked (2026-12-05) for that gap filled too. Story
`collect-the-core-grammar-words`. The conjunctions (als, wenn, nachdem, bevor, dass, weil, obwohl ...) were already
lexicon words with example sentences.

- **Words.** 54 new lexicon words of topic Wissen in `lexicon/wissen-05.calamus`: question words (wer, wen, wem, was,
  wo, wohin, woher, wie, warum, welcher, wie viele), small words of place and time (und, aus, nach, zu, bis, auf, vor),
  indefinites and quantifiers (jemand, niemand, nichts, man, alle, viele, wenige, einige, mehrere, beide, jeder,
  dieser, andere, kein, manche), object pronouns (mich, mir, dich, dir, ihn, ihm, uns, euch, sich), and story words
  (erste, zweite, dritte, je, desto, weder, entweder, sowohl, darüber, worüber, wessen, werden). Each has an example
  sentence; werden is a verb with its forms and Präteritum.
- **Look-alikes.** A word's `confusables` are three words that do NOT fit its sentence: Als, Wenn and Wann against
  each other, mir against mich, das against dass, denn against weil by word order, Mann against man. A new tier-2
  question kind `look-alike` asks the sentence with those as the wrong choices, harder than the tier-1 sentence
  question whose wrong choices are any word. 17 words already in the lexicon got look-alikes too (als, wenn, ob, dass,
  weil, denn, obwohl, trotzdem, deshalb, sondern, nachdem, bevor, während, seit, damit, ab, wann), and wann got an
  example sentence. Job practice and the vault ask it like the Präteritum (D-434).
- **Where they come from.** Five jobs with a story each, on boards a learner meets early: Nadelstadt (Reporterin
  Frieda's interview questions), Quellbad (Kurgast Herr Irrweg's letter home), Uhrenberg (Wachtmeisterin Spür's case
  of the clock nobody touched), Möwenhafen (Matrose Kalle's love letters, mir or mich) and Weisenburg (Märchenerzähler
  Jakob's lost thread, after the Präteritum lesson). wann moves from its Wörterbuch stack to the Nadelstadt job.
- Written by `german_grammar_words.py` in the project files' `collector/tools`, which refuses a look-alike that is the
  gap, a gap not in the sentence, or a capital that gives the answer away.

**Why:** these words are in every sentence the game shows, and the hard part of them is telling them apart, not what
they mean, so the question is about the look-alikes. Not reviewed by Dean: which words, the boards and stories, and that
a question word and its look-alikes are asked without a lesson first.

## D-436: Battles are fought in front of a backdrop that suits where they started

> **Parked (audit 2026-12-06, D-573):** There are no battles; talks happen in the world (D-486, D-519). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Dean (2026-12-05): more fight backgrounds, made to suit the environment the player was in when the battle started, all
of them. Every arena battle had been on one round meadow ringed with trees, even in a cave, on the water, in a gym and
in the memory vault. Epic `lexifera-battle-backdrops-that-match-where-the-fight-started`.

- **Content, not code.** A pack type `BattleBackdrop` (`backdrops/<id>.calamus`): ground and surface (earth, water,
  ice), the pads under the monsters, rings of scenery pieces around the patch, flat patches (a lake, a canal, a rug),
  a hall's walls and a lamp for dark places. The pieces are the ones map legends name, built by the same code
  (`AreaScene.ScenePiece`, split out of the area builder), so backdrops are inked, hatched and paper-toned like the
  world and take the area's look: its foliage, grass, water, light and weather. A ring can also take from the area
  itself (`map:wall`, `map:scenery`, `map:light`), which is how a cave shows its own crystals or torches and the vault
  its own walls, statues and lights.
- **Choice.** The tile the player stood on wins when it says more than the area (water, coral, ice), then the area's
  `backdrop`, then indoors a hall, dark a cave, a town a square, else the meadow. The German pack has 21: meadow,
  fields, forest, darkwood, autumn, snow, dunes, moor, highland, lakeside, heath, park, street, town, cave, grotto,
  water, beach, ice, hall and vault, and every outdoor battle area names one; the content check keeps it so.
- **Light and weather.** In a dark area the arena's glowing pieces and its lamp get point lights of their own (at most
  six, gone when the battle ends), and the area's weather keeps falling around the arena.

**Why:** the place a fight starts in is part of what the player remembers about it, and authoring it as content keeps
new areas one line away from a fitting backdrop. Not reviewed by Dean: the tile winning over the area, weather in
battle, and each area's choice of backdrop.

## D-437: Regions 2 to 4 play only the grammar taught so far

The onboarding plan (D-403..D-406) tagged region 1's minigames with shapes; regions 2 to 4 were left untagged, so every
round there was always open and a route table on the Bergpass asked for the Perfekt and modal verbs before Nadelstadt
taught them. Dean asked (2026-12-05) for the rest of the onboarding leftovers. Story
`tag-region-2-and-3-hosts-and-question-kinds`.

- **Every round and sort is tagged.** All 30 sentence tables and the 11 grammar sorts of regions 2 to 4 name a shape.
  A round takes the shape of the latest grammar it needs, read off its words: relative clause, zu with an infinitive,
  a modal verb, a verb-last clause (weil, dass, wenn, ob, als, obwohl, nachdem, bevor, an indirect question), a
  separable verb, the Perfekt, mein and dein, den and einen, wir and ihr, a fronted time or place, a question, nicht,
  and plain subject-verb-object last. The wo-or-wohin and wann-wie-wo tables take their own shapes whole. Article sorts
  are `sort-article`, the plural sort `sort-plural`, the haben-or-sein sorts `sort-helper`, the separable sort
  `sort-separable`, the accusative-or-dative sort `sort-case` and Wanda's sort `sort-wo-wohin`. Topic sorts sort by
  meaning and stay untagged, so always open.
- **Five new introductions open the new shapes.** "weil, dass, wenn" (`satzbau-subordinate`) opens with the Nadelstadt
  badge, at the start of region 3, not region 4 as the plan said, because region 3's route tables (Sonnenfeld,
  Mühlental, Nebelmoor) are all verb-last sentences. "der Mann, der ..." (`satzbau-relative`) and "zu + the verb"
  (`satzbau-zu`) open with the Uhrenberg badge, at the start of region 4. "wo or wohin?" (`sort-wo-wohin`,
  `satzbau-wechsel`) opens with Möwenhafen's lesson, and Wanda introduces it as she offers her sort on the Wolkenhang,
  which comes first. "wann, wie, wo" (`satzbau-tekamolo`) opens with Möwenhafen's lesson, and Schüler Paul introduces it
  as he offers his table. The Perfekt, separable verbs and the Dativ introductions also open their sorts.
- **Easy rounds for the way to Nadelstadt.** The Bergpass, Quellbad, Uferweg and Nadelstadt route tables were written
  ahead of region 2's lessons and would have had nothing open on the way. Each gets three rounds in what region 1 and
  Frau Steiner's badge taught (`Heute ist der Weg steil`, `Seid ihr müde?`, `Im Wasser schwimmen Fische`). The route
  builders say "Want to build some with me?" in place of "five", since how many are open now varies.
- Written by `german_round_shapes.py` in the project files' `collector/tools`; `--arrival` prints how many rounds of each
  table are open when the player first gets there.

**Why:** a learner should never be asked a structure before it is taught, and region 1 already works that way. Not
reviewed by Dean: where the verb-last idea opens, the classifier's reading of each sentence, and the new easy rounds'
German.

## D-438: The field guide keeps every introduction as a note

The onboarding plan promised a page where an introduction can be read again. Story
`a-field-guide-page-lists-every-open-introduction`.

- **A Notes tab** is the field guide's eighth page, after the wardrobe, with a Notes line in the pause list ("30 ideas").
  The list holds every open introduction, the latest first, under a heading for its region. The card under the cursor
  shows on the right with who taught it and all its pages; Enter shows it again in the dialog box, which opens nothing.
- To fit eight tabs in a 1024 wide window, the tab labels went from 24 to 22 px and their padding down by two pixels.
- To fit eleven lines on the pause notepad at 720 high, each line's padding went from 10/8 to 9/7 px; with ten it ran 12 px
  past the top of the screen.
- The tab's drawing is a stand-in notepad and pencil (`icons/tab-notes.png`, drawn by
  `lexifera-leftovers/tools/draw-tab-notes.py` in the project files) until Dean draws one.

**Why:** an idea taught once in a card is easy to miss or forget, and the notes are where a learner looks it up again.
Not reviewed by Dean: the tab's name and place, and the stand-in drawing.

## D-439: A pen-pal agency picks who writes the letters

> **Superseded (audit 2026-12-06, D-573):** The pen-pal agency became the phone's social app, and the first friend texts (D-529, D-534). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The story doc (`games/lexifera/docs/archive/story-and-world-design.md`) makes the pen pal why the player moves to Sternheim, and
Dean asked for a pen-pal agency at the start that offers a few people to write to. Feature
`a-pen-pal-agency-and-the-pen-pals-letters`.

- **The agency comes first.** A new game opens the Sternheim Pen-Pal Agency's letter before the player walks off
  (`modes/agency-mode.nyx`, on the notice board's screen). It is in English, since region 1 is. It asks who the player
  is (a woman or a man), lists four profiles and shows each in full with "Write to <name>". Esc goes back a step but
  never past the first, so a game can't start without a pen pal. A game left before answering opens it again.
- **Four pen pals:** Paulina (19, café worker, the letters there were), Ruben (24, a baker's apprentice), Selin (28, a
  cellist) and Fabian (34, a carpenter who restores old houses). Two women and two men, of different ages and lives. They
  are files of a new type, `PenPal` (`content/packs/german/pen-pals/`, `contract/pen-pal.nyx`).
- **Kept in flags, so the save format doesn't change:** `agency:waiting` until the agency is answered, then
  `penpal:<id>` and `player:woman` or `player:man` (`game/pen-pals.nyx`).
- **Saves from before keep Paulina.** A save with none of those flags is from before the agency; its pen pal is Paulina,
  as it always was, so it loads with nothing taken away. Tests play the same way unless `LEXIFERA_AGENCY` is set.

**Why:** choosing someone to write to already says something about the player, needs no gender rule, and gives the
journey a person at the end of it. Not reviewed by Dean: the agency's name and wording, offering only "a woman" and "a
man", the three new people, and asking at the very start rather than after the first town.

## D-440: Letters follow the chosen pen pal and teach the same words

> **Superseded (audit 2026-12-06, D-573):** The pen-pal agency became the phone's social app, and the first friend texts (D-529, D-534). See `games/lexifera/docs/design-audit-2026-12-06.md`.

- A Job names its pen pal (`penPal`). A notice board lists a letter only when it is from the player's pen pal; one
  already taken stays.
- Letter N of every pen pal is on the same board, opens after the same badge, teaches the same words and pays the same
  as Paulina's letter N. Only the reading, its questions and the lines around it differ, so the choice changes the story,
  not the German. The content check lets letters of different pen pals share words and still refuses any other job that
  shares one. The last letter's mastered reward is each pen pal's own Briefbündel keepsake.
- Each new run follows Paulina's grammar ramp, a step a letter: the present, the Perfekt, weil and dass, the Präteritum,
  comparisons and relative clauses, the Passiv, the Konjunktiv II, the Plusquamperfekt with nachdem, indirect speech,
  the nominal style. Letter 11 is the week the Rathausuhr stopped, seen from each pen pal's corner of Sternheim, and
  letter 12 invites the player to meet: Ruben's bakery opening, Selin's first solo concert, Fabian's restored house (with
  the little house next door for sale, ahead of the house the player can buy).
- Romance stays open. Sonder isn't built, so the letters are warm and personal and assume nothing; a pen pal can end up a
  friend or more once relationships exist.
- `games/lexifera/tools/pen_pal_letters.py` writes the new letters from `pen_pal_letter_texts.py`, taking the shared
  fields from Paulina's files. Any picker that scans `jobs/` for free words must skip every `brief-<pen pal>-*` file,
  not only Paulina's.

**Why:** every learner should meet the same words whoever they write to, and the letters are the one part of the story
that is already about a person. Not reviewed by Dean: the three runs' German and stories.

## D-441: Letters greet the player by their sex

> **Superseded (audit 2026-12-06, D-573):** The pen-pal agency became the phone's social app, and the first friend texts (D-529, D-534). See `games/lexifera/docs/design-audit-2026-12-06.md`.

A letter's reading can hold `{Liebe Freundin|Lieber Freund}`. The game shows the first form to a woman and the second to
a man, and both ("Liebe Freundin, lieber Freund") to a save from before the agency, which is what Paulina's second letter
always said. Every pen pal's second letter opens this way.

**Why:** the greeting is the first place German marks who the reader is, and it is a small, true lesson in itself.
## D-452: Field lexicons are pack data the endgame's teachers will read

Dean settled the endgame on 2026-12-05: specialist fields come from people through Sonder, the taboo fields from close
friends and a romantic partner, and idioms and proverbs from archetypes in the vault's depths. Their word lists can be
written before any of that is built. Stories `field-lexicons-that-never-repeat-a-lexicon-word` and
`idiom-proverb-and-word-building-content-with-phrase-questions`.

- **A new content type, `FieldLexicon`**, one file per field in `content/packs/german/fields/`. Its words are written
  like lexicon words (gender, plural, present, Perfekt and Präteritum forms, comparison, an example sentence with its
  gap), but they are not actions or pool words, so nothing collects or asks them until a person or an archetype teaches
  them. The file says who teaches it (`teacher`: `person`, `close-friend`, `romantic-partner` or `archetype`) and
  suggests who (`teachers`). The contract is in `games/lexifera/docs/content-contract.md`.
- **The everyday fields**, all `person`: Erste Hilfe (Ida, the trainee nurse), Behörden und Amt (a Bürgeramt clerk or
  Lena), Musiklehre (Pjotr or Geigerin Johanna), Erdgeschichte (a Silberstollen miner), Umwelt und Klima (the
  Seenplatte research station), Licht und Farbe (Astronomin Vesper or a painter) and Chemie und Periodensystem (a
  chemistry teacher), 426 words in bands 4 and 5, every one with an example. Chemie and the Periodensystem are one field,
  since a chemistry teacher teaches both.
- **No field word repeats the lexicon.** `german_field_lexicons.py` in the project files' `collector/tools` reads the
  hand-written lists in `lexicon/fields/*.txt`, refuses any headword that is already a lexicon word, a pack action or in
  another field, checks every example with the lexicon examples' checker, and writes the Calamus files. Many words from
  the 2026-12-04 coverage count turned out to be in the lexicon now (Notarzt, Verbandskasten, Finanzamt, Mineral,
  Klimawandel, Teleskop, Kupfer and more), so the lists hold only the holes.

**Why:** the words are the slow part of every field, and writing them now lets E2 and E4 of the Schatten and Sonder plan
use them as soon as people and archetypes can teach. Not reviewed by Dean: the field names, which words each field holds,
the teacher suggestions, and the German of the example sentences.

## D-445: The German pack plays one self, der Schatten

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Slice S1 of `games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`. Story
`s1-a-party-of-one-the-schatten-replaces-the-starter`.

- **A pack can name a self** (`selfDefinitionId`) and how many travel with the player (`partySize`, default 6). The German
  pack names `schatten` and a party of one, and starts every new game with it (`startingCollection`). The example pack is
  still a collector on the same code.
- **The Schatten is an ordinary owned instance** of a `schatten` definition: base numbers 60 / 6 / 6 (between a stage-1
  and a stage-2 monster, with more health because it fights alone), type "Schatten" (no type chart entry, so every word
  hits it normally), the "ghost" body in dark violet as a stand-in, and the four first words of the old starters
  (Apfel, Hund, Baum, essen) at level 1 so the first practice has words to use.
- **Frau Linde's lab explains it** instead of handing out one of three starters: the three starters and their dialogs are
  gone, her talk introduces "Words are moves" and starts the practice, and the village gate asks for that talk
  (`met-linde`) instead of a partner monster. The words-are-moves and choose-four-words introductions speak of the
  Schatten.
- **Health is called Fassung** (pack `healthName`) on the health cards, the battle lines, the team page and the bag.
  Losing is the old wake-up at the last heal point, with the pack's `loseLine`: the Schatten loses its Fassung and falls
  silent. No coins are lost.
- **No Team in the battle menu** when nobody can be switched to, and no catch items in a self pack's battle bag.
- **Saves are format 9 and nothing older loads**: an older save starts a new game (Dean, 2026-12-05). The test of the
  wardrobe's migration of format 7 saves became the test that a format 8 save starts a new game.
- The compendium leaves the self out, and the HUD's team chip and the pause list show "Schatten Lv 5".
- Content comes from `collector/tools/german_schatten.py` in the project files, run after `german_english_road.py` by
  `generate_german_pack.py`; it reads the teacher's name from the files, so it works before or after the English road.

**Why:** Dean's item 4 of the story plan (2026-12-05): one Schatten replaces the party, health becomes Fassung, no
catching, no save migration. Provisional, not reviewed by Dean: the Schatten's numbers, type and stand-in look, its four
first words, the lab's lines, keeping the example pack a collector (plan question 1), a neutral defence type
(question 3) and the losing line (question 5).

## D-446: A self picks up a word from each opponent it beats

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Without catching, the 427 words that only monster learnsets taught (Apfel, laufen, Baum, most of the A1 core) had no way
to reach the player. A self that beats an opponent now picks up the first word of the opponent's learnset, up to the
opponent's level, that it doesn't know yet ("Schatten picked up a word from Hoppelhas: springen!"), with the move check's
lesson for it. The words are kept on the instance (`learnedActionIds`, saved) and count wherever learned words count:
the team page, the word chooser and the gates' `Knows`. One word an opponent, so wandering and fighting different
Leerstellen is what grows the vocabulary, as catching different monsters did.

**Why:** keeps every word in the pack reachable and the region gates' word counts fair the moment catching stops.
Provisional, not reviewed by Dean: one word per opponent, and the first one in learnset order.

## D-447: A self's band grows with its level until topic ranks take over

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

A monster's lexicon band was one step per ten levels plus one per evolution stage. A self never evolves, so its band is
one step per seven levels (`Growth:::SELF_BAND_LEVELS`), about as fast, and covers the collected words of every topic. A
word scroll read by the Schatten collects one word from each topic in turn, the least collected topic first.

**Why:** a stand-in so S1 plays fairly; slice S2 replaces it with a band per topic from the topic ranks (Dean,
2026-12-05: ranks decide how hard the words of a topic can be). Superseded by D-465.

## D-453: Close friends and a partner teach the taboo fields, with a register on every word

Dean (2026-12-04, kept on 2026-12-05): a learner meets slang, swearing and the words for sex in films, on the street and
at the doctor's, and textbooks skip them. They come from closeness: slang and swearing from close friends, relationship
and sex words from a romantic partner, and only from one. Story `field-lexicons-that-never-repeat-a-lexicon-word`.

- **Three fields**, written like D-452's: Umgangssprache (`close-friend`, 59 words: money, food, sleep, drink, people and
  the body as friends say them), Schimpfwörter (`close-friend`, 42 words: curses, insults and slurs, from "verflixt" to
  the words that end a friendship) and Liebe und Sexualität (`romantic-partner`, 59 words: dating, contraception, the
  body, sexual health, identity and consent, with the clinical, everyday and vulgar words side by side).
- **Every word has a `register`**: `clinical`, `neutral`, `casual`, `rude` or `offensive`, so a question can ask how strong
  a word is, which is the useful part (Mist is fine at work, Arschloch is not).
- **Matter-of-fact examples.** The rude and offensive words, slurs above all, are shown in sentences that say what they
  are or how they land ("Schwuchtel ist ein Schimpfwort gegen schwule Männer"), never aimed at anyone in the game. Sex
  words sit in a clinic, a counselling session or a conversation between partners, never in a scene.
- The 2026-12-04 design's fourth plain-speech field, the hard topics (death, addiction, violence, where to get help), is
  not written: Dean's endgame decision names three taboo fields. A few of its words are here where they belong (Übergriff,
  Einwilligung, Schwangerschaftsabbruch).

**Why:** a learner needs to recognise these words and know how strong they are long before they would use them.
Not reviewed by Dean: the words, their registers and the example sentences.
## D-462: Sonder's core is content-neutral Nyx in games/lexifera/sonder

Dean settled where Sonder lives on 2026-12-05 (the story thread's item 6): with the game, as a Nyx prototype to be
rewritten in Nox as an engine system once it settles. Story `p1-sonder-core-in-content-neutral-nyx`.

- **Its own folder, no game imports.** `games/lexifera/sonder/` names no Lexifera content and imports nothing from the
  game; the game will talk to one object, `SonderWorld`. Nothing in the game uses it yet.
- **`Sonder` in generic names.** The game imports from the same search path, so a bare `Person` would clash with
  `world/people.nyx`. Sonder's own people are `SonderPerson`, its rule namespaces `SonderEdges`, `SonderLanguages` and
  `SonderFlagRules`. The design's own type names stay where nothing clashes (`RelationshipEdge`, `PersonalityProfile`).
- **The design's types, cut to the slice.** `PersonalityProfile` (nine dimensions, 0.5 is neutral), `RelationshipEdge`
  (affinity, trust, familiarity, exclusivity, kind, the last 8 events of intensity 0.3 or more), `InteractionEvent`,
  `LanguageLevel` (half-CEFR steps 0 to 12, question 8's recommendation, provisional), `ConversationTier` and
  `SonderFlags`. Kinds are Acquaintance, Friend, Rival and Romantic; professional and family wait for a use.
- **Edges are one-way and the player has none.** An event moves the target's feelings about the instigator, and for a
  conversation, shared experience or conflict the instigator's too. The player is only ever the other end of an edge.
- **Flags fall back, and a bad combination is listed.** Personality off weighs everyone as the neutral profile;
  relationships off ignores events; `Problems()` lists combinations that can't run (relationships without personality,
  romance without relationships, the scheduler or attraction, which aren't built), and events are refused while any is
  listed. Romance is off by default until P6.
- Tested by `sonder-people-feel-an-event-by-who-they-are` and
  `sonder-how-close-two-people-get-is-capped-by-the-language-they-share`, with made-up people only.

**Why:** a content-neutral folder with a small surface is what makes the later Nox rewrite a port, not a redesign.
Not reviewed by Dean: the `Sonder` prefix, the base numbers in `SonderEdges:::Change`, and the log's size and threshold.

## D-463: Closeness costs language, and the shared language caps it

From the story direction (closeness costs German; classmates who share only German with you are only as close as the
weaker speaker's German allows). Story `p1-sonder-core-in-content-neutral-nyx`.

- **Shared level** is, over the languages both speak, the lower of the two levels, and the best of those. A person who
  speaks only one language (`speaksOnly`, the immersion school) counts only that one; two people insisting on different
  languages share nothing. It works both ways: a classmate whose German is weaker than the player's caps it too.
- **Conversation tiers** are the game's list: each has a shared level that opens it, a familiarity ceiling, and the
  kinds it opens. Familiarity stops at the best open tier's ceiling (0.1 when even the first tier is out of reach), but
  never goes down when the shared level does. Becoming friends or romantic needs a tier that opens that kind; falling
  out needs no words.
- **Intensity is how well it was understood.** Affinity and trust scale with intensity; a conversation at intensity 0
  still teaches a quarter of its familiarity and wins no affinity.
- **A kind changes at a moment, not by drift.** `EligibleKinds` says what the numbers and the language allow;
  `ChangeKind` is the moment, and refuses a kind that isn't eligible.

**Why:** it makes learning the language the way to get close to people, in both directions. Not reviewed by Dean: the
quarter-familiarity floor and the 0.1 ceiling without a tier.

## D-464: Sonder is coarse, people away from the player sleep, and a test times it

Dean is wary of Sonder's cost in Nyx (2026-12-05). Story `p1-sonder-core-in-content-neutral-nyx`.

- **Two tiers.** People who live in the player's area are active; everyone else is dormant. The design's background and
  warming-up tiers aren't needed at Lexifera's scale.
- **No per-frame work.** Sonder runs only when the game calls it: an event, `EnterArea`, `AdvanceDayPart`. A new part of
  the day moves on only the active people.
- **Catching up is one step.** Between events, affinity fades towards neutral by a rate per part of the day (0.01 for a
  middle-of-the-scale person, scaled by `1.5 - stabilityNeed`), so `n` parts multiply it by `(1 - rate)^n`. A dormant
  person is caught up in one step when they wake, when an event reaches them (a letter), or when anyone reads their
  feelings, and ends where stepping every part of the day would have. Trust, familiarity and exclusivity don't fade.
- **A timing test.** `sonder-a-day-part-over-hundreds-of-people-stays-within-its-time-budget` builds 300 people in ten
  areas (about 10,000 relationships) and times, best of five: a new part of the day (budget 4 ms), arriving in an area
  after a week away (6 ms) and a burst of 100 events (16 ms). On a four-core cloud machine they took about 1.8, 2.6
  and 7.4 ms. Stepping every person each part of the day instead of the active ones took 20 ms and fails it.
- **Commitment** is a new interaction kind (the design has nothing that raises exclusivity, which Friend to Romantic
  needs): the instigator's promise, weighed by the receiver's `partnerExclusivity`. Provisional, on the story's
  `exclusivity-how-a-friendship-can-become-romance` task.

**Why:** cost problems should show up as a failing test, not as a hitch in play. Not reviewed by Dean: the fade rate,
the budgets, and the Commitment kind.

## D-454: The Trickster teaches idioms and the Wise Old Man proverbs, each with a phrase gap

Dean's endgame decision (2026-12-05): the language's own fields come from Jung's archetypes in the vault's depths,
idioms from the Trickster and proverbs from the Wise Old Man. Story
`idiom-proverb-and-word-building-content-with-phrase-questions`.

- **Two `archetype` fields**: Redewendungen (54 idioms, from "die Daumen drücken" to "Tacheles reden") and Sprichwörter
  (42 proverbs, from "Übung macht den Meister" to "Gelegenheit macht Diebe"), bands 4 and 5.
- **Each is one `other` word** whose `displayName` is the whole phrase, with `phrase.gap` (the word a complete-the-phrase
  question blanks, one that keeps its form in the example) and `phrase.blanked`, `literal` (word-for-word English),
  `english` (the English idiom that means the same), `meaning` (what it means in plain German, for a "what does it
  mean" question with four plain-German choices) and an example of it in use.
- Word building (Wortbildung), the third language field the old design planned, isn't written: no archetype teaches it
  yet.

**Why:** idioms and proverbs are the part of German that a word list never reaches, and the archetypes are where the
game teaches the language itself. Not reviewed by Dean: which idioms and proverbs, their gaps and the German meanings.
## D-448: Three language schools, chosen by letter after the pen-pal agency

> **Superseded (audit 2026-12-06, D-573):** The school is chosen in the moving chain and taught in Sternheim (D-524, D-544, D-548). See `games/lexifera/docs/design-audit-2026-12-06.md`.

A new game asks, after the pen-pal agency, which of three language schools in Sternheim the player applies to: the
Volkshochschule Sternheim (evening classes, community-minded), the Akademie Grammatica (strict grammar) or the Sprachhaus
am Markt (German only). Their letters are English, on the notice board's screen, and name each school's teacher, the
rival and the classmates. Applying is for good, kept as the flag `school:<id>`; no save-format change. A game without one,
new or saved before the schools, asks when it loads (provisional). Schools are content (`School`, `schools/`) and every
name and line is placeholder text from `games/lexifera/tools/school_texts.py`, for Dean to rewrite.

**Why:** the school is where the player's people come from, so it has to be chosen before the road starts. Data files
keep the writing swappable without touching code (Dean, 2026-12-05: writing must not block the gameplay).

## D-449: School people are Sonder-shaped content, standing in their schools

Each school has five people (teacher, rival, three classmates), type `Person` in `people/`, read as the Nyx type
`SchoolPerson` (not `Person` or `SonderPerson`, so it can't clash with the world's `Person` class or Sonder's types).
They carry Sonder's fields: languages by half-CEFR level, `germanOnly`, the nine personality values, `homeAreaId`. Sonder
P2 copies them into its own people. Everyone stands in their school's building through a MapExtras file, so the other
schools' people can be met from the start; recruiting them waits for Sonder. The immersion school stands in the
Sternheim café until it has a building (provisional).

## D-450: The rival meets the player on the Field Lane and returns after badges

> **Superseded (audit 2026-12-06, D-573):** The school is chosen in the moving chain and taught in Sternheim (D-524, D-544, D-548). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The rival of the player's school stands on the Field Lane, the first road out of Maplebrook, and speaks first when the
player arrives there. A new `showFlag` on map characters shows them to that school's players only; they leave the road
once the first badge is won. Later scenes play on the next arrival after badges 1, 3, 6, 9 and 12, anywhere. The latest
unseen scene whose badges are won plays and counts those before it as seen, so a save that went past one never gets it
late. No region 1 to 3 content was edited: the rival comes from a MapExtras file and the scene from the rival's data.

## D-451: School effects live on the school

The school's effects are fields on its content, read through `game/schools.nyx`. The Sprachhaus drops a dialog line's
last bracketed English gloss once one badge is won (provisional: region 1 stays readable) and pays 125% experience; the
Akademie keeps a word's tip until the word is mastered (word level 3) instead of
level 2, and a question with no tip of its own (the Präteritum, plurals, the Perfekt and the rest) shows the rule its kind
tests, without the answer; the Volkshochschule's allies assist at 150% and its classes
are in the evening, for when allies and day parts exist. The experience and tip effects went into the battle rules once
the Schatten's first slice had landed, as agreed with that thread, so the two didn't edit them at once: the session
takes both from the school when a battle begins.
## D-455: The residence permit is three notice-board jobs, all in flags

The story direction (`games/lexifera/docs/archive/story-and-world-design.md`, "The paperwork") puts the residence permit around
the sixth milestone (B1). Feature `the-residence-permit-and-a-home-in-sternheim`. Every word of the lexicon was already
in a job, so the paperwork brings fifteen new Behörden words (Ausländerbehörde, Aufenthaltstitel, Bürgeramt, Passfoto,
Reisepass, Wartenummer, Sachbearbeiterin, Familienstand, Meldeadresse, stempeln, Bescheid, bewilligen,
Meldebescheinigung, Kaufvertrag, Aufenthaltserlaubnis; Gesellschaft, bands 3 and 4) and teaches them through the jobs
the game already has:

- **A letter** (`amt-einladung`, Brief) from the Ausländerbehörde Sternheim, on Kelterburg's board once
  `won:gym-amboss` (the sixth badge) is won: go to the Bürgeramt in Sternheim's Rathaus with a passport and a photo.
- **The form** (`amt-antrag`, Formular) on the Bürgeramt's own board, which Frau Siegel opens from a new counter in
  Sternheim's Rathaus once the letter is paid. Its reading is the form and its tasks are its fields (marital status,
  registered address, reason for the stay, the signature).
- **The Bescheid** (`amt-bescheid`, Brief) on Sternheim's board once the form is paid: "by post" to the city where the
  player applied. Paying it gives the Aufenthaltstitel, a keepsake, and `job:paid:amt-bescheid` is the permit.

No save-format change: jobs already keep their state in flags, so versions 9 to 13 stay free for the Schatten, Sonder
and Leerstellen work. All the writing is placeholder for Dean to rewrite.

**Why:** a paperwork beat in a language game should teach the language of paperwork, and the board's read-answer-learn
loop is exactly the shape of a letter and a form. Rejected: a dialog-only beat (it teaches no words and can't ask the
form's questions). Not reviewed by Dean: the trigger (the sixth badge, not a Shadow milestone yet), the boards, the
words and all the German.

## D-456: A house in the Brunnengasse, bought with the `buy` dialog effect

Once the permit is through, Maklerin Frau Wohlfahrt sells the little house at Brunnengasse 2, beside the carpenter's
workshop (Fabian's last letter offers the house next door to his), for 4000 coins.

- **People who come and go by flag.** A map character's new `showFlag` puts them there only once the progress has it,
  beside `hideFlag`. Two Maklerinnen stand on the house's doorstep: one, until the permit, says she may not sell
  without it; the other, from the permit until `home:sternheim`, sells. Standing on the doorstep, she is the door's
  lock, so the house needs no gate.
- **`buy`** (a dialog effect) pays `count` coins for `label` and sets `flag`. The dialog asks first, as taking a monster
  does; when the player can't pay, none of the dialog's effects run and its once flag isn't set, so they can come back.
- 4000 coins is about what the jobs of one region pay (about 240 coins a job on average).

**Why:** buying is a story beat, not a shop line, and a lock that is a person reads better than a gate bar on a front
door. Not reviewed by Dean: the price, the street and the Maklerin.

## D-457: Home is an area with keepsakes on show and a bed that restores Fassung

`sternheim-zuhause` is a one-room haven. Started small, as the story doc's open question 7 (what owning it opens up)
is still open.

- **Keepsakes on show.** A map's new `displays` list tiles (here four tables along the back wall) that hold `room`
  keepsakes each; the scene stands one small framed picture on them for each keepsake the player owns, in the pack's
  order. A sign's new `dialogId` makes a tile usable (its `text` is then the hint), and the shelf's dialog runs the new
  `keepsakes` effect, which tells each keepsake owned on a page of its own.
- **Resting restores Fassung.** The bed's dialog runs the new `rest` effect: `LexiferaGame.RestoreFassung`, then home
  is where the player wakes after a lost fight. Fassung is the Schatten's health (the pack's `healthName`, D-445), so
  `RestoreFassung` heals the party, which in the German pack is the self alone; it is the one seam a later Fassung of
  its own changes.
- `LEXIFERA_COINS` gives coins for tests and screenshots.

**Why:** the home makes the move real, and keepsakes from the whole journey give it a reason to come back to. Not
reviewed by Dean: the room, the pictures standing in for each keepsake's look, and that resting heals the team until
the Schatten lands.
## D-458: Every German definition stands in for a Leerstelle

Slice S4's content pass in `games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`. Story
`s4-content-leerstelle-names-and-descriptions-for-every-definition`. Dean settled on 2026-12-05 (item 5) that the
existing monsters stay as placeholders for the Leerstellen, the "wild silences" where the player's German runs out, and
that none is deleted.

- **Two pack fields on every German definition except the Schatten:** `leerstelleName`, German with its article ("Der
  Schalter", "Das Telefonat", "Der schnelle Kellner"), and `leerstelleDescription`, one or two English sentences about
  the moment that silence stands for, in the story doc's tone. They sit after `description`. The contract doesn't name
  them: the game reads them from the definition's `source` (`JsonRead:::Text(source, "leerstelleName", "")`), the way
  the move check reads `evolutionPage`. The S4 engine slice (no catching, Leerstellen in the compendium) shows them.
- **Nothing else changes.** `displayName`, `description`, looks, numbers, learnsets and evolution stay as they are, so
  the example pack, saves and every test see the same definitions.
- **An evolution line is one situation getting harder.** Stage 1 is the small version (Die Bäckertheke), stage 2 the
  bigger one (Der Wochenmarkt), stage 3 the one that comes once you belong (Das „Wie immer?“). Lines whose words are C1
  get the situations a C1 speaker meets: the salary talk, the lease, the oral exam. Each line keeps its topic, and all
  177 names are different.
- **Written by a script:** `german_leerstellen.py` in the project files' `collector/tools`, run at the end of
  `generate_german_pack.py` after `german_schatten.py`. It refuses to run if a definition has no Leerstelle, a Leerstelle
  has no definition, or a name is used twice; running it again changes nothing.

**Why:** the S4 engine slice needs something to show in place of a monster's name, and writing it as content first keeps
that slice to code. Not reviewed by Dean: every name and description (all placeholder writing), and the pairing of
lines to situations.
## D-460: The Schatten goes into the memory vault

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Slice E1 of `games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md` (Track C). Dean (2026-12-05): the vault stays as
the flashcard engine, but stops assuming a party of monsters now that the player is one Schatten. Story
`e1-the-vault-without-monsters`.

- **Memories stand at the player's level**: the self's level in a pack with a self, the party's average in a collector
  pack (`MemoryVault.PlayerLevel`, debug `Vault/MemoryLevel`). A memory is still drawn as a pale definition of its
  words' topic (the Leerstellen of S4 are the existing definitions), but never as the pack's self.
- **The Schatten stands on the player's side** of a memory's battle (`memory-recall`): its name, `Lv` and figure in
  place of "You" and an empty spot (debug `Battle/Player`, "name|badge|definition id"). A collector pack still shows
  "You".
- **Fokus stays the vault's own meter.** A wrong recall or parry costs Fokus, never the Schatten's Fassung, and the well
  and the rest spring refill Fokus as before (card question q1).
- Tests: `the-schatten-goes-into-the-vault-against-memories-at-its-level`; the vault's review, relearning, almost-right,
  Fokus and save tests already played a Schatten (S1).

**Why:** the vault reviews words in its own zone (D-414), so it neither wounds nor heals the Schatten for the main game;
showing the Schatten makes it the player's own descent. Provisional, not reviewed by Dean: keeping Fokus apart from
Fassung, and memories at the Schatten's level.

## D-461: The German memory vault rewards without monsters

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Same story. A pack with a self catches nothing and takes no monster along.

- **The German vault shop sells no monsters**: Laternchen, Sanduhrling, Kesseldrache and Uhrwerkdrache are gone from
  its offers, leaving the Wortrolle, the Wortpaket and the three pieces of clothing. The `monster` offer kind stays in
  the contract for collector packs, and `VaultShopMode` never lists one in a pack with a self.
- **Stamp rewards give no nets**: 30 stamps give 2 Wortpakete instead of a Meisternetz, and 100 stamps give 5 instead of
  a Sternennetz; the Goldbrezel at 7 stays. The Wortpaket is read to the Schatten (one word from each topic in turn,
  D-447), and its description and the Wortrolle's say so.
- **The content check** reports a vault monster offer, or a catch item as a chest item or stamp reward, in a pack with a
  self.
- Content comes from `collector/tools/german_vault_schatten.py` in the project files, run last by
  `generate_german_pack.py` (after `german_wardrobe.py` and `german_schatten.py`); running it again changes nothing.
- Test: `the-vault-shop-sells-for-keepsakes-and-a-monster-only-once` became
  `the-vault-shop-sells-for-keepsakes-and-no-monsters-to-a-schatten`.

**Why:** the plan's E1 drops the vault's monster rewards, and nets are no use without catching. Wortpakete grow the
vocabulary without levels, so the vault still can't over-level the game (D-414). Provisional, not reviewed by Dean: the
stamp rewards (card question q2), and that the shop has nothing in place of the monsters yet.


## D-465: A self's band in each topic comes from the words of it mastered

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

A self no longer has one band from its level (D-447). Its band in a topic is 1, and one step more at 20, 60, 140 and 260
mastered words of that topic (`Growth:::SELF_BAND_STEPS`), up to band 5. Every collected word of any topic within that
topic's band is the self's to use (`Progress.ShareLexicon`, `UsableWordsOfAnyTopic`), and a word scroll collects each
topic's words up to that topic's band. The self keeps its band and its rank in each topic as numbers
(`topicBand:<topic>`, `topicRank:<topic>`); its team page's "Topics" list (in place of "What it learns") shows each
topic's rank, band, and words mastered, collected and in the lexicon. Topic ranks themselves are unchanged (one per 25
mastered words, D-359).

**Why:** Dean (2026-12-05): levels drive stats, topic ranks decide how hard the words of a topic the Schatten can take
on. The steps aren't the 25-word ranks because Gesellschaft has 22 band-1 words and Gefühle 23, so a 25-word step would
never open their band 2. Provisional, not reviewed by Dean: the step sizes.

## D-466: A self fights with four words, and one more per milestone, from an ability list

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

A self has four word slots and one more for each milestone passed, up to 16 (`Growth:::SlotsOf`, kept as its
`wordSlots` number). Until the Shadow milestones exist, a milestone is a badge won. When it gains slots they fill with
its words; after that the player chooses them on the team page as before. In battle, Fight shows a self's words as an
ability list: one word to a line under a heading for each topic, scrolling, beside the message box with the focused
word's detail (`battle-ability-panel.chaos`). The number keys still pick the first nine.

**Why:** Dean (2026-12-05): word slots past four, shown in a Persona-like list, four plus one a milestone up to sixteen.

## D-467: A self's stats are Fassung, Ausdruck, Verständnis and Tempo

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

A self's summary names its stats Ausdruck (attack), Verständnis and Tempo (speed); health is Fassung (D-445).
Verständnis is new: a definition's `understanding` attribute, growing an eighth a level like attack, and a word aimed at
the self does 100 / (100 + Verständnis) of its damage. Monsters have none. A self's rank in a topic adds 2% a rank to
its words of that topic (`Growth:::WordTopicBonus`), where a monster's rank in its own type raises all its words.

**Why:** Dean (2026-12-05) agreed the stat names; with every topic its own, the topic bonus follows the word. Provisional,
not reviewed by Dean: the Verständnis formula and the Schatten's base 6.





## D-442: The road from the English land: English names that fade into German

> **Superseded (audit 2026-12-06, D-573):** Region 1 is the English home town and regions 2 and 3 are parked (D-520, D-535). See `games/lexifera/docs/design-audit-2026-12-06.md`.

The story direction (`games/lexifera/docs/archive/story-and-world-design.md`) has the player grow up in an English-speaking land
and travel north into the German land. Feature `the-road-from-the-english-land`.

- **Places in the English land have English names that translate the German ones.** In English text a place has its
  English name, in German text its German name, so the German names later regions use (Kalle writing to his sister "in
  Lindenstadt", Dr. Lemma's notes) are simply what Germans call those places. Area ids, save files and job boards keep
  the old ids.

  | German | English | Why |
  | --- | --- | --- |
  | Ahornbach | Maplebrook | Ahorn is maple, Bach is brook |
  | Feldweg | Field Lane | Feld is field, Weg is way |
  | Lindenstadt | Lindentown | Linde is linden, Stadt is town |
  | Wiesenpfad | Meadow Path | Wiese is meadow, Pfad is path |
  | Dunkelwald | Darkwood | dunkel is dark, Wald is wood |
  | Steinburg | Steinburg (Stonebury on its sign) | the border town, the first place named in German |

- **Signs fade in four steps.** Maplebrook's signs are English only. From Field Lane to Darkwood they are English first
  with the German in brackets ("Field Lane (Feldweg). North: Lindentown (Nördlich: Lindenstadt)."). From Steinburg,
  the border town, through region 2 they are German first with the English in brackets, as before. In region 3
  (Sonnenfeld, Mühlental, Nebelmoor, Uhrenberg) they are German only.
- **Maplebrook speaks English.** Its people are Mum, Mr Maple (Herr Ahorn), Mrs Linden (Frau Linde), Mrs Summer
  (Frau Sommer), Mr Last the shoemaker (Herr Leisten) and Mia, and none of them speaks German. German there is only
  what is taught: Mr Maple's greetings lesson at the gate and his "Gut gemacht! That's German for well done.", and
  the words the Schatten learns (Mrs Linden's talk about it comes from `german_schatten.py`, which uses whichever name
  this pass left). Mrs Summer's "Wie heißt du? Ich
  heiße ..." moved to Jonas, the first person the player meets on Field Lane, so the first German anyone speaks to the
  player is "Hallo! Wie heißt du?" just past the village gate (the dialog-colour and compendium tests read his lines now). Region 1 past Maplebrook keeps its German with English
  glosses, as the onboarding plan wants.
- **The land is never named**, and neither is the border: Steinburg's signs say it is the town of stone on the border,
  and that north is "das deutsche Land".
- Written by `german_english_road.py` in the project files' `collector/tools`, a post-pass that rewrites the region 1 to
  3 files in place and changes nothing when run again. `generate_german_pack.py` runs it before `german_schatten.py`. Regions 4 to 12, the monsters and the battle code are untouched.

**Why:** Dean (2026-12-05): the first town is English only, and German translations start immediately after; he isn't
fussy about the names yet. Not reviewed by Dean: the names themselves, the four steps of the fade, where the border
falls (Steinburg), and the Maplebrook people's English names.

## D-443: The pack's subtitle is just "Deutsch"

**Decision:** the German pack's display name, the subtitle under Lexifera on the title screen, is "Deutsch". It was
"Deutsch A1: Der Weg zum Meer". Feature `settle-the-game-s-title`.

**Why:** Dean (2026-12-05) dropped "Der Weg zum Meer", which no longer fits a game about moving to Sternheim, and the
pack now runs from A1 to C2, so "A1" was wrong too. Lexifera itself stays on hold until the story has a shape.

## D-444: Kalle's sister is Oma Hilde

**Decision:** Kalle's sister is Oma Hilde of Lindenstadt, as the content already has her: Kalle writes to his sister in
Lindenstadt from Möwenhafen, Oma Hilde of Lindenstadt takes the train from Uhrenberg to her brother Kalle by the sea,
and the middle boards carry on their story. Oma Lene is a different grandmother, the cook in Mühlental whom the mill job
leads to. Only `quests-design.md` said otherwise, and it now says this. Feature `fix-kalle-s-sister-s-name`.

**Why:** every piece of content already agrees on Hilde, including regions 5 to 8; changing the doc is the smallest fix.

## D-470: Sonder's week: day parts, weekdays and schedules

Slice P3's core, with no game changes (the game's part waits for the save versions reserved before it). Story
`p3-day-parts-and-schedules`, taking its question's recommendation provisionally: day parts advanced by activities,
with weekdays; real days keep driving reviews.

- **One counter.** The world's `dayPart` goes up by one per part of the day; the part, day and weekday are read off it
  through `SonderCalendar` (four parts and seven weekdays by default, named by the game). `AdvanceDayParts` moves several
  at once and `AdvanceTo` moves to the next morning (or any part), never zero.
- **A week of tasks.** A `ScheduledTask` covers some weekdays and some parts of the day (empty lists mean all) and says
  where (an area and a spot), what (`activityTag`) and how much it matters (`urgency` and `importance`, the design's two
  axes). The first task covering a part of the week wins; no task means home. With the scheduler off everyone is home.
- **Who is where is worked out once per person.** For every part of the week, `whereabouts` lists who is in each area,
  so a new part of the day reads one list instead of walking schedules; a changed schedule redoes only that person
  (`ScheduleChanged(id)`). The active people are whoever is in the player's area now, not whoever lives there.
- **Interruptions.** `WillStopFor` compares the interruption's priority with the task's (the larger of urgency and
  importance), the task's weighed by `0.5 + stabilityNeed`; a social interruption is weighed by
  `0.5 + relationshipPriority` and by `1 + affinity` towards the one asking. Someone at home always stops, and nothing
  holds against priority 1.
- **Timing.** The budget test gives all 300 people a week (a third of them in classes, see D-471). On the four-core
  cloud machine: a part of the day 1.9 ms (budget 4), arriving after a week 3.0 ms (6), 100 events 9.0 ms (16), one
  schedule changing 0.7 ms (budget 2), everyone's week worked out from nothing 99 ms (budget 200; once, as a game
  starts, and Lexifera's cast is tens of people, not hundreds).

**Why:** schedules are what make people feel like they have lives, and reading them from a table keeps a part of the
day as cheap as before. Not reviewed by Dean: the interruption weights and the default calendar names.

## D-471: People learn languages on their own, and the first real conversation is marked

Slice P4's core, with no game changes (the classmates and the classes the player attends come with the schools feature
and P2). Story `p4-classmates-who-learn-alongside-you`. From Dean's Tokyo example: classmates who share only the
language being learned can only get as close as the weaker speaker allows, and you may have to wait for them.

- **Growth from classes.** A `ScheduledTask` can `teach` a language; each part of the week it covers is a session.
  A person's `LanguageGrowth` raises that language one step every `sessionsPerStep` sessions, up to `cap`, keeping the
  sessions left over. It happens whatever the player does.
- **Caught up like everything else.** Sessions are counted when a person is caught up: whole weeks at once from where
  their week was placed, then the leftover parts one by one, so a classmate followed every part of the day and one
  caught up after weeks away end at the same level. `LanguagesNow` reads someone's languages caught up; `Fire` and
  `EligibleKinds` catch both people up before comparing their languages.
- **The first real conversation.** An edge records `firstRealConversationDayPart`, once: the first conversation at
  intensity 0.5 or more when the shared level opens the world's `realConversationTier` (the second tier by default,
  past small talk).

**Why:** everyone having their own progress is what makes waiting for a classmate, and the first proper talk with
them, a moment. Not reviewed by Dean: sessions per step, the intensity for a real conversation, and which tier counts.
## D-468: A self's form comes from how the player played

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

A self has no evolution line. Its form (`game/self-form.nyx`) is worked out from play whenever the collection or the
milestones change:

- **Stage:** 1, and one more for each milestone passed (a badge, until the Shadow milestones exist), up to 12.
- **Core and accents:** the topic with the most words mastered is the core; the second and third are the accents.
  Temperament, the third layer, waits for the personality from play (S7).
- **Look:** each topic has a part on the self definition (`formParts`: a figure feature and a colour). The core's
  feature always shows and its colour tints the body; the first accent shows from stage 3 and tints the accent colour;
  the second shows from stage 6. How far the colours move is the stage's weight, a twelfth at stage 1 and all of it at
  stage 12, so a change of core shifts the look a little early on and drastically at the end. The self also stands 3%
  taller a stage. Battle draws it this way; its summary says "Form 4 of 12, shaped by Essen, with Tiere, Natur".
- **Ultimate form:** once every lexicon word is mastered, the self takes the form its definition names
  (`ultimateName`, `ultimateLook`, `ultimateColor`, `ultimateAccent`): das Selbst for the Schatten. It replaces the
  endgame's word-building mythic.
- The form isn't saved: it follows from what is (the mastered words and the milestone flags), so a loaded game shows
  the same form.
- A self's learnset words never hold its level and it is never a word master (`Growth:::SELF_TAG`): the region gates'
  word counts gate progress instead.

**Why:** Dean (2026-12-05): the final form depends on how you played, a stage per milestone, live shifts within a stage
(subtle early, drastic late), and das Selbst for every lexicon word mastered. Provisional, not reviewed by Dean: the
parts each topic adds (a placeholder until his art), the accent stages and the tint. `LEXIFERA_SELF_FORM_PROBE` lets a
test compare forms without playing that far.
## D-473: Archetypes in the memory vault's depths teach idioms and proverbs

> **Parked (audit 2026-12-06, D-573):** The vault dungeon waits for an endgame; daily review is the Review app and the class warm-up (D-530, D-550). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Slice E4 of `games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md` (Track C). Dean (2026-12-05): idioms and proverbs
come from archetypes in the vault's depths, fought as a self, which teach them on their defeat. Story
`e4-archetypes-in-the-vault-s-depths`.

- **The phrases are words.** A field lexicon whose `teacher` is "archetype" (Redewendungen, Sprichwörter; D-454) has its
  words loaded as Actions too (`ContentLibrary.AddFieldPhrases`), in no topic's pool, so only their archetype hands
  them out. Once taught they are collected (source `archetype:<id>`), practised on practice floors and reviewed in the
  vault like any lexicon word.
- **Archetypes are vault content** (`MemoryVaultSettings.archetypes`, `VaultArchetype`): a field, the floors of a
  visit it stands on (`firstFloor`, then every `every`th), how many phrases one defeat teaches (`teaches`), its
  keepsakes and greeting. On its floor, while its field has phrases the player hasn't collected, it stands in the stairs
  room with the next `teaches` of them, in the field's order; the first matching archetype wins. It doesn't bar the
  stairs. German: der Schelm (Redewendungen) on floors 3, 6, 9 and on, der alte Weise (Sprichwörter) on 5, 10, 15,
  six phrases and 40 keepsakes a defeat, so 9 and 7 defeats teach the two fields.
- **Its battle is `memory-recall` with `teaching` set**, drawn as the pack's self at the Schatten's level: its greeting,
  a lesson page per phrase (the phrase, its English, what it says word for word and its plain-German meaning), then a
  recall of each, the phrase shown with its `phrase.gap` left out and that word typed, with parries asking what a phrase
  means between them. Wrong costs Fokus as in any memory; nothing it asks passes or fails a review. Beaten, it pays its
  keepsakes, the player keeps its phrases (`BattleOutcome.collectWordIds`), and it leaves the floor.
- **A taught phrase in an ordinary memory** is asked the same way: the gap word typed, under the phrase's English.
- The content check refuses an archetype whose field doesn't exist or isn't an archetype's, or whose floors or count
  are below 1. Debug `Vault/Archetype` and `Vault/WordSources`; showcase `vault:3:archetype`.
- Content from `collector/tools/german_vault_archetypes.py` in the project files, run last by `generate_german_pack.py`.
- Tests: `the-schelm-teaches-idioms-in-the-vaults-depths`,
  `a-taught-idiom-comes-back-in-the-vault-asked-by-its-missing-word`.

**Why:** an archetype is a lesson the vault gives as a reward for going deep, and keeping its phrases as ordinary words
means the existing reviews keep them alive. Provisional, not reviewed by Dean (card questions q1 to q3): the floors, six
phrases a defeat, the gap-word recall, the names and greetings, and archetypes drawn with the Schatten's figure until
they have their own.

## D-472: Ida and the rivals are the first people the player gets close to, and closeness costs German

Slice P2, the first time the game uses Sonder (D-462 to D-464, D-470 and D-471). Story `p2-first-vertical-slice-ida-and-the-rival`.
Its question (which two people) is answered provisionally with the recommendation: Ida and the player's school rival.

- **One place talks to Sonder.** `game/relationships.nyx` builds Sonder's world from every file in the pack's
  `people/` folder (the schools' people as they are, through `SchoolPerson`, plus people of the world with the new role
  `local` and no school) and the pen pals, who have no personality in their files and get the neutral one. Ida is a
  `local`: a trainee nurse standing in the Heilbrunn bath house (a MapExtras file), German only.
- **The player's German follows the badges** (the plan's question 8): one half-CEFR step per badge, beside native
  English. Lexifera's conversation tiers by shared level: a few words from 1 (familiarity up to 0.25), small talk from 3
  (0.45), everyday life from 5 (0.7, opens friendship), anything from 8 (1.0, opens romance, which stays switched off).
  Sharing nothing caps familiarity at 0.1. A rival from the immersion school can't get close to a player who has no
  German yet; one who shares English can, which is the temptation the story doc names.
- **Conversations are dialogs.** A dialog gains `talkWith` (who), `reply` (a German question with choices and the right
  one) and `gift` (an item the person would like). After the last page the reply is asked: right is a conversation at
  intensity 1, wrong at 0.35 (with a toast naming the right answer), no reply at 0.5. A talk counts once a visit to an
  area. With the gift in the bag, the dialog offers it by its German name ("Kakao verschenken?"), and giving it is a
  gift event. The three rivals' school dialogs ask a question; Ida asks one and would like a Kakao.
- **Letters are conversations on paper.** The first reading of each of the pen pal's letters is a conversation at 0.5.
- **The People page.** A new field guide tab after Notes, drawn on the notes' screen: everyone with an opinion of the
  player, the kind of relationship, how well they know each other, how they feel, what holds it back in plain words
  ("You can only talk about simple things together yet") and what it could become. Its tab has no drawing yet.
- **Saved as `sonder`.** Save format 10 adds `sonder.relationships`: each changed edge, copied into the progress as it
  changes (`RelationshipRecord`), so saving needs nothing else. A version 9 save still loads, with nobody known yet.
  Sonder gains `AllEdges` and `RestoreEdge` for this.

**Why:** the design's "closeness costs German": understanding someone is what brings them closer, and the language you
share is what limits it. Not reviewed by Dean: the tiers' levels and ceilings, the intensities, once a visit, Ida's
personality and place, the questions, the cocoa, and that the People page sits after Notes without its own drawing. No
clock moves in the game yet (P3's integration), so feelings don't fade between visits. All the writing is placeholder.

## D-469: Wild opponents of a self are Leerstellen, overcome by beating them, and the German pack has no nets

> **Superseded (audit 2026-12-06, D-573):** There are no nets, no catching and no random encounters; you talk to the people you can see (D-502). See `games/lexifera/docs/design-audit-2026-12-06.md`.

2026-12-05, slice S4 of the Schatten (`games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`).

- **No catching:** a self can't catch. A catch item used in a self battle is refused ("A Leerstelle can't be caught.
  Beat it and it is overcome.") and isn't spent. A wild battle a self wins hands back each opponent as overcome
  (`BattleOutcome.overcomeDefinitionIds`), which the game records in the existing `caught` list. A collector pack keeps
  catching as before.
- **Leerstellen in the compendium:** in a self pack the first book is called Leerstellen. Its entries use the
  definition's `leerstelleName` and `leerstelleDescription` where it has them, else its own name and description; they
  are met, then overcome, never caught, and the filters say Met, Overcome, Not overcome and Not met. A page shows what
  the Leerstelle stands for and where it waits, and once it is overcome the words it carries; the evolution line and
  base numbers are left out. The player card, save slots and HUD count Leerstellen overcome.
- **No nets in the German pack:** the content pass `german_no_nets.py` turns every net a dialog, shop, extra, milestone,
  job, challenge, map or the vault hands out into the heal item nearest its price (netz to Brezel, stadtnetz to Kakao,
  gutes-netz to Currywurst, seidennetz to Eintopf, meisternetz to Käsespätzle, sternennetz to Sauerbraten), keeping
  each shop item once. Frau Linde gives five Brezeln. The net items stay in `items/`, and the catch kind stays in the
  contract for the example pack.
- **No new save format:** the `caught` list already holds what is overcome, so the save's shape doesn't change and save
  format 11 stays unused.

**Why:** Dean (2026-12-05): no catching, monsters become Leerstellen as placeholders, none deleted. Provisional, not
reviewed by Dean: the heal item for each net, and that lines which still talk about nets ("Nimm diese Netze") wait for
his writing pass, since all writing is placeholder. Battles still name an opponent by its monster name; the Leerstelle
names show in the compendium first.

## D-474: Every trainer of the German pack fights as one Schatten

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

2026-12-05, slice S5 of the Schatten (`games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`).

- **Contract:** a challenge opponent may be a self definition with `words`, the actions it speaks in place of its
  learnset. It fights under the trainer's name ("Lisa's Schatten"), the player's self picks up a word from those
  words when it wins, and the words a trainer teaches when first beaten come from their topics. A self definition is
  never listed in the compendium. Collector packs keep teams of monsters.
- **Speakers:** four self definitions, one per kind of speaker: `schatten-muttersprachler` (a native speaker, the
  default), `schatten-lernende` (another learner: students), `schatten-kind` (a child: Schüler, Schülerin) and
  `schatten-amt` (an official: judges, foresters). Each has its own placeholder look and colour.
- **Content:** `german_schatten_speakers.py` moves all 428 trainer challenges to one speaker self each, at the old
  team's highest level, speaking every word the old team had ready (each monster's last four learnset words up to its
  level). A check over every challenge found no trainer lost a word it used. Gym leaders keep their challenges; only
  how they fight changes. Wild encounters stay Leerstellen (D-469).
- **No new save format:** nothing a save holds changes.

**Why:** Dean's design (story-and-world-design.md, Fighting): every speaker has a Schatten, natives with grown ones, so
each fight is two selves talking. Provisional, not reviewed by Dean: the four kinds and how a trainer's name picks
one, a speaker self's numbers (health 50 to 70 and 120 experience, so one self is worth about a team of two), and
that a trainer with a bigger old team now fights a shorter battle.
## D-475: The week comes into the game: a saved clock, people where their task says, classes the player can join

Slices P3 and P4 in the game, on the cores of D-470 and D-471, after P2 (D-472). Stories `p3-day-parts-and-schedules`
and `p4-classmates-who-learn-alongside-you`. P4's question (shared English as a temptation the Schatten notices) is
answered provisionally with the recommendation: it waits for S7, which can read the shared levels off the edges itself.

- **The clock is saved.** The progress keeps Sonder's day part (`sonder.dayPart`) and the classes the player joined
  (`sonder.classesAttended`), and each kept relationship the day part it was kept at (`kept`). Save format 13, the
  number the plan reserved for P3; 11 and 12 stay with the Schatten's slices. A new game starts on Monday morning.
- **Time moves with what the player does,** never with the frame clock: joining a class takes one part of the day,
  sleeping at home (the `rest` effect) lasts until the next morning. A toast says the time after each. Travelling and
  healing at an inn don't move it yet.
- **People have weeks.** A person's file gains `schedule` (contract/person-task.nyx: weekdays and parts of the day by
  name, an area, a `spot`, an activity, what a class teaches, urgency and importance) and `languageGrowth`. A spot is the
  id of a map character in that area: it stands there only while that task is the person's task now. With no task
  covering now they are at home and can't be met. Characters no schedule names behave as before.
- **The German pack's weeks.** `tools/schools.py` writes them: class at their school on weekdays at its class time, a
  rival's outing (Noa painting at the harbour at weekends, Tomasz at work at the station on weekday days, Victoria on
  the market square on weekend afternoons and evenings), and otherwise around their school until night. Ida works at
  the Bäderhaus Monday to Saturday in the mornings and afternoons and is in the Kurpark every evening.
- **Classes.** Talking to someone in class at the player's own school asks the player in ("Join the class?"). Joining is
  a shared experience with everyone in the class and counts a class. Someone whose task won't let them stop for the
  player (Sonder's `WillStopFor`, with a pull of 0.6) says they are busy instead of their dialog: anyone in class at
  another school, and Noa while she paints.
- **Classmates learn on their own.** Each student learns German from the classes in their week: four classes a step at
  the Sprachhaus, five at the Akademie, six at the Volkshochschule, up to C2.2. A loaded game starts the clock at the
  beginning, catches everyone up to the saved part of the day, and only then puts the feelings back, letting each fade
  for the time since it was kept; so what classmates learned needs no save data.
- **The first real conversation is shown:** once, as a toast ("You and Noa really talked for the first time."), and
  on the People page with the day ("You first really talked on Monday morning."), which also says how far a learner's
  German has come ("Their German: A1.1.").

**Why:** the plan's Persona-style day parts: a coarse clock the player moves by what they choose to do, people who are
somewhere because their week says so, and classmates who get better whatever the player does. Not reviewed by Dean:
the weeks, the class times' effect on who is where, the pace of learning, the busy rule's numbers, that only classes and
sleep move time, and the busy line. All the writing is placeholder.

## D-476: A self pack's party is the Schatten alone: no inn storage, no lead, no swapping

> **Parked (audit 2026-12-06, D-573):** There is no team (D-527). See `games/lexifera/docs/design-audit-2026-12-06.md`.

2026-12-05, slice S6 of the Schatten (`games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`).

- **The party paths stay, guarded by the pack's `partySize`.** The team screen opened as an inn's storage lists only the
  party when `partySize` is 1, and its action menu has no Make lead or Bring along. A battle already offers no switch
  to a party of one, and the self's form replaces the evolution line (D-468), so neither changes.
- **The German pack has no team storage.** The keeper of each inn's team cupboard (Herr Kasten and his colleagues, 15
  inns) and their dialogs are gone; the landlords, guests and practice fights stay. Nets went in S4 (D-469). The
  content check now reports a dialog that opens the team storage in a pack with a self.
- **The example pack keeps collecting** (the plan's question 1, its recommendation taken provisionally), so the party
  code is guarded rather than deleted.

**Why:** the plan's S6: the code paths a self pack no longer reaches are fenced off and its German-only content is
removed, while the example pack keeps its monster party. Not reviewed by Dean: keeping the example pack a collector.

## D-477: The Schatten's personality grows from play, and shared English is a temptation it notices

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden behind `selfShown` (D-526). See `games/lexifera/docs/design-audit-2026-12-06.md`.

2026-12-05, slice S7 of the Schatten (`games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`).

- **A digest of play.** The progress keeps a digest (`game/self-personality.nyx`), saved with Sonder (`sonder.digest`,
  `sonder.digestDay`) without a new save version, since a save without it reads an empty one. It counts finished
  battles, the topic of every word the Schatten lands in battle, conversations, who they were with, and whether the
  player answered in German or in shared English. Every count fades by a tenth for each real day since it was last touched.
- **Four dimensions move.** These are Sonder's own dimensions, each starting at 0.5 and moving at most 0.4 either way:
  - socialDrive: talking against fighting.
  - riskTolerance: answering in German against falling back on English.
  - stabilityNeed: one topic against many.
  - relationshipPriority: how much of the talking goes to one person.

  The other five stay neutral. The profile is the player's in Sonder (`SonderWorld.playerProfile`), ready for
  attraction (P6); nothing reads it yet.
- **Temperament.** The form's third layer is the strongest one or two leanings in words ("cautious and devoted"), or
  "still finding itself". The team screen's summary adds it to the form line. It doesn't change the look yet.
- **Shared English as a temptation.** After a person's question, the Schatten may answer "(Just say it in English)"
  when that person speaks English at B1.1 or better and isn't held to German (the immersion school's students are). It
  always lands, but only as small talk, it says so, and it counts as English in the digest. Packs without a self are
  unchanged.
- **The dialog box shows a second row of answers.** It drew only the first two, so a question with three answers (Ida's)
  hid its third, and the English answer would have been hidden too.

**Why:** the plan's S7. Sonder's player has no profile, so the Schatten's stands in for it, built from what the player
actually does in German, and the easy way out of English is there to be chosen or resisted. Not reviewed by Dean: the
dimensions picked and how they are read, the daily fade, the B1.1 bar for offering English, the English reply's weight,
and the temperament words. All the writing is placeholder.
## D-478: One ally who helps in fights, by the kind of the relationship

> **Superseded (audit 2026-12-06, D-573):** There are no fights (D-486). See `games/lexifera/docs/design-audit-2026-12-06.md`.

Slice P5 of the Schatten and Sonder plan, on P2 (D-472) and the schools (D-448..D-451). Story
`p5-one-ally-slot-in-battle`. Two questions answered provisionally with the recommendation: help is offered after a talk
and the ally comes to every fight but a milestone (q1); a teacher who is a friend is a mentor, and a friend still
learning German takes a quarter off instead of half (q2).

- **Relationships change kind.** An acquaintance whose relationship Sonder says could be a friendship now becomes a
  friend ("You and Ida are friends now."), or a real rival when they are the player's rival at their school ("Victoria
  sees you as a real rival now."). Sonder's own Rival kind needs low affinity, so the game sets these two itself.
- **The offer.** After a conversation, someone who is a friend, rival or partner, likes the player at least 0.4, puts
  people first at least 0.3, isn't the ally already and hasn't offered on this visit asks "Soll ich dir bei deinen
  Kämpfen helfen?". Yes makes them the ally, replacing any other. There is one ally, saved as `sonder.ally` without a
  new save format, since an older save simply has none.
- **What an ally gives,** scaled by the school's `allyBonusPercent` (150 at the Volkshochschule):
  - a rival pushes: 25% more experience from a win;
  - a friend helps the player understand: the opponent's words do half their damage when the friend speaks German
    natively, three quarters when they are learning it too;
  - a teacher who is a friend hints: a word's tip stays a level longer;
  - a partner takes the first hit.
  Help follows the relationship as it is at the fight, so an ally who has drifted back to an acquaintance gives none,
  and the People page says so.
- **Never at a milestone.** The gyms (the challenges with a badge) are the player's own: the ally stays away.
- **Everyone at the schools talks.** Every school person's dialog is now a conversation (`talkWith`), so small talk with
  a classmate or teacher counts and any of them can become a friend and offer to help.

**Why:** the plan's P5: a Persona-like reward for closeness that shows in the battles. Not reviewed by Dean: the
numbers (0.4, 0.3, 25%, a half and a quarter, one tip level), which kinds give what, that the ally is offered rather
than chosen from the People page, and the lines. All the writing is placeholder.

## D-479: People teach their specialist fields once the two are close enough

2026-12-05, slice E2 of the endgame (`games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`, Track C). D-478 is
held by the allies slice (P5).

- **`Person.teaches`** (`contract/field-teaching.nyx`) names a field lexicon whose `teacher` is `person`, the
  conversation tier it opens at, how many words a lesson gives (4) and the line the lesson is offered with. Those
  fields' words are loaded as Actions in no pool, as the archetypes' phrases are (D-473).
- **Seven teachers, all existing map characters made Sonder people** (placeholder lines): Ida, Erste Hilfe; Frau Siegel
  at the Bürgeramt, Behörden und Amt; Steigerin Barbara at the Silberstollen, Erdgeschichte; Pjotr at Sternheim station,
  Musiklehre; Professorin Ufer at the Seenplatte station, Umwelt und Klima; Ines at Leuchtenburg, Licht und Farbe;
  Melisse, after her badge in Heilbrunn, Chemie und Periodensystem. Their dialogs gained `talkWith`; Pjotr's, Ines's and
  Melisse's also a reply question. The ones that open a board or a challenge stay small talk, so their flow is unchanged.
  They speak only German with the player.
- **When a lesson is offered:** at the end of a conversation that counted (one a visit to an area), once the shared
  German reaches the field's tier ("everyday life", five badges, for six fields; "anything", eight, for Chemie),
  familiarity is at least 20% and affinity at least 15%. The offer comes once a visit, taken or not; Not now leaves it
  for the next visit.
- **A lesson** shows one page a new word (the word with its article, its English, its example sentence and what that
  means), in the field's order, and collects them with the source `person:<id>`. No quiz in the lesson: the words are
  practised and reviewed in the memory vault like every collected word, and the Schatten doesn't fight with them.
- **The People page** says what each person teaches, how many of its words the player has, and what a lesson still
  waits for. The content check reports a bad field, tier or lesson size, a teacher no dialog talks with, and a person's
  field nobody teaches, and a taught field's word that is also a lexicon word: Behörden und Amt lost ten such words
  (Bürgeramt, Bescheid and others), which the residence permit's jobs already teach from the lexicon.

**Why:** the plan's E2, with its recommended answers taken provisionally (the card's questions q1 to q5) so the work
could go on overnight. Not reviewed by Dean: who teaches what, the tiers and thresholds, four words a lesson, one lesson
a visit, no quiz, and that teachers share no English. All the people's lines are placeholder.
## D-480: Attraction decides who meets and who could fall for whom; dates make a couple

Slice P6 of the Schatten and Sonder plan, after S7 (D-477) and P5 (D-478). Story `p6-attraction-and-preferences`. Its
three questions are answered provisionally with the recommendations.

- **Sonder's attraction is built** (`sonder/attraction-profile.nyx`), from the attraction design: each person has trait
  tags, likes and dislikes of tags, a liked personality, a receptivity and the sexes they could fall for. Physical traits
  are hand-written for named people; nothing is generated. `enableSocialAttractionSystem` can now be turned on.
- **First meetings** (q3). When the clock moves, strangers in the player's area may start talking (one quiet conversation),
  more likely the more one is drawn to the other, when both are there for the same thing, and the lonelier and more
  outgoing they are. The roll is fixed by the pair and the clock. Areas away from the player meet nobody new yet, and
  who met whom among the people of the world isn't saved.
- **Romance is each person's own decision.** Sonder allows a romance only with someone a person could fall for: looking
  for romance with the other's sex, and drawn to them at least 0.2. With attraction off, anyone could, as before.
- **The player is read by the Schatten alone** (q1). The player has no traits and no sex in the game, so people's liked
  personality meets the Schatten's (S7); a Schatten still finding itself draws nobody, since every liked personality
  in the German pack sits at least 0.2 from the middle. Teachers and Rosa aren't looking for romance.
- **Dates** (q2). A close friend who could fall for the player, while the player is with nobody, asks after a talk to
  go out. Each yes is a date: a promise (Sonder's Commitment) that takes a part of the day. Once Sonder allows it (three
  dates with Ida) they are together, and the People page says so; a friend who couldn't fall for the player is shown as
  close but not seeing the player that way. One partner at a time.
- **Taste shifts.** A partner's liked personality moves 2% toward the player's Schatten with every good moment, saved
  as `sonder.tastes` without a new save format.

**Why:** the plan's P6 and the story doc: romance is optional and everyone has their own preferences, so not everyone
is into the player, and who the player is in German is what people react to. Not reviewed by Dean: every number, the
trait tags each person has, who is looking for romance, that people ask the player out rather than the other way round,
and the lines. All the writing is placeholder.

## D-481: Close friends and partners teach the words that come from closeness

2026-12-05, slice E3 of the endgame (`games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`, Track C), after E2
(D-479) and P6 (D-480). Story `e3-words-that-come-from-closeness`; its questions q1 to q6 are answered provisionally with
the recommendations.

- **Nobody's people file says who teaches these.** The three closeness fields (Umgangssprache and Schimpfwörter, whose
  `teacher` is `close-friend`; Liebe und Sexualität, `romantic-partner`) are taught by whoever's relationship with the
  player is of that kind, as Sonder keeps it: a friend or a partner for the first two, a partner only for the third. An
  acquaintance or a rival teaches none of them, and a person stops as soon as the relationship stops being of the kind.
  Words already taught stay collected.
- **Each closeness field carries a `lessons` block** (`contract/field-teaching.nyx`, the same shape as a person's
  `teaches` plus `minimumFamiliarity` and `minimumAffinity`), written by the field lexicon tool from a `# lessons:` line:
  Umgangssprache at tier 3, familiarity 50%, affinity 40%, four words; Schimpfwörter at tier 3, familiarity 65% (just
  under the tier's 70% ceiling), affinity 50%, three words; Liebe und Sexualität at tier 4, familiarity 60%, affinity 50%,
  four words. Offer lines are placeholder. Their words load as Actions in no pool, like E2's.
- **One lesson a visit with each person, from the open field the player has the smallest share of.** On a tie the
  partner's field comes first, then a close friend's (the one needing less closeness first), then the person's own
  specialist field. So a close friend who is also a teacher alternates between slang and their field.
- **Mildest first.** A closeness field's words are taught plain, clinical and neutral first, then casual, rude and
  offensive, in the field's order within each. A page names the register after the word when it is casual, rude or
  offensive: "die Knete (casual): the dough, the cash".
- **Sources:** `friend:<personId>` and `partner:<personId>`, beside E2's `person:<personId>`.
- **The People page** adds a line for each closeness field a friend or partner teaches ("Umgangssprache, from
  closeness: you have 4 of its 59 words."), followed by what it still waits for. The content check reports a closeness
  field without lessons or with a tier, lesson size or closeness out of range.
- **No setting to keep rude and offensive words out** for now: they only come when a friend or partner offers, and the
  player can say Not now.

**Why:** the plan's E3 says the same mechanism as E2, keyed on the relationship's kind, so the words can't be farmed.
Not reviewed by Dean: the thresholds, that a partner also teaches the close-friend fields, the smallest-share rule and
its tie order, mildest-first order, and no content setting.

## D-482: A promise is not a guarantee: partners can stray, feel guilt and break up

Dean's correction (2026-12-06) to P6, which treated a date (Sonder's Commitment) as a promise of exclusivity: Sonder is
meant to allow people who would cheat on a partner. When it is in their personality and a moment arises, they can; it
changes them a little (guilt, for those predisposed), it can end the relationship, and it knocks on to everyone involved,
so the people the player knows change through their own lives. Story `p7-partners-can-stray-temptation-guilt-discovery-and-breakups`.

- **Lives of their own** (`sonder/sonder-lives.nyx`, flag `enableLivesOfTheirOwn`, on in Lexifera). When the clock
  moves, people in the player's area who know each other may spend the part of the day together: friends, partners and
  rivals anywhere, acquaintances only when there for the same thing. Free friends who could fall for each other go out
  (Commitment), and become a couple once both sides allow it. Each person spends a part of the day with one other at
  most, and has a moment with only the first two they know, so a crowded area costs no more than a small one.
- **Temptation.** Someone with a partner, with someone else they could fall for (who could fall for them, and is free
  or keeps to their own partner loosely), may stray: temptation = attraction x (1 - partnerExclusivity) x
  (0.5 + riskTolerance) x (1 - guilt) x (1.5 - liking for the partner). Strictly faithful people and people weighed down
  by guilt are never tempted.
- **What straying does.** Time together for both, a secret kept, guilt up by 0.6 x (1 - selfishness), and how strictly
  they keep to one partner moves: up by guilt, down by selfishness, so the guilty firm up and the self-serving find it
  easier each time. Guilt fades 2% a part of the day.
- **Finding out.** A partner in the same place catches them half the time (the player is always there); otherwise guilt
  may make them confess later. The betrayed partner feels a Breach (softer when told), resents the lover if they know
  them, and ends it when their trust or liking falls under 0.3. Their friends who know the one who strayed think less of
  them. A partner who ends it falls back to friend, rival or acquaintance by the numbers.
- **The player.** The player's partner can stray. When the player catches them or they confess, the toast says so, the
  People page says the player hasn't said what they'll do, and the next talk asks to be forgiven: forgiven, they stay
  together; "It's over" ends it. Someone free who doesn't mind may ask out a player who is taken, and someone tempted
  may ask though they have a partner; a date then is straying, and the player's partner finds out when they know the
  other person, or by chance. News of couples forming, ending and straying found out reaches the player when they know
  someone involved.
- **Saved** without a new save format: guilt, faithfulness and secrets as `sonder.consciences`; the edges between
  people that a life event touched go in `sonder.relationships` beside the player's.
- **Timing.** The timing town now has attraction, couples and lives on; a part of the day took about 4.3 ms on a
  four-core cloud machine (it was 1.9 before attraction), so its budget went from 4 to 8 ms, twice that as before.

**Why:** Dean's rule above. Not reviewed by Dean: every number, the shape of the temptation formula, that
acquaintances only keep company at a shared task, that only the first two people someone knows get a moment each part
of the day, that the player's partner always risks being seen by the player, the forgiveness choice and its lines, the
asking rules while taken, and the day-part budget. All the writing is placeholder. Supersedes D-480 where it calls a
date a promise of exclusivity.

## D-484: Everyone on the maps is someone in Sonder

Dean's rule (2026-12-06): every NPC in the world is part of Sonder, the people on the routes between towns too, so the
world is one web of everyone that changes as they live their own lives. Story `p8-everyone-in-the-world-is-in-sonder`.

- **Who joins.** Every character on every area's map and its map extras, keyed `<area id>/<character id>` (ids repeat
  across maps), except a character standing at a people-file person's spot, one with a people-file person's name (their
  story appearances), and creatures (a character with a `definitionId`). About a thousand people.
- **What they are.** Generated from a hash of their key, the same on every load (`game/world-people.nyx`): nine
  personality values (most keep to one partner: partnerExclusivity 0.35 to 1; selfishness at most 0.6), two traits of
  their own and two they like, a little taste in personality, receptivity 0.3 to 0.9, and romantic interest in the other
  sex (both for one in ten). Their sex comes from a word in their name (Frau, Herr, Tante, Opa, ...), a name ending in
  -in, -a or -e, else the hash. Children (kind, junge, maedchen, schueler in the id or name) have the sex `child`, which no
  romantic interest names, and none of their own. German natives with up to A2 English; in the English land (regions 1
  to 3), English natives with up to A2 German. They keep no week: they live where they stand.
- **The starting web.** Each person knows the two after them on their map (in a ring), 20% of pairs as couples when both
  could fall for each other and are free, 30% as friends, the rest acquaintances; the first person of each area knows
  the first of the next. Built again on every load, after the clock is replayed, with the save's edges laid over it, so
  only changes are saved and no save format changes.
- **Talking.** Speaking to any of them is quiet small talk (a conversation at 0.5), so they reach the People page,
  headed "from <area>".
- **Coming back.** An area the player left a day or more ago lives one round of people's own lives on arrival, and its
  news is told like any other part of the day.
- **Cost.** People without a week are kept as residents of their home area rather than placed in every part of the
  week; each person weighs at most two strangers a part of the day (further along each time, so every pair gets its
  turn); contact likelihood reads each person's task once; attraction goes over the preferences once. The game's debug
  values and People page read `knowPlayer` and the named people instead of everyone. The timing test's new town of a
  thousand townsfolk, twenty in the player's area, takes about 4.5 ms a part of the day (against 4.4 ms for the 300-person
  town after P7) and coming back a day later about 0.5 ms; both budgets are 8 ms. Building the townsfolk adds well under
  a second to loading.

**Why:** Dean's rule above. Not reviewed by Dean: every generated number and share, the sex and child heuristics,
skipping creatures and name matches, that a return lives one round only (Dean wants more: towns should change a lot
while the player is away, which a later slice works toward with a per-frame time budget and a queue of owed rounds),
the two-strangers cap, and the headline. All the writing is placeholder.
## D-485: Twelve parts of the Shadow replace the gyms, set off by the old gym leaders

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden (D-526) and badges are gone; milestones will come from the school (Dean, 2026-12-06). See `games/lexifera/docs/design-audit-2026-12-06.md`.

2026-12-05, feature `shadow-milestones-replace-gyms-and-badges` (story M1). The story doc's open question 1, answered
provisionally with placeholder writing (Dean asked for building to go on with placeholders; all of it is his to rewrite).

- **The twelve parts, one per half-CEFR step, in region order:** the fear of sounding stupid (A1.1, Frau Steiner),
  homesickness (A1.2, Herr Faden), impatience (A2.1, Frau Glocke), hiding behind English (A2.2, Kapitänin Welle),
  pride, hating being a beginner (B1.1, Professorin Weise), perfectionism (B1.2, Meisterin Amboss), loneliness (B2.1,
  Kellermeisterin Traube), comparing yourself (B2.2, Leuchtturmwärterin Lumen), the polite mask (C1.1, Meisterköchin
  Würze), exhaustion on the plateau (C1.2, Kurärztin Salvia), the inner judge (C2.1, Oberrichterin Justa) and the
  stranger you were when you came (C2.2, Astronomin Vesper).
- **A challenge with a `shadowPart` block is a milestone** (`contract/shadow-part.nyx`): step, level, the part's German
  name and English gloss, who sets it off and what happens with them (`setOffLines`), the certificate and its letter.
  Its `badge` is the certificate's name ("Zertifikat A1.1").
- **A confrontation is the existing word battle** against the part, one definition per part (`schatten-teil-<key>`,
  tags `self` and `part`, so it isn't listed as a Leerstelle), fighting as "Dein Schatten: die Angst". It keeps the
  gym's level and every word the gym spoke, so no word the gym taught is lost and the difficulty curve doesn't move.
  A monster battle's opponent can now carry its own `name`, and a challenge its own `opener` line.
- **The gym buildings stay** as the person's place (Frau Steiner's classroom, Herr Faden's tailor's shop and so on):
  same maps and doors, new names, and new dialogs for the person after the milestone and at the locked door.
- **Flags keep their `won:gym-*` ids**, since saves and over sixty requirements use them. About 490 other German pack
  files still say badge, gym or Arena; story M3 sweeps them once the real writing exists.
- Content is written by the project-files tool `collector/tools/german_shadow_milestones.py`, run last by
  `generate_german_pack.py`; S5's speaker tool now leaves milestone challenges alone.

**Why:** the story doc settles that each region ends with confronting a part of the Shadow, set off by the former gym
leader and faced alone; reusing the word battle builds it now without a new rule set. Not reviewed by Dean: the twelve
parts and their order, who sets off which, that the confrontation is the word battle, that the buildings stay.

## D-483: A milestone is faced alone, and the certificate comes by post once the player moves on

> **Parked (audit 2026-12-06, D-573):** The Schatten is hidden (D-526) and badges are gone; milestones will come from the school (Dean, 2026-12-06). See `games/lexifera/docs/design-audit-2026-12-06.md`.

2026-12-05, story M2.

- **Set off first, then faced:** trying the person's door with its requirement met plays the person's `setOffLines`
  (speaker the person), and the confrontation starts as that dialog closes. The HUD says "Go in to Frau Steiner".
- **Alone:** milestones are the badge challenges `progress.milestoneChallengeIds` lists, which the battle already keeps
  the player's ally out of (D-478).
- **By post:** winning sets `post:due:<challenge id>`. Entering another area turns it into `post:arrived:<id>`, and as
  soon as the player stands still a letter from their school (from "The language school" when they have none) brings
  the certificate. A certificate is held once its milestone is won and nothing about it is in the post, so saves and
  tests that set `won:gym-*` hold their certificates with no letters to read. No save format change.
- **Gates don't wait for the post:** what a milestone opens keeps checking its `won:` flag.
- **Counted as milestones:** the player card says "Milestones 3 of 12", the last part faced and the latest certificate,
  and lists the certificates where it listed badges; the pause list and the save slots say milestones. A pack without
  Shadow milestones still says badges.
- **A `door:<areaId>:x:z` showcase** stands the player at the door above that tile and opens it as if its requirement
  held, for tests and screenshots.

**Why:** the story doc says the certificate follows the person: the paperwork catches up with the change, so it comes
after, and moving on is the simplest "after" the game has without making the day parts drive it. Not reviewed by Dean:
the trigger (next area entered), the letter's sender and wording, and that the certificate is only a record for now.
## D-493: Lexifera's sound can be turned off, and the choice lasts

Dean (2026-12-06) asked for a mute button so he doesn't have to listen to the music all the time, then asked for it to
turn off all sound for now, with a settings menu for single sounds later. M out in the world or on the notepad turns
all sound off or back on, and the notepad has a Sound line (after Mastery) that does the same and says "on (M)" or
"off (M)". A toast says what happened out in the world.

- **What is muted.** The engine's `master` bus, so music, stingers, ambience, effects and menu sounds all go quiet. The
  music stems keep running and easing underneath, so turning the sound back on comes in where the music has got to.
  Volumes per bus are left for a settings menu later.
- **Saved on its own.** `settings/sound-settings.nyx` writes `{"soundMuted": …}` to the save `<prefix>-settings`
  (`lexifera-settings` when playing, `test-settings` in the tests), type `LexiferaSettings`, format 1. It isn't part of a
  save slot's progress, so it holds for every slot and the title menu, and the save format stays at its version.
- **Where M works.** Only out in the world and on the notepad, because a typed answer and the compendium's search read
  every letter key, M included.
- **The icons.** `icons/menu-sound.png` and `icons/menu-sound-off.png` are stand-ins drawn by script for Dean to
  redraw.

**Why:** Dean's request. Not reviewed by Dean: M as the key, the line's place in the notepad, and the stand-in icons.
Card: `lexifera-music-mute` story on the `collector-layered-audio-field-guide-sounds-and-area-ambience` epic.
## D-486: Conversations replace word battles with people (direction approved)

Dean (2026-12-06) asked for a combat overhaul: guided conversations instead of picking a word and naming its meaning,
with Sonder and the word collection taking the place of the RPG elements. Design:
`games/lexifera/docs/conversation-design.md`; epic `lexifera-conversations-replace-word-battles`. Nothing is built.

- A conversation is a new rule set, `conversation`, beside `monster-battle`, `gap-fill` and the rest, so it plugs into
  the battle framework and `BattleOutcome` like every other rule set. The example pack keeps the monster battle.
- It is a run of exchanges: the player's line, the other person's answer, and working out each word in it the player
  hasn't collected (the Leerstelle). Fassung falls on a wrong guess; an Understanding bar fills on a right one; reaching
  the last exchange with Fassung left wins.
- Understood words are collected at the end, won or lost; missed words are seen.
- Answers are found, from region 3, in a sentence index of every German sentence the pack has, tokenized into word ids
  through `word-forms.calamus` and a table of function-word forms, picking a sentence with exactly N words unknown to
  this player. Regions 1 and 2 use written scripts per situation, since a beginner matches almost no lexicon sentence.

**Why:** Dean's direction above; comprehensible input one step past what the learner knows is how the game should teach.
Dean approved the direction on 2026-12-06 ("a good direction for now"), with details to be adjusted from playtesting.
The rule set split, the Understanding bar, the numbers and the sentence index are not individually reviewed.

## D-487: The game offers the player's lines; the player picks one (provisional)

From the conversation design (D-486), question 1 on story C2. The game offers two or three lines that fit the situation,
built from the player's phrases and collected words, and the player picks one. A line that doesn't fit costs no Fassung
but moves nothing. Later regions put a grammar gap (article, ending, case) in the player's own line, so the move check's
question kinds and the introductions schedule still open in order.

**Why:** Dean asked for moves chosen from known words and context; picking among a few keeps the player speaking.
Not reviewed by Dean; the alternative is the game choosing the line outright.

## D-488: Repair phrases are moves (provisional)

From the conversation design (D-486), question 5, on story C4. "Wie bitte?", "Noch einmal, bitte", "Langsamer, bitte"
and "Was bedeutet ...?" are phrases the player learns in Maplebrook. Saying one makes the other person say it again more
simply (the Leerstelle swapped for a known word or explained), costs a little Fassung (a tenth, against a quarter for a
wrong guess) and some of the speaker's patience, from Sonder's personality.

**Why:** asking again is the real skill a beginner needs with fast speakers. Not reviewed by Dean, nor the numbers.

## D-489: Losing a conversation ends it where it happened (provisional)

From the conversation design (D-486), question 6, on story C7. At zero Fassung the player falls silent and the talk ends
politely; there is no blackout to the last heal point. Words understood are still collected. Fassung comes back with
rest, tea and time. A named person likes the player a little less (an awkward moment in Sonder, more with an impatient
person); a stranger can be talked to again later.

**Why:** Dean: failing someone who speaks over your head can hurt affection in Sonder. Not reviewed by Dean.

## D-490: Maplebrook grows and teaches the first phrases (provisional)

From the conversation design (D-486), question 10, on story C5. Maplebrook (Ahornbach) grows by about half (a square,
a bakery, a train halt) and gets six phrase quests: Mum (greetings), Mrs Linden (names, ja and nein, the Schatten), Frau
Sommer (how are you), the baker (please, thanks, ordering), Mr Maple (where is) and Mia (repair phrases). Each ends in a
taught conversation with every word glossed. About 20 phrases and 30 words by the gate, which asks for the phrasebook's
first chapter instead of the greetings gap-fill; Mr Maple's greetings become the last taught conversation.

**Why:** Dean asked for quests in a bigger first town that teach a starter set of words and phrases. Not reviewed by
Dean: the size, the six people and the phrase lists. All writing is placeholder.

## D-491: The conversation rule set's first numbers (provisional)

Story C2 of the conversation design (D-486) builds `rules/conversation.nyx`, a content-neutral rule set, and one test
conversation, `feldweg-gespraech-lena` (Lena on Field Lane, from the design's sample), which nothing in the world starts
yet.

- Fassung counts in tenths of a wrong meaning: a conversation's `fassung` (wrong meanings allowed, 4 by default) times
  10. A wrong meaning costs 10, "Wie bitte?" costs 4, and a line that falls flat costs nothing.
- A word is a Leerstelle when the pack's WordForms table names it, it isn't one of the pack's little words, it has an
  `english` meaning, and the player hasn't collected it. Names and words the table doesn't know are never asked, so a
  talk never asks about "Lena" or "Ahornbach". Until the sentence index (C1) and collectable function words, little words
  count as known.
- Wrong meanings come from the challenge's `distractors` first, then from words of the same topic and kind.
- Won or lost, every understood word is collected (source `conversation:<challengeId>`) and counts a landing; on a win
  every collected word the player said in a fitting line counts one too; missed words are marked seen. `BattleOutcome`
  gains `collectWordSource` and `seenWordIds` for this, and the game now collects before it lands, so a word collected in
  the same outcome counts its landing.
- Repair re-asks the same Leerstelle: with the answer's `simpler` line when it has one, else with the English of the
  whole answer as help.
- The general battle screen shows it for now: the player's lines and the meanings as buttons, the Leerstelle in brackets,
  Fassung on the player's card and Understanding (right meanings over meanings asked) on the other's. The conversation
  screen is story C3.

**Why:** Dean approved the direction on 2026-12-06 and wants to tune it from playing it, so the rule set comes first with
simple numbers that are easy to change. Not reviewed by Dean.

## D-492: The sentence index is baked content, read one sentence at a time (provisional)

Story C1 of the conversation design (D-486). A content tool in the project files,
`collector/tools/german_sentence_index.py` (run last by `generate_german_pack.py`), writes the German pack's
`sentences.calamus` (type SentenceIndex, `contract/sentence.nyx`): every lexicon, action and field word's example
sentences and every gap-fill lesson question, filled in, as text, English, and one id per token. On 2026-12-06 it indexes
6,478 of 7,606 sentences.

- A token's id comes from `word-forms.calamus`, then from the word's own id, then from the verbs' Präteritum, present
  and participle forms, then from an inflected adjective's base (neue, alten), an imperative's infinitive (mach, hoer)
  and a short list of irregular forms (sei, wäre, gib, nimm). Little words are `~`, numbers `#`, names `=` (a list of
  common names and places, or a word the English repeats).
- A sentence with any token still unknown is left out, and the run lists those tokens (kam and ging are found; beiden,
  letzten, aufs and ans are not yet), so the forms table can grow later. A lesson where most tokens are unknown is English
  (the English road) and is skipped quietly.
- A sentence whose English is a hint rather than a translation (it has "..." or, for a lesson, brackets) is left out,
  and a word of its own wins over a phrase the forms table names a part of (kleine is klein, not der-kleine-finger).
- The game keeps the index as JSON and reads one sentence when asked, instead of building thousands of values at every
  start. Its content check runs only with `LEXIFERA_SENTENCE_CHECK` (test
  `the-sentence-index-names-a-word-for-every-token`). It adds about 1.1 MB to `content.json` (9.1 to 10.2 MB).
- Nothing reads it yet: region 1 and 2 conversations are written scripts (D-486), and the index takes over from region
  3 (story C11). The situations a sentence fits are not in the index yet; they come with C11.

**Why:** the conversation design needs answers known but for N words, and only a word-level index can count them. Not
reviewed by Dean.

## D-494: Topic talks, an offline topic engine over hand-written lines (provisional numbers)

Story C12 of the conversation design (D-486). Dean (2026-12-06) asked for conversations where the other person brings a
topic, the player builds a reply from their own words and the other person responds to it, and chose a topic engine:
game AI in the older sense, fully offline, with no language model anywhere (not in the game, not as a hook, not to write
the lines).

- A new rule set, `topic-talk` (`rules/topic-talk.nyx`), beside the scripted `conversation` rule set (D-491), which stays
  for taught conversations. It shares C2's Fassung, repair, Leerstellen and outcome.
- Topics are content (type ConversationTopic, `topics/` in the German pack): openings, lines and the player's moves. A
  move may have a gap filled from the player's collected words of a topic and kind, offered as up to four tiles.
- The other person's answer is chosen by rules: lines answering the player's move, the ones naming the player's word
  first, then the one whose unknown words come closest to the speaker's number (C2's rule).
- A talk ends on the player's goodbye, when the topics run out (won), after `turns` moves (12) or when Fassung does.
- Two topics so far (herkunft, essen) and one test talk, `feldweg-plaudern-lena` (test
  `a-topic-talk-answers-the-word-the-player-chose`). Moves are chosen with the same choice keys as a battle until C3's
  screen draws tiles of their own.

**Why:** a reply built from the player's own words makes what they have collected matter in every talk, and rules over
written lines keep every sentence checked and the game offline. The numbers (12 turns, four tiles) are not reviewed by
Dean.


## D-495: Lexifera's tile maps stay the source; the 3D world is generated from them

Dean asked (2026-12-06) whether Lexifera can move from its top-down tile world to true 3D on Lantern's terrain. The
assessment is `games/lexifera/docs/true-3d-assessment.md`; the epic is `lexifera-true-3d-world`.

- The tile map (`contract/tile-map.nyx`) stays the game's map and the unit of its rules: encounters, exits, gates,
  pickups, needs, trainers, people's spots and routes, the save's tile and every test that walks by tile keep reading it.
- The 3D form of an area (a terrain from its `heights`, pieces for cliffs, stairs, water and buildings, colliders for
  what blocks) is generated from the map at bake time, so the shipped game reads only baked data, as the asset rule asks.
- Throwing tiles away is not planned: it would mean rewriting the content contract, the 164 maps and their generators,
  the memory vault's floor builder and most of the field logic.

**Why:** the renderer already draws Lexifera in 3D; what is 2.5D is the camera, grid movement and tile-built scenery.
Generating from tiles changes those without touching the content or the rules. Provisional, not reviewed by Dean.

## D-496: True 3D is built in region 1 only, one step at a time

- Region 1's 18 maps (`ahornbach`, `feldweg`, `lindenstadt`, `wiesenpfad`, `dunkelwald`, `steinburg` and their
  interiors) move first; regions 2 to 12 stay on the tile view until Dean is happy with region 1, then follow region by
  region.
- Each area says which view it uses. Later regions may break meanwhile: a break is written on the card that moves that
  region, and a later-region test that breaks is skipped with that card's key.
- The steps are separable and come in this order: measure (V0), camera (V1), terrain from tiles (V2), free movement (V3),
  people (V4), the world around an area (V5), art (V6).

**Why:** Dean's direction (2026-12-06): during large design changes, get the start of the game right first, keep updates
small and fast, and push changes out once he settles them. Order and slices provisional, not reviewed by Dean.

## D-497: With free movement, the player's tile is the one under their feet

When Lexifera's movement stops being one tile per step (V3):

- The player's tile is the tile under their feet, and every arrival rule (exit, tall grass, pickup, field skill,
  trainers) runs on entering a new tile, so `ExploreMode.Arrive` keeps its meaning.
- Interaction picks the nearest person, sign, gate or well within reach in front of the player, falling back to the faced
  tile.
- What blocks (walls, closed gates, water without the skill, ledges, people) becomes colliders, rebuilt when a gate opens
  or a skill is learnt.
- The save keeps the tile and adds a position and facing; an older save stands the player at its tile's centre.

**Why:** keeps every tile rule and the content's coordinates working unchanged. Provisional, not reviewed by Dean;
whether free movement happens at all is his first open question.

## D-498: Lexifera keeps one-metre tiles until region 1 shows what scale it needs

The generated world stays at one metre a tile in V1 and V2. V0 shows Ahornbach at 1, 1.5 and 2 m a tile, and Dean picks;
interiors keep an overhead camera whatever the outdoor camera is.

**Why:** the maps were drawn at top-down RPG scale (one-tile lanes, houses three tiles wide), which is tight for a
shoulder camera, but scaling changes walk times and feel, which only playing decides. Provisional, not reviewed by Dean.

## D-499: Lexifera's walking tests steer to tiles

When movement is free, `LexiferaRig` gains "walk to tile", which steers the player at a tile's centre until
`Lexifera/Tile` says they are there, and the walking tests use it in place of one key press per tile. Tests that only
read `Lexifera/Tile` don't change.

**Why:** a timed key press no longer means one tile, and tests that depend on timing flake. Provisional, not reviewed by
Dean.

## D-500: Region 1's outdoor areas become one open world; interiors and caves stay behind doors

Dean asked (2026-12-06) whether the 3D world can be open rather than stages you transition between, since a modern game
would be. Slice V5 of `lexifera-true-3d-world`.

- Region 1's six outdoor maps are placed in one world frame at bake time, each at the offset its exit pairs give, checked
  for overlaps, with generated border ground filling the gaps between their rectangles.
- The game builds a neighbouring area's scenery when the player nears it and clears it when they are far, spending a
  budget a frame; the player's area is the map whose tiles they stand on, and arriving happens on crossing its edge.
- Interiors, caves, battles and conversations stay separate scenes.
- Later regions follow after region 1, region by region; their generators place maps in one frame from the start.

**Why:** region 1's exit pairs already agree, so its maps can be joined without redrawing them, and tile logic, saves
and Sonder keep working per map. Provisional, not reviewed by Dean.

## D-501: True 3D means a turnable camera and free movement

Dean's answer (2026-12-06) to the first open question of `lexifera-true-3d-world`: Lexifera's true 3D is a camera the
player turns and free (analogue) movement, like modern Pokémon or Persona, not a lower camera over grid steps. So slices V3
(free movement) and V4 happen, and NPCs need a new navigation system rather than tile stepping (story V4). Tiles stay the
source and the unit of the rules (D-495, D-497). Region 1 only for now (D-496).

**Why:** Dean's decision.

## D-502: No random encounters; you talk to the people you can see

Dean (2026-12-06): there are no random encounters any more. The player talks to people they can see in the overworld.
In region 1, tall-grass zones stop rolling encounter tables (story `retire-random-grass-encounters-in-region-1`), and what
the tables gave moves to visible people or goes, in step with the conversations design (D-486..D-492). Later regions keep
their tables until they move.

**Why:** Dean's decision. Not decided yet: what replaces each table entry.

## D-503: Region 1's outdoor areas use a turnable follow camera over the grid, as the first step

Slice V1 of `lexifera-true-3d-world`, before free movement exists:

- `FollowCamera` has two views. **Overhead** is the old fixed view looking north, kept for interiors and for every area
  not yet moved. **Follow** orbits 6.4 m from a point 1.1 m above the player's feet, with a 55° lens. It turns with Q and
  R or the right stick at 2.2 radians a second, tilts with the right stick between about 5° and 70° (starting at 19°), and
  both turns and tilts while the mouse is dragged with the right button held (0.006 radians a pixel), because Dean asked to rotate
  it round the character. Changing view (a door) eases over a half-life of 0.18 s.
- The follow view starts each game looking north and keeps its turn across areas. Grid steps are read from where it
  looks: the stick is turned by the camera's yaw and the stronger axis wins, so at the start up is still north and the
  walking tests don't change.
- Which areas: region 1's outdoor areas. `LEXIFERA_VIEW=tiles` keeps the overhead view everywhere (for comparing), and
  `LEXIFERA_VIEW=3d` follows in every outdoor area.
- The cutaway stays as it was. There is no camera collision: Lexifera has no collision world until the generated ground
  (V2, V3).
- `LEXIFERA_PREVIEW_WORLD_SCALE` (measuring only, V0; a percentage) shrinks the player, the people and the follow view by
  100/percent, which frames the area as it would look were the world that much bigger.

**Why:** the cheapest way for Dean to feel the turnable camera he asked for (D-501) with nothing else changed. Not
reviewed by Dean: the distances, the lens, the turn keys and speed, and keeping the turn across areas.
## D-504: The conversation screen: a speech bubble over the arena and a talk panel (provisional)

Story C3 of the conversation design (D-486), region 1 first. Both conversation rule sets (`conversation`, D-491, and
`topic-talk`, D-494) set the session's `scene` to "conversation", and the battle screen then draws them its own way:

- What the other person said last (`BattleSession.opponentSaid`) sits in a speech bubble across the middle of the arena
  (`ui/talk-bubble.chaos`), the word being asked about on an ochre highlight. The bubble stays up through the player's
  next turn, so they can read it while answering.
- The panel below (`ui/talk-panel.chaos`) has the player's turn on the left ("The new word" or "Your turn", the question,
  the line under it) and the choices on the right, two to a row unless a label is long.
- Fassung and Understanding stay on today's two health cards. The mockup's "You said" card and phrase cards wait for
  phrases (C4).
- A word whose English meaning is written the same as the German ("in") is no longer asked about: the player reads it
  without help.

**Why:** the first playable step towards the mockup, small enough to judge in play. Not reviewed by Dean.


## D-505: Region 1's ground is one terrain baked from the authored map, and the follow view's world is twice the figures' size

**Context:** Dean (2026-12-06): "the world still needs to be recreated with a terrain", before any frame-rate work in
Dunkelwald; the terrain must be the same every time ("we don't want" procedural); and of the scales tried, "2 is the right
answer".

**Decision:**
- In the follow view (region 1 outdoors) the ground is one smooth terrain per area, baked from the map's heights when the
  area loads (`world/ground-terrain.nyx`): two cells a tile, each tile's middle at the height the walker stands on, shared
  sides and corners at the highest neighbour, vertex colours mixed from the tiles' ground colours and tinted towards rock
  where the ground drops more than half a metre. The tile slabs, earth columns, ramps and corner pieces are not built
  there. Everything else stands where it did. Meshes are kept per area for the session.
- The engine gains `lantern:::meshes:::BeginTerrain`, `SetTerrainVertex` and `FinishTerrain` (`TerrainDraft`): a
  rectangular terrain with a colour per vertex, one mesh per 32 by 32 cells so the renderer culls by chunk.
- Nothing is generated at random: the authored map is the only source, so the same map gives the same ground.
- The follow view draws the player and people at half size (`LexiferaGame.WORLD_SCALE` 2): one map square reads as two
  metres. Steps keep their timing for now, so the player covers ground twice as fast for their size until free movement
  (V3) sets real walking speeds. `LEXIFERA_PREVIEW_WORLD_SCALE` still overrides
  it for comparing. Houses and doors now look big next to the player; they are adjusted in the next slice.

**Why:** the quickest way to put real ground under region 1 for Dean to steer, with rules, tests and content untouched.
Hand-designed hills and valleys come later, as does free movement (V3).

## D-506: In the follow view houses are drawn 0.6 times as tall

**Context:** at world scale 2 (D-505) the doors stood twice the player's height; Dean: "the houses will need adjusting a
little".

**Decision:** `AreaScene.buildingHeightScale`, set to `LexiferaGame.BUILDING_HEIGHT_SCALE` (0.6) in the follow view,
scales storey heights, doors and windows (the roof by 0.8). Footprints stay on their tiles, so exits and rules are
untouched. The tile view keeps 1.

**Why:** a door a little taller than the half-size player, with the least change. Street lamps and other tall pieces are
left for a later pass.

## D-508: In region 1's follow view the player walks freely, and the tiles keep their rules

**Context:** Dean (D-501): true 3D means "turnable camera with free movement". V3 on the board.

**Decision (first slice, provisional):**
- In the follow view the stick moves the player in any direction, from where the camera looks
  (`FollowCamera.WorldDirectionFor`), at up to one tile per step time (walking 0.2 s, running 0.12 s, riding 0.075 s),
  scaled by how far the stick is pushed. Keys give full speed. `GridWalker` keeps the player's position in tiles
  (`freeX`, `freeZ`), and the tile they stand on is the nearest one.
- The tile rules still decide everything. The player crosses into a tile only when a step onto it would have been
  allowed (`IsWalkable`: walls, gates, people, heights, skills). Crossing counts as arriving (exits, pickups, trainers).
  A refused crossing stops the player 0.45 of a tile from the tile's middle, gives the refused step's word once per
  push, and lets them slide along the other axis.
- Height comes from the middles of the four tiles round the player, blended. A tile they couldn't step to counts as their
  own height, so they are never lifted up a cliff they're standing beside.
- What's "ahead" for E is still the nearest of the four directions they face.
- The test rig's `StepOnce` holds its key until the tile changes (6 to 16 frames), so walking tests read the same on the
  grid and off it. `running-shoes-and-the-bike-speed-up-the-walk` now expects the distances free walking covers.
- Not yet: real collision with pieces (V3b, on the colliders the terrain work bakes), diagonal-only gaps between
  blocked tiles, and people walking freely (V4).

**Why:** the smallest change that lets Dean walk freely in region 1 while every rule, piece of content and save still works
by tile (D-497, D-499).

## D-507: Region 1 has no random encounters (provisional)

Dean (2026-12-06): no random encounters; the player talks to people they can see in the world (the follow camera and
free movement are coming, D-501..D-503). Region 1 goes first, as with every large design change.

- A step into a grass zone in region 1 (Ahornbach, Feldweg, Lindenstadt, Wiesenpfad, Dunkelwald, Steinburg and their
  interiors) no longer rolls the zone's table: `LexiferaGame.RandomEncountersHere` is false when `Pack.RegionOf` is 0.
- The zone data stays, so the map generators, the grass's look and regions 2 to 12 are unchanged; packs without regions
  (the example pack) keep their grass too. The zones go once every region has moved.
- What region 1 loses: wild Leerstellen to overcome and their experience. Words still come from visible people
  (trainers' first wins, lessons, minigames) and bags. People who start conversations in region 1 are the
  conversation slices' work (C3, C5), not this one.
- Jonas on Field Lane and the Leerstellen introduction no longer send the player into the tall grass
  (`german_no_monster_talk.py` in the collector tools carries the new lines).
- Provisional, not reviewed by Dean: dropping the tables' Leerstellen in region 1 for now rather than placing them as
  people (card retire-random-grass-encounters-in-region-1, q1).

## D-512: Phrases as content and the phrasebook, collected when said (provisional)

Story C4 of the conversation design (D-486), region 1 first:

- `Phrase` is a content type (`contract/phrase.nyx`; the German pack keeps them in `phrases/`): its German and English,
  with `{word}` for a gap, the situations it fits (greet, introduce, ask-how, ask-where, ask-back, like, thank, repair,
  farewell, ...) and the lexicon words in it. Ten for region 1: Hallo, Tschüss, Danke, Wie bitte?, Wie geht's?, Mir
  geht's gut, Woher kommst du?, Ich komme aus ..., Ich esse gern ... and Und du?. The content check refuses a phrase
  without German, English or a situation, a `{word}` gap in only one language, or a word the lexicon doesn't have.
- A topic move names the phrase it says (`phrase`). Saying it in a talk, and asking "Wie bitte?" in either conversation
  rule set, puts the phrase in the player's phrasebook (`Progress.collectedPhrases`, with the talk it came from) when the
  talk ends, won or lost: the player used it.
- The save keeps the phrasebook (`collectedPhrases`, format 14); an older save loads with an empty one.
- The field guide has a Phrases tab, last after People (`modes/phrasebook-mode.nyx`, on the notes' screen): the phrases said,
  grouped by when they are said in a conversation's order from hello to goodbye, each with its English, its words and
  the talk it came from. A gap shows as `___`.
- The phrasebook doesn't yet change what the player may say: moves are still offered by the topic. Phrases taught by
  people come with C5.

**Why:** phrases need to exist and be kept before the screen and the quests can use them; collecting on use matches
"understood in a conversation and then used" in the design. Not reviewed by Dean.

## D-510: Maplebrook's phrase quests are taught conversations, and the gate asks for all of them (provisional)

Story C5 of the conversation design (D-490), region 1 first, slice C5a:

- A conversation can be **taught** (`taught` in its parameters, `rules/conversation.nyx`): every answer is shown with its
  English and no Leerstelle is asked, so it can't be lost. Won, it collects the lexicon words in `teaches` and the
  phrases in `teachesPhrases` (source `conversation:<id>`), as well as the phrases the player said. A conversation line
  may name its phrase (`phrase`), and saying it puts the phrase in the phrasebook, in any conversation.
- Five of Maplebrook's people each teach about four phrases this way, as a quest: a few pages of lesson in English, then
  the taught talk. Mum: Hallo, Tschüss, Guten Morgen, Gute Nacht. Mrs Linden: Ich heiße ..., Wie heißt du?, Ja, Nein,
  before her talk about the Schatten. Mrs Summer: Wie geht's?, Gut, danke!, Und dir?, Mir geht's gut. Mr Maple: Wo ist
  ...?, Hier!, Da, links, Da, rechts. Mia: Wie bitte?, Ich verstehe nicht, Noch einmal, bitte, Bitte. Each is a
  character with the taught talk as its `challengeId`, the lesson as `dialogId` and what they said before as
  `afterDialogId`, so a won quest leaves them saying their old lines. Sixteen new phrases; 26 in all.
- The village gate asks for every quest (`won:ahornbach-phrases-<person>`) and the Schatten talk, and the locked gate
  names the quests still to do. Mr Maple's greetings, the gate's challenge, become a conversation with nothing glossed
  built only from the chapter's phrases (slice C5c). The baker's quest comes with the bigger map (C5b).
- Someone waiting with a conversation doesn't count as a trainer for the music's alert layer.
- Field Lane's talks with Lena use what Maplebrook taught: every player line in her conversation names its phrase, she
  asks "Wie geht's?" and the player answers "Gut, danke! Und dir?", and agreeing or disagreeing in the origin topic says
  the Ja and Nein phrases. So the phrasebook fills from talks out in the world too.
- The German lives in the generator (project files, `collector/tools/german_maplebrook_phrases.py`), run after the
  other Maplebrook passes. All writing is placeholder.

**Why:** the design's six small quests, built from what exists (dialogs, challenges, flags, the gate's requirement)
without a quest system; a taught talk can't be lost, so the first town teaches without testing. Not reviewed by Dean.

## D-511: Maplebrook grows south by half, with a bakery, a square and a train halt (provisional)

Story C5 of the conversation design (D-490), slice C5b, region 1 only:

- Maplebrook's map grows from 20 rows to 30, and only to the south, so nothing that was there moves and the exit north to
  Field Lane stays where it was. The new part has a bakery on the west side, a small square with a fountain and lamps, a
  bench, and a train halt: a platform along a fence that stands in for the tracks, with a sign. Placeholder art.
- Mr Becker the baker, who baked in the German land for twenty years, stands in front of his bakery. His phrase quest
  teaches ordering: Ich möchte ..., Bitte, Danke, and the words Brot and Brötchen. Mia no longer teaches Bitte. The gate
  asks for his quest too, which makes six quests and 26 phrases.
- The bike-ramp prize that sat in the old southern tree line lost its hiding place, so the ramp and ledge are gone and
  its pickup lies by the halt.
- The rows come from the same generator pass as D-506 (`german_maplebrook_phrases.py`), added below row 18.

**Why:** the design's "about half as big again", done without moving anything that tests, exits or the open-world frame
(D-500) depend on. The true-3D terrain bakes from the map's heights, so the new rows are flat ground. Not reviewed by
Dean.

## D-509: Sonder moves to Nox as an engine system, with a background job (provisional)

Sonder's simulation (`games/lexifera/sonder/`, Nyx) is ported to Nox as `lantern:::sonder` in `engine/src/sonder/`, file by
file and name by name, since Nyx and Nox share their syntax. The game's Nyx reaches it through a host object type,
`lantern:::sonder:::World` (`engine/src/host/SonderApi.nox`), behind a thin Nyx facade that keeps today's names. Areas owe
rounds of their own lives for every part of the day the player is away (capped at a week); the player's area lives its
round at once on the main thread, and away areas are worked a little each frame under a time budget, then on a Nox job
whose changes merge at the frame boundary in a fixed order, so the same start always gives the same world. The plan and
its slices are `games/lexifera/docs/sonder-in-nox-plan.md`.

**Why:** the move to true 3D leaves less of each frame for the interpreter, and Dean wants towns to keep living while
the player is away. Not reviewed by Dean.

As built (N3 and N4, 2026-12-06): the game's `SonderWorld` keeps its people as the game added them and asks the engine
for everything Sonder changes; an edge it returns is a copy. Settings are sent before any call that depends on them.
Determinism comes from settling: every member of the host type that reads or changes people first lives the rounds
still owed, so the per-frame budget only decides when the work is done, never what happens. The Nyx rules stay for now
as the reference the port is tested against.

## D-515: Round pieces block only their middle when walking freely

**Context:** with free walking (D-508) every wall tile stopped the player at its square edge, so a lamp post or a tree
blocked as much as a wall did.

**Decision:** in the follow view a lamp, sign, tree, pine, dead tree, barrel, statue, bush, rock, boulder or well blocks
a circle round its tile's middle (0.1 to 0.4 of a tile, plus the player's 0.15). The player may walk through the corners
of its tile without crossing into it, so the tile they stand on stays the last one they entered. Walls, fences, hedges,
water, benches and stalls still fill their tile, and so does someone standing there. Test:
`the-player-walks-round-a-lamp-post-in-region-one`.

**Why:** the cheapest "bump into things" that feels right, with the tile rules unchanged. Real colliders baked from the
pieces can replace the table later.

## D-516: Region 1's hills are placed by hand, and the follow camera stays above them

**Context:** region 1's heights came from the pack generator's gentle noise, a level or two across a whole map, so in
the true 3D view the ground read as flat. Dean wants hills and valleys, authored and the same every play (D-505).

**Decision:** each hill is written by hand in `collector/tools/region_one_hills.py` (project files): its top tile, how
many levels it adds and how far it reaches. The tool adds them to a map's heights, keeps the exits, the water, the
buildings and the bike ramps at their levels, smooths so no walkable step climbs more than a level, and lifts the trees
along the map's sides into wooded banks (two levels a tile away from the walkable ground). It rewrites only the map's
`heights` rows; the Calamus file stays the source. Feldweg is first: five hills up to seven levels and banks up to ten. Ahornbach (a knoll east of the square, and wooded banks) and the Wiesenpfad (seven hills on top of
its generated relief) follow. The tool never lowers ground, so the generator's cliffs, stairs and banks stay as they
were; Dunkelwald and the two towns keep their generated ground for now.
In the follow view the camera's eye stays at least half a unit above the highest ground round it, and the ground is no
longer cut away round the player, so a hill behind the player never opens a hole in the world. Walking round a round
piece (D-515) also needs its tile to be within a step of the player's.

**Why:** hand-placed hills are authored, need no new format, and keep every walking rule and test as it was. A level per
tile keeps slopes under about 14 degrees; steeper hills would need the walking rule changed, which is left for Dean.

## D-513: The people on the Field Lane talk instead of battling (provisional)

Story C6 of the conversation design (D-486), region 1 only. With grass encounters gone from region 1, a conversation
starts by walking up to someone you can see:

- Lena, Lisa, Felix, Anja, Benno, Carla and Max on the Field Lane run the `topic-talk` rule set (D-494) instead of a monster
  battle. They no longer spot the player from a distance (no `sightRange`); the player walks up and talks to them. What
  they say before and after is rewritten for talking, not fighting.
- Three new hand-written topics carry their words: `tiere` (a dog that jumps, cats that sleep, a horse that is too big),
  `picknick` (a warm day, the river, apples and cheese) and `zuhause` (a house by the hill, a green tree, a clean little
  house), beside Lena's `herkunft` and `essen`. Each person brings one or two.
- Each talk names its own distractors for the words it may ask about, so the wrong meanings are plain words of the
  same kind ("the pear", "the bread") rather than whatever the lexicon has.
- Winning still pays the old reward as coins, for now (the question on C6 stays open).
- The six tests that fought Lisa as a monster battle now fight Sophie in Lindenstadt (level 6, one Schatten), whose
  region still battles.

**Why:** region 1 needs a way into conversations now that nothing jumps out of the grass, and the Field Lane's people
are the first the player meets after Maplebrook. Not reviewed by Dean.

## D-514: A talk with someone on the map moves how they feel (provisional)

Story C7 of the conversation design (D-486), region 1 only. A conversation with someone the player walked up to is now a
Sonder event between them, on top of the small talk that starting it already counts:

- A finished talk tells the game how much was understood: `BattleOutcome.understanding`, right answers over questions
  asked (0 to 1), from both the `conversation` and the `topic-talk` rule sets; -1 for anything that isn't a talk.
- A talk kept to the end is a Conversation with that person, its intensity from a wrong reply's 0.35 to a right reply's
  1.0 by how much was understood (`Relationships.Conversed`).
- A talk that falls apart (Fassung ran out) is an awkward moment: a Conflict at 0.3. Sonder already makes an impatient
  person (a high stress response) take it harder, so nothing extra is needed for that. The person can be talked to again.
- The person is found from the challenge: the map character holding it, as their scheduled person or as the map's own
  Sonder person. A taught or test talk with nobody on the map holding it moves nobody.
- The talk's last page says how it went ("You understood each other. Lena feels closer.", "That was awkward. Lena seems a
  little cooler towards you."), or the relationship news when the talk changed what the two are.

Patience for repair and tiers deciding situations, the rest of C7, are left for later slices.

**Why:** Sonder and the word collection replace the RPG elements (D-486), so a talk has to count with the person it was
with. Not reviewed by Dean.

## D-517: Someone's patience sets how often you can ask again, and friends give you more Fassung (provisional)

The rest of story C7 (C7b), region 1 only. Before a talk with someone on the map starts, Sonder decides how they take it
(`TalkTemper` in `progress/talk-temper.nyx`, worked out by `Relationships.Temper`):

- **Patience for repair.** A person whose stress response is 0.7 or more (they fight) puts up with one "Wie bitte?"
  fewer than the talk allows; one at 0.3 or less (they freeze, so they wait) puts up with one more. Never fewer than none.
- **Closeness.** With a friend, a rival or a partner, the player is at ease and has one wrong answer's worth more
  Fassung.
- An intro page says so before the first choice ("Lena is impatient: one "Wie bitte?" fewer.").
- Taught talks and talks nobody on the map holds are unchanged.

"Tiers decide situations" from the design is read narrowly for now: closeness widens what a talk allows. Choosing topics
by conversation tier waits until there are enough topics to choose from. Showcase `meet:<area>:<parts>:<character>:<times>`
now gets to know the character over that many talks first.

**Why:** the design asks that hard or impatient speakers make a talk harder and that relationships matter in talks
(D-486); the numbers are placeholders to tune by playing. Not reviewed by Dean.

## D-518: In region 1's follow view people stroll, find their way and look at the player

**Context:** V4 asks for people who move like people once the player walks freely (D-508). They still stepped a tile at
a time like the player used to, stopped behind anything on the straight line to their next route point, snapped round
in quarter turns and stood with their backs to a player walking up to them.

**Decision:** a first slice, with the tiles still saying where everyone is (so talking, trainer sight and Sonder are
unchanged). In the follow view a walker takes the shortest way over walkable ground to its next route point (a search
over the tiles, ignoring people), strolls at 0.8 seconds a tile, turns smoothly, and waits while the player is within
0.8 of the tile it is heading for. Someone standing still turns to look at the player within 2.5 tiles and back the way
they faced once the player leaves. Debug values `Lexifera/Whereabouts` and `Lexifera/LookingAtPlayer`. Test:
`people-in-region-one-stroll-their-routes-and-look-at-the-player`.

**Why:** the cheapest change that makes the people feel alive in 3D. Walking off the tile grid, Sonder destinations
and avoidance between people come in later V4 slices.

## D-520: Lexifera starts with a slow daily routine in one open home hub

**Context:** Dean (2026-12-06) wants the start slow: the player lives an ordinary English life at home for a while
before moving to the German land comes up. His answers to the first draft: the game has two hubs, home and Deutschland;
all of region 1 becomes one open-world home hub moved around freely (no separate errand area); no road is closed; the
player leaves by train and later lives mostly in Deutschland, coming back now and then to check in on people.

**Decision:** region 1 (Maplebrook, Field Lane, Lindentown, Meadow Path, Darkwood, Steinburg and their interiors) is the
home hub: all English, open from day 1 (the village gate's requirement goes), each area with a use in the routine
(home, café and square; shops and fun in Lindentown; walks; the station). Joining the outdoor maps without loading stops
is the true-3D plan's V5 (D-500). The train is the only way to Deutschland. Plan:
`games/lexifera/docs/home-town-routine-design.md`; board epic `lexifera-home-town-daily-routine`.

**Why:** Dean's direction. The hub introduces every system the game keeps using in Deutschland.

## D-521: The pen pal texts on a phone; the day's German comes from studying in your room

**Context:** Dean (2026-12-06): the pen pal is the main source of early German, and texts like a modern pen pal, so the
game needs a phone and its mechanic. The day's new German should come from studying in your room, as part of the
routine, invoked by wanting to talk to the pen pal more in German.

**Decision:** the player has a phone, opened with a key over the world, with notifications and apps: Messages and a
general social media app first; more later. The social app replaces the agency's start screen: signing up asks the same
question (D-439) and suggests four people from Sternheim as the player's first friend. As relationships grow (Sonder),
other people's handles unlock and their feed shows what has been happening in their lives, which Sonder changes over
time.
The pen pal sends **home texts** a few times a day at set parts of the day, mostly in English, each with a hook the
player wants to answer in German, and mirrors back the German the player has used. The new German comes from
**studying at the bedroom desk**: one session takes a part of the day and teaches one phrase and two or three words,
picked to answer what the pen pal last wrote. The player replies by choosing lines from phrases they own with gaps
filled from owned words (no free typing); writing a phrase collects it as saying one does (D-512). Mum knows no German.

**Why:** Dean's direction. The amounts per session and the reply bar are recommendations, not reviewed by Dean.

## D-522: Time is something to spend: four parts a day on Sonder's clock; work is a café shift

**Context:** Dean (2026-12-06) liked the day as the unit, and wants it to open up so the player chooses how to spend
their time, like something to consume.

**Decision:** the routine runs on Sonder's clock (morning, afternoon, evening, night; Monday to Sunday). Each part of
the day is time the player spends: an activity takes one (a shift, studying, a meal out, a film, going out), sleep
moves to the next morning, and walking, talking and texting take none. The first days steer (work in the morning, the
pen pal's texts pulling the player to the desk); later days leave more parts free to choose. A finer clock (hours on a
day planner in the phone) can replace the four parts later without changing what activities cost. The job is a morning
shift at the café on Maplebrook's square, a short English task, on working days (Monday to Friday to begin with);
missing one loses its pay. The bedroom is a second interior upstairs (bed, desk, pinboard, shelf). A HUD line names the
time, and evening and night have their own looks.

**Why:** Dean asked for routine mechanics on the scheduler, for work to be some kind of task (a café or similar, not
important yet), and for time to be something to spend. The steering and the later planner are recommendations.

## D-523: The routine's stats are needs: sleep, hunger, fun and social

**Context:** Dean (2026-12-06): stats should be needs like sleep, hunger and fun, which give a reason to be social and
keep a routine; balancing work and school adds to this later.

**Decision:** four needs shown as small meters on the HUD: sleep (filled by sleeping), hunger (meals), fun (the cinema
or arcade, walks, games, photos) and social (talks, going out, a little from texting). Each runs down with the parts of
the day and has one mild effect at empty, never a game over, and nothing in the move needs a need full. Levels,
experience and the battle stats stay parked. Shifts pay coins; meals, fun and the ticket cost them.

**Why:** Dean's direction. Which needs, their rates and effects are recommendations to tune by playing.

## D-524: From the idea of moving to the train; most talks at home are English, one or two people show German

**Context:** Dean (2026-12-06): after a couple of days the idea of moving opens, leading to signing up at a school and a
letter of acceptance; then the train, allowed only with the acceptance letter. Regular conversations at home are in
English with most people and teach the conversation mechanics; one or two people know some German and show how German
fits into that mechanic, since German takes it over in Deutschland. There is no separate "villager phase".

**Decision:** conversations with people at home are English talks on the conversation screen (D-510), and they teach how
talking works and build the relationships the player may come back to. Two people know some German and offer a few words
and phrases inside a talk (recommended: Mrs Summer, who lived in Germany, and Mia, who is learning it at school); the
talks that are taught in German today mostly become English. The pen pal brings up the idea of moving on day 4 or 5;
nobody asks the player to decide: the player goes to Mum and says they want to go (Dean), which puts a Moving checklist
on the pinboard.
The schools' brochures move from a new game's start to the day after the decision; applying, a three-day wait, the
acceptance letter (a keepsake), then the ticket office sells a ticket only to someone holding it, and buying it (the player's second choice) starts
the moving events and a going-away party; the train,
and an end card for now.

**Why:** Dean's direction; who the German speakers are, the timings and the end card are recommendations, not reviewed
by Dean.

## D-519: Conversations happen out in the world, with the camera on the other person's face (provisional)

**Context:** Dean (2026-12-06): conversations no longer need a change of scene. Zoom in on whoever you are talking to,
so you look at them, and have the dialog options pop up while you talk. Region 1 first. Conversations (C2, C3, C6)
still cut to the battle arena, with both health cards, even though the person is standing right there.

**Decision:** a conversation with someone standing in the area plays where they stand. Talking to anyone (E, or a person
who sees you) turns the two to face each other and eases the camera in over the player's right shoulder onto their face
(`FollowCamera.FrameTalk`, in either view, half-life 0.22 s, a 40 degree lens); the camera can't be turned meanwhile and
eases back out when the explore mode is on top again (`EndTalk`). The battle mode builds no arena for such a talk
(`BattleMode.inWorld`): the speech bubble sits at the top over the person's head, the opponent's card is left out, the
player's Fassung card and the talk panel stay at the bottom. The conversation rules are untouched. A conversation with
nobody here to have it with still goes to the arena. Showcase `chat:<areaId>:x:z:<challengeId>[:picks]`, debug value
`Lexifera/TalkCamera`. Test: `a-conversation-happens-where-the-other-person-stands`.

**Why:** the smallest change that gives the in-world talk Dean asked for, reusing the conversation screen as it is. The
lead-in lines, endings that still say "battle" and the music come in the next slice.

**Addendum (C14 slice 2):** an in-world talk keeps the area's music (no battle layers), and a conversation's end says
"Good talk!" or "The talk is over." with how it went, and "walk on" instead of "back to the map".

## D-525: The field guide's tabs are two fixed rows: sections, then the shown section's pages

**Context:** since the pause list grouped the guide into sections, the section shown opened out inline into its own
pages, so the tab bar changed as you flipped: in the Journal it read Team Bag Journal Leerstellen Words Phrases Notes
World You Settings, in the World Team Bag Journal World Map People You Settings. Dean found tabs that appear and vanish
confusing.

**Decision:** the first row is always the six sections (Team, Bag, Journal, World, You, Settings), the one shown picked and
wearing the drawing its pause line wears. A second, smaller row under it holds the pages of the section shown (Journal:
Leerstellen or Monsters, Words, Phrases, Notes; World: Map, People; You: Player, Wardrobe), the page shown picked. It keeps
its 30 point height when a section has one page, so nothing under it moves as you flip. Q and E (L1 and R1) still step one
page at a time and cross into the next section, wrapping round at the ends: every page stays one key away, and no new
key is needed (Left and Right, A and D and the triggers already belong to the pages). The map's drawing shrinks from
896x504 to 840x472 to give the row its room at 720 high.

**Why:** the simplest layout where the bar never changes shape. Q and E moving by section with another key pair for
pages was the other option; it would need keys the pages already use. Not reviewed by Dean.

## D-526: The Schatten is hidden behind one switch, kept for later (provisional)

**Context:** Dean (2026-12-06): with talks with real people replacing word battles, the Schatten idea is mostly
superseded and can "go in the bin", but not be scrapped completely, because it may be repurposed. Levels, stats and
coin rewards stay as they are for now.

**Decision:** the pack's `selfShown` (default off) decides whether the player meets their self. Off, the German pack
still plays with its self underneath (save format unchanged), but every text the pack lists in `selfHiddenWording`
(`shown` to `hidden`, whole texts only; an empty `hidden` drops a line from a list) is read as its hidden line: dialog
lines, introduction titles and pages, item descriptions, the pack's description and lose line, gate requirement lines,
a conversation's answers and a Shadow milestone's set-off lines. Region 1, the items and the introductions are listed;
later regions keep their Schatten wording until a sweep (Dean's region 1 rule). Battles and the team screen are left
alone: talks in the overworld replace battles, and there is no team any more (Dean, 2026-12-06). Turning `selfShown`
on brings every line back as it was. Test: `the-schatten-stays-hidden-while-its-switch-is-off`.

**Why:** one switch keeps the whole Schatten (code, content, saves) ready to come back, and a wording table keeps the
original lines in their files instead of rewriting them. Rejected: deleting the Schatten (Dean said not to), and a
second set of hidden lines in every content file (more to maintain than one list in the pack). Not reviewed by Dean.

## D-527: The book and the pause list have no Team

**Context:** there is no team any more, since there is no combat (Dean, 2026-12-06), but the book's top row (D-525) and
the pause list still opened with Team.

**Decision:** the sections are Bag, Journal, World, You and Settings, and the pause list's lines follow them (the bag is
its first line). Q and E wrap from the settings round to the bag. The team page is left in the code: Tab and the inn still
open it, without the book's tabs, until the team is retired for good.

**Why:** the smallest change that takes Team out of what the player sees in the book. Removing the team page, Tab and the
inn's team screen is its own piece of work. Not reviewed by Dean.

## D-528: The Words page leaves out "Known by" while the Schatten is hidden

**Context:** with the Schatten hidden (D-526) a word's details on the Words page still ended "Known by Schatten (level 1)",
since the line names whichever of the player's monsters know the word.

**Decision:** while the pack hides its self, the line is left out. The word's level already shows beside its status
("Learning   word level 1 of 3"), so nothing the player needs goes with it. A pack played as a collector keeps the line.

**Why:** the plainest wording is none: without a team there is nobody to name. Not reviewed by Dean.

## D-529: The phone is a mode over the world, and the social app replaces the pen-pal agency's screen

**Context:** D-521 (Dean, 2026-12-06): the pen pal texts on a phone, and the agency becomes a general social media app
where the player signs up and picks one of four people from Sternheim as a first friend.

**Decision:** `PhoneMode` (games/lexifera/modes/phone-mode.nyx) opens over the world with P (View on a pad) and is put
away with P, or Esc from its home screen. Its UI is its own screen (`Screen:::Phone`, ui/phone-screen.chaos), a
handset on the right so the world stays in view, with the clock in its status bar. Two apps for now: Messages (Mum,
and the first friend once added) and Social (working name: sign up as a woman or a man, four suggested people, a
profile, "Add as a friend", then the friend's posts). A new game opens the phone at the sign-up instead of the
agency's screen, and the phone can be put away before signing up; the app keeps a badge. The friend is stored as the
pen pal was (`penpal:<id>`, `player:<sex>`), so saves are unchanged; reading the friend's first texts sets
`phone:read:<id>`. Pen pals gain `firstTexts` and `posts` (English). Rows carry a round letter icon for now, so the
German app names after the move can swap in under icons the player knows. The agency's mode and its showcase are
gone; showcases use `phone[:app[:sex[:n]]]`.

**Why:** the smallest phone that carries Dean's direction. Texts arriving over the day, replies and photos are later
slices (H3, H4). Not reviewed by Dean.

## D-530: The phone's Review app (H11)

The phone gains a third app, Review, over the memory vault's spaced repetition (Dean, 2026-12-06: offer the SRS as an
app, and make it free). Its home row shows how many words are due today, with a badge. It asks them one card at a time:
the German (a noun with its article), then "Show the answer" turns the card to its meaning and example sentence, and
the player says whether they knew it. Knowing a word passes its review as landing it in the vault does
(`Progress.LandWord`); not knowing it drops it a step and keeps it due (`ReviewMissed`), and it is asked once more at the
end, where knowing it relearns it at its dropped step's gap. The app only brings back words already mastered; new German
still comes from the desk. It takes no part of the day and can be used anywhere the phone opens. Showcase
`phone:review`.

**Why:** the vault's review engine already decides what is due; the app is a quicker way to the same reviews, self-graded
like a flashcard deck rather than typed, so it stays a minute's work on the bus. Not reviewed by Dean.

## D-531: The phone's app names turn German when the player has moved (H11)

Each app keeps its icon. Its name is English at home and switches to German when the player has moved: Messages
becomes Nachrichten, Review becomes Wiederholen, and "Your phone" becomes "Dein Handy". The switch happens all at
once, when the moving chain sets `moved:deutschland` as the player boards the train, not word by word as words are
learned (Dean, 2026-12-06). Social is a brand and keeps its name. The notes under the names stay in English for now.
The needs' names (Schlaf, Hunger, Spaß, Kontakte) follow the same flag once they are on the HUD (H7), and so does the
HUD clock.

**Why:** the player already knows each app by its icon, so the swapped name teaches the German word with no lesson. Not
reviewed by Dean.

## D-532: Photos in the phone are captioned prints, written as "photo:" lines (H11)

A pen pal's text or post written as `photo: <picture> | <caption>` shows as a photo: a white-bordered print with the
caption under it. The picture is named for the pictures atlas. Until the photos are drawn, the print shows a placeholder.
Each pen pal gets one photo post: Paulina's cat Wolke on her chair, Ruben's first loaves, a selfie of Selin with her
cello, and Fabian's dog Hobel in the shavings. The texts work the same way, so selfies can arrive in Messages as the
home texts are written (H3).

**Why:** a line convention keeps texts and posts as plain lists, which the home texts work is also extending. The print
works whatever the art turns out to be. Not reviewed by Dean.
## D-533: The pad's debug HUD toggle moves to the left stick click

The engine bound the gamepad's Back (View) button to the debug HUD, and the phone (D-529) takes Back to open, so on a pad
the phone opened with the HUD over it. The engine's pad toggle is now a click of the left stick, which no game uses; F1
and the backquote stay. The phone also counts as input for the play clock, and Enter on the phone picks the phone's own
cursor row, which wraps, rather than the UI focus.

**Why:** CodeRabbit's review of #446. The phone is a player control and the HUD is a debug one. Not reviewed by Dean.


## D-534: The first friend's home texts arrive by the clock and echo the player's German (H3)

Each pen pal has a run of home texts (`homeTexts` on the PenPal, `game/phone-texts.nyx`): two or three a day for the
first eight days, each set to a day (1 is the day the player added them) and a part of the day. A text arrives when
Sonder's clock reaches it, so it comes in while the player works, walks or sleeps; a toast says who texted, and the
phone counts the texts nobody has opened. Nothing new is saved: the history is worked out from the clock, the day the
friend was added (`friend:day:<n>`), how many texts were opened (`phone:seen:<id>:<n>`) and when the player first
texted each phrase (`phone:said:<phraseId>:<dayPart>`).

The texts are casual English. Every day one of them shows a German phrase, glossed, in the order the desk teaches them
(H4): Ich heiße, Tschüss, Guten Morgen and Gute Nacht, Wie geht's, Ich komme aus, Danke and Bitte, Ich möchte, Ich
verstehe nicht. A text can name a phrase (`echoPhrase`): if the player texted it before the text arrives, the pen pal
sends `echoText` instead, which answers in that German. All four pen pals have their own run in their own voice, with
the same German, and a photo of Sternheim on day 4, rendered by the engine from a photo shoot (D-542): the market
square, the old-town bakery, the station or the old town's roofs, one per pen pal. The content check covers photo lines
in home texts too. The explicit invitation to move is left to the moving chain (H8).

**Why:** the pen pal is the reason to learn, so their texts are the hook and the echo is the reward, while keeping the
German at the player's own pace. Not reviewed by Dean.

## D-535: Region 1 is one open hub: no gates, the border north of Steinburg, and a new game wakes in the bedroom (provisional)

**Context:** D-520 (Dean, 2026-12-06): region 1 becomes one open home hub with no closed roads, the train is the only
way out and only with the acceptance letter, and a new game starts in the bedroom (story H6).

**Decision:** Maplebrook's village gate is gone (its tile is the path north; the gate and its locked dialog are
deleted), so every area of the hub is open from day one. Steinburg's road north to the Bergpass ends at the trees and
its sign says the border has no road across: the train from Maplebrook halt (the moving chain, H10) is the only way out.
Steinburg's guard gate and its locked dialog are deleted; its challenge stays as unplaced content, as does Herr Ahorn's
greetings challenge. Mum's German greetings quest goes (Mum knows no German, D-524); her talk is plain English. Packs
gain an optional `wakeAreaId`: a player's new game wakes there (the bedroom), with the bad-day wake-up there too, while
the tests keep starting at `startAreaId` unless `LEXIFERA_WAKE_AT_HOME` is set. A new game no longer opens the schools'
letters: they move into the moving chain (`LEXIFERA_SCHOOL` still asks for them). The content changes are made by
project files collector/tools/german_open_hub.py. Test: `region-one-is-one-open-hub-and-a-new-game-wakes-at-home`; the
village gate's and Steinburg gate's tests are gone with them.

**Why:** the smallest change that opens the hub without touching the people, conversations or the move, which other
stories own. Rejected: changing `startAreaId` to the bedroom (over a hundred tests walk from Maplebrook's spawn), and
a "road closed" sign north of Steinburg (Dean: no closed roads). Not reviewed by Dean.

## D-536: Work is a weekday-morning shift at Mr Becker's café, a few English orders (provisional)

**Context:** D-522 (Dean, 2026-12-06): work is a café shift or some other task, not important yet (story H5).

**Decision:** on a weekday morning (Monday to Friday) in region 1, talking to Mr Becker on Maplebrook's square offers
the day's shift before anything else he has to say; "Not now" leaves it for later that morning. A shift
(`CafeShiftMode`, games/lexifera/modes/cafe-shift-mode.nyx, over game/cafe-shift.nyx) is three English orders read
out in the dialog box; the player brings each a plate from three, and the right plate earns a 5 coin tip on top of the
30 coin pay. The shift ends with the pay, the flag `cafe:worked:<day>` and `LexiferaGame.PassTime(1, …)`, which takes
the morning (and, with H7, runs the needs down). The day's orders come round a fixed list by day number, kept in code
rather than the pack while the task may still change. A missed shift simply isn't paid. Test:
`a-weekday-morning-shift-at-the-cafe-pays-and-takes-the-morning`.

**Why:** the smallest job that spends the player's time and pays, built on screens that exist. Not reviewed by Dean.

## D-537: Needs are levels from 0 to 1 that run down per part of the day, shown as pips under the clock

**Context:** story H7 (D-522, D-523). Dean (2026-12-06): sleep, hunger, fun and social to start; hunger and sleep empty
in about a day, fun and social in about two, tuned by playing; time is spent in whole parts of the day.

**Decision:** `game/needs.nyx` keeps each need as a level from 0 to 1 on the progress (`needs`, saved without a new
format version: a save without it has every need full). Each part of the day spent awake (`LexiferaGame.PassTime`) uses
up a quarter of sleep and hunger and an eighth of fun and social; sleeping until morning fills sleep and runs the others
down through the night, so the player wakes hungry; a talk that counts (`TalkWith`) gives back an eighth of social. When
sleep runs out in the home hub the player falls asleep and wakes at home the next morning. The HUD shows the four needs
under the clock while the player walks the home hub, each with an icon, its name and four pips that turn red when it is
low. The names are English at home and German (Schlaf, Hunger, Spaß, Kontakte) once the progress has
`moved:deutschland`; the icons are topic-atlas stand-ins until the needs are drawn. Test:
`the-home-hub-needs-run-down-with-the-day-and-sleep-fills-up`.

**Why:** levels per part of the day follow the clock the routine already runs on, so whatever takes time (a shift, a
lesson, an evening out) uses up needs without knowing about them. Four pips read at a glance and don't suggest a
precision the rates don't have. Rejected: draining needs in real time while walking (walking and talking cost no time,
D-522), and a meter bar (a pip row is simpler to draw in the field guide look). Not reviewed by Dean.

## D-538: Activities are a dialog effect, `spend`, that says what it costs before the player commits

**Context:** story H7 (D-522): each activity costs a part of the day and says so before the player commits; meals, fun
places and going out fill needs, and meals and fun cost coins (D-523).

**Decision:** a dialog effect `spend` with `label` (the yes button and the question: "Play a game? It takes the
evening."), `parts` (0 takes no time), `coins` (paid as `buy` is, so a player who can't pay is told and nothing
happens), `needs` (each need filled by its amount) and `line` (the toast). The needs fill first, then the time goes by
and uses them up as any time does (D-537). The first two are in the player's house: the kitchen table gives something
to eat (half of hunger, no time) and the shelf of old games a game (half of fun, a part of the day), from the post-pass
`collector/tools/german_home_needs.py`. Going out with someone fills half of social and a quarter of fun. A player whose
sleep runs out while it is already morning sleeps into the afternoon, not round to the next morning. The showcase
`area:<id>:<x>:<z>:<parts>` lets that much time go by first. Test:
`the-home-hub-activities-say-what-they-cost-and-fill-needs`.

**Why:** content places activities wherever the hub needs them (the open hub, the café, the cinema) without new code,
and the question always says what time and money it takes, as D-522 asks. Rejected: an activity content type of its own
(a second place to look for what a sign does, for no gain yet). Not reviewed by Dean.

## D-539: Each empty need has one mild effect: hungry talks, lonely fun, too bored to study, falling asleep

**Context:** D-523 gives each need one mild effect at empty, never a game over.

**Decision:** in the home hub, with hunger empty a talk starts with one wrong answer's worth less Fassung, and its first
pages say "you are hungry" (`LexiferaGame.TalkTemperFor`, `Needs:::Hungry`); with social empty an activity fills fun at
half its amount (`Needs:::Changed`); with fun empty `LexiferaGame.TooBoredToStudy` is true, for the desk (H4) to turn a
lesson down ("You're too bored to study. Go and do something fun first."); with sleep empty the player falls asleep
(D-537). Test: `the-home-hub-s-empty-needs-have-mild-effects`.

**Why:** each effect points at the routine that fixes it (eat, see people, have fun, sleep) without blocking anything
in the move. Not reviewed by Dean.

## D-540: Every area of the home hub has a place to spend time, each a spot with a `spend` dialog (provisional)

**Context:** D-520 (Dean, 2026-12-06): region 1 is one open hub where each area gets a use in the routine, and time is
something to spend (story H6). H7 gives dialogs a `spend` effect that says what an activity costs.

**Decision:** eight places in region 1's outdoor areas, each a sign entry with a `dialogId` on a sign, a bench or a
new sign in front of a building, so the hint names the activity and E opens a page and the cost question:
Lindentown's Picture House (a film: a part of the day, 6 coins, fun), the Linden Inn (a meal: a part, 5 coins, hunger
and social), the shop (a pretzel: no time, 2 coins, hunger) and a bench by the park (a part, free, fun and a little
social); Field Lane (a walk: a part, fun); Meadow Path (a picnic by the stream: a part, 3 coins, hunger and fun);
Darkwood (exploring: a part, fun); Steinburg's museum (a part, 4 coins, fun). Maplebrook keeps home, the café (H5)
and the halt. The places are made by project files collector/tools/german_hub_places.py. The prices and amounts are a
first guess, to tune by playing. Test: `every-area-of-the-home-hub-has-something-to-spend-time-on`.

**Why:** reuses H7's activity effect and the usable-sign spots the home already has, with no new code. Not reviewed
by Dean.

## D-541: Talks at home are English and teach the talk; Mrs Summer and Mia show German inside them (provisional)

**Context:** Dean (2026-12-06): most conversations at home are in English and teach the conversation mechanics; only
Mrs Summer and Mia know some German and show how German fits that same mechanic, which German takes over in
Deutschland. Maplebrook's people still taught German phrase quests (D-510, D-511, C13). Story H9, region 1 only.

**Decision:** the `conversation` rule set takes English: a line or answer written with only `english` is said in
English, shown as it is with no gloss and no word asked, and an English answer is shown before the talk goes on, as a
taught one is. An answer may carry hand-written `ask` entries (`form`, `meaning`, `choices`, and `wordId` when it is a
lexicon word to collect), so a word can be worked out from context in English as well as German. Asking again is
"Sorry?" to an English answer and collects no phrase. A talk where everything said to the player is English ends with
"Bye!" and "Good talk!". Maplebrook's talks become English, each teaching one part of talking: Mum and Mr Becker choosing
a line (and one that falls flat), Mr Maple and Mrs Penny working out a local word ("parky", "a steal"), Mrs Linden
asking again. Mrs Summer and Mia start in English and then show a little German: their phrases stay taught and glossed,
and each has one German word to work out from context (Sonne, lerne). Mia learns German at school and wants to live in
Sternheim one day, the seed of a later event where she moves to the city too (card H9c, not built). Challenge and
character ids stay, so flags, the moving chain's hooks and the maps are untouched. The writing lives in the generator
`collector/tools/german_home_talks.py` (project files), run after Maplebrook's other passes. All writing is placeholder.

**Why:** the talk mechanics (lines, Fassung, working a word out, asking again) are learnt at home with nothing at stake,
in English, and German arrives in them through two people, as Dean asked. Hand-written asks keep it offline and
authored, with no word list for English. Not reviewed by Dean.

As built for the Field Lane (H9b): Lena, Lisa, Felix, Anja, Benno, Carla and Max have English `conversation` talks in
place of their German topic talks (D-513), keeping their challenge ids, coins and Fassung (3, one "Sorry?"). Lena, Max,
Benno and Carla each have a local word or more to work out (Lena three, so a talk with her can still be lost for D-514).
Their lead-in and after lines are English. The German topics (tiere, picknick, zuhause, herkunft, essen) stay in the
pack for the desk and Deutschland.

## D-542: Friends' photos are rendered by the engine and baked as pictures (H11)

Dean chose (2026-12-06) to render the phone's photos in the engine rather than draw them. A photo is a **photo shoot**
(contract/photo-shoot.nyx, the pack's `photos/` folder). A shoot names an area and a part of the day, optionally another
area's look to light it, where the hidden player stands, the camera's eye and target, and the people posed in the
frame, each with clothes colours. `LEXIFERA_SHOWCASE=photo:<id>` stages the shoot in PhotoStudioMode, which shows no UI.
`engine/tools/render-lexifera-photos.sh` captures every shoot, or the ones named, into
`pictures/generated/photos/<id>.png`. The game's picture bake then turns those into `photos/<id>`, which the phone's
print draws with `<icon>`, as the monster pictures are drawn. In the cloud, run the script with
`VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/lvp_icd.json LANTERN_GPU_DRIVER=vulkan`. A `photo:` line must name a shoot
that exists; the content check reports one that doesn't. Four shoots, all in Sternheim: Paulina at the fountain in the
morning, Ruben off to the bakery at night, Selin's selfie by the fountain in the evening, and Fabian by the old houses.
The daytime shoots borrow Maplebrook's look, since Sternheim has only its night look so far.

**Why:** the photos match the world the player will arrive in, cost nothing at run time, and follow the asset rule: the
game reads only the bake. Pets wait for animal models. Not reviewed by Dean.

## D-543: The bedroom desk teaches eight lessons, one a part of the day (H4)

Sitting at the desk (the dialog effect `study`, modes/study-mode.nyx) offers the next lesson (`StudyLesson`, the pack's
`lessons/` folder) and says what it costs: "Study until afternoon? This takes the morning." A lesson is a phrase or two
and two or three words, in the order the pen pal's home texts bring them up (D-534): names and Tschüss, Guten Morgen
and Gute Nacht, Wie geht's, Ich komme aus, Danke and Bitte, Ich möchte, Ich verstehe nicht, Auf Wiedersehen. It shows
the German with its English, then drills each piece as a three-way choice, then puts the phrases in the phrasebook
and the words in the player's words (source "desk"), sets `studied:<lessonId>` and takes one part of the day through
`LexiferaGame.PassTime`, so needs and texts move on with it. At night the desk sends the player to bed; Esc before the
end costs nothing. With fun empty (D-539) the desk turns the lesson down: "You're too bored to study. Go and do
something fun first." A lesson uses an eighth of fun on top of the part of the day. A `{word}` gap shows as "…" for now.

**Why:** Dean (2026-12-06): the day's German comes from studying in your room, for the pen pal. The drill is a plain
choice for now, not the memory vault's engine; the phone's Review app brings the words back later. Not reviewed by Dean.

## D-544: The move to Sternheim is a chain of flags, told through Mum, the postman and the halt

**Context:** D-524 and Dean's answers (2026-12-06): the friend brings up moving around day 4 or 5; nobody asks the
player, they go to Mum and say they want to go, which starts the Moving checklist; the acceptance is a paper letter by
post, three days after applying, and the player checks the post office each day until it comes; the train is the only
way out and needs the letter; buying the ticket starts the moving events and the going-away party; arriving is an end
card for now. Mum knows no German.

**Decision:** `MovingChain` (games/lexifera/game/moving-chain.nyx) keeps each step as a progress flag, with the day of
the steps later steps count from (`move:decided:<day>`, `move:applied:<day>`, `move:ticket:<day>`,
`move:party:<day>`, plus `move:brochures`, `move:accepted`, and `moved:deutschland`, which the phone reads to switch
its app names), so saves are unchanged. From day 5 (counted from 1) the first friend's conversation in Messages has
three texts about coming to Sternheim. While a step has something for them, Mum, Mr Fern (the postman, standing in
Maplebrook) and Mrs Signal (the guard at Maplebrook halt, where the line north already starts) say a `moving-*`
dialog instead of their usual talk (a hook in `ExploreMode.TalkTo`, so the villagers' own dialogs stay theirs):
- Mum: "Tell Mum you want to move to Sternheim?" (I want to go / Not yet), then her answer; later the party.
- Mr Fern: the schools' brochures from the day after the decision (opening the schools' letters; applying costs 30
  coins and can be put off), then "nothing today" until three days after applying, then the letter, the keepsake
  `zusage-brief` ("Zusage", glossed as a yes).
- Mrs Signal: no ticket without the letter; with it, a ticket for 50 coins; after the party, from the next morning,
  boarding the train, which sets `moved:deutschland`, saves and shows the end card (`EndCardMode`).
The bedroom pinboard adds the checklist, ticked as the steps are done. The party lists, with a goodbye each, the people
from the home hub the player has got to know (familiarity 0.15 or more), then sleeps until morning. New dialog effects:
`decideToMove`, `schoolBrochures`, `buyTicket`, `goingAwayParty`, `leaveByTrain`. Content comes from
`german_moving_chain.py` in the project's tools. Test: `the-move-to-sternheim-goes-from-telling-mum-to-the-train`.

**Why:** the station already in Maplebrook and the postman already there carry the chain without new places, and flags
keep it out of the save format while other slices change it. The fee, the price, day 5, the three days and the
goodbye threshold are first numbers to tune by playing. Not reviewed by Dean.

## D-545: Replying to the first friend: learnt phrases or English, once a part of the day (H4)

A conversation whose newest text is the friend's ends with a Reply button (a list at the end of a scroll can't be kept
in view while the first button has focus). Reply opens the choices: a casual English line for the part of the day,
then the last three phrases the player has collected, the newest last and picked first. No typing (Dean,
2026-12-06). A `{word}` gap is filled with Maplebrook for "Ich komme aus", "einen Kaffee" for "Ich möchte" and "…"
otherwise. A reply is the flag `phone:reply:<friend>:<dayPart>:<choice>`, so the conversation shows it in place, and
a German reply also sets `phone:said:<phrase>:<dayPart>`, which the friend's later texts echo (D-534). The friend
answers a German reply at once: warmly, or with a gentle correction for Guten Morgen after the morning or Gute Nacht
in the day. One reply a part of the day.

**Why:** the reply is the payoff of studying, and German is never wrong, only warmer. Raising closeness with the
friend waits until pen pals are Sonder people. Not reviewed by Dean.

## D-546: Social shows the people the player has met at home, each posting in their own language (H2, provisional)

**Context:** Dean (2026-12-06): a person's Social handle unlocks as soon as the player meets them, even when they don't
get on, and their posts are in English or German depending on who they are and, for a learner, how far along they are.

**Decision:** talking to someone (`ExploreMode.TalkTo`) sets `social:met:<areaId>:<characterId>`. The people at home
who have a handle have a `SocialProfile` (contract/social-profile.nyx, the pack's `social/` folder): Mum, Mr Maple, Mia,
Mr Becker, Mrs Penny, Mr Fern, Mrs Signal, Mrs Summer and Mrs Linden, with a handle, a line about them, how they post
("english", "german" or "learning") and posts dated by the day of the game. Mrs Summer posts in German with its English
in brackets; Mia, learning German at school, takes in more of it from day 3. The Social app opens on the people the
player follows: "Your feed" (the six newest posts of everyone met, then the first friend's posts), the first friend,
and a row per handle, which opens that person's posts so far, newest first (game/social-feed.nyx). The feed is a page of
its own because a list of rows after a long run of posts scrolls the posts out of view.
The content check makes sure each profile's person stands on its map.
Sternheim's people, whose lives Sonder changes, get handles from their Sonder story after the move, in a later slice.

**Why:** the feed is how the player keeps up with people, and home is where it starts. Dated posts make Maplebrook
change over the week without Sonder, which doesn't run the home villagers. Not reviewed by Dean.

## D-547: Deutschland's day: school, work, homework, errands and people in one open Sternheim

**Context:** Dean (2026-12-06) wants the main loop settled fast so he can study German with the game. The home hub
(D-520 to D-524) ends at the train; Deutschland is where the game is mostly played.

**Decision:** Sternheim (its four quarters and interiors) is the second open hub, plus one small day-trip area later.
The day keeps four parts and seven weekdays. Weekdays have a class at the player's school's part of the day; work at
the Café am Markt two or three afternoons pays a weekly rent (the savings from home cover two weeks, so money is a
gentle push); homework takes a part at the WG desk; errands (the Anmeldung, shops, the Wochenmarkt) and people fill the
rest; Sunday the shops are shut. Needs carry on, and German talks fill social more than English texts. Plan:
`games/lexifera/docs/deutschland-loop-design.md`; board epic `lexifera-deutschland-the-main-loop`.

**Why:** the home hub's systems (time, needs, the phone, the desk, conversations) carry over, and school is the one new
thing that competes for time. Approved by Dean (2026-12-06).

## D-548: One curriculum, three schools

**Decision:** the three schools (D-448) teach the same course units. They differ only in class time (Volkshochschule
evenings, Akademie and Sprachhaus mornings), how they teach (Akademie: an extra rule tip; Sprachhaus: no English on
demand in class from unit 2) and their people.

**Why:** one curriculum to write, test and tune, while the choice of school still matters to the day and to who the
player meets. Approved by Dean (2026-12-06).

## D-549: A class has six steps, built from a course unit

**Decision:** a course unit is one topic for a week of five classes. A class takes one part of the day and runs:
warm-up (due cards, in the room), input (a short scene at i+1), notice (one grammar point from the scene's sentences),
practice (drills on the existing gap-fill, sequence, sort and move-check rule sets), use (a topic talk with a
classmate) and homework (a desk page and, most days, a task in the city, handed in at the next class). New per class:
one or two phrases, one grammar point and six to eight words, picked by frequency from the unit's topic. Friday's class
ends with a ten-question test of the unit; each half-level ends with an exam and a certificate by post (the school's
milestone awards in place of badges). The A1 term is eight units.

**Why:** a fixed shape lets the player know where they are, follows input, noticing, practice and use, and reuses the
rule sets the game has. Approved by Dean (2026-12-06).

## D-550: One memory model on real days for words, phrases and grammar that never blocks play

**Context:** the Calendar already counts real days and mastered words come back after 1, 3, 7, 14 and 30 days. But a
word is mastered after five landings, which can happen in one sitting, and phrases and grammar are not reviewed.

**Decision:** everything learnt is a card (word, phrase, grammar point) with a step and a real due day. A card taught
in class needs one right answer there, then its first review is the next real day; passing starts the ladder 1, 3, 7,
14, 30, 60, 120 days, a miss drops a step and makes it due tomorrow. Past the 30-day step it counts as known. A review is
the first use of a card on or after its due day, anywhere: the Review app, the class warm-up, the Friday test, or using
it right in a conversation, a reply or homework. Reviews ask recognition first, then recall, then typed production from
the 7-day step. Landings still count for the collection and topic ranks but no longer decide the schedule. Real days never
block play (Dean, 2026-12-06: fun and immersive, not a chore): there is no cap and no waiting. Until its first real-day
review a new card has in-game steps (the next part of the day, the next in-game day) through the world, the reply bar
and the class warm-up, so a long sitting is spaced inside the game. After a break the first class opens with the cards
most at risk and people lean on due German; the Review app shows the honest number, most at risk first, and is never
required. Past about 25 new cards since the last real-day boundary (a setting) the world recycles the day's German
harder; classes still teach.

**Why:** the game exists so Dean keeps the German. Memory works on real days, so the schedule must too, but the game
must never make him wait; every use in context counts as a review, which should make it more efficient than plain SRS. Approved by Dean (2026-12-06).

## D-551: People in the city prefer the player's due German, and the next class's words for Leerstellen

**Decision:** when a Sternheim person picks a line that fits the move and topic (D-494), it must leave at most N words
unknown; among those, lines using cards due for review come first, and the Leerstelle is preferably a word the next
class teaches, then the unit's topic, then frequency. The player's own line cards prefer due phrases. Understanding or
using a due card in a talk is its review.

**Why:** conversations become review and preview, so living in the city is how German sticks. Offline rules over
hand-written lines checked by the sentence index (D-492), as before. Approved by Dean (2026-12-06).

## D-552: The ramp from zero German in Sternheim

**Decision:** the friend meets the player at the station and the learning flatmate shares English. Unknown words per
sentence: classmates, teacher, shop staff and flatmates 1; people in the street 1 or 2; officials 2 or 3 (in unit 1 all
but officials 1). The English under a line fades per card: it goes once every card in it is past the 3-day step.
English is always a fallback that works but raises no card and brings people less close. Repair phrases arrive in unit
1. Question kinds ramp by unit: meanings, then which German word fits, then articles and forms in the player's own lines
as grammar is taught, typed from unit 3.

**Why:** a player may arrive knowing nothing (skipping the desk at home is allowed), and help should fall away as each
piece is learnt, not by region. Approved by Dean (2026-12-06).

## D-553: The first Deutschland slice is the arrival and school week one

**Decision:** days 0 to 7 in Sternheim with unit 1: the arrival (replacing the end card), the WG and flatmates, five
classes, homework, the Anmeldung, a café shift in German, six to eight people with unit 1 topic talks, the Friday test,
the memory model and the Review app asking instead of self-grading. It is done when Dean can play a real week of it and
the Review app shows how much of unit 1 he kept on day 8. Units 2 to 8, certificates and the day-trip area wait for his
verdict.

**Why:** the smallest piece that tests the whole loop, including retention, which is the point. Approved by Dean (2026-12-06).

## D-554: The player's first home in Sternheim is a WG room

**Decision:** the player arrives into a room in a shared flat near the market (`sternheim-zuhause`) with two
flatmates, one German and one learner who shares English. The room has the bed and the desk; the kitchen is where
flatmate talks happen. The house in the Brunnengasse (D-456) stays for later.

**Why:** daily German at home with patient speakers, and a cheap, believable first home for a language student. Not
reviewed by Dean.

## D-555: One card store keyed by kind, and a missed card relearnt the same day comes back tomorrow (DL1a)

**Context:** D-550 puts words, phrases and grammar on one schedule. The game kept word reviews in three maps
(`wordReviewDue`, `wordReviewStep`, `wordReviewLapsed`) and phrases had none. A word relearnt after a miss came back after
its dropped step's gap (three days for a word dropped to step 1).

**Decision:** `Progress.memoryCards` holds one `MemoryCard` (progress/memory-card.nyx) per thing learnt, keyed
`word:<id>`, `phrase:<id>` or `grammar:<id>`, with its step, real due day, taught day, last review day, whether it is
lapsed, and its in-game step for DL1b. `MemoryLadder` holds the rules: gaps 1, 3, 7, 14, 30, 60, then every 120 days;
mastered from step 5 (past the 30-day review); a pass moves up one step; a miss drops one, keeps the card due and marks it
lapsed; a right use the same day relearns it for tomorrow without a step; only the first review of a card on a real day
counts. The word review calls the vault, the Review app and the team screen use read word cards, so they kept working.
A collected phrase is taught at once. Words are still taught when landings master them, until DL1c. Save format 15
writes the cards; a format 14 save's word reviews become cards at the same step and due day, and its phrases are taught
the day it loads.

**Why:** one schedule for everything learnt, as D-550 asks, without a second source of truth for words; "due again
tomorrow" is D-550's rule for a miss. Old saves keep their reviews. Not reviewed by Dean.

## D-556: In-game steps until the first real review, risk order after a break, and a soft new-card count (DL1b)

**Context:** D-550 says real days never block play: a long sitting is spaced inside the game, a break is met with a
gentle catch-up, and past about 25 new cards the world recycles harder without refusing anything.

**Decision:** a card still learning (no real-day review yet, not due) has in-game steps counted in Sonder's parts of the
day: it comes round the next part of the day after it is taught, and after each right use the next in-game day (a wrong
one brings it back the next part). `Progress.UseCard(cardId, right)` is the one entry for a use anywhere: a card due for
real takes its review for the day, a learning card come round takes an in-game step, anything else is practice.
`InGameDueCards` lists what the world, the reply bar and the warm-up should bring back. Due cards are ordered by risk:
a lapsed card first, then days overdue divided by the gap it last had to hold, then oldest due. A save keeps the real day
it was last played (`lastPlayedDay`, no format bump); three or more days away is a break, and `WarmUpCards` takes the most
at risk first, then the in-game due. `RecyclesHard` is true past the `newCardsBeforeRecycling` setting (25 cards taught
today); it only tells the world to lean on the day's German.

**Why:** the in-game steps make the first real review likely to pass without moving the real ladder, so the real days
stay honest. A one-day card a week overdue is far more forgotten than a two-week card a week overdue. Not reviewed by
Dean.

## D-557: Collecting teaches a card, and every right use is its review (DL1c)

**Context:** D-550: landings no longer decide the schedule, and a review is any right use on or after the due day.
Until DL1c a word went on the schedule only once five landings mastered it.

**Decision:** collecting a word or a phrase (a talk, the desk, a lesson) teaches its card, first review tomorrow. A
word used right anywhere (landed in a talk or a practice, known in the Review app) goes through `Progress.UseCard`, as
does a phrase said again in a talk that is already in the phrasebook and a learnt phrase sent as a phone reply: a due
card takes its review for the day, a learning card come round takes an in-game step, anything else is practice. Landings
still count for mastery in the collection and for topic ranks. Grammar cards use the same calls once class content
(DL3/DL4) teaches them.

**Why:** the world, not a deck, does most of the reviewing, which is why this should beat plain flashcards. Not
reviewed by Dean.
## D-558: The language course is content: units, classes and grammar points, with drills in the existing rule sets

**Context:** the Deutschland loop (D-549) builds every class from a course unit, and the class, homework, the Friday
test and the memory cards (D-550) all need to read the same course.

**Decision:** three content types in `content/packs/german/course/`. A `CourseUnit` has its order, half-level, German
title and English, topic, the talk topics it opens, the week's errand, the names its German may use, five class ids and
how many questions its Friday test asks. A `CourseClass` has its unit and number (1 Monday to 5 Friday), a setting and an
input scene of lines, each with a speaker role (teacher, classmate, player, official) and German and English; at most
one grammar point; the words and phrases it teaches; drills; a homework page of drills; and a city task (say a phrase to
N different people, optionally in one area). A `GrammarPoint` has a title, a rule in English, a small table, examples
and card sentences in the gap-fill question shape, which a grammar card's reviews ask. A drill is a rule set id
(gap-fill, sequence, sort) plus that rule set's own parameters, so the class plays it with the rule sets the game has.
Scene and drill German names people with placeholders ({teacher}, {classmate}, {player}, {playerHome},
{classmateHome}, {friend}) that the class fills in, so one curriculum serves all three schools (D-548). Read through
`library/course-reader.nyx` (`Course:::Units`, `FindClass`, `FindGrammar`).

**Why:** the class (DL4), homework (DL5), the Friday test (DL9) and the cards (DL1) can be built in parallel against one
shape, and drills reuse tested rule sets instead of new minigames. Provisional, not reviewed by Dean.

## D-559: A class's German uses only what the course has taught by then

**Decision:** the content check (`library/course-check.nyx`) walks the course in order and refuses any German in a
scene, drill or grammar sentence that isn't a little word, a number, a name the unit lists, a placeholder, a word of a
phrase taught so far, or a form (by the pack's WordForms) of a word taught by that class or an earlier one. It also
checks references, five classes a unit, a word or phrase taught only once, each grammar point taught by one class, four
choices a question with the answers among them, and the city task's phrase and area. A test probe
(`LEXIFERA_COURSE_LINE_PROBE`, "class id|German line") shows what a line would need.

**Why:** the course promises a player with no German that class 1 works from zero and that every class is i+1. A
checker keeps that true as units 2 to 8 are written. Provisional, not reviewed by Dean.

## D-560: Unit 1's shape: four grammar points over four days, Friday for people and the test

**Decision:** unit 1, "Hallo! Ich bin …" (Kennenlernen, A1.1): Monday sein; Tuesday W-questions with the verb second;
Wednesday regular verbs (ich, du, er/sie, Sie); Thursday du or Sie, as a role play of the Anmeldung, so the week's
errand is rehearsed in class first. Friday teaches no new grammar: introducing other people (friend, flatmates), then
the test. Seven words a class (35), nine phrases including the three repair phrases (Wie bitte?, Noch einmal, bitte,
Langsamer, bitte) by Thursday, three new phrase files (Ich wohne in …, Guten Tag!, Langsamer, bitte). The card's
"verb second" is folded into the W-question point, and du/Sie gets its own point because the Rathaus needs it.

**Why:** the plan's unit 1 row, fitted to the week's story: the player meets people on Monday and needs Sie at the
Rathaus. Writing is placeholder quality until Dean reviews it. Provisional, not reviewed by Dean.
## D-561: The arrival in Sternheim: the journey card, the friend on Gleis 1 and the WG near the market

**Decision:** the end card of the move becomes the journey: it ends with "Step off the train", which puts the player on
a new platform area, Gleis 1 (`sternheim-gleis`), on the day they boarded and a part of the day later (morning train,
afternoon arrival). Their first friend from the phone waits there (one map character per friend, shown by the
`penpal:<id>` flag), welcomes them in English with their first German ("Hallo! Willkommen in Sternheim!") and walks them
to the WG (the dialog effect `walkToTheWg`). The WG is a new area, `sternheim-wg`, behind a new door in the Marktviertel,
not `sternheim-zuhause` as D-554 said: that is the interior of the Brunnengasse house (D-456), which stays for later.
The WG is home from then on (where the player sleeps and wakes after a bad day). In the WG the friend introduces the
flatmates and leaves. Every step is a progress flag (`arrived:sternheim:<day>`, `arrival:wg`, `arrival:wg:<friend>`,
`arrival:settled`), as in the moving chain, so saves hold nothing new. Code: `game/arrival.nyx`; content tool
`german_arrival.py` in the project files.

Sternheim is walked in the follow view, as the home hub is, and so are its interiors (the platform, the WG and the rest), not only its outdoor areas (Dean, 2026-12-06: "we appear to have gone top down again instead of third person"); `Arrival:::InSternheim` decides it in `LexiferaGame.FollowsHere`.

**Why:** Dean asked for the friend on the platform and a WG (DL6, questions 3 and 4). A separate platform area keeps
the arrival out of the station hall's existing people, and a separate WG area keeps the house for later. Arriving on a
Sunday, as the slice's table says, needs the city week's calendar and is left to DL7. Not reviewed by Dean.

## D-562: The flatmates are Lotte, who is German, and Arjun, who is learning

**Decision:** Lotte (Brenner on the doorbell) is from Sternheim and speaks German at home: her first talk is a
conversation in German with the English beside it, where the player works words out from context (Mitbewohner, Küche).
The line whose word is asked keeps its English back until the player has answered, so the question isn't given away.
Arjun (Rao) moved from Pune in the summer and is learning German too: his first talk is in English and hands the player
the repair phrases (Wie bitte?, Noch einmal, bitte). Both are untaught conversation challenges in the WG's kitchen, with
an after-line once won. Their later talks belong to DL8 (Sternheim people talk German) and unit 4's WG house meeting.

**Why:** D-554's two flatmates, one to hear German from every day and one to share being new with. Names and writing
are placeholder. Not reviewed by Dean.

## D-563: The Review app asks: recognise at a card's first step, recall after, a grammar card's gap sentence

**Decision:** the phone's Review app no longer shows a card and asks the player whether they knew it. It asks
(`game/review-questions.nyx`): a word or phrase at step 0 (its first real-day review) shows the German and four
meanings in English; from step 1 it shows the English and four German choices, a noun with its article. A grammar card
asks one of its point's gap sentences with that sentence's own choices, a different sentence each day. The three wrong
choices are the player's own collected words or phrases first (a word of the same kind first), then the pack's; the
order is shuffled from the card and the real day, so a card asks the same way all day. The queue is every card due for
real, the most at risk first, then the cards learnt in this sitting that have come round in game. Every pick is the
card's use through `LexiferaGame.UseCard`, so a right answer is its review (or an in-game step) like a right use
anywhere; a wrong one is a miss, the card is asked once more at the end, and getting it right then relearns it. A word
answered right also counts a landing. From step 2 (the 7-day review on) the player types the answer with the phone's
on-screen keyboard or their own: the German for the English, a noun with its article, a phrase whole, or a grammar
sentence's missing word. Case, punctuation at the ends and umlauts written out (ae, oe, ue, ss) don't matter; the
article does. While a typed answer is open every key types, so P doesn't put the phone away; Esc leaves the review.

**Why:** the plan's three review kinds (D-550), with "the first steps" read as step 0 only so a card meets recall at its
3-day review and typing at its 7-day one. Self-grading let the player pass what they half knew; picking from four keeps
it quick and honest. Still free and never required (D-521). Provisional, not reviewed by Dean.

## D-564: The retention line counts every real-day review of the last seven days, wherever it happened

**Decision:** `Progress` counts each card's first real-day review of a day as passed or missed, by real day, in
`reviewsPassed` and `reviewsMissed` (saved without a new format version; a save keeps the last 14 days). The Review app
ends with "This week you remembered N% of what came back.": passed over all, in the last seven real days, today
included. A review in a talk, a reply or the vault counts the same as one in the app; relearning a card missed the same
day doesn't count again. With nothing reviewed that week the line isn't shown.

**Why:** D-553's success measure is how much of unit 1 Dean keeps after a real week, and every use counts as a review
(D-550), so the line has to count the world's reviews too, not only the app's. Provisional, not reviewed by Dean.

## D-565: A class is a mode that plays a course class in six steps, entered by joining class at your school

**Decision:** joining the class at the player's school (talking to someone in class there, the existing "Join the
class?" question) plays the next course class the player hasn't had, in `ClassMode` (`modes/class-mode.nyx`, logic in
`game/school-class.nyx`): warm-up, scene, notice, practice, use, homework (D-549). The warm-up asks up to four of the
player's due cards (six after a break of three real days), the most at risk first, then those come round in this sitting
(`Progress.WarmUpCards`); a word or phrase is asked German to English with four choices, a grammar point by one of its
cards' gap sentences; every answer is a use of the card (`LexiferaGame.UseCard`), so the warm-up is its review when it
is due, and with nothing due the class starts with the scene. The scene comes a line at a time with the class's new
words named and the English a button away. The class teaches its words, phrases (source `class:<unit>`) and grammar
card when the scene ends, so practice and the talk already use them. Each drill is played on its own rule set at the
study table with the teacher hosting; the Use step is a topic talk with a classmate (the school's first classmate by
id) on the unit's `talkTopics`; mistakes cost nothing and the class goes on whatever the result. Homework is set as
the flag `homework:<class>` for DL5, and the class is marked `course:<class>`. Pack up takes the part of the day and
counts as a shared experience with the people in the room. Class drills and talks set no `won:` flags. A player who
has had every class gets the old part-of-day class. Placeholders: the player is "Sam" (setting `playerName`) and
`{playerHome}` is Maplebrook until Dean answers the story's questions on the board.

**Why:** the plan's six steps, reusing what exists: Sonder already puts the class and its people in the school at its
part of the day, and the rule sets already play the drills. Provisional, not reviewed by Dean.

## D-566: The schools teach the class their way: a rule tip at the academy, no English at the immersion school

**Decision:** at Akademie Grammatica the Notice step adds a tip (the grammar point's first card's explanation) and the
teacher says the point's rule as a page before each drill. At the Sprachhaus the scene has no English button from the
course's second unit. The Volkshochschule teaches as written.

**Why:** D-548's table, with the smallest change that makes each school feel different in class. Provisional, not
reviewed by Dean.

## D-567: The city week: the Sunday train, opening hours with signs, the week's plan on the fridge, the routine in Sternheim

**Decision:** the train to Sternheim leaves Maplebrook halt on Sunday mornings only, so the player always arrives on a
Sunday afternoon, with the shops shut and the first class the next day (Mrs Signal's line `moving-halt-sunday` on any
other day or later on a Sunday). A save made on the journey card, before stepping off in Sternheim, can board again.
Sternheim's shops and offices have opening hours by part of the day (`CityWeek:::AllHours`, `game/city-week.nyx`): the
Kaufhaus shuts on Sundays, the bakery opens on Sunday mornings only, the Rathaus on weekday mornings and afternoons, the
library and the schools on weekdays, the museum shuts on Mondays, and everything shuts at night. A shut door doesn't let
the player in and shows its sign, in German with the English after it ("Sonntags geschlossen. (Closed on Sundays.)")
and its hours; nothing else explains Sunday. The week's plan hangs on the WG's fridge (`sternheim-wg-wochenplan`): the
class at the player's school, the hours of the places the player needs, the Saturday market and the quiet Sunday. Once
the player has arrived, the routine of the home hub runs in Sternheim too (`LexiferaGame.LivesHere`): the HUD clock (in
German, "Sonntag, Nachmittag", like the needs' names), the needs and their mild effects, falling asleep (waking in the
WG) and the evening looks. A talk in German in the city fills social twice as much as a talk at home (0.25: the plan's one
change to the needs, "The week").

Signposts show the way between the WG, the schools, the Marktviertel, Mitte and the station (DL7b): Sternheim's old
signs, some still about nets and arenas, now name the quarters' places and the way to them, in German with the
English directions in brackets, and new signs stand by the WG's door, the café (the Sprachhaus upstairs) and the
Rathaus. The quarters stay joined by exits until the true-3D work joins them. Content tool `german_city_week.py`.

Work and rent (DL7c): the Café am Markt takes the player on for Greta on Tuesday and Thursday afternoons, the same
shift as Mr Becker's at home (game/cafe-shift.nyx), but the orders are German with the English after them and the
plates are named in German, so the player matches the word they hear. Lotte collects the rent, 30 coins a week, when
the player talks to her on a Sunday at least a week after arriving (dialog `sternheim-wg-lotte-miete`, effect
`payRent`, flag `rent:paid:<day>`); a player short of money pays what they have and the rest is forgotten. The
fridge's plan lists both.

The Anmeldung (DL7d): registering the address is a conversation with Frau Siegel at the Rathaus's Bürgeramt
(challenge `sternheim-anmeldung`, speaker "official", so up to three new words a sentence) in the Sie-form, using the
phrases the player already has (Guten Tag, Ich heiße, Ich komme aus, Ich wohne in). It is open when the Rathaus is
(weekday mornings and afternoons). Once won, her desk is the Bürgeramt's job board again; until then the fridge's plan
lists it. Nothing is locked behind it yet.

The Stammtisch and the Wochenmarkt (DL7e): some of Sternheim's people come only at set times, kept as a table in
game/city-week.nyx (`AllPresence`, the same weekday letters as the opening hours) and added to who is away while the
player lives in the city. The Wochenmarkt's stalls stand on the square on Saturday mornings, and its shops sell at 75
percent (a shop effect's new `pricePercent`). The Stammtisch meets at a reserved table in the Café am Markt on
Wednesday evenings: the first evening is a talk with Uschi, who speaks simply (speaker "learner", three repairs), and
after that sitting with them is a `spend` that costs an evening and 4 coins and fills social and fun. Tomasz, a learner
from Kraków, sits with her. The sign on the table and the fridge's plan say when.

**Why:** the slice's day 0 is a Sunday (D-553), and arriving on a Sunday is the design's small lesson: the player finds
the closed door themselves. Gating the train rather than skipping time keeps every in-game day the player's own, and
real days never block play. The German clock follows Dean's rule for app and need names: familiar slots, labels
switched once the player has moved. Not reviewed by Dean.
## D-568: Every interior is seen in the third-person follow view, with low capped walls

**Decision:** every interior is walked in the follow view, Maplebrook's included, not only Sternheim's (Dean,
2026-12-06: "Yes all interiors are 3rd person"). Outdoors, region 1 and Sternheim follow as before and other regions
keep the overhead view. Indoors in the follow view, walls are drawn 1.1 m high instead of 2 m, with a dark cap on top
like the cut edge in a cutaway drawing, so the camera behind the player sees over them into the room and a wall a tile
thick reads as a cut wall rather than a block. The camera starts tilted higher indoors (0.7 rad, outdoors 0.33) and
goes back to the usual tilt outside; the player can still tilt it. The talk close-up indoors is pulled toward the
player until its eye stands over open floor, so it never sits inside a wall or a piece of furniture.

**Why:** Dean's answer to the question after D-561. Full-height, tile-thick walls boxed the camera in small rooms and
the talk camera clipped into them. Not reviewed by Dean.
## D-569: Interiors are laid into their host map and stay areas of their own

**Decision:** An interior's area names the area its building stands in and where it goes (`hostAreaId`, `hostX`,
`hostZ`, `hostFloor`). Building the host lays each interior's tiles, people, signs, displays and pickups into the host's grid in one
scene (`world/interior-layout.nyx`); doors between the host and its interiors become doorways (floor). Each interior
stays an area with its own map file: the area the player is in follows the square they stand on (the innermost interior
holding it, else the host), and crossing a doorway changes area without a load (Sonder's arrival, look, music, camera
tilt). Saves keep the area and the square in that area's own map, so the save format, the wake area, Sonder's schedules
and every `area:<interior>:x:z` keep their meaning. Plan: `games/lexifera/docs/seamless-interiors-plan.md`.

**Why:** Dean (2026-12-06) wants interiors in third person in the same open-world scene, loaded only near them. Keeping
interiors as areas changes the least: authoring, saves, Sonder and tests keep their names. Provisional, not reviewed by Dean.

## D-570: Interiors are redrawn to fit their buildings

**Decision:** An interior laid into the world is its building's footprint: its outer walls are the building's walls.
Interiors are redrawn at their building's size, and buildings grow where the rooms need it. Maplebrook's house becomes
9 by 5 squares, the kitchen below and the bedroom above.

**Why:** today's interiors are much bigger than their houses (Maplebrook's kitchen alone is 10 by 8 squares against a
5 by 3 house). Provisional, not reviewed by Dean.

## D-571: An interior's pieces are built near its building and cleared far from it

**Decision:** An interior's tiles are always part of the host map. Its pieces (furniture, low walls, floor) are built
into a shape group of their own when the player is within 6 squares of its building and cleared beyond 10, and the
building's closed box hides while the player is inside it. The first slice builds a near interior at once; a per-frame
budget comes with towns that need it (story I2).

**Why:** Dean asked for interiors to load only when the player gets close. Provisional, not reviewed by Dean.

## D-572: Upper storeys are laid over the ground floor while the player is on them

**Decision:** An interior with `hostFloor` above 0 is an upper storey over the ground floor's squares. Only the storey
the player is on is laid into the scene; an exit between storeys becomes a staircase square that swaps the storeys
without building the scene again. The upper storey's squares are raised by one storey's height (`Terrain.Lift`), and the
floor below shows as a solid block under it. Maplebrook's bedroom stays upstairs, over the kitchen.

**Why:** the tile map holds one floor per square. Dean chose to keep the bedroom upstairs (decision card, 2026-12-06).


## D-573: Outdated designs are archived with a line saying what replaced them, and old board epics move to a second board

**Context:** Dean (2026-12-06) found the old battle screen in his build and asked for a sweep of the settled design
against what is built, and an audit that archives outdated designs, because threads kept reading monster-collector
documents, decisions and cards as if they were current.

**Decision:** `games/lexifera/docs/design-audit-2026-12-06.md` records what of the old design a player can still reach,
what of the current design is built, and what is outdated. Outdated Lexifera documents move to
`games/lexifera/docs/archive/`, each opening with an "Archived … superseded" line naming what replaced it. Decisions keep
their numbers and places, since code and tests cite them; a superseded or parked one gets a first line saying so and
what to read instead. Superseded epics and features move to `docs/kanban-archive/`, a second board read with
`cairn --root docs/kanban-archive`, because Cairn has no archived status and `cairn next` would otherwise keep offering
their open cards. The cleanup of what players can still reach is epic
`lexifera-retire-the-old-design-from-what-players-reach` (stories R1 to R7, decisions D-574 to D-579 reserved for them).

**Why:** a second board keeps every card and its history while taking it out of what threads pick up, with no Cairn
change. Not reviewed by Dean.
## D-580: Region 1's outdoor areas are laid into one open-world map; areas stay logical zones

**Decision:** an outdoor area with a `worldId` belongs to that open world. When the game builds an area of a world, it
builds the whole world as one map (`world/world-layout.nyx`): each area's map, with its interiors already laid in
(D-569), is placed by the exit pair that joins it to an area already placed, so stepping off one map's edge lands on
the other's; those exits become path. The first area by id is placed first and the world is shifted so its north-west
corner is (0, 0). Areas stay what the rules, saves and Sonder use: the area is the one whose map holds the player's
square (`TileMap.parts`, `PlaceAt`), and crossing into another changes it without a load (`CrossInto`, as for
interiors). Saves keep the area and the square in that area's own map, so no save format change. Pickup flags keep
the map they were placed on (`MapPickup.mapName`), and cleared-square flags name the area and its own square. Debug
`Lexifera/Tile` is now the square in the area's own map and `Lexifera/SceneTile` the square in the scene. The world is
"home"; the first slice puts Maplebrook and the Field Lane in it, the rest of region 1 follows (D-582).

**Why:** Dean's playtest (2026-12-06): "it should be 1 whole open world for the first area and a new map for
deutschland which is a larger open world". The exit pairs already agree (D-500), and keeping each area's file and
squares means authoring, saves, Sonder schedules, showcases and tests keep their names. Not reviewed by Dean.
## D-581: A world's scenery, ground and people stream by distance with a per-frame budget

**Decision:** an open world's scenery is built in chunks of 4 by 4 squares (`AreaScene.StreamNear`): the chunks within
24 squares of the player as the world is entered, then the nearest missing chunk once a frame while exploring, and a
chunk past 32 squares is cleared. The work is redone only when the player's chunk changes. The ground terrain is made in
bands of 32 rows of cells (`GroundTerrain`): the bands within 10 rows of tiles of the player as the world is entered,
then those within 40 rows a few columns at a time, about 3 ms a frame; made bands are kept for the session. People more
than 40 squares from the player stand still instead of walking their routes, and trainers are checked by distance before
anything else. A world map finds a square's legend entry with one search (`TileMap.legendSymbols`) instead of a walk
through its legend, which holds every area's entries.

**Why:** region 1's six outdoor maps hold about 15,400 entities (the true-3D assessment) and 85,000 ground vertices;
building them all at once took 22 s and made every frame pay for people and trainers across the whole world. With the
budget, entering region 1 costs about 2.4 s more than Maplebrook alone did and a frame about 2 ms more on lavapipe.
Provisional, not reviewed by Dean.

## D-582: The gaps between a world's maps are woods at the nearest map's ground level

**Decision:** the world is a rectangle and its maps aren't one, so squares no map covers are woods, at the ground level
of the nearest map square in their row, so no cliff opens beside a path. Every woods square is a wall. Those beside a map
(any of the eight around it covered) have a tree, so a path's edge reads as a wall of trees; deeper in, a scatter of
squares has a tree (1 in 4) or undergrowth (1 in 6) and the rest are bare forest floor. All six region 1 outdoor areas
are in the home world: Steinburg in the north, then Darkwood, the Meadow Path, Lindentown, the Field Lane and Maplebrook
in the south, 53 by 252 squares.

**Why:** the edges of each map are already lines of trees, so the woods read as the same forest carrying on, and a
sparse inside keeps about 4,600 woods squares from each costing a tree. Not reviewed by Dean.

## D-583: People have talks that open as their lives move on in Sonder; Mia is the first

**Decision:** someone from the people files can carry `talks` (contract/person-talk.nyx): conversations in order, each
opened by what has happened in their own life in Sonder, never by who they are in code. A talk can need their German
(or any language) to have grown to a level, which their schedule's classes do on their own whatever the player does,
and a story flag (matched by its start, so `move:decided:` matches the day-stamped flag). At most one new talk a day
per person; the day it started is kept in a flag (`talks:<personId>:<n>:<day>`), and between talks they say the
dialog that goes with the last one. game/person-talks.nyx works it out and ExploreMode.TalkTo asks it for anyone
standing at their spot. A people file's `sex` may now be "child", which has no romantic interest, as world people
already could.

Mia is the first. She is a person file now (child, Maplebrook, German class on weekday mornings, out on the lane the
rest of the day, German from A1.1 growing a step every two classes, cap A2.2). Her four talks open with it: her first
lesson (Hallo, ich heiße Mia, Tschüss) from A1.1, questions and Wie bitte? from A1.2, where people live and Ich
verstehe nicht from A2.1, and telling her about the move from A2.1 once the player has told Mum. The player says
English and only echoes a phrase Mia has just shown them; the German is hers. Telling her is a step of the move: the
pinboard lists it, and Mrs Signal sells the ticket only after it, sending the player to Mia first
(`moving-halt-tell-mia`, MovingChain.MIA_TOLD_FLAG).

**Why:** Dean's playtest (2026-12-06): the first Mia talk had the player saying more German than they could know, and
put all of hers in one talk; he asked for her talks to come over several days as her German improves, and for her to
be part of the main story before the player leaves. He then asked that this not be Mia-only: every NPC should have
more to share each day from going about their routine, which is how Sonder feeds back into everything. Language
growth is the first thing a talk can wait on; other things a life produces (what they did yesterday, a new job, a
partner) can be added as further needs on the same contract. Writing is placeholder. Not reviewed by Dean.


## D-584: Conversations move along on their own, with a slimmer screen

**Decision:** a conversation no longer stops for "Go on". What the other person says goes straight into the speech
bubble and stays there, and the player's next lines come up under it at once; when they talk on over several exchanges
with nothing for the player to say, their lines run together in the bubble. A choice's messages that only repeat a line
(the line the player picked, or the other person's line now in the bubble) aren't shown as pages, so a talk is mostly
picking lines; feedback such as "Richtig!" or "looks puzzled" still is. The choice screen is the bubble and the lines
to pick, across the whole panel: no "Your turn", "What do you say?" or "You are talking with ..." beside them. A turn
that asks something the bubble doesn't (what a word means, which word fills a gap) keeps its question on the left. In a
taught talk the English of a German line sits under it in the bubble, where the "Go on" page used to show it. English
talks never ask "What does this mean?": an `ask` on an English answer is ignored. The Fassung card shows only in a talk
with German in it, from either side. The intro page about how someone takes the talk (patience, closeness, hunger) shows only then
too, since all it changes is Fassung and repairs; an English talk can't be lost, so the hungry player's lower Fassung
does nothing at home until hunger gets another mild effect there.

**Why:** Dean's playtest, 2026-12-06: the "Go on" prompts were redundant, the choice screen had too much on it, Fassung
means nothing in an English talk, and Mia's talk already introduces the German mechanics, so English talks don't need
to. Mr Maple's, Mrs Linden's and Mrs Penny's `ask` entries are left in their files for the thread rewriting the home
talks to remove.


## D-577: No team, monsters, badges or Schatten on screen while the self is hidden

**Decision:** while the pack hides its self (`selfShown` off, D-526), nothing on screen speaks of the old collector
design: Tab (North on a pad) opens the Journal's Words page instead of the team, and C opens the phrasebook instead of
the monsters; the Journal has no Monsters page (Q and E flip past it, and the compendium shows no Monsters/Words switch);
the HUD shows the coins (and the bike) but no team chip, caught count or badges; the pause list's "You" line drops the
badge count; the title menu's save cards drop the team line and show the words met instead of badges and caught; and the
rival's scenes wait for Sternheim's school. Packs that show their self, collector packs and old saves with a team of
monsters keep everything. The code stays, as the Schatten's does.

**Why:** Dean's playtest, 2026-12-06: Tab brought up the Schatten's page, which is outdated and should be hidden. The
design audit (story R4) listed the other places the old design still shows. Not reviewed by Dean.

## D-585: Walking freely is a light walk, running a jog

**Decision:** in the follow view a tile (two metres to the figures) takes 1.0 s to walk (2 m/s), 0.5 s to run (4 m/s)
and 0.25 s to ride. People walking in the follow view take 1.25 s a tile (1.6 m/s), a little slower than the player, so
the player can catch them up. The overhead view's grid steps keep their old quick timing, and the test rig holds a
step's key (keys, D-pad or stick) until the tile changes, for up to 72 frames, so a free step can cross a whole tile.

**Why:** Dean's playtest, 2026-12-06: walking was far too fast in third person (10 m/s) and running "insanely fast"
(17 m/s); they should feel like a light walk and a jog. Provisional: tune by playing. Not reviewed by Dean.

## D-586: The mouse looks around while walking

**Decision:** while the player walks in the follow view, the cursor is hidden and held in the window (SDL's relative
mouse mode, through `lantern:::screen:::SetMouseCaptured`) and moving the mouse turns and tilts the camera, with no
button held. Any screen on top of walking (a talk, the phone, the pause list, the field guide, a dialog) frees the
cursor, and walking again takes it back. Q/R and the right stick still turn the camera; holding the right button still
drags where the mouse isn't looking already (the overhead view).

**Why:** Dean's playtest, 2026-12-06. On macOS, relative mouse mode needs the window to have focus; Cmd-Tab away
frees the cursor, and SDL takes it again when the window has focus back.


## D-574: The people on the Meadow Path and in Darkwood talk instead of battling (provisional)

**Context:** Story R1 of the design audit (D-573). D-507 stopped random encounters in region 1, but the 28 people on the
Meadow Path and in Darkwood still held monster battles and spotted the player from up to four tiles away, so walking
either route still opened the old battle screen.

**Decision:** Twelve of them (Marty, Emma, Jakob, Leon, Gesa and Sophie on the Meadow Path; Lukas, Hanna, Ole, Nina,
Jannik and Lea in Darkwood) have short English talks on the conversation rule set, as the Field Lane's do (D-513, H9b),
with no words to work out, since English talks ask about none (D-584). The other sixteen say a plain English line or two. Nobody on
either map has a sight range: the player walks up and presses E. Names that clashed with someone the player already
meets in region 1 changed: the Meadow Path's Max is Marty and its second Emma is Elsie; in Darkwood the second Hanna is
Hattie, Felix is Finn, Mia is Milla and Jonas is Joe. The monster battles and after-lines nobody uses any more are
deleted. Sophie on the Meadow Path has her own talk (`wiesenpfad-sophie`); `lindenstadt-sophie` stays as an unplaced
monster battle because six battle tests use it. Winning a talk pays its old reward in coins, as on the Field Lane. The
content comes from the generator pass `german_route_talks.py` in project files `collector/tools`.

**Why:** region 1 is the home hub, where talks are in English and teach how talking works; nothing there should start a
fight on sight. Sixteen plain lines keep the routes lively without asking the player to sit through 28 talks. All
writing is placeholder. Not reviewed by Dean.

## D-575: Nobody at home starts a fight: Mrs Linden says a plain line, inn guests talk, innkeepers sell a drink (provisional)

**Context:** Story R2 of the design audit (D-573). After her phrase talk, Mrs Linden's after-talk was still the old
welcome: five pretzels, the `words-are-moves` introduction and the practice battle `ahornbach-uebung`, and nothing else
set its once flag, so every player who spoke to her again got the battle. The Lindentown and Steinburg inns each had two
guests whose dialogs started sparring battles, and innkeepers who healed a team.

**Decision:** Mrs Linden's after-talk is a plain English line (`ahornbach-lab-linde-after`). The old welcome stays in the
pack, unplaced, because the tests of the choice question and of the hidden Schatten lines read it. In each inn one guest
has a short English talk (Rosie in Lindentown, Ivy in Steinburg) and the other says a plain line (Tom, Sam). The old
names (Mia, Paul, Emma, Leon) clashed with people on the routes, so they changed. The sparring battles that became plain
lines are deleted. The innkeepers, Mrs Bell and Mrs Stone, offer a drink by the fire (a `spend`: one part of the day,
3 coins, some fun and social) in place of `heal`, and the guests no longer talk about losing Fassung. Content comes
from the generator pass `german_home_no_sparring.py` in project files `collector/tools`.

**Why:** region 1 is the home hub; nothing there should open the old battle screen, and with battles gone an inn is a
place to spend time, not to heal. All writing is placeholder. Not reviewed by Dean.

## D-576: The gym, the school's lessons and the area word games are parked in region 1 while the Schatten is hidden (provisional)

**Context:** Story R3 of the design audit (D-573), audit findings O4 to O6. Steinburg's gym (Frau Steiner's gate, the
trainers Jan and Klara with sight 5, the Shadow milestone) was reachable in region 1, and the Lindentown school's three
gap-fill lessons were its requirement. Every region 1 outdoor map also had a word quiz, a sort and a Satzbau host
(D-314), and some villagers (Farmer Klaus, Marta, Opa Willi, Otto the watchman, the museum visitor, the shops' second
cashier) ran a word game too. None of it fits the home town routine (D-520): the desk teaches at home and the class
drills in Sternheim (D-558).

**Decision:** park, don't delete. The pack lists what the player can't reach while `selfShown` is false:
`parkedPlaces` (an area and the sign on its door) and `parkedPeople` (a map, a character on it, and an optional dialog).
The content library reads them only while the self is hidden, so a pack played as a collector, or with `selfShown` on,
parks nothing. A parked place's door works like a closed shop in the city week: E reads its sign and walking in keeps the
player outside. A parked person without a dialog isn't on the map; one with a dialog stays and says only that, with no
challenge, sight range or after-dialog. Parked now: the Steinburg gym and the Lindentown school; the word game hosts on
the Field Lane, Meadow Path, Darkwood, Lindentown and Steinburg, the Satzbau cashiers in both shops, the school's
teachers and pupils, and Jan, Klara and Rosa in the gym. Farmer Klaus, Marta, Opa Willi, Otto and the museum visitor stay
with a plain English line. The content check reports a parked place that isn't an area or has no sign, and a parked
person who isn't on their map or whose dialog doesn't exist. Content comes from the generator pass
`german_parked_old_design.py` in project files `collector/tools`.

**Why:** players in region 1 should meet only the current design, and parking keeps everything for Dean to bring back:
he may want some word games back as activities that cost a part of the day (question on R3). The thorn bushes on the
Meadow Path and in Darkwood still need schneiden, which the gym teaches; their locked line is left for R5. All writing is
placeholder. Not reviewed by Dean.

## D-578: No battles or random encounters after the move while the Schatten is hidden: Sternheim's gym, region gates and vault door are parked (provisional)

**Context:** Story R6 of the design audit (D-573), audit findings O16 to O19. Grass outside region 1 still rolled
encounters (84 zones), Sternheim's gym had three `monster-battle` trainers behind an ordinary door, the inn had two
practice fighters, the six region gates said "Look at … (locked)" and listed other regions' Prüfung battles, and the
library led into the memory vault dungeon, which the Deutschland plan parks for the endgame.

**Decision:** `RandomEncountersHere()` is false whenever the self is hidden, so no grass rolls anywhere in the German
pack (D-502); the example pack and collector-mode tests keep their grass. R3's parking (D-576) grows a third list,
`parkedGates` (a gate and its sign): while the self is hidden a parked gate stays shut and E reads its sign instead of
its locked dialog and missing requirements, and its prompt is "Look at <gate>" without "(locked)". Sternheim's six gates
read "Baustelle! Die Straße … ist gesperrt. (Roadworks: this road is closed for now.)". Parked places: `sternheim-gym`
("Die Turnhalle ist geschlossen.") and `gedaechtnisgewoelbe`, the library's door to the vault ("Nur für Personal.").
Parked people: the gym's three trainers and the inn's practice fighters Leni and Ole. The `door:` showcase still opens a
gate's challenge directly, for the tests of the parked content.

**Why:** after the move the player lives in the city and talks to people; nothing there should open the old battle
screen. All writing is placeholder. Not reviewed by Dean.

## D-579: A content check keeps the old design out of region 1 and Sternheim while the Schatten is hidden (provisional)

**Context:** Story R7 of the design audit (D-573). R1 to R3 and R6 took the battles, sight ranges, gyms and grass out of
what a player reaches, but the German pack is written by generator passes, and a rerun or a new pass could put any of it
back without anyone noticing until Dean played.

**Decision:** `ContentCheck.OldDesignProblems`, part of the content check, runs only while the self is hidden. For every
area of region 1 and Sternheim that isn't a parked place, on its map as the player meets it (parked people left out or
re-voiced), it reports a person whose challenge uses the pack's battle rule set, a person with a sight range, a dialog or
after-dialog that starts such a challenge, and a gate that isn't parked and opens one. It checks placed people only:
battles left unplaced for tests (`lindenstadt-sophie`, `ahornbach-lab-frau-linde`, `ahornbach-uebung`) aren't
reachable. Zones aren't checked, because no grass rolls while the self is hidden (D-578). There is no allow-list: R1 to
R3 and R6 land together. Every German test that expects no content problems is now the guard, and
`Lexifera/OldDesignReachable` lists what the check found, for the test
`region-1-and-sternheim-keep-the-old-design-out-of-reach`.

**Why:** the audit found the old battle screen because Dean played into it; the check finds it before he does. Not
reviewed by Dean.


## D-587: Homework is a page at the WG desk, due at the next class, where the teacher praises it or corrects one slip

**Decision:** while a class's homework is set (`homework:<class>`, D-565) and not yet done or handed in, sitting at the
WG desk opens the page (`HomeworkMode`, `modes/homework-mode.nyx`, logic in `game/homework.nyx`) instead of desk study,
which stays a button away ("Study on your own"). The page is the class's homework drills, each on its rule set at the
study table; it takes one part of the day and a little fun, not at night or when too bored, and uses the class's grammar
card (right when no drill was lost). A lost drill is a slip (`homework-slip:<class>:<drill>`). Sitting down in the next
class hands in every set homework not yet handed in (`handed-in:<class>`): the class's opening says "Sehr gut!" for a
clean page, or one gentle correction naming the slipped drill and its first `why`, and a word for a done city task.
Undone homework isn't mentioned, and once handed in it is no longer offered: the next class sets new homework. The
week's plan on the fridge lists the open page and tasks. All of it is flags, so the save format doesn't change. Done
pages and tasks are counted per unit (`Homework:::DoneInUnit`) for the Friday test (DL9). Typed answers from unit 2
wait for unit 2.

**Why:** the plan's "Homework" section with the smallest new state. The rule sets report a drill won or lost, not single
mistakes, so a slip is a lost drill for now. Provisional, not reviewed by Dean.

## D-588: A city task is said in place of a talk: pick the task's line, the person answers and counts once

**Decision:** in Sternheim, once the player lives there, talking to someone who has time while a task is open (and not
yet said to them) offers the task first (`CityTaskMode`, `modes/city-task-mode.nyx`): the teacher's goal and how many
have heard it, four German lines (the task's own `said`, the others from the course's other tasks) and "Just chat", which
goes on to the person's usual talk. The right line gets the person's `reply` (with its English), uses the task phrase's
memory card, and counts the person once (`task:<class>:<person>`); the task is checked off when `count` people have
heard it (`task-done:<class>`), with a toast either way. A wrong line uses the card as a miss and counts nothing. It
takes no time. `CityTask` gains `said`, `reply` and `replyEnglish`, which the course check holds to the German taught by
then, with `{person}` as a placeholder for who hears it.

**Why:** the city's people don't have talks the task phrases fit yet (DL8), and a task should be doable this week. A
short, in-place exchange keeps it to real people in the world without a new conversation per person. Provisional, not
reviewed by Dean.

## D-589: The Friday test is ten questions from the unit's cards after the last class's talk, marked with homework counted

**Decision:** the last class of a unit (by its `number`) goes from the Use step to the test (`game/friday-test.nyx`,
`FridayTest`, played in `ClassMode`) before the homework is set: ten questions, one card each, every grammar point of
the unit among them and the rest spread evenly over its words and phrases, asked as the warm-up asks them (German to
English, or a grammar card's gap) but with no feedback until the end. Every answer is a use of its card. The percent is
the right answers plus one point for each page and city task of the unit's homework done (D-587), at most 100. The mark:
sehr gut from 90, gut from 75, befriedigend from 60, ausreichend from 50, else nicht bestanden. The teacher and the
classmate react, and the result is kept as `test:<unit>:<percent>` (the latest replaces an earlier one). The friend's
reaction waits for the phone's texts to have a hook for it.

**Why:** the plan's "The Friday test" with what the class already has: the warm-up's questions and the memory cards.
A point per piece of homework is small enough that the test still measures the German. Provisional, not reviewed by
Dean.

## D-590: Testing out of a unit: its test in place of its first class on Monday, 90% marks it had and its cards learnt

**Decision:** the first class of a unit, on a Monday, before any class of that unit has been had, offers "Take this
unit's test now" beside "Sit down". The same ten questions, with no homework points. 90% or more: every class of the unit
is marked had (and its homework handed in), its words and phrases collected and every card of the unit learnt
(`Progress.MarkCardLearnt`: taught if it wasn't, and moved up to step 2, so it comes back for review in a week), the
flag `tested-out:<unit>` is set, and the morning is over. Less: nothing is skipped, the answers still count as uses of
their cards, and the class goes on as usual from its warm-up.

**Why:** Dean's answer on DL9 q1 ("No skipping, but a unit's test can be taken on Monday; 90%+ marks its cards learnt
and moves on"). Step 2 is the plan's "they still come back for review". Provisional in its details, not reviewed by
Dean.

## D-599: Walking across an open world eases the sky, light and fog into the next area's

**Decision:** when the player walks from one outdoor area of a world into the next, `AreaAtmosphere.BlendTo` eases the
look shown into the new area's over 2.5 seconds: the sky, sun, ambient light, fog and their amounts move together, and
the lamps keep their glow. A change that goes into or out of the dark, indoors, or during a battle is applied at once,
as before, since lamps and the night sky can't be half on. The music already eases between its layers (the sound
director's rates) and the area's name already shows on arrival, so neither changes.

**Why:** in one world the edge between two areas is a step on a path, and a sky that snaps at that step shows the seam
the open world is meant to hide. Not reviewed by Dean. (The number may be renumbered at merge.)

## D-595: German people say the line the player can follow that brings back the most due cards

**Decision:** a topic talk (`rules/topic-talk.nyx`) chooses among the lines that fit the player's move with
`rules/talk-level.nyx`: only lines with at most the speaker's number of unknown words (as before); of those, the one with
the most words whose memory cards are due today or have come round again in game, then the most unknown words up to
that number, then the one whose unknown word the next class teaches (`SchoolClass:::Next`), then a word of that class's
unit. With none to follow, the one with the fewest unknown words. The player's moves with a due phrase come first. A
due word in a line the player understood counts as its review (landed, so `Progress.UseCard`). Little words never count
either way. This is D-551 built for topic talks; scripted `conversation` talks keep their single written answers.

**Why:** the Deutschland loop plan (D-551): the world brings back what the player is due to review, and meets them with the
next class's word first. Provisional, not reviewed by Dean.

## D-596: A German line's English fades per card

**Decision:** in a topic talk the English under what the other person said shows only while any of its words is still
learning: a card that hasn't passed its 3-day review (step below 2) or was missed and waits to be relearnt. Once every
word of the line is past it, the line is German only. A move the player can say shows its English on the same rule.
Nothing shows while a word is being worked out.

**Why:** D-552, "glosses fade per card, not per region". Provisional, not reviewed by Dean.

## D-597: English is a fallback in every German topic talk

**Decision:** every turn of moves in a topic talk offers "In English: ...", the first offered move said in English (a
gap filled with a word's meaning). It always works and costs no Fassung, and the other person answers as if the move
had been said in German, but it puts no phrase in the phrasebook and lands no word. The talk's outcome carries the share
of turns said in English (`englishShare`): it brings the person less close (half as close for a talk all in English,
`TalkLevel:::EnglishCloseness`), and in Sternheim a talk fills social as a German talk does only when less than half of it
was English, else as a talk at home. A class talk at a school whose classes are German only (the Sprachhaus from unit 2,
`SchoolClass:::HidesEnglish`) offers no English.

**Why:** D-552, "English is a fallback, never a wall". Provisional, not reviewed by Dean.

## D-598: Anyone in Sternheim who speaks German starts a chat on what the course has reached

**Decision:** once the player lives in Sternheim, talking to a Sonder person who has no talk of their own left (no
challenge, or theirs is won) starts a chat in German (`game/street-talk.nyx`), when they speak any German and haven't
chatted with the player today. It is a topic talk on the `streetTopics` of the course units the player has reached
(their next class's unit and those before), at most two topics, the ones not yet had with this person first. What the
speaker can talk about is their own German now, from Sonder: a learner covers four units per half-level they have
(A1.1 is units 1 to 4), so a classmate has more to talk about as their classes go on; someone native has every topic. A
native speaker leaves two unknown words a sentence from unit 2, a learner one; in unit 1 everyone leaves one. Where
they're from comes from their people file's headline, else Sternheim. Flags `street:<personId>:<day>` and
`street-topic:<personId>:<topicId>`. Nothing is written per person.

**Why:** Dean (2026-12-06): every NPC lives their routine, their German changes, and what they talk about is the content
the player learns from; build the system, not per-person content. D-551/D-552 give the line choice. Provisional, not
reviewed by Dean.

## D-591: A gap-fill question can be typed, and homework types its answers from unit 2

**Decision:** a gap-fill question with `typed: true` has no choices. The player types what fills the gap with the
keyboard or the on-screen keyboard (at the study table too, in place of the tiles), and it counts when it matches one
of its `answers` as the memory vault checks a typed word: case, punctuation and umlauts typed as ae, oe, ue and ss
don't matter, and one letter off is still a miss. The course check takes a typed question with an answer and no
choices, and checks the answer itself is German taught by then, since the player has to write it. Every homework page
from unit 2 on is typed; class drills stay picked.

**Why:** the Deutschland plan and Dean's answer 5 (2026-12-06): "typed answers start in the second unit" for
homework. Writing a word is a harder recall than picking it, and homework is the quiet place for it. Reusing the vault's
check keeps one rule for what counts as typed right. Provisional, not reviewed by Dean.
## D-592: Unit 2 is Zahlen und Zeit, with numbers above ten written as digits

**Decision:** unit 2 (a1-02) follows the plan's table: haben (Monday), the numbers (Tuesday), ja/nein questions
(Wednesday), nicht and kein (Thursday, the café's shift rota as a role play) and a phone shop role play on Friday, where
the player gets a German number. The words are 0 to 10, the days of the week and time words; numbers above ten are
taught by the number grammar point's table and written as digits in sentences (Ich bin 24 Jahre alt.), so the
taught-German check holds without teaching every number as a word. The class talk is a new topic, kurs-nummern
(phones and numbers), which works from the Monday class.

**Why:** numbers, times and days are what the city week already asks for (opening hours, the shift, the Sunday train),
and a German phone number is the first thing a newcomer needs. Writing is placeholder until Dean reads
lexifera-deutschland/unit-2.md. Not reviewed by Dean.

## D-593: Unit 3 is Essen und Einkaufen

**Decision:** unit 3 (a1-03) teaches ordering and shopping: möchte (Monday, a café order), the accusative after haben,
möchte and brauchen (Tuesday, the bakery), plurals (Wednesday, the WG shopping list), the e-to-i verbs essen, nehmen
and sprechen (Thursday, the Wochenmarkt as a role play) and a Friday talk about food with no new grammar. It reuses the
existing phrases ich-moechte, ich-nehme-das, das-ist-teuer and ich-esse-gern and adds was-moechtest-du, das-ist-alles,
wir-brauchen and haben-sie. The class talk is the existing essen topic.

**Why:** food and shops are the next things a newcomer does every day, and the city week already sends the player to
the café, the bakery and the Wochenmarkt. Writing is placeholder until Dean reads lexifera-deutschland/unit-3.md. Not
reviewed by Dean.

## D-601: A room's walls are thin: its wall squares become its floor, with the wall on their outer edge

**Decision:** when an interior is laid into its host (D-569), each plain wall square round its edge (kind wall, piece
`wall`) becomes floor of the room's ground colour. Furniture on the edge, such as a shelf in the back wall, stays as it
is. The scene draws the wall as a thin panel (0.12 of a square, low-wall height with its cap) on the outer edge of every
edge square, leaving a gap at each doorway. A step in or out of the room crosses the wall (`TileMap.WallBetween`)
unless the inside square is one of its doorways (`MapInterior.doors`, counted from its corner). Rooms are still
authored with a `#` ring, so content and its checks don't change.

**Why:** story I5. With whole 2 m wall squares, a 7 by 5 building held a 5 by 3 room, and the front wall hid the room's
front row. Thin walls give the room the building's whole footprint, with no change to the area files. Doors that swing
open wait. Provisional, not reviewed by Dean.

## D-618: Both ends of the move are station platforms laid into their hub's open world, built to look like different places

**Decision:** Maplebrook's halt and Sternheim's Gleis 1 are part of their hub's map, walked in the follow view with no
load. Maplebrook's map gains two rows at its south edge for a village halt: one track on wooden sleepers with rusty
rails and weeds, a low platform of weathered slabs with an old stone edge and a painted yellow safety line, a timber
shelter, flower boxes, a white name board and the timetable sign. Sternheim's station quarter (`sternheim-bahnhof`)
gains ten rows at its north edge for a city station: two tracks on concrete sleepers under a contact wire on masts, a
red train standing on track 1, a high concrete platform with a white line and a ribbed guide strip, a long steel roof,
a departure board, a clock, a ticket machine, cool white lamps and a level crossing where the Auenwald road crosses.
The `sternheim-gleis` scene is gone: the friend waits on the new platform (`Arrival:::PLATFORM_AREA`), the hall's far
door opens onto it, and everything pointing into the station quarter moved ten rows south. A save standing on the old
Gleis 1 loads on the new platform. The railway's pieces live in `games/lexifera/world/station-pieces.nyx`; the
platform roof stands 4.4 high, above the train and the follow view's eye, so the camera looks along the platform under
it instead of cutting a hole through it.

**Why:** Dean (2026-12-06) asked for the platforms at both ends to exist in each hub's open world and to look different,
so getting off the train feels like having travelled. Saves standing elsewhere in the station quarter are not moved ten
rows (that would need a save-format bump); they wake ten rows north of where they were, still in the quarter.
Provisional, not reviewed by Dean.

## D-602: Anyone can sprint, the walk is quicker again, indoors is a little slower with a closer camera; Mia is out in the morning

**Decision:** Shift runs for everyone from the start; the shoemaker no longer gives running shoes (the item stays in the
pack unused). Walking freely takes 0.75 s a tile outdoors (was 1.0) and running 0.4 s (was 0.5). Inside a laid-in
room (`map.indoors`) a tile takes 0.9 s walking and 0.5 s running: slower than outdoors, still a little quicker than the
old outdoor walk. Indoors the follow camera also eases in from 6.4 m behind the player to 3.2 m. Mia is out on the lane in the morning, at class on weekday afternoons and back out in the evening, so
she is one of the first people a new game meets; her German still grows a step every two classes (D-583).

**Why:** Dean's playtest on 2026-12-07: running shoes were redundant, the walk had become too slow, rooms should feel a
bit slower, with the camera much closer so a room feels less spacious, and Mia, the childhood friend, should be in town when the player first steps out. Speeds to be tuned by
playing.

## D-603: Everyone in the game is an adult; Mia is the player's childhood friend

**Decision:** there are no children. A person file's `sex` is "woman" or "man" and its `age` is 18 or more; the content
check reports anything else. Sonder no longer makes a map character a child from a word in their name (kind, junge,
mädchen, schüler): everyone gets an adult's romantic interest. The conversation speaker kind "child" is gone. Mia is the
player's childhood friend, 22 and a woman, learning German at a class in the village hall on weekday afternoons; her
talks keep their ids and gating (D-583, D-602) with lines rewritten for an adult. Later regions' cave and school
characters whose names say they are children (Höhlenkind, Kellerjunge) wait for their regions' rework (H9g).

**Why:** Dean, 2026-12-07: Mia should be the childhood friend most of the early game bounces off, the same age as the
player, and everyone in the game should be adults of various ages.

## D-604: The early game runs through Mia, on generic systems

**Decision:** Mia, the player's childhood friend (D-603), is the first user of the home hub's systems: she texts the
player, her Social posts follow her class, she hears what the player studied, she is a café regular, she asks the
player out, and she is there through the move. Each is a generic mechanism on a person file or in Sonder that any
person can use; nothing in `game/` names her. The early German splits three ways: the desk teaches, the pen pal is the
reason and mirrors, Mia says it out loud. Plan: `games/lexifera/docs/mia-childhood-friend-plan.md`, slices MF0 to MF6.
Provisional answers: Mia has no job, the phone still opens on waking, Mum hosts the party.

**Why:** Dean, 2026-12-07: "She should be like the childhood friend, so most of the early game should bounce off of
her", and (2026-12-06) every person should have more to share each day from going about their routine.

## D-605: People text the player after their talks

**Decision:** a person file may carry `texts` (contract/person-text.nyx): each follows one of their talks (`afterTalk`,
from 1) and arrives `daysAfter` days after that talk started, at `part` of the day. Messages lists a conversation for
everyone who has texted, between the first friend and Mum, with an unread count kept by the same `phone:seen:<id>:`
flag as the friend's; passing time toasts "<name> texted you." for every sender. There is no reply to them yet. Mia
has seven texts, one or two after each talk (story MF1).

**Why:** the first slice of D-604: Mia is in the player's phone from day 1, and any person can text the same way.

## D-606: Social posts can wait for a person's life to reach them

**Decision:** a Social post may name a `language` and `level` and a `flagPrefix`, as a person's talk does (D-583). It
shows from its `day` once the person standing at the profile's spot speaks that language at that level now in Sonder,
and the story has a flag starting with the prefix. Mia's German posts wait for her class: a post on day 8 needs her
sixth class (story MF2).

**Why:** D-604: what people post should follow their lives, not only the calendar.

## D-607: People try out the phrases the player has learnt

**Decision:** a person file may carry `practice` (contract/person-practice.nyx): a phrase, the language and level they
need now, and a dialog. Between their talks, on a day without one, the first entry whose phrase is in the player's
phrasebook and whose level their language has reached opens its dialog, once (flag `practised:<id>:<phrase>:<day>`),
at most one a day. Mia has six, all phrases from the desk's lessons that her own talks don't teach, each waiting for her
class to reach it (story MF3). Turning a phrase a talk would teach into practice when the player already has it waits
for the conversation screen's owners.

**Why:** D-604: what the player studies at the desk should come up with the people who know it.

## D-608: Café regulars come from Sonder

**Decision:** a schedule task may have the activity "cafe" (sitting in a café as a customer), and a person file a
`usualOrder` (contract/usual-order.nyx). When the player works a shift, the people Sonder has in the café now with a
usual order are served first, then the day's turn of the café's own list (skipping anyone already served). Mia sits in
the café on Wednesday mornings with a hot chocolate, and the list's own Mia order became Mr Last's (story MF4).

**Why:** D-604: the people the player serves should be the people living in the village.

## D-609: People ask the player out

**Decision:** a person file may have `invitations` (contract/person-invitation.nyx): a dialog, the talk it waits for,
the weekdays and parts of the day it fits and how many days apart they ask. On a day without one of their talks, after
any practice, meeting them opens the first that fits, and the flag `invited:<personId>:<dialogId>:<day>` keeps it from
coming back too soon. The dialog's `spend` effect takes `withPerson`, so saying yes takes the time, fills needs and
brings the two closer as a shared experience. Mia asks the player for an evening walk to Darkwood every few days after
her first talk, and to an old German film in Lindentown on weekend afternoons after her second (story MF5).

**Why:** D-604: time together is how a friendship grows, and it should come from the person, not a menu.

## D-610: People turn up for events in the player's life

**Decision:** a person file may have `appearances` (contract/person-appearance.nyx): a flag that starts it and the
days after the day it keeps, a flag that ends it, the parts of the day, and a map character (`spot`) in an area with
what they are doing and a dialog. While one holds, Relationships stands the person at that spot instead of where Sonder's
schedule has them (their other spots are away, they will always stop to talk, and they aren't in class), and talking to
them opens its dialog. Mia waits at the post office from the day the school's letter is due until the player has it,
and is on Maplebrook halt's platform the mornings after the going-away party until the player has gone, each a map
character of her own (story MF6). Her talk about the idea is her fourth talk, which already waits for the decision,
and the party already takes the people the player is close to, so neither needed anything new.

**Why:** D-604: the move should feel like leaving a friend behind, and any person can now turn up for an event by adding
lines to their own file.

## D-611: German lines gloss their learning words on top, not the whole line in brackets

**Decision:** in a German line (speech bubble, talk choice, dialog, sign label, German text message), each word or
phrase whose memory card is new, learning (step 0 or 1) or lapsed carries a small English gloss on top of it, like
furigana, in the `word-learning` blue. A known phrase gets one gloss across its words. A Leerstelle has none while it is
asked. A word's gloss goes when its card reaches step 2 (`TalkLevel:::GlossShown`). When more than half of a line's
words would be glossed, the line gets a translation note (D-612) instead. Bracketed English in German lines goes.

**Why:** Dean (2026-12-07) asked for something smarter than English in brackets afterwards. Glossing only the words the
player is still learning keeps the German readable, and makes English fade word by word as cards climb. Plan:
games/lexifera/docs/translation-display-design.md. Provisional, not reviewed by Dean.

## D-612: A line that teaches something whole gets a translation note under the bubble

**Decision:** the whole English of a line shows only in a note card pinned under the speech bubble, and only when the
line teaches something as a whole (a taught phrase, a class scene line, a grammar point, an idiom) or would need more
than half its words glossed. The note can carry one `explain` line. It leaves when the phrase's or grammar point's card
reaches step 2. The class's "English?" button becomes this note.

**Why:** Dean's idea of a separate English box that comes up only when new concepts are explained. Provisional, not
reviewed by Dean.

## D-613: A new word gets its own card when it is first taught, and lessons list words as rows

**Decision:** when a word or phrase becomes a memory card for the first time, a field-guide card slides in at the side
(German with its article colour, English, one line of description or example, topic, where it came from). It never
blocks, queues, and more than three at once become one list card. The desk lesson and the class's new words use the
same word rows as the field guide.

**Why:** Dean's idea of a pop-up with a description when a word is taught. Provisional, not reviewed by Dean.

## D-614: Words that belong to a place go on the place; scanned information goes in lists

**Decision:** reading a sign shows its German on a label over the sign, glossed while new, and the dialog box stays in
one language. Bracketed stage directions become the panel's hint line. Lessons, checklists, hours and menus read as
rows. Region 1 and Sternheim content loses its bracketed English.

**Why:** Dean asked to clean up how text and information are shown, using lists and elements in the world. Provisional,
not reviewed by Dean.

## D-615: Talk panels are compact, and text size is a setting

**Decision:** the engine scales every Cosmos font size by one text scale (`lantern:::ui:::SetTextScale`, 0.75 to 1.5).
Lexifera's settings page has a "Text size" row (Small 0.875, Normal 1.0, Large 1.125, Larger 1.25), saved with the
sound setting. The talk bubble, translation note, choices and battle panels use smaller type and tighter padding.
In a conversation the speech bubble sits at the bottom, just above the replies, and the English note is a small card of
its own beside it, so the bubble keeps its size and place whether a talk shows the English or not. The player's card
moves to the top right, and the middle of the screen stays on the world.

**Why:** Dean, after seeing the translation note mock: "there is a lot of space being taken up on the screen now. can we
compact things down a bit. maybe reduce the text size (add a setting in the settings page to allow for different
sizes)". Then, on the compact shots: "have it at the bottom just above the responses and then have a little detached
panel for the english translation ... Try keep dialogue out of the center of the screen". Provisional, not reviewed by
Dean.

## D-616: The phone has a look of its own, laid out like a real phone

**Decision:** the in-game phone stops borrowing the field guide's cream paper. It is a black handset with a dark screen,
light text and bright app colours, so it stands out from the rest of the UI. The home screen is a grid of square app
tiles with white drawings and their names under them, and an unread count is a red dot on a tile's corner. Texts are
bubbles: the player's on the right in blue, everyone else's on the left in grey, with a reply bar and a send button at
the bottom of a conversation. The Social app opens on a strip of round pictures (the feed, the first friend, everyone
met) above the feed. A post of words reads like a short-text app (picture, name, handle and age, the words, then reply,
share-again, like and send drawings); a photo post reads like a photo app (the writer, the picture the full width of the
screen, the drawings, then the caption). The Review app's question is a flash card with the answers as pills under it.
Everywhere, less text: an app tile has only its name, and every action is a drawing. The drawings are stand-ins drawn
with code (`games/lexifera/icons/phone/`) until Dean draws an atlas for them.

**Why:** Dean: "the color of the ui matches our game Ui which is should probably stand out from. messages should look
like sent and revieved with different colors and left/right alignments for each. the apps should be squares and laid out
in a grid with their names underneath. the social feed should probably resemble something like twitter/threads when
it's just text and instagram when it has images ... probably a general, less text more icons approach on the phone
across the board."

## D-617: Text can pick another face of the game font, and the phone is in Roboto

**Decision:** a game can name extra font faces in `game.json` (`"fonts": { "Roboto": "fonts/Roboto-Regular.ttf" }`),
and a Cosmos rule picks one with `font-family`, inherited by everything inside. Each face is loaded like the game font
and its glyphs are packed into the game font's atlas below the glyphs it already has, so the overlay keeps one texture
and one draw call (`lantern:::renderer:::AddFace`, `Font.faces`). Chaos hands the face to the engine as a number: the
engine names its faces to the bridge (`lantern_chaos_ui_name_font_face`) and a style's `font_face` says which one. A name
with no face keeps the game font. Lexifera's phone uses Roboto (Regular, and Medium for names, titles and badges);
everything else stays in Kalam. Dean's drawn phone icon atlas replaces the stand-in icons.

**Why:** Dean (2026-12-07 14:37 Perth) sent Roboto and his icon atlas: "can we use this for the font on the phone
please". A second face is what makes the phone read as a phone next to the hand-written field guide.

## D-619: The phone's Review app becomes the German app

**Decision:** the phone's third app is the German app ("German", "Deutsch" once the player has moved, under the same
drawing). Its home page leads with a big Review button that says how many cards are ready (the review itself is the
old Review app, unchanged and still free), then three numbers (what came back this week and was remembered, the words
and the phrases collected) and a page each for Words, Phrases, Grammar and, once a class has been had, the Course. A list
shows each card with what it means and when it comes back ("today", "3d", "known"); picking one shows it whole: the
German, its meaning, an example or the rule and its table, and when it comes back. The field guide's Journal pages stay
as they are for now: Dean will work out what belongs where (a hybrid), and more apps can come as features do.

**Why:** Dean (2026-12-07 15:15 Perth): "maybe the review app should become a german learning app and it holds all the
information about your german learning progress ... it should allow you to easily access the flash cards for review
from the apps home page but also give you options to look at everything else."

## D-620: Two tiers of tests: affected tests per push, the whole suite per merge batch

**Decision:** a working thread runs `mist run test-affected` (`engine/tools/run-affected-tests.sh`) before it pushes:
the tests its branch's changes can affect, chosen by path, with Lexifera's smoke set (`engine/tests/lexifera/smoke.txt`).
The reviewer runs the whole `mist run test` once per merge batch, on the stacked tree, before merging it. A change the
rules don't know runs the whole suite.

**Why:** the whole suite took 15 to 45 minutes on a 4-core cloud machine, nearly all of it Lexifera's game tests, and
running it on every PR stalled every thread. Dean (2026-12-07 17:48 Perth): "waiting 45 mins for tests in extremely
unacceptable and massively slows down progress so please smash out this plan now". Plan: `docs/faster-tests-plan.md`.

## D-621: Lexifera's content check runs when the content changes, not at every start

**Decision:** the game skips the whole-pack content check at start unless `LEXIFERA_CONTENT_CHECK` is set (an
environment variable for a player or developer, a flag a test sets through D-624's call). `mist run check-content`
(`engine/tools/check-lexifera-content.sh`) runs it on the example and German packs and fails on a problem, and the
suite runs the same two tests. `a-lexifera-start-stays-within-its-time-budget` keeps the start from growing back.

**Why:** the check took 7 to 8 s of every start on a busy 4-core cloud machine, players' starts included, and its answer
only changes when the content does. Dean approved it with the plan on 2026-12-07.

## D-622: Lexifera's game tests run as scenarios forked from one booted game

**Decision:** a suite's game tests become scenarios of one runner program that boots Lexifera once and forks a child per
scenario, one per core. Each scenario keeps its name and can be run alone. A spike checks that forking a booted game is
safe first; if it isn't, the fallback is a fresh Nyx runtime per scenario that reuses the loaded program (a Nyx board
card).

**Why:** the suite started the game about 357 times, and the start, not the frames, was most of the cost. Dean's idea
(2026-12-07): "boot up many copies of the game in parallel and test different cases all at once". Approved with the plan.

**Measured in the B0 spike (2026-12-07, `docs/scenario-tests.md`):** forking a loaded game is safe (one thread, its own
save folder and output per child). The part every start shares, the script and the pack, is about 1.6 s of a 6 to 7 s
start, because 299 of the 363 starts differ; the rest is building the area a start enters, which part C's world bake
makes cheap and loadable before the fork. Frames turned out to be about half of the suite's time.

## D-623: Scenarios check behaviour and screens with recorded snapshots

**Decision:** a scenario may record text snapshots of debug values at named checkpoints and of the Chaos UI tree
(element, class, rectangle, text), kept beside the test and re-recorded with `LANTERN_UPDATE_SNAPSHOTS=1` after reading
the diff. About eight key Lexifera screens also get lavapipe pixel references in the screenshot suite, run with the
whole suite only. Explicit assertions stay where a test means one rule.

**Why:** Dean (2026-12-07) asked for behaviour to be checked and screens validated "(cimmerian snapshots and visual
snapshots could help with this too)". Text snapshots need no GPU and take milliseconds. Approved with the plan.

## D-624: Lexifera tests run the whole-pack content check only when they read it

**Decision:** `LexiferaGame.LoadPack` runs `ContentCheck:::Problems` unless `checksContent` is off, and `main.nyx`
turns it off in test mode unless the `LEXIFERA_CONTENT_CHECK` flag is set. The test rig sets that flag on the next start
after `lantern:::testing:::CheckLexiferaContentOnNextStart()`, which the thirty tests that read
`Lexifera/ContentProblems`, `FirstContentProblem` or `OldDesignReachable` call. Without the check `ContentProblems` and
`OldDesignReachable` read `unchecked` and `FirstContentProblem` says the check didn't run, so a test that forgets the
call fails instead of passing on an empty list. D-621 later turned the check off at every start, the game's too.

**Why:** the check took 7 to 8 s of every 13 s Lexifera start on a 4-core cloud machine, and the suite starts the game
about 350 times, so it was close to a quarter of the full `mist run test`. Its result is the same for every start of the
same pack, so one test reading it is enough to catch broken content. Dean approved the plan it belongs to on 2026-12-07
(`docs/faster-tests-plan.md`).
## D-625: Lexifera rule tests run their checks without starting the game

**Decision:** a Lexifera test that checks a content value or a rule runs a Nyx checks file (`checks.nyx` beside the test)
through `lantern:::testing:::RunLexiferaChecks`, on a runtime that has Lexifera's Nyx and the engine's API registered on a
headless engine state, and loads the pack once (`LexiferaTestPack`). No game starts: no world, UI, Sonder people or
frames. The checks call the same Nyx functions the game does, and a whole-pack content check runs only in the tests that
are about it. A check that needs a player's progress starts a `LexiferaGame` without its world and sets it up with
`TestStart` (`games/lexifera/game/test-start.nyx`), the functions main.nyx runs for its debug settings, moved out of
main.nyx so both kinds of test share them. See [`lexifera-rule-tests.md`](lexifera-rule-tests.md).

**Why:** a game start costs 6 to 13 seconds, and many Lexifera tests started the game only to read one value. Dean
(2026-12-07): waiting 45 minutes for tests is "extremely unacceptable". The engine's whole API is registered, rather than
only `lantern:::files`, because Lexifera's content check imports world code, and Nyx's C API has no way to declare names
without registering them.


## D-626: An open world's ground is baked ahead of time, and the game uses the bake only when its stamp matches

**Decision:** each Lexifera open world has a bake, `games/lexifera/assets/worlds/<world id>.bake`, made from the baked
content by the game's own Nyx (`world/world-bake.nyx`) and committed with the game. It holds a stamp, a fingerprint of
everything the world is built from (its areas' and their interiors' Area, TileMap and MapExtras values, through
`lantern:::files:::Fingerprint`), the stitched world map's squares (its legend, rows and heights) and its terrain (each
tile's level and kind), with no upper storey shown and with each upper storey laid in, any problems laying the world
out found, and every row of vertices of the world's ground as the engine reads them
(`lantern:::meshes:::SetTerrainRow`: heights in eighths of a metre, then colours, as runs). Entering the world sets each
band of ground one row per engine call from the bake, instead of working out every vertex in script, the terrain loads from two characters a tile, and the world map is the baked squares with only its people and things
gathered from the areas' maps (`WorldLayout:::LaidThings`). A bake whose stamp
doesn't match the loaded content is ignored and the ground is worked out as before, so a stale bake costs time, never
correctness. `the-committed-baked-worlds-match-the-content` fails while a committed bake is stale;
it also checks that each bake reads back as the world it was made from. `LANTERN_UPDATE_BAKED_CONTENT=1` rewrites it, the same switch that rewrites `content.json`. The ground under a building
comes from its ground floor whichever storey the player is on.

**Why:** faster tests, part C2 (plan approved by Dean 2026-12-07): a game start into region 1 spent about 0.9 s working
out the ground's vertices in script and 0.7 s working out its terrain. Laying out the world's rows took about 0.4 s more. Entering region 1 went from
2.4 to 2.7 s to 0.8 to 0.9 s. The asset rule (2026-11-18) says builds bake what
the game needs; this keeps the bake checked against its sources the way `content.json` is.


## D-627: A game can publish a few debug values quickly, and a reader of one of them doesn't build the rest

**Decision:** besides `OnPublishDebugValues`, a game's application may define `OnPublishQuickDebugValues`, which
publishes the few cheap values a reader asks for on every frame. `GameHost.PublishedDebugValue(path)` runs the quick
publish when the script has run since it last did, noting which paths it set (`DebugValues.StartRecordingPaths`,
`Recorded`), and runs the full publish only when `path` isn't one of them. The test rig's `DebugText` reads through it;
the debug window (F1) and a failed expectation's dump still read every value. Lexifera's quick values are where the
player is (`Lexifera/Area`, `Tile`, `SceneTile`, `SceneArea`), the screen (`Screen`, `ModeDepth`, `Dialog`,
`DialogSpeaker`) and `SonderOwed`; its full publish sets them too. A game without the quick method publishes everything
on every read, as before.

**Why:** the Nyx profiler (2026-12-08) found that half of the world scenarios' Nyx time was the full publish, because
the rig reads `Lexifera/Tile` on each frame it steps. With the quick publish the world scenarios' Nyx frame time went
from 73.3 s to 31.3 s, and the suite from 1m38 to 1m14 on a 4-core cloud box.

## D-628: The build bakes a game's content into stores, and neither the bake nor the stores are committed

**Decision:** `game.json` may name a `content_bake`, a Nyx function `Namespace:::Function(storesFolder) -> string` (the
problem, or ""). After the engine bakes the Calamus files into `<assets>/content.json` and `content.stamp`, it calls that
function in a headless runtime of its own (`lantern:::gamecontent:::BakeGameStores`: the engine's API on a headless
state, no window, no game start) whenever the stamp differs from `<assets>/content-bake.stamp`, which it writes after
the function succeeds. That stamp also holds a fingerprint of the `.nyx` files in the folders `content_bake_sources`
names (Lexifera's `library` and `contract`), so a change to the bake's code bakes again too. Every start from the game's folder does this, as does the content watcher and
`lantern bake <game-directory>` (`mist run bake`, `engine/tools/bake-games.sh`), which the test scripts and
`package-game.sh` run first. Lexifera's is `ContentStoreBake:::WriteStores`: each pack loaded from `content.json` and its
stores written to `assets/stores/<pack>/`. `content.json`, `content.stamp`, `content-bake.stamp` and `assets/stores/`
are no longer committed; a package ships the stores and the stamp, not `content.json`. The tests that compared the
committed bake and stores are replaced by `the-build-bakes-the-content-into-the-game-stores`.

**Why:** Dean (2026-12-08): Calamus and its JSON bake are the surface people edit, and the running game must not read
them; the build turns them into what the game looks up. Committing the bake and the stores put about 22 MB into the
repository, rewritten on every content edit.

## D-629: Gameplay tests are checklists: one game start, many named checks

**Decision:** a Lexifera gameplay scenario may play several cases on the game it started. `ScenarioRunner` gains
`Step(name)`, `Check(gameHost, condition, name)` and `CheckNoScriptError(gameHost, moment)`: a check prints
`check passed: STEP: NAME` or `check FAILED: STEP: NAME` with the game's published state, and the scenario goes on; a
scenario with any failed check exits 1, and the runner prints every check line of a passed one, so `expected.txt` names
every check. Lexifera's `RestageShowcase` (called through `RestageLexifera`) stages another showcase on the running
game without a new start. Cases share a scenario only when they share a start, every step uses one `ScriptedPlatform`
and one `FrameLoop` (game time is the platform's frame count), and a case that needs a fresh game keeps a start of its
own. Converting a test keeps every assertion as a named check. The talks suite is converted as the pilot; the other
suites wait for Dean. `docs/checklist-tests.md` has the rules, the audit and the plan.

**Why:** Dean (2026-12-08) asked for fewer gameplay tests that each run a checklist of cases. Starting the game is most
of a gameplay test's cost: the talks suite went from about 75 starts to 16, 130 s to 70 s of scenario time and 39 s to
21 s of wall time, while reporting 326 checks by name instead of 46.

## D-630: The home land is rebuilt as a small open sandbox around Maplebrook

**Decision:** region 1's outdoor world is drawn again from scratch: six maps in two rows of three, meeting along whole
edges, with Maplebrook (area `ahornbach`) in the middle of the southern row, Brook Farm to its west, Lindentown to its
east, and Ashwood, Beacon Hill and Kingsford (the home land's city) to the north. The railway station moves from
Maplebrook's halt to Kingsford's north edge (Dean, 2026-12-08), where the line leaves; no track crosses the rest of the
land. The Field Lane, the Meadow Path,
Darkwood and Steinburg leave region 1. Every activity the player has now is kept and moved to a place on the new map.
The plan, its slices (MS0 to MS5) and the decisions that follow (D-631 to D-637, written as each slice lands) are in
`games/lexifera/docs/maplebrook-sandbox-plan.md`; board epic `lexifera-maplebrook-as-an-open-sandbox`.

**Why:** Dean (2026-12-08): the home land still feels linear, from the collector's routes, many of its people belong to
older designs, people speak German the further you walk from Maplebrook, and Steinburg is too close to Sternheim.
Maplebrook should be the small town the player and Mia are from, with some surroundings and bigger towns and cities to
visit and maybe work in, kept fairly small.

**How to undo:** restore region 1's maps and areas from before the MS1 pull request.

## D-631: The home land's six maps come from one layout script, and a terrain draft may be up to 1025 vertices a side

**Decision:** the six home maps (`ashwood`, `beaconhill`, `kingsford`, `brookfarm`, `ahornbach`, `lindenstadt`) are
written by `german_maplebrook_sandbox.py`, and everything that named a retired area is repointed by
`german_maplebrook_sandbox_references.py` (both in the project files' `collector/tools`), so the layout can be
redrawn and generated again. Neighbouring maps meet along whole edges; an edge square lands one square inside the next
map. The railway station is on Kingsford's north edge and Mrs Signal works there; the Maplebrook halt is gone and no
track crosses the land. The engine's `TerrainDraft` now takes up to 1025 vertices a side (`MAX_DRAFT_SIDE`), with the
old total of 257 by 257 vertices as its budget, because the home world is 120 squares wide (289 vertex columns) but only
33 rows deep.

**Why:** Dean (2026-12-08) chose the two-rows-of-three layout and moved the station to Kingsford, with the line running
north. With the old 257-a-side limit the wider world never began its terrain and the game hung at the start.

**How to undo:** restore the maps from before the MS1 pull request and set the draft's side limit back to `MAX_COLUMNS`.

## D-632: Old-design people and places leave the home land

**Decision:** Mrs Linden, the route trainers and the people of Steinburg, the Field Lane, the Meadow Path and Darkwood
leave with their areas. Lena the dog walker stays, English-speaking, at Brook Farm. Frau Steiner's classroom (the
parked gym) stays in the pack as a room nothing leads into: it is unhosted, no map has a door to it, and its own exit
points at Kingsford only so the content check finds no exit to a missing area. Its gym tests start inside it, and the
Schatten-hidden check of a closed door now uses Sternheim's. The mountain pass loses its exit to Steinburg. The rivals Noa, Tomasz and Victoria meet the player in
Kingsford instead of anywhere.

**Why:** Dean (2026-12-08) asked for no people from older iterations of the game and no German before the train. A
rival scene with no area fired anywhere, including in Sternheim during the city week.

**How to undo:** restore the people, the social profiles and the scenes from before the MS1 pull request.

## D-633: The home land gets an English-speaking cast placed by one script

**Decision:** 26 adults stand or walk in the home land, all speaking English: in Maplebrook (Mrs Ashby, Mr Pollard,
Dev, Mrs Hale in the village hall), Brook Farm (Joan Brook, Owen, Mr Reed), Ashwood (Ranger Elsie, Mr Finch), Beacon
Hill (Mrs Gale, Theo, Ruth), Lindentown (Mrs Cole and Mr Hart between the market stalls, Pat at the Picture House, Nell, Kit, Mrs
Bloom in the shop, Mr Rowe at home) and Kingsford (Mr Grant, Ms Patel, Lou, Alf, Mrs Quill in the museum, Mr Okafor in
the shop, Mrs Dunn at home). Outdoor people go in the area's extras, people in rooms in the room's own map, each with a
short dialog `home-<id>`. They are written by `german_maplebrook_people.py` (project files `collector/tools`), which
refuses any square that isn't plain floor or that a sign, building, pickup, exit or someone else's route takes. Their
writing is placeholder for Dean; daily routines and talks that open over days are the next slice.

**Why:** Dean (2026-12-08): the land "feels a bit empty with the amount of buildings there are and lack of people".

**How to undo:** run the script's characters back out of the extras and room maps, and delete `dialogs/home-*`.

## D-634: The home land's cast keep a weekly routine, and a routine's extra places are map characters of their own

**Decision:** each of the 26 people of D-633 has a person file, `people/<id>`, with a weekly schedule, written by the
same script. Shopkeepers, the museum guide, the ranger, the farmers and the stallholders work their days; Mr Grant
rushes for his train on weekday mornings, is away at work in the afternoon and sits outside the Crown in the evening;
Dev runs in the mornings and goes to the Crown's Thursday quiz; Owen, Ruth, Kit and Mr Hart spend evenings at the Linden
Inn; Joan Brook and Ms Patel are at the Saturday market; Ruth's picnic on Beacon Hill is on Sundays; Pat runs the
projector from the afternoon; Nell, Theo and Mr Reed come out in the afternoon. A place a routine adds is a map
character of its own, `<id>-<place>` with the person's look and a dialog `home-<id>-<place>`, shown only while the
routine puts them there (game/relationships.nyx's spots). Nobody in the home land is out at night. Every task has
urgency 0.1 and importance 0.2, below the pull of the player, so nobody turns the player away: the "busy" line is
German, and region 1 shows none.

**Why:** Dean (2026-12-08) asked for a land that feels lived in; a routine makes the time of day matter, and the same
people turn up in more than one place.

**How to undo:** delete the 26 person files and the ten `<id>-<place>` characters and their dialogs; the people of D-633
then stand where they are all day.

## D-635: The home land's cast have English talks that open over the days

**Decision:** each of the 26 people of D-633 has an English talk, and nine of them (Mr Pollard, Dev, Joan Brook, Ranger
Elsie, Theo, Pat, Kit, Mr Grant, Mrs Quill) a second one. Each is a conversation challenge, `challenges/home-talk-<id>`
(and `-2`), named in the person's `talks` with no language level, so the first opens at once and the second on a later
day (person talks open at most one a day). A talk has three exchanges: the person opens, the player picks a line beside
one that doesn't fit, and the person closes with something about the land or their life. Some second talks follow on
from the first (Dev's race, Theo's painting going to the museum, Kit going back to university). They are written by
`german_maplebrook_talks.py` (project files `collector/tools`), run after the people script. The writing is
placeholder for Dean.

**Why:** the plan's MS3 gives each new person "an English talk or two that open as their life moves on".

**How to undo:** delete `challenges/home-talk-*` and the `talks` of those 26 person files.
## D-636: Old region 1 dialogs and challenges that nothing names move to an archive outside the content

**Decision:** the dialogs and challenges of the old region 1 (Field Lane, the Meadow Path, Darkwood, Lindentown,
Steinburg and Mrs Linden's lab) that no pack file, game code or test names any more move to
`games/lexifera/archive/content/german/`, which the game neither bakes nor loads. Its README says not to build from
them. Files that later regions still use stay where they are. The move comes in two pull requests to stay under 100
files: the paths, woods and lab first, Lindentown and Steinburg second.

**Why:** Dean (2026-12-08): "feel free to archive the old stuff", once the new cast's talks were in.

**How to undo:** move a file back into `content/packs/german/` under the same folder.

## D-637: The home land stays English until the train, and the content check holds it there

**Decision:** before the move, everything the player meets in the home land (the six maps around Maplebrook and the
rooms they host) is English. The exceptions are Mia, Mrs Summer, the pen pal's letters and the desk. The Lexifera
content check now walks every home area: its name, its signs and the dialogs they open, its map characters and their
dialogs and talks, and the people who live there. It reports any `german` field and any text that looks German
(umlauts, ß, or common German words), except for Mia, Mrs Summer and their spots. Talks with no German in them hide
the "Verstehen" badge and the understood bar. A person too busy to talk says so in English while the player is in the home land, and in
German everywhere else. The talks tests that played the old Field Lane and route talks now play the new cast's talks, and
17 old route challenges nothing names any more go to the archive (D-636). Paul's market line no longer speaks of his
mother (adults only).

**Why:** Dean's ask for the sandbox (2026-12-08): no German outside the pen pal, the desk, Mrs Summer and Mia until
the train. A check keeps later content from slipping German back in by accident.

**How to undo:** drop `HomeLandLanguageCheck:::Problems` from `content-check.nyx`; the badge and busy line read
`AnyGerman` and the scene's world.

## D-640: Scenery near the player streams in over a wider ring and grows in with the cutaway's inked edge

**Decision:** in an open world, `AreaScene` builds chunks within 40 squares (was 24) and clears them beyond 48 (was 32).
Arriving still builds only the chunks within 24 squares at once, so the start costs the same; the rest stream in a chunk a
frame. A chunk counts as near as soon as a building anchored in it reaches that near (`chunkReach`), so a large house no
longer waits for its north-west corner. Every chunk built while walking fades in over 0.8 s through a new engine call,
`lantern:::world:::FadeIn(entity, seconds)`: `MeshRenderer.appear` grows each frame (`World.AdvanceAppearing`), the lit
shader grows the mesh in as patches with the cutaway's ragged ink line and paper wash (`AppearReach` in
`lit-common.glsl`), and its shadow starts halfway.

**Why:** Dean (2026-12-08, playing the home land of PR #571) found buildings popping in very aggressively. They appeared
24 m away in clear air, since the daytime fog only starts at 40 m, and a house approached from the south or east
appeared even nearer. Dean suggested reusing the cutaway's look for the fade. Measured on the cloud box (Nyx profiler,
walking north through Maplebrook at about 20 squares a second): building costs 1.8 ms a frame (was 1.3 ms), the start's
build is unchanged, and the chunk list sort that would have cost 20 ms a crossing at 40 squares was replaced by a
counting sort (2 ms).

**How to undo:** set `NEAR_CHUNK_SQUARES` and `FAR_CHUNK_SQUARES` back to 24 and 32 and drop the `shapes.FadeIn` call in
`AreaScene.StreamNear`; the engine call can stay unused.

## D-645: Lexifera's conversations are built on a finished Sonder

**Decision:** The player's texts and talks become procedural: lines tagged by speech act, topics each person pulls
toward, news and gossip from Sonder, open threads, mood, plans, a shared vocabulary per relationship, async texts with
left-on-read, and lies both ways. Everything is hidden from the player, who picks whole lines. Sonder is finished first
(archetypes, knowledge and gossip, the attention digest, mood, plans), then the conversation layer is built on it,
mostly in Nox inside Sonder and content-neutral. Lexifera keeps German rendering, shared vocabulary and teaching on the
game side. The plan is `games/lexifera/docs/procedural-conversations-plan.md`, and the engine-neutral design is in
fearless-hq's `projects/sonder-social-simulation-engine/` (`knowledge-and-gossip.md`, `mood-and-plans.md`,
`conversation-system.md`, and the v4 milestone in `overview.md`).

**Why:** Dean (2026-12-08) found the player barely gets to say anything: Mia's texts can't be answered and Paulina's
four replies rarely fit. In a design session he chose systems over per-person scripts, with scripted conversations
layered on top.

**How to undo:** keep the fixed reply list in `game/phone-texts.nyx` and drop the PC epic.

## D-646: Sonder and Lexifera move to clock time

**Decision:** Sonder's clock counts minutes. Tasks have a start, a duration and optionally a duration range. Lexifera
shows 24-hour time, and morning, afternoon, evening and night become names for ranges of hours, derived from the
clock, until every user of day parts has been moved over. Time flows while the player walks around and pauses in
talks and menus, but not on the phone, which opens over the world while the player keeps walking. Activities jump the
clock by their length. The rate is tuned by playing.

**Why:** Dean (2026-12-08): plans should be real (meet Mia at a time, be late, not show), which day parts can't
express. He chose flowing time on a decision card the same day.

**How to undo:** keep the day-part counter (`SonderCalendar`, `progress.dayPart`).

## D-647: Sonder places people by the hour, and tasks can have clock times (PC1b)

**Decision:** Sonder keeps counting parts of the day for living people's lives (rounds, growth, relaxing), and adds a
minute within the part (`SonderWorld.minuteOfPart`, set by the game's clock) and each part's start
(`partStartMinutes`, 06:00, 12:00, 18:00 and 22:00 for Lexifera). A scheduled task may give `startMinute` and
`endMinute` instead of parts of the day (`from` and `until`, "07:30", in the people files). Whereabouts are worked out
per hour of the week (168 slots) instead of per part (28): a task covers an hour when it covers its half past. The
world's day still turns at its first part's start, so a Friday task from 22:00 to 02:00 is Friday's at 01:00. A class
counts as one session per part it touches. The game moves Sonder's minute as its clock flows and shows the people of
the area again on the hour. Mia's German class is now 13:00 to 16:00 on weekdays, and her Wednesday café 09:00 to 11:00;
a café shift serves the regulars who come in at any time during it.

**Why:** Dean (2026-12-08) wants real plans and clock time (D-646). Hours keep the per-person data small (168 entries
each, about six times the old 28) while letting people come and go within a part.

**How to undo:** leave `from` and `until` empty; every task then covers whole parts as before, and the hourly slots
give the same answers.


## D-648: Activities take set lengths of time, and needs drain by the minute (PC1c)

**Decision:** An activity moves the clock by a length of its own instead of a whole part of the day
(`games/lexifera/game/activity-times.nyx`): studying at the desk 90 to 150 minutes, homework 60 to 105, a class 120, a
café shift 360 and going out 150 to 210, each picked in quarter hours from the day and the activity so it is the same on
a reload. The toast says the time afterwards ("It is 10:15 now.") and the study prompt how long it takes ("Study for
two hours?"). Needs drain by the minutes that pass, flowing time included, at the old rate of a part of the day per six
hours. A learnt card's in-game step still waits for the next part of the day (D-550), so a phrase learnt at the desk in
the morning comes round in the afternoon. Dialog `spend` and the train still move whole parts for now.

**Why:** Dean (2026-12-08) chose clock time with tasks of defined durations (D-646); a whole part of the day per
activity made a morning's study end at noon.

**How to undo:** give each activity in `ActivityTimes` a length of exactly the part it used to take.

## D-649: World people are drawn from twelve archetypes (PC2)

**Decision:** Sonder holds the twelve archetypes its design names (`engine/src/sonder/SonderArchetypes.nox`): anchor,
drifter, operator, romantic, pragmatist, powder-keg, ghost, connector, loyalist, climber, empath and free-agent, each a
base profile on the nine personality dimensions. Lexifera's world people (the map characters without a people file) are
no longer nine independent rolls: each picks an archetype by how common it is in a town (anchors and pragmatists most,
then romantics, loyalists and empaths, one of each of the rest in every twenty) and moves each dimension up to 0.15 from
its base, the same on every load. People written by hand keep their own profiles. Any profile can be read as the
archetype it sits nearest (`NearestArchetype`), which the conversation system will use to pick a person's voice.

**Why:** Dean (2026-12-08) wants style from personality, with pools of responses per type (conversation-system.md).
Random rolls gave a town of people with no recognisable kind; archetypes give each a kind to write lines for, while the
variance keeps two anchors from being the same person.

**How to undo:** give `WorldPeople:::Personality` its nine rolls back; nothing else reads the archetypes yet.

## D-650: People keep facts, in one pool with a bounded memory each (PC3)

**Decision:** Sonder has a knowledge layer (`engine/src/sonder/SonderKnowledge.nox`, knowledge-and-gossip.md), behind a
switch of its own, `enableKnowledgeSystem`, which Lexifera turns on. A fact is a small claim (a life event, an
interaction, a plan, a trait, an opinion, whereabouts) kept once in the world's pool; holders (people and the player)
keep knowings of it: who told them, when, and how sure they are. Life events become facts known by the two they happened
to (a straying only by the two who strayed); interactions worth telling (gifts, rescues, conflicts, betrayals, breaches,
commitments, shared experiences; never small talk) are known by both sides. Each holder keeps at most 48 knowings and
lets go of the least relevant (salience times belief, plus care for the person it's about, less age). Once a day,
knowings older than they last are forgotten (a day for small talk, weeks for a breakup, four times as long about one's
own life) and facts nobody holds leave the pool. Lexifera saves the pool and the knowings (`facts` and `knowings` in the
save's `sonder`, no new version) and puts them back after replaying the clock.

**Why:** Dean (2026-12-08) said yes to a knowledge record, starting simple, as the base for gossip, plans, lies and
conversations, and asked that data growth be watched since everyone is in Sonder. References into one pool, a cap per
person and expiry keep it bounded; the timing test runs with knowledge on.

**How to undo:** leave `enableKnowledgeSystem` off; no fact is made and nothing reads one yet.

## D-651: News passes between people who spend time together, and sometimes comes out wrong (PC4)

**Decision:** With `enableGossip` on (Lexifera turns it on; it needs knowledge), two people keeping company in a lives
round may each pass on their likeliest two facts the other doesn't know, each on a roll of the design's share
likelihood: salience times closeness (familiarity times trust) times talkativeness times belief, less discretion about
someone the teller likes and plus malice about someone they dislike, both scaled by how sensitive it is. Nobody is told
news about themselves. A retelling is believed 0.85 as much as the teller believes it, less again for a teller trusted
less; it comes out wrong 4% of the time from someone sure of it, up to 16% from someone who doubts it, as a new fact that
isn't true and stands in for the true one (a rumour grows a little). `Gossip(teller, listener)` lets a game make a
meeting tell, and `TellPlayer(teller)` gives the player the thing the teller most wants to pass on, for conversations.
The "told" list of the design is the listener's own knowing: someone already knowing a fact is never told it again. A
couple keeping company now makes one fact of their commitment a day, not one each part of the day.

**Why:** Dean (2026-12-08): gossip spreads with consequences and drama emerges from the system. Spreading runs only
where people already meet (lives rounds), so it costs a few comparisons per meeting and never runs per frame.

**How to undo:** leave `enableGossip` off; people keep only what they lived through or were told by the game.

## D-652: People mind when the player gives their time to someone else (PC5)

**Decision:** Sonder keeps an attention digest of the player: each talk (every player interaction Lexifera fires) adds
its intensity to that person's attention, which fades by a fifth at each day's turn. A person's share is their attention
over that of the five people the player gives the most time to. At the day's turn, someone who likes the player
(affinity 0.2 or more) and whose share fell while someone else's rose loses affinity toward the player, and toward the one
who gained most if they know them: the drop times attachment style times relationship priority times 0.5. Then the
shares are kept for the next day. Nothing is shown; it is read only through how people treat the player.
`AttentionDrop` is there for conversations ("you never text me any more", PC8 on). Saved as `attention` in `sonder`.
Phone replies add attention from PC10, when texts start to count.

**Why:** Dean (2026-12-08): jealousy must emerge from the system (Mia jealous you text Paulina more), all hidden. A
share, not a raw amount, means a busy week with everyone stings nobody; the sting is once a day over at most five
people, so it costs nothing per frame.

**How to undo:** stop calling `NoteAttention`; with no attention nobody's share moves.

## D-653: People have moods that colour what happens to them (PC6)

**Decision:** With `enableMood` on (Lexifera turns it on; it needs relationships), each person keeps what lately lifted
and lowered them: events that matter (gift, shared experience, rescue, commitment up; conflict, betrayal, breach down; small
talk neither) by their intensity, and life events (friends and couples up; being caught, a confession and a break-up
down, the one left behind counting it a loss). It fades by 0.6 a day. Mood is worked out when asked, never stored:
valence is the lean of good over bad (each more adds less, steadier for people who need routine) plus comfort less a half;
energy is rest by the time of day (0.9, 0.8, 0.6, 0.35) unless the game gives it, lifted a little by sociability;
openness is half sociability plus half the need for company plus a quarter of valence. The need for company gains the
missing terms of the attraction design: a recent loss and a recent move. Mood scales the next event: a kind thing weighs
less on a good day and more on a bad one for someone anxious, a harsh one more on a bad day. Saved as `moods` in `sonder`.

**Why:** Dean (2026-12-08) said yes to moods. Conversations (PC8 on) read energy and openness for short or open answers
and valence for jokes. Small talk is left out so a chat never makes someone's day, and routine company between other
people stays in, at its lower intensity.

**How to undo:** leave `enableMood` off; everyone is level and events weigh what they did.

## D-654: People make plans, and mind when they are broken (PC7)

**Decision:** With `enablePlans` on (Lexifera turns it on; it needs the scheduler and relationships), Sonder keeps plans
between two people: where, what for, when (clock time, up to six days ahead) and for how long, each side's answer and
arrival. A yes puts a timed task carrying the plan's id first in both people's days, so it beats everything else, and a
game's new schedule for someone keeps it. Someone Sonder simulates decides by affinity, openness and whether it breaks a
routine they need (`DecidePlan`); the player answers through the game. Plans settle once their time is over: both there
is a shared experience, lateness past ten minutes a small breach, a no-show a breach that hurts the anxiously attached
more, and someone simulated who said yes occasionally stands the other up (selfishness x risk tolerance). Calling off
stings less the earlier it is done. With knowledge on a plan is a fact both know, so others can hear of it. At each day's
turn people in the player's area may plan an evening for tomorrow with the person they like most, and everyone keeps
away from low-priority tasks where someone they dislike will be. Plans are between two people for now; group plans wait
for group talks. Saved as `plans` in `sonder`.

**Why:** Dean (2026-12-08): Mia's invitation must be genuine, answered by phone or in person and then actually kept at
the planned time; a no-show hurts. Plan-making runs only for people near the player, and avoidance only once a day, so the
whole web stays cheap.

**How to undo:** leave `enablePlans` off; schedules are authored only.

## D-655: People talk in speech acts and handwritten lines (PC8)

**Decision:** Conversations are built from speech acts (greet, ask, answer, share news, react, joke, complain,
sympathise, invite, decline, teach, deflect, silence and the rest of conversation-system.md's list, 28 in the German
pack). A pack's `SpeechActs` files give each act how the twelve personality and mood dimensions lean toward it and which
acts can answer it, with weights; its `LinePool` files hold handwritten lines keyed by act, topic, voice (nearest
archetype), closeness tier, mood band, channel (spoken, text or either) and an optional fact kind the speaker must hold.
`game/conversation-lines.nyx` loads them and teaches Sonder the keys (`AddSpeechAct`, `SetActLean`, `AddPairing`,
`AddLine`) each time the world is built; the words stay in Nyx. Sonder picks the next act from the pairings reweighted by
the speaker's personality and mood, offers the player the likeliest replies, and picks a line from most to least
specific (exact, any mood, any voice, any topic), seeded by speaker, listener and clock so a reload says the same thing,
with lines the speaker said lately weighing a fifth as much. The content check requires a plain fallback line for every
act and that every reply and line names a known act. Lines are English for now; their German forms come with PC12.

**Why:** Dean (2026-12-08): procedural talks and texts on top of Sonder, offline and with no language model, where the
player only says lines they have learnt or English. Keeping words in the pack and keys in Sonder lets writers add lines
without code.

**How to undo:** leave the pack's `talk/` folder empty; nothing picks lines then.

## D-656: Talk drifts between topics, and interest runs out (PC9)

**Decision:** A pack's `TopicMap` files (`talk/topics.calamus`, 16 topics in the German pack: weather, town, food, work,
hobbies, music, travel, language, plans, friends, family, the move, love, worries, dreams, secrets) give each topic the
closeness tier it needs, how personality and mood lean toward it, a lead line, and links to where talk drifts. People
files may list `interests` (region 1's Mia, Dev, Mr Pollard, Mrs Ashby and Mrs Hale do). Sonder works out each person's
pull toward a topic from those, fresh news on it the listener hasn't heard, and threads and running jokes the two left
open, and drifts talk along the links by pull, never to a topic the two aren't close enough for. A hidden interest
starts from mood openness and affinity, falls every exchange, faster on topics that don't pull, and rises on ones that do;
it shows as engaged, waning or closing. When talk runs dry the player can be offered lead topics, alternating the most
and least pulling, so paying attention pays. Threads fade by the day, jokes more slowly, and are saved as `threads` in
`sonder`. The content check requires every link, line topic and interest to name a topic and every topic a lead line.

**Why:** conversation-system.md "Topics and Gravity" and "Interest and Taking the Lead": the same opener ends in different
places for different people, and a talk ends when interest does rather than after a fixed number of lines.

**How to undo:** leave the pack's topic map empty; `NextTopic` then stays put and every pull is 0.

## D-657: Mia and Paulina answer texts in their own time (PC10)

**Decision:** Texting runs on the conversation core. A message thread (`progress.chats`, saved as `chats` in `sonder`)
holds who sent each line, its act, topic and line id, when it was sent, when its answer is due, and when the player read
it. The player replies by picking a whole line: two lines for the acts the other person's last message most likely draws
(`OfferActs`, `PickLine` on the text channel, `talk/text-lines.calamus`), a lead line on a topic they could take the talk
to once interest is waning, and the last three German phrases they learnt. A reply is not answered at once: Sonder gives
the delay from personality, mood and affinity (`TextReplyDelay`), and the answer arrives once that time has passed and the
person's own day lets them look at their phone (07:00 to 23:30, not in class or at work). Some people forget to answer.
Leaving someone on read past their patience (`ReadPatience`) brings a follow-up ("did you see my message?", the new
`nudge` act) and a small breach in the relationship. Replies count toward the attention digest (0.25 each), so texting one
friend more than another can stir jealousy. A German reply still gets Paulina's or Mia's reaction to it, and the phrase is
marked as said. Texts arrive while the clock flows, also with the phone open.

**Why:** conversation-system.md "Texting": async, people reply when their schedule lets them, and personality decides
now, later, forget or ignore; Dean's playtest found Mia's texts couldn't be answered and Paulina's replies were a fixed list.

**How to undo:** empty `talk/text-lines.calamus`; the reply page then offers only the learnt German phrases.


## D-658: Talks face to face run on the same core as texts (PC11)

**Decision:** Someone whose people file lists `interests` (region 1's Mia, Dev, Mr Pollard, Mrs Ashby and Mrs Hale)
talks on the conversation core when nothing scripted takes over (`modes/talk-mode.nyx`). Scripts still come first: a
person's next talk, a practice line, an invitation, the move, a busy line or a class. When the dialog they would have said
is only lines (no effects, question or once flag), its pages open the talk and the procedural layer carries on from
there, starting with something about themselves; with no dialog they greet the player. Each turn shows their line in the
dialog box over the world and up to four whole lines the player could say back: two for the acts that fit after theirs
(one, plus a new subject, once their interest wanes), the newest learnt German phrase, and goodbye, which Esc also says.
Talk starts on what the two last talked about by text or face to face, else the topic that pulls them most, and drifts
by pull. Their interest stays hidden: while it wanes they deflect every other turn ("Anyway..."), and when it runs out,
or after twelve turns, they say goodbye. The talk counts as a conversation scaled by how keen they still were (0.35 to
1, full at interest 0.6), leaves the topic open as a thread when they were still engaged, and is kept as `talked` in
`sonder` (person, topic, last act, interest) so texts carry on from it. Spoken lines are `talk/spoken-lines.calamus`
(channel spoken). The clock stays paused during a talk, as in any dialog.

**Why:** conversation-system.md "Channels: Talk and Text" and "Scripted Conversations": one conversation per pair
through two channels, and scripts that take over and hand off to the procedural layer, so people have more to say than a
fixed line between their talks.

**How to undo:** remove `interests` from a people file; that person's own dialog shows as before.

## D-659: Lines turn German as people share phrases, and teach each other (PC12)

**Decision:** A line's segments may name a learnt phrase (`phrase`, with an optional `german` of their own; otherwise the
phrase's German is said). The player's lines say every phrase they learnt in German, so "Anyway, I should go. See you!"
becomes "Anyway, I should go. Tschüss!" once they know Tschüss. Someone else says a phrase's German only when the player
knows it too, and then always if they speak German at level 2 or better, else only when the two share it. A phrase is
shared (`vocab:<personId>:<phraseId>` flags, `game/shared-words.nyx`) once either says it to the other, by text or face
to face. In a talk, a learner (German level 1 to 5, Mia in region 1) who is engaged asks every third turn how to say the
newest phrase the player knows that they don't share ("Wait, how do you say "Hello!" in German?"). The player teaches it
(shared from then on), gives another phrase they know (shared as that one, `vocab:<personId>:<phraseId>:as:<givenId>`, and
a running-joke thread on language opens: they keep saying the wrong German where the line has the phrase), or doesn't
know. A native pen pal who isn't in Sonder writes German as a native. Region 1 lines with German pieces are a handful of
greetings, goodbyes and how-are-yous; PC14 adds more.

**Why:** conversation-system.md "Shared vocabulary" and Dean's answers (2026-12-08): lines turn German, hybrid lines
stitched from tokens, and Mia and the player teach each other, with mistakes becoming inside jokes.

**How to undo:** take `phrase` off the segments; lines are then English as before and nobody asks how to say anything.

## D-660: People lie, the player can lie, and the truth catches liars out (PC13)

**Decision:** Sonder gets a lying switch (`enableLying`, needs knowledge) and a short list of lies told (at most 64).
A lie is an untrue copy of a true fact, standing in for it; the listener believes it as a retelling and the liar keeps the
truth. How likely someone is to lie rather than admit a fact follows knowledge-and-gossip.md: the truth's sensitivity
times nerve and selfishness, plus a freezer's fear, less conscience (unselfishness times trust in the listener). Whenever
a listener holds both the lie and the truth, they weigh each by belief and trust in whoever told them (full trust for
what they saw themselves); if the truth weighs as much, they let go of the lie and it is a breach from the liar, harder
the more the truth mattered. The caught lie stays on the list until the game plays out the listener's reaction, by stress
response: a freezer stews (nothing shows), a flier withdraws (their interest drops and the talk ends soon), a fighter
confronts the liar at the start of the next talk ("You told me you weren't seeing much of Paulina. That's not what I
heard."). In a talk (modes/talk-mode.nyx): asked about themselves, someone with a secret from the player (a true fact
about their own life at least 0.3 sensitive) covers it with a lie when the roll says so, or confides it when engaged.
Someone who likes the player (affinity 0.3 or more) and sees another person get at least twice their attention (and at
least 1) asks about it once a day, on the second turn; the player admits it (they learn the attention fact), denies it (a
lie, caught at once if they saw it themselves, or later when gossip brings the truth) or dodges it. A player who has
caught someone out can call them on it. Lies are saved in `sonder.lies`. The `drama:` showcase sets these up for tests and
screenshots.

**Why:** conversation-system.md and Dean's answers (2026-12-08): lying both ways, with ripples, and drama that emerges
from the system rather than authored events. Lying stays a separate switch so a game can keep everyone honest.

**How to undo:** turn `enableLying` off: nobody lies and nobody is caught; a denial is simply believed.

## D-661: Named people get voices of their own, and the library gets archetype voices (PC14)

**Decision:** A people file or pen pal file may name a `voice`; Sonder looks a speaker's lines up under that voice or
their nearest archetype's (either matches), before falling back to lines in any voice. The player has no voice, so their
options come from the unvoiced library. Region 1 content: Mia (`talk/voice-mia.calamus`, 56 lines, spoken and texts:
warm, teasing, learning German, the move), Paulina (`talk/voice-paulina.calamus`, 21 text lines: the café, Wolke, her
newspaper, little German lessons), and the archetypes Maplebrook's cast falls into (anchor, connector, pragmatist,
climber, powder-keg; about eight lines each). Voiced lines carry weight 2 so a person's own lines win over the generic
ones. German comes only from known phrases on segments. The content check reports a voice nobody has lines for.

**Why:** conversation-system.md "Style from personality" and the plan ("Named people can be given one in their file").
Mia and Paulina are the two the player talks to most, so they are first; the rest of the cast speaks by archetype.

**How to undo:** drop `voice` from the people and pen pal files; everyone then speaks by archetype and generic lines.


## D-662: The debug window's Talk page shows what a conversation is doing and why (PC16)

**Decision:** A talk face to face publishes its state on the debug window's Talk page (`Talk/*`): who it is with, the
turn, their interest and band, the topic, their last act and why it was chosen (which rule fired: a pairing, the
learner's ask every few turns, waning deflects, a lie, a confrontation), what the talk waits on, the acts that can follow,
and the lie flags. `TalkOptions/*` lists the player's options with act, topic and line id, and `TalkLog/*` keeps the whole
talk, wrapped to the window: each line said, its act and line id, how Sonder found the line (exact fit, any mood, any
voice or any topic; how many lines fit and the chosen one's chance, from `SonderWorld.LastPick`), interest changes and
topic drift. The phone's reply bar publishes `Texts/*` on the same page: what the options reply to (or that a written
text above isn't on the conversation core), the acts after it, the topic, interest, each option, and why their answer was
chosen.

**Why:** Dean's playtest (2026-12-09): talks have no natural flow and loop, and texts answer something else. The page
makes the cause visible in the game, before the flow is redesigned (PC17).

**How to undo:** drop `PublishDebug` and the `Texts/*` values; nothing else reads them.


## D-663: Conversations move by gravity from schedules and history, and Mia starts as an old friend (PC17)

**Decision:** What anyone says next in a talk or a text is weighed, not ruled (game/conversation-moves.nyx,
`ConversationMoves:::Weigh`). Every candidate move gets a weight and a seeded roll picks one: a question pulls hard toward
its answer (and a little toward a dodge); news pulls toward a reaction and a "tell me more"; what is on the speaker's mind
pulls toward being told; the questions they would like to ask pull by how much the topic pulls them (early ones such as
"how are you?" fade as the talk goes on); someone learning German asks how to say a phrase as much as class is on their
mind; leaving pulls harder as interest fades and the talk runs long. Answering or being told something holds the other
pulls back. The turn-count rules are gone (asking every 3 turns, deflecting every other turn when waning, asking about a
rival on turn 2, the 12-turn cap); interest running out still ends a talk.

- Lines can be keyed to an **exchange** (`exchange` on a line): what a question asks or an answer answers. A keyed line
  fits only its exchange; with no keyed line, an act's generic line is said (`SonderWorld.PickExchangeLine`). Exchanges,
  the topic each activity on a schedule leaves on someone's mind, and what learnt phrases do in a talk are pack data
  (`TalkExchanges`, talk/exchanges.calamus).
- **Experiences:** Sonder notes what each person did on their schedule over the last 3 days as facts of kind Experience
  (6), fading by day, so Mia's daily class becomes her news. **History:** named people carry authored past in their file
  (`history`, contract/person-history.nyx), added as facts of kind History (7) they keep for good, known to the player
  too when shared. `SonderWorld.OnMind` lists what someone would bring up with a listener, strongest first.
- **Standing:** a people file's `withPlayer` gives the friendship both ways on a new game. Mia starts as a friend
  (familiarity 0.85, affinity 0.8, trust 0.75) with four pieces of shared or own history, open to whatever Sonder makes
  of it.
- The player's options come from the same weighing: their two strongest moves as lines, a learnt phrase that does what
  one of them does (`hallo` to greet back, "Mir geht's gut" to answer how they are) or, with a learner, one to practise,
  and goodbye, said with a learnt goodbye ("Tschüss!") when the player has one. Past lived together is only brought up
  with someone who was in it (the player never reminds Paulina of Mia's tin-can phone). Texts run on the same moves, and a person's written texts say what they do (`act`, `topic`, `exchange`),
  so Mia's "Who's this new friend?" text is answered. A chat shows written texts and chat texts in the order they came.
- Drama sits on the same weighing: someone who minds the time the player gives a rival brings it up first (a strong
  pull); asked how they are or what they have been up to, someone with a secret covers or confides it; withdrawn after
  catching a lie, they leave on the next turn. Authored history is never a "secret": it has its own lines.
- Each share a speaker makes in a talk halves the pull of their next one, so neither side reminisces every turn, and a
  talk already on language draws a learner to ask how to say something.
- The people page opens on the person a showcase talked to, so tests that check one person's page still do now that Mia
  is known from the start.
- The debug Talk page lists the weighed moves (`TalkMoves/*`) with each one's chance and reason.

**Why:** Dean's playtest and direction (2026-12-09): no hard rules; behaviour should come from gravity, a person's
schedule informing their conversations and a preset history informing the dynamic system, and Mia should be a window
into a developed relationship.

**How to undo:** restore modes/talk-mode.nyx's and game/text-chats.nyx's pairing turns from git; the exchange key,
experiences and history are inert without lines keyed to them.

## D-664: Conversation is built from blocks, and a statement is a Sonder fact (PC18 plan)

**Decision:** Anything with content that someone says (news, a question, an answer) is a **statement** put together
from blocks: a subject (a person, with *I* and *you* resolved against speaker and listener), a verb and an object (a
person or a thing), with an act (tell, ask yes or no, ask with a slot open, answer) and a tense. The player picks the
blocks; the game renders the statement afterwards through a frame per language (verb second and the participle last in
German). A statement maps onto a Sonder fact (subject, kind and detail, other), so telling one is telling that fact,
telling one that matches nothing the speaker knows is a lie, and a question with an open slot is the exchange its
answers fill. Each block is in German for a given speaker and listener as phrases are (shared-vocabulary flags), and
the frame follows the verb: a German verb gives a German sentence with any English nouns left in it, an English verb an
English sentence with German nouns dropped in. Whole lines stay for fixed acts (greetings, thanks, reactions). Blocks
live in `talk/blocks.calamus` and point at the pack's actions and lexicon words. Dean accepted the mixed sentence
rule, blocks next to whole lines and the first two tenses (2026-12-09). The plan is
`games/lexifera/docs/conversation-blocks-plan.md`; the engine-neutral side is
`fearless-hq/projects/sonder-social-simulation-engine/statement-blocks.md`.

**Why:** Dean (2026-12-09): build conversations from the smallest blocks, each with an English and a German form that
swaps to German when appropriate, the player selecting blocks and the game formatting the sentence afterwards. German
word order means a sentence can't be built by swapping words, so frames are per language. Making a statement a fact lets
gossip, lies and the v2 flow (PC17) use what Sonder already has.

**How to undo:** drop the plan and the board story PC18; nothing is built yet.


## D-665: A German learner keeps a saved list of the words they know, which their classes fill every day (PC18 B3)

**Decision:** A named learner (Mia first) has a saved word list: the ids of the words and phrases they know, each with
the day they learnt it (`Progress.learnerWords`, keyed `<person>:<id>`, saved in `sonder` with `learnerClasses`). Their
German class adds to it every day they have one: their class follows the pack's course, so their Nth class adds what the
course's Nth class teaches. The list is filled lazily (`LearnerWords.CatchUp`) from the classes Sonder has counted as their
German sessions, before they talk or text, so the schedule needs no hook. The player adds to it by teaching. How sure
they are of a word is how many days ago they learnt it (shaky for three days). A sentence block is in German between the
player and a learner only when both know its words; with a fluent speaker, when the player knows them; the player says
what they have collected to anyone who speaks some German; someone with no German hears none. Native speakers and the
world's other people store nothing.

**Why:** Dean (2026-12-09): focus on Mia, a learner the player learns together with; give her a library of the words she
has learnt, as an array of ids, which her German classes add to every day; storing that for everyone would be expensive.
A list of ids with a day each is a few kilobytes for a whole A1 course, and holds what the course can't predict (words
the player teaches, later forgetting). Dean: good enough for now; it may need a leaner store if many more people
become learners (for example interned ids in Sonder, or the course position plus only the words off the course).

**How to undo:** drop `learnerWords`/`learnerClasses` and game/learner-words.nyx; blocks then follow the phrase-sharing
rule of D-659.

## D-666: People's replies are built from the same blocks, and the player can "yes and" a reaction with a statement (PC18 B5)

**Decision:** When a person's move is about a fact (`ConversationMove.about`), the fact is said as a statement built from
blocks (`StatementFacts:::FromFact`): the verb whose fact kind and detail it is (for an experience, its activity), who it
is about as the speaker names them ("I" for themselves), and whom or what. It renders in the German the speaker and
listener share (D-665), and voice and exchange lines wrap it with `{statement}` ("Guess what? {statement} Proper verbs and
everything."). A line that wraps a statement is only picked when there is one to put in it. Told a statement by the
player, a person reacts by saying it back from their own side (`StatementFacts:::Mirror`: the player's "I learned German."
is Mia's "You learned German."), and a told statement pulls a reaction hardest (7, against 3 for other news), so a
statement turns the conversation toward it without fixing the turn. Asked what they know nothing about, a person says so
in their own voice (exchange `unknown`) instead of a line about something else. The phone's reply bar offers the first
reaction line followed by the block picker ("wait really? + who · did what · what"), so the player can react and then add
a statement of their own: the "yes and" Dean asked for. New verb block `learn` (lernen), the experience of a class.

**Why:** Dean (2026-12-09): responses should be built off the same system; the player's reactions should be able to "yes
and" with building blocks, e.g. after Mia's why-German line, "Oh, that's good." + subject/verb/object, pivoting the
conversation. Question words and more of regular language come later; these are the fundamentals.

**How to undo:** drop the `statement` and `unknown` exchanges and their lines, `FromFact`/`Mirror`, the `{statement}` slot
in `TextChats.Answer` and `TalkMode.SayMove`, and the phone's `build:yes-and` row.

## D-667: A "yes and" works face to face too: a talk's reaction can lead into a statement picked from blocks (PC18 B6)

**Decision:** In a talk, when one of the player's lines reacts or answers in English, the options add that line followed
by "+ …" (before goodbye). Picking it turns the options into blocks for the statement's next slot (who, then a verb, then
whom or what), with the reaction and the slots picked so far in place of the person's line ("Oh, that's good. + I ·
learn · what"); Esc goes back to the line's options. The finished statement is said like any other line, after the
reaction (`TextChats:::SayStatement`, shared with the phone: told or lied as a fact, teaching a learner its German
blocks), and the person reacts to it as in texts (D-666), saying it back from their side. The dialog box shows up to six
choices, three rows of two, so a slot's six verbs all show. The phone and the talk pick slots with the same
`StatementFacts:::NextChoices`/`Picked` and show chips with `BlockLanguage:::PlayerChip`.

**Why:** Dean (2026-12-09): after Mia's why-German line, "Oh, that's good." + subject/verb/object should pivot the
conversation in response; that example was a talk.

**How to undo:** drop the `yes-and` and `block` options from `TalkMode` and the third choice row in dialog-box.chaos.
