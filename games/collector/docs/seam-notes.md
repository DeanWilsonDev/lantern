# Seam notes: hosting Nyx and Chaos from Nox

The seed of a guide to hosting Nyx and Chaos from a Nox program, written from what the collector needed. Lantern's
engine is Nox; every line of the collector is Nyx or Chaos. This is how the two sides meet, and where the seam rubbed.

## The layers

```
 Nyx game (games/collector)            .nyx, .chaos, .cosmos
 ───────────────────────────────────── the Nyx C API (nyx.h) and lantern-native's Chaos C API
 lantern:::nyx   engine/src/nyx/       Runtime, Program, Value, HostNamespace, HostType, InheritableType, CallContext
 lantern:::host  engine/src/host/      one *Api.nox per namespace the game sees, ScriptSession, EngineState
 lantern:::chaosui engine/src/chaosui/ mounting Chaos components, laying out and drawing what they produce
 Nox engine                            renderer, world, input, audio, saves on disk
```

- **Nyx is reached only through its C API**, declared to Nox in a foreign block (`foreign "lantern-native"`). `lantern:::nyx`
  wraps each C handle in a Nox class that owns it: a `Runtime` owns the `nyx_runtime`, a `Program` a mounted program, a
  `Value` a value handle. A ledger on the runtime makes sure every handle is released before the runtime is.
- **Chaos is C++,** so the engine reaches it through a small C library of its own (`lantern_chaos_ui_*` in
  `lantern-native`). Chaos runs on the game's own Nyx runtime, so a component's Nyx and the game's Nyx share values.
  The engine never draws Chaos widgets: it takes a snapshot of the laid-out nodes each frame and draws them in its overlay
  (`lantern:::chaosui:::Draw`).

## Giving Nyx a namespace

`HostNamespace` registers a namespace's functions, each with a Nyx signature string and a Nox closure that gets a
`CallContext`:

```nox
modes := new HostNamespace(runtime, "lantern::modes");
modes->Function("Depth", "() -> i32", new (context: lantern:::nyx:::CallContext~*) -> void [ui] {
    unsafe {
        context->ReturnI32(ui->modeStack->PlannedDepth());
    }
});
failure = modes->Finish();
```

- The namespace name uses `::` (the C API's spelling) but signature strings are Nyx and use `:::` for namespaced types.
  Getting that wrong fails registration without saying where (a Lantern gap card).
- The closure captures raw pointers to engine state (`ui`, `state`). They outlive the runtime because `EngineState`
  releases the runtime first.
- A closure reads arguments with `context->Text(i)`, `I32(i)`, `Argument(i)` (a `Value` handle), checks
  `Stopped(context)` after reading, and ends with one `Return…`, `Fail`, `Refuse` or `NotFound`. A host failure arrives
  in Nyx as an ordinary error value, which a `when` can match.

Every namespace's signatures are written to `engine-host-surface.json`, which each game keeps a copy of so nyx-lsp can
check the game against the engine's names.

## Letting Nyx classes extend a host class

`InheritableType` (new with the collector) registers a base class that has only hooks, each with an empty default, and
no host state per instance. `lantern:::modes:::Mode` is one:

```nox
modeType := new lantern:::nyx:::InheritableType(MODE_TYPE_NAME);
modeType->AddHook("OnEnter", "() -> void");
modeType->AddHook("OnFixedUpdate", "(dt: f32) -> void");
failure~ lantern:::nyx:::NyxError*!? = runtime->RegisterInheritableType(modeType!);
```

A Nyx `BattleMode :: class : lantern:::modes:::Mode` overrides what it needs, and the script makes one with `new`. The
host keeps the Nyx instance (a `Value`) and calls hooks with `Program.CallMethod`.

Where it rubbed: calling a hook the subclass didn't override doesn't reach the registered default through the C API, so
the engine asks `Program.DefinesMethodOn` first and skips the call (a Nyx card). Hook records are handed to Nyx with
`rawElements(array)`, which gives a C pointer to a Nox array's elements; `HostType` still does it with a `memset` trick.

## Calling into Nyx each frame

`ScriptSession.Call(hook)` is the one place the engine calls game code:

1. The application's hook (`OnFixedUpdate`, `OnUpdate`, `OnRender`, …).
2. Apply the mode changes scripts asked for (`Push`, `Pop`), calling `OnExit`, `OnCovered`, `OnEnter` and `OnUncovered`.
3. The modes' hooks: the top mode's update hooks, every mode's `OnRender` from the bottom up.
4. Apply the mode changes again.

Changes are queued and applied between calls, never during one, so no Nyx code runs inside another hook's call. A Nyx
failure in a hook is logged with its Nyx call stack and the game keeps running.

## Passing data across

- **Small values** cross as typed arguments (`string`, `i32`, `f32`, `bool`, host data types such as `Vec3`).
- **Game objects** cross as `Value` handles the host keeps, never copied: a mode, the application.
- **Anything structured** crosses as JSON text. A save is written as `lantern:::save:::Write(slot, typeName, version,
  valueJson)` and read back as text; the engine never knows the shape. The baked content is one JSON file the game reads
  with `lantern:::files:::ReadText`. This kept every API small and the engine content-neutral, at the cost of building
  JSON by hand in Nyx (a Nyx card).

## Mounting Chaos

The game calls `lantern:::ui:::Mount(file, component)`. The engine mounts it with the game's application value as its
argument, so a screen reads game state through `application.game.ui`. A `@signal` field written by Nyx re-renders the
slots that read it; the engine snapshots the tree each frame, lays it out with the Cosmos styles and draws it in the
overlay with the game's font. Input reaches screens as navigation (previous, next, confirm, pointer); a screen sends a
choice back by calling a method on the UI model.

## Hot reload

The engine watches the game folder. A `.cosmos` change restyles in place. A `.nyx`, `.chaos` or Calamus content change
rebakes what needs baking and restarts the game on a fresh runtime, releasing every handle and mode first; the game then
loads its last save.

## What a guide should say first

1. Wrap every C handle in a Nox owner, and release them all before the runtime.
2. Queue anything a script asks for that changes what is being called, and apply it between calls.
3. Pass objects as handles and data as JSON text; keep the engine's API small and ignorant of the game.
4. Write signatures as Nyx, and check them against a committed host surface in a test.
