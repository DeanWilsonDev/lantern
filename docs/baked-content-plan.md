# Baked content: no JSON at run time

Status: plan, awaiting Dean's choice of option (2026-12-08).

## What Dean asked

Calamus files (and the `content.json` bake made from them) are the surface people edit. The game must not read them
at run time. The build should turn them into something the game can look up directly, so a start does no big read,
no parse and no search.

## What a start does today

Numbers are from `LANTERN_NYX_PROFILE` on the German pack, a 4-core cloud box, with the typed Json readers
(nyx #83) in place.

| Step | Cost | What happens |
| --- | --- | --- |
| Read `content.json` | ~30 ms | 10.4 MB of text, 4,381 baked Calamus files |
| Parse it | ~150 ms | the whole document, every start, tests included |
| Index it | ~60 ms | walk `files`, build `indexByKey` and `idsByType` |
| Split the lexicons | ~160 ms | 10.6k words become Action entries, pools and the word index, in Nyx dictionaries |
| Decode records on demand | ~100-150 ms | `FindArea`, `FindDefinition`, `FindTileMap` and the rest read fields one host call at a time |

That's about half a second, and all of it is the same every start until someone edits a Calamus file.

## The plan

The game's own Nyx already knows how to turn a baked file into an `Area`, a `Definition` or a `TileMap` (the `Read*`
functions in `games/lexifera/library/content-library.nyx`). Run that code once, at build time, and keep what it
makes.

1. **The engine bakes as it does now**: Calamus to `content.json`, which stays a build intermediate next to the
   project, never shipped and never read by a running game.
2. **The game bakes its own store.** A new Lexifera entry point, `BakeContent`, runs headless at build time (the same
   step that writes `content.json`, and `mist run bake-content` by hand). It reads `content.json` with today's code,
   decodes every record into its typed value, and writes them to `content.store` with the lookups the game needs:
   records by type and id, ids by type in name order, words by form, pools by type, extras by map path.
3. **The running game opens the store.** `ContentLibrary.Load` reads the store's header and index, not the records.
   `FindArea(id)` is one index lookup and one read that hands back a ready `Area`. No JSON, no walking, no dictionary
   building at start.
4. The engine stays Lexifera-agnostic: it knows the store's file format and nothing of what is in it. Which records
   and which lookups go in is the game's choice, in Nyx.

The store needs one thing Nyx doesn't have: a way to write typed values (data, arrays, dictionaries, enums, strings,
numbers) to bytes and read one back by key without reading the rest. That's a Nyx standard library feature, so it goes
on the Nyx board as a `[proto]` card and is built in nyx-proto. The engine's part is the build step, packaging the
store into the game, and the content watcher rebaking it when a Calamus file changes.

Estimated start cost afterwards: tens of milliseconds for opening the store and the records a start actually reads.
This is an estimate; each slice reports measured before and after numbers.

## Options

- **A. Typed store (recommended).** As above. Removes the parse, the indexing, the lexicon split and nearly all decode
  cost, and the decode code moves to build time instead of being rewritten. Needs the Nyx typed value file.
- **B. Indexed raw store, no Nyx change.** The engine writes a binary store of the same JSON-shaped records with a
  baked id index and the game's lookups. A start opens the index and parses only the records it reads, then decodes
  them field by field as now. Removes the parse, indexing and lexicon split (~400 ms) but keeps per-field decoding
  (~100-150 ms). It's also the first slice of A, so nothing is thrown away if A follows.
- **C. Generate Nyx source.** Write the content as Nyx `data` literals and load them as scripts. Not recommended: 10 MB
  of Nyx to parse and analyse each start (the in-game parse cache is off while Chaos sets a preprocessor), and every
  record loads up front.

## Slices (region 1 first, small PRs)

1. **Store container and id index** (engine + game, works for A and B): `content.store` with records by type and id,
   ids by type; `ContentLibrary` reads `Raw`, `Has` and `IdsOf` through it; records hold their JSON text and are parsed
   one at a time on first use. `content.json` is no longer read by a running game. Rebaked by the content watcher and
   packaged instead of `content.json`.
2. **Game lookups baked**: words split out of the lexicons at bake time, pools by type, word index, extras by map
   path, field phrases. `AddLexicon` and `IndexExtras` stop running at start.
3. **Nyx typed value file** (Nyx board card, nyx-proto PR, then a Lantern lock bump).
4. **Typed records**: `BakeContent` stores decoded values; `Find*` returns them straight from the store. One type per
   PR, areas and tile maps first (the biggest decode costs), then definitions, then the rest.
5. **Retire the run-time JSON path**: the `Read*` decoders run only in `BakeContent`, and the content check reads the
   store.

Slices 1 and 2 are option B. Slices 3 to 5 are what A adds.

## Open questions

- Option A or B (asked of Dean as a decision card).
- Whether the store is one file for every pack or one per pack. Proposed: one per pack (`content-german.store`), so a
  start opens only its own.
