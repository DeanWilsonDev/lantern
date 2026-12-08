# Lantern's engine in Nox

This directory is Lantern's engine, written in Nox on the `nox-proto` branch. It was ported from an earlier Rust engine,
which now lives only in the `proto` branch's history. The platformer in `games/platformer/` runs on it unchanged, and the work is
tracked on the board's `engine-on-nox` epic (`docs/kanban/engine-on-nox`), one feature per milestone.

So far it has the scaffold (milestone L0): a Nox project, its C dependencies through Mist, the SDL3 and Nyx bindings,
the shaders in GLSL and an entry point that links SDL3, cgltf and stb_image and reads one asset with each. It also has
the core module (milestone L1), the window and frame loop (milestone L2), the renderer, with PNG and glTF loading and
the SDL GPU backend (milestone L3), collision and the world file (milestone L4), and the entity world, audio and debug
drawing (milestone L5), and most of the game host (milestone L6): the Nox wrapper over Nyx's C API, the engine state a
game runs against, the whole engine API, the script session and the host that runs a game, described under "Layout".
`build/lantern <game-directory>` runs a game, the platformer (`../games/platformer`) included.

## What you need

- `nox` on `PATH`, from [nox-systems-language](https://github.com/fearlessgamelabs/nox-systems-language) on `proto`:
  `git clone -b proto https://github.com/fearlessgamelabs/nox-systems-language && cd nox-systems-language`, then
  `cmake -B build -G Ninja && cmake --build build && cmake --install build --component nox --prefix ~/.local`.
- `mist` on `PATH`, from [mist-package-manager](https://github.com/fearlessgamelabs/mist-package-manager):
  `git clone https://github.com/fearlessgamelabs/mist-package-manager && cd mist-package-manager`, then
  `git submodule update --init --recursive && cmake -B build -G Ninja && cmake --build build && cmake --install build --component mist --prefix ~/.local`.
- CMake 3.30 or later, a C++26 compiler (GCC 14, Clang 19 or a recent AppleClang) and Ninja, which Mist uses to build
  SDL3, SDL3_image, SDL3_ttf and lantern-native.
- To change a shader: `glslangValidator` and `spirv-cross`.

On macOS with Homebrew:

```sh
brew install cmake ninja glslang spirv-cross
```

On Arch Linux:

```sh
sudo pacman -S cmake ninja glslang spirv-cross
```

## Building

From the repository root:

```sh
mist install
mist run game
```

`mist install` fetches and builds everything the root `mist.json` names: cgltf, stb_image, SDL3, SDL3_image and SDL3_ttf
from Mist's index, penumbra-ui-engine and penumbra-bridge, and lantern-native (below). `mist run game` runs
`nox run --release` in this directory, with Mist's library directories on the search paths. Arguments after the
script's name go to the program: `mist run game ../games/other`, or `mist run game --stub` for the stub scene. With none it plays the platformer. `nox run` builds `build/lantern` and runs it. The stub prints the
SDL version, the size of `games/platformer/assets/textures/ground.png` and the number of meshes in `games/platformer/assets/models/gem.glb`, read through
stb_image and cgltf, then opens a window and draws a lit scene through SDL GPU (a textured ground, the gem spinning, a
cube with debug lines, and overlay text) from a stub game in the frame loop, until you press Escape or close the
window. It logs window events to standard error and prints a summary of frames, fixed steps and renders when it stops.
Run it from this directory, since the asset paths are relative to it. The compiled shaders load at run time from
`../shaders/compiled/` beside the executable, which is `shaders/compiled/` for `build/lantern`.

- `LANTERN_LOG` sets the log level (`error`, `warn`, `info`, `debug`, `trace` or `off`; `info` by default).
- `LANTERN_MAX_FRAMES=N` stops after N frames.
- `LANTERN_CAPTURE_PATH=out.png` saves the last frame as a PNG when it stops.
- `LANTERN_WINDOW_SIZE=1024x768` opens the window at that size in points (1280x720 when unset), to check a layout at
  another size.
- `LANTERN_GPU_DEBUG=1` turns on SDL GPU's debug mode, `LANTERN_GPU_DRIVER` picks a driver (`vulkan`, `metal`), and
  `LANTERN_VSYNC=0` turns vertical sync off.
- `LANTERN_SHADER_DIRECTORY` loads the compiled shaders from another directory.
- `LANTERN_NYX_PROFILE=/some/dir/name` times the game's Nyx with Nyx's profiler. Each game session writes
  `name-<process id>-<session>-start.txt` (the start: loading the scripts, `OnStart` and the first UI update) and
  `name-<process id>-<session>-frames.txt` (every frame after it, written when the session ends): a table of script and
  host functions with their own time, time including callees and call counts. Beside each is a `.folded` file of call
  stacks for flame graph tools. `LANTERN_NYX_PROFILE_FROM_FRAME=N` leaves the first N frames out (a session that ends before then writes no frames profile). It works in tests too,
  where each forked scenario writes its own files.
- Scripts run on Nyx's bytecode VM by default: every Nyx runtime the engine creates sets `NYX_EXECUTION_ENGINE=bytecode`
  unless it is already set. `NYX_EXECUTION_ENGINE=walker` (any other value) runs them on the tree walker instead, to
  compare the two or rule out a VM bug, and `NYX_VM_EXPLAIN=1` prints which functions compiled and why the rest didn't.
- `LANTERN_WINDOW_SCRIPT=1` resizes the window to 800x450 on frame 5, minimises it on frame 15, restores it on frame 30
  and asks to quit on frame 45.

`native/` is lantern-native, the one library that holds Nyx's C API, the Chaos UI bridge
(`native/src/ChaosUiBridge.cpp`, which runs Chaos and Cosmos on the game's own Nyx runtime) and penumbra-bridge's C API.
They're one library so there's exactly one copy of Nyx, and it exports only the `nyx_`, `lantern_chaos_ui_` and
penumbra-bridge functions. `native/mist.json` describes its build: Mist fetches nyx-scripting-language,
chaos-ui-framework and cosmos-styling-language on `proto` (with their submodules) and penumbra-bridge on `main`, runs
`native/CMakeLists.txt` over them, and writes the `NyxC` and `ChaosUiC` bindings with `nox bind-c`.

A `nox.json` names Mist's packages with `@` sources: `@sdl3`, `@lantern-native`, `@cgltf` and `@stb_image` are each
package's bindings, and `nox` asks `mist resolve` where they and their libraries are. Each binding records the host's
struct layouts, so the bindings are written on each machine, in Mist's cache.

To work on Nyx, Chaos, Cosmos or penumbra-bridge beside Lantern, link your checkout and install again:

```sh
mist link nyx-scripting-language ../nyx-scripting-language
mist install
```

Mist then builds lantern-native from that checkout, and `mist unlink nyx-scripting-language` goes back to the locked
commit. Links live in `mist.local.json`, which isn't committed.

## Layout

`../docs/engine-structure.md` explains how the folders are organised and why; `../docs/renderer.md` walks through the
renderer one frame at a time, and `../docs/application-and-game-loop.md` the start-up, the game loop and shutdown.

- `src/main.nox` is the entry point, and `src/application/` the composition root: `Application.nox` (`Application`:
  SDL, the window and the platform; `CreateRenderer`, `OpenAudioOutput`, `Run` and `RunObserved`; shutdown in order),
  `ApplicationConfig.nox` (the window and the environment variables) and `Programs.nox` (`RunGame`, a Nyx game, and
  `RunStubGame`).
- `src/core/` is the Rust `core` crate: `Conventions.nox` (axes, yaw, perspective, `MoveTowards`, `WrapAngle`, `Aabb`)
  over `VectorMath.nox`, `Handle.nox` (`Handle<T>` and `Pool<T>`), `Time.nox` (`FixedStepClock`, `FrameStats`),
  `Input.nox` (keys, buttons, actions, bindings, `InputSnapshot`, the radial dead zone), `Color.nox`, `Debug.nox`
  (`DebugValues`), `Logging.nox` (the stderr logger, filtered by `LANTERN_LOG`), `Text.nox` (padding and fixed
  decimals), `Json.nox` (`lantern:::json`: a JSON document, its parser and a writer that lays text out as serde_json
  does, until the Nox library has JSON), `Files.nox` and `LibM.nox` (the C functions they call).
- `src/engine/` is the Rust `engine` crate, one folder per job: `input/InputRouter.nox` turns platform events into each
  frame's action snapshot and latches presses and releases until a fixed step takes them; `loop/Game.nox` is the `Game`
  interface and `loop/GameLoop.nox` the `GameLoop`, which runs events, the fixed steps, the frame update and the render
  for a `Game`, pausing the simulation while the window is minimised; `entities/World.nox` holds the entities (`World`:
  names, scenes, `Transform`s, the parent and child hierarchy, interpolation between fixed steps and `MeshRenderer`s;
  `ComponentStore<T>` for a game's own data; `ExtractDraws`, which turns visible mesh renderers into draws); and
  `audio/AudioSystem.nox` is the `AudioSystem`, which plays named sounds and tops the device queue up to 60 ms each
  frame.
- `src/audio/` is the Rust `audio` crate: `Wav.nox` (`SoundData`, 16-bit PCM WAV decoding and encoding, linear
  resampling) and `Mixer.nox` (`Mixer`: effect voices, one looping music track, volumes and the soft clip;
  `SoundBank`, sounds by name).
- `src/debug/` is the Rust `debug` crate: `DebugDraw.nox` (capsules, spheres, triangle edges and arrows as debug lines)
  and `Hud.nox` (`DebugHud`, the grouped panel of `DebugValues`).
- `src/nyx/` is the Rust `nyx` crate, `lantern:::nyx`, over lantern-native's `NyxC` binding: `Runtime` (mounting, diagnostics, the
  host surface, making values, registering host functions and types), `Program` (calling functions and methods,
  asking for hooks), `Value` (a retained `nyx_value`, read as `Result`s), `Errors.nox` (`NyxError` with its status,
  message, failure value and Nyx call stack; `Diagnostic`), `Host.nox` (`CallContext`, what a host callback reads its
  arguments from and returns through, and `HostCall`, one registered callback) and `HostType.nox` (object types,
  whose instances are `HostObject`s the type keeps by slot, and value types laid out as C structs). Every callback is
  one trampoline that finds its `HostCall` from the C userdata pointer. Delete values and programs before their
  runtime: each one counts itself in the runtime's `RuntimeLedger`, and deleting a runtime while any is alive stops
  the program with a message naming what's left.
- `src/host/` is the Rust `game-host` crate, `lantern:::host`: `GameManifest.nox` (`game.json`, the assets directory
  and the `ScriptSource`), `ScriptSession.nox` (one loaded game: its runtime, program, Chaos UI, which hooks it defines
  and the time each takes, and `EngineHostSurface`, the API as a host surface manifest), `GameHost.nox` (the `Game` the frame
  loop runs: hooks, F5 reload, F1 HUD, the script error overlay, the HUD's engine values, the capture on quit, and the game's UI: the mouse and
  `SetNavigation`'s actions before `OnUpdate`, Chaos's updates and messages, and drawing after `OnRender`),
  `EngineState.nox` (everything the engine owns while a game runs, the engine's own F5 and F1 actions, the tags world
  files give entities, `ParseColor`), `HostApi.nox` (`HostNamespace`,
  which registers functions under a namespace path such as `lantern::input`, and the argument helpers: vectors cross
  as `lantern:::math:::Vec3` and `Vec2` value types, handles as `i64`, a failure is `Error:::NotFound` or
  `Error:::Unknown`) and one file per group of the engine API: `MathApi.nox`, `EngineApi.nox` (engine, audio,
  overlay, camera, renderer and screen), `InputApi.nox` with `DeviceNames.nox`, `WorldApi.nox` (world files and
  entities), `PhysicsApi.nox` (`RayHit`, `ControllerStep` and `CharacterController` as host object types),
  `AssetsApi.nox` (textures and meshes), `DebugApi.nox`, `GameUiApi.nox` (`lantern::ui`: `Mount`, `Unmount`
  and `SetNavigation` over the session's `GameUiState`, which holds its `ChaosUi` and the game's application value), and `EngineApis.nox`, which registers them all. `docs/game-api.md` lists every call.
- `src/sdl-facade/` is everything that calls SDL, one folder per domain it serves (the Rust `sdl-facade` and `sdl-gpu`
  crates). `core/SdlContext` (initialises SDL and shuts it down when deleted), `window/SdlWindow`,
  `platform/SdlPlatform` (the `PlatformBackend`: events, the clock, one gamepad and relative mouse mode),
  `platform/SdlEvents.nox` (SDL events to `PlatformEvent`s, by physical key position) and `audio/SdlAudioOutput` (an
  `AudioSink` on the default playback device). Delete the platform and the audio output before the context.
  `renderer/` is the SDL GPU backend, `lantern:::gpu`: `GpuRenderer` implements `lantern:::renderer:::RenderBackend`.
  It owns the device, the swapchain, the three pipelines (`GpuPipelines.nox`, from the shaders `GpuShaders.nox`
  loads) and every mesh and texture (`GpuResources.nox`), and draws a `RenderWorld` to the window (`Render`) or to
  memory (`Capture`, `RenderOffscreen`): it culls draws against the camera's `Frustum`, sorts them (`GpuDrawList.nox`)
  and draws the meshes, the lines and the overlay in one pass. `GpuDevice.nox` sets up the device and swapchain and
  `GpuUniforms.nox` holds the shaders' uniform blocks.
- `src/renderer/` is the Rust `renderer-3d` crate, the backend-neutral renderer: `RenderBackend.nox` (the
  `RenderBackend` interface every renderer implements, and `RenderReport`), `HeadlessRenderer.nox` (a `RenderBackend`
  that hands out handles and counts what's live, so a game runs in a test without a GPU), `Frustum.nox`, `Camera`, `Mesh.nox` (`Vertex`, 48 bytes
  as the lit shader reads it, and `MeshData`), `Primitives.nox` (cube, box, plane, ramp, capsule, sphere, gem),
  `RenderWorld.nox` (`DrawItem`, `DirectionalLight`, the debug lines and the 2D `Overlay`), `Texture.nox`
  (`TextureData`, solid and checker textures, sRGB encoding, PNG loading through stb_image and `ToPngBytes`, written by
  `Png.nox`), `GltfLoader.nox` (a `.glb` or `.gltf` flattened into one `MeshData` through cgltf) and fonts: `FontData.nox` holds the glyphs of
  Daniel Hepper's public-domain `font8x8_basic`, `Text.nox` bakes them into the 128x48 atlas, defines `Font` and lays
  text out into the overlay, and `FontBuilder.nox` packs a TrueType font's glyphs, which
  `src/sdl-facade/text/SdlTrueTypeFont.nox` rasterises with SDL3_ttf, into an atlas of their own.
- `src/chaosui/` is the Rust `chaos-ui` crate, `lantern:::chaosui`: `ChaosUi` (starting Chaos on a `Runtime`, mounting
  components, keyboard, gamepad and mouse navigation that sends focus, press and release to the nodes, and Chaos's
  messages), `Node.nox` and `Style.nox` (the bridge's snapshot as `UiNode`s with their resolved Cosmos `Style`s),
  `Layout.nox` (stacks in rows and columns with padding, margins, gaps, alignment, flex-grow and positioned boxes),
  `TextFit.nox` (text wrapped or cut with `…` to its room), `<icon>` drawn from the icons in the overlay atlas
  (`renderer/IconAtlas.nox`, baked by `icons/IconBake.nox`), `<scroll>` clipped with a scroll bar (`Overlay.PushClip`), `<inline>` flowing and wrapping its children and `Draw.nox` (rounded and gradient boxes, borders, shadows
  and text into the overlay). Only one `ChaosUi` runs at a time.
- `src/physics/` is the Rust `physics` crate: `Geometry.nox` (triangles and closest points between points, segments
  and triangles), `World.nox` (`CollisionWorld`: static triangles in a uniform grid, kinematic bodies, capsule casts,
  contacts and raycasts) and `Controller.nox` (`CharacterController`: walking, jumping with coyote time and a jump
  buffer, sliding along walls, stepping up stairs, snapping to the ground and riding moving platforms).
- `src/world/` is the Rust `world-format` crate: `WorldFile.nox` (`WorldFile` and `WorldEntity`, loading, validation
  and atomic saving of `.world.json` files) and `WorldPieces.nox` (`BuildPieces`: each entity's world matrix, mesh and
  collision triangles).
- `src/editor/` is the world editor's logic, the Rust `editor-core` crate, `lantern:::editor`: `Document.nox`
  (`EditorDocument`: the open world, its undo and redo history of `Edit`s, coalesced typing, previews that commit as
  one step, dirty tracking and saving), `Palette.nox` (`Palette`: the game's `games/platformer/assets/editor/palette.json`, its Silhouettes panel
  `EntityTemplate`s, `MarkerStyle`s and materials, or `Palette:::Fallback`), `Preferences.nox` (`EditorPreferences`, a
  sorted map of strings saved as JSON in the user's config directory), `Camera.nox` (`OrbitCamera`, `Ray` and
  `ViewportProjection`), `SceneGeometry.nox` (each entity's world-space triangles and bounds, picking and placement),
  `Gizmo.nox` (the move, rotate and scale handles: hit tests, drags along an axis, a plane or a ring, drawing, snapping),
  `Inspector.nox` (an entity's fields as text, and `ApplyField`, which parses and checks typed values), `Viewport.nox`
  (what the viewport draws: `BuildViewport`, outlines, the grid, markers, arrows and the rubber band) and
  `Session.nox` with `SessionTypes.nox` (`EditorSession`: selection, hiding and locking, tools, snapping, view options,
  clicks, drags, keys and flying, every editing command, camera bookmarks and the log).
- `src/editorbackend/` is the Rust `editor-backend` crate, `lantern:::editorbackend`: `EditorBackend.nox`
  (`EditorBackend`: the session, preferences, rendering the viewport off-screen and its statistics), `ViewportGpu.nox`
  (`GpuViewportResources`, the meshes and textures the viewport draws with, on an off-screen `GpuRenderer`),
  `Preview.nox` (the turntable preview and thumbnails of a palette template) and `Play.nox` (play in editor: finding
  the game runner and running it as a child process). `editor-backend/` builds it into a static library behind
  `include/lantern_editor.h`: `src/EditorApi.nox` exports the C API as `lantern:::editorapi`, and
  `shim/lantern_editor.c` implements the header over those exports. Its `CMakeLists.txt` builds the library and a C
  test of the API (`tests/lantern_editor_test.c`). The world editor's Nox host (`apps/world-editor/nox`) imports
  `lantern:::editorapi` directly rather than going through the header.
- `src/stub/` is the stub game `main` runs for `--stub` (`AssetReport.nox` first prints what SDL,
  stb_image and cgltf read): it quits on Escape, counts what the loop calls and
  draws `LitScene`, and `WindowScript` drives the window for the check below.
- `src/platform/Platform.nox` holds the platform vocabulary: `WindowConfig`, `WindowMetrics`, `PlatformEvent`, and the
  `PlatformBackend` and `AudioSink` interfaces a backend implements.
- `tests/<module>/<test>/` is one test program each: a `main.nox`, a `nox.json` naming the engine sources it needs,
  and an `expected.txt` with the exit code and output it must produce. They're the Rust tests, one program per test. Code a suite's
  tests share is in `tests/support/<suite>/`, `tests/support/games/drop/` is a small game without Chaos that the
  host tests and the runner check run, `tests/support/games/broken/` is a game whose hook fails, and
  `tests/support/games/menu/` is the menu the `tests/chaosui` programs mount. `tests/support/platformer/` runs
  `games/platformer` headless for the `tests/host` programs that play it, as the Rust `headless_game` tests did.
- `tests/host/the-platformer-matches-the-rust-trace/` plays the platformer under the autopilot for 600 frames and
  walks it from the menu for 240 frames, and compares every frame's player, camera and game debug values and draw
  count with `rust-autopilot.trace` and `rust-walking.trace`. They match exactly at the precision the game prints
  them (two decimals for positions and speed). The camera stays still in both runs, so its values only show it starts
  the same. With `LANTERN_TRACE_DIRECTORY` set, the Nox test writes `nox-*.trace` there too. The `rust-*.trace` files are frozen records of what the Rust engine
  printed; nothing can regenerate them now, and they stay as the reference the port is held to.
- `benchmarks/headless-platformer/` times the autopilot run; `benchmarks/results.md` records the numbers, including
  the ones taken against the Rust build before it was removed.
- `tests/world/the-course-matches-the-rust-trace-at-every-display-rate/` runs the jump course the way the Rust
  `course_traversal` test does and compares every fixed step's position, velocity and grounded flag with the Rust run's
  `rust-<hz>hz.trace`, which match bit for bit. Set `LANTERN_TRACE_DIRECTORY` to write the Nox traces there too. The
  `rust-<hz>hz.trace` files are frozen, as above.

## Testing

```sh
mist run test
```

runs `tools/run-tests.sh`, which runs `nox test` over every suite under `tests/`, and passes its arguments through (`--backend c`, for one). It needs a
`nox` that builds a test program from the `nox.json` beside it, which nox-systems-language's `proto` has from #4 on.
Run `mist install` first. The script relies on the library paths `mist run` sets, so run it through `mist run test` rather than on its own. Two of the `tests/gpu` programs render with a real GPU device
and skip (logging why) when there isn't one; set `LANTERN_REQUIRE_GPU=1` to make that a failure. On Linux with no
display, the script uses SDL's offscreen video driver, which renders with a software Vulkan driver such as lavapipe
(Ubuntu's `mesa-vulkan-drivers`).

```sh
./tools/check-window.sh
```

runs `build/lantern` with `LANTERN_WINDOW_SCRIPT=1` and checks its log: the window resized, minimised and restored, the
stub game didn't render while it was minimised, and it quit. With no `DISPLAY` it starts Xvfb and openbox (which it
needs for minimising), as in a cloud session; on a desktop it uses the display you're on. Build first.

## Shaders

`shaders/` holds the three shaders as GLSL 4.50: `lit` (lit, textured meshes), `lines` (debug lines) and `overlay`
(the HUD and menus). They're the Rust engine's old WGSL shaders rewritten line for line.
`mist run build-shaders` (`tools/build-shaders.sh`) compiles each stage to SPIR-V with `glslangValidator` and translates the SPIR-V to Metal
Shading Language with `spirv-cross`, into `shaders/compiled/`. The compiled files are committed, so building the
engine needs neither tool; run the script again after changing a shader.

The bindings follow SDL GPU's layout, the same as the Rust engine's:

| GLSL | Meaning | MSL |
| --- | --- | --- |
| `set = 1, binding = b` | vertex uniform buffer `b` | `[[buffer(b)]]` |
| `set = 2, binding = k` | fragment texture and sampler `k` | `[[texture(k)]]`, `[[sampler(k)]]` |
| `set = 3, binding = b` | fragment uniform buffer `b` | `[[buffer(b)]]` |

| Shader | Vertex uniform buffers | Fragment samplers | Fragment uniform buffers |
| --- | ---: | ---: | ---: |
| `lit` | 2 | 1 | 2 |
| `lines` | 1 | 0 | 0 |
| `overlay` | 1 | 1 | 0 |

The SPIR-V entry point is `main` and the MSL one `main0`.
