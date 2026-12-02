# Collector

A small, content-neutral creature collector, built to find the engine's shape and the gaps in Nox, Nyx, Calamus, Chaos
and Cosmos. Walk a tile area with a top-down camera; tall grass rolls weighted encounters that collect something, start
a battle or open a dialog; battles are turn-based with their rules in Nyx; a gate with a data-driven requirement and a
challenge opens the next area; progress saves to one file with a format version. Everything is placeholder cubes.

Two packs play on the same code: `example` (creatures, the default) and `german` (A1 words, sentences with a gap, and a
gym that needs eight words used right).

## Running it

From `engine/`, with the shaders built:

```sh
LANTERN_SHADER_DIRECTORY=$PWD/shaders/compiled nox run --release -- ../games/collector
COLLECTOR_PACK=german LANTERN_SHADER_DIRECTORY=$PWD/shaders/compiled nox run --release -- ../games/collector
```

Arrows or the left stick walk, E talks or confirms, Tab opens the collection, Esc saves and quits. `COLLECTOR_NEW_GAME=1`
ignores the save. The tests are `engine/tests/collector/` and run with `mist run test`.

## The write-ups

| Document | What it is |
| --- | --- |
| [content-contract.md](content-contract.md) | The agreement between a content pack and the code. Theme-free; start here. |
| [shape-notes.md](shape-notes.md) | What the collector says about the shape of a game on Lantern. |
| [gap-list.md](gap-list.md) | What was missing or wrong in the stack, each with its card. |
| [friction-list.md](friction-list.md) | What worked but cost more than it should. |
| [seam-notes.md](seam-notes.md) | How the Nox engine hosts Nyx and Chaos: the seed of a guide. |
| [german-pack-extensions.md](german-pack-extensions.md) | Every extension the German pack needed. |

The engine pieces it added are recorded in `docs/decisions.md` as D-297 to D-300.
