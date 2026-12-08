# Baked content: no JSON at run time

Status: plan. Dean chose option A, the typed store (2026-12-08).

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

Dean chose A. The order changed once the Nyx store was built first:

1. **Nyx typed value file**: `standard:::ValueStore` (nyx-proto, merged). `write<T>(path, keys, values)` writes typed
   values with a key index; `read<T>(path, key)` reads one back without reading the rest.
2. **Areas and tile maps** (merged): the game writes one store per type and pack, `assets/stores/<pack>/Area.store`
   and `TileMap.store`, plus `stamp.store`. The engine bake writes `assets/content.stamp`, the baked content's
   fingerprint, next to `content.json`. A start reads the stores only when their stamp matches `content.stamp`;
   otherwise it falls back to decoding `content.json`. The test
   `the-committed-content-stores-match-the-content` keeps the committed stores current (`LANTERN_UPDATE_BAKED_CONTENT=1`
   rewrites them). After a Calamus edit the stores are stale, and the game decodes JSON, until that test is rerun.
3. **Records and lookups from the store** (merged): the game also writes `Index.store` (every lookup `Load` builds: ids by
   type, word pools, extras by map path) and `Record.store` (each record's JSON text by its place). With current
   stores, `Load` reads the index and never opens `content.json`; a record is read and parsed the first time it's
   asked for. `AddLexicon` and the whole-file parse no longer run at start.
4. **Baked answers to whole-content questions**: what a start would otherwise read every record of a type for goes in
   the index, such as the badge challenges (`BadgeChallengeIds`: 742 challenges read, 60 ms, before).
5. **Typed records, type by type**: definitions, actions and the rest stored as the game's types, so the `Read*`
   decoders run only when the stores are written. Then `content.json` stops being packaged.
6. **Bake at build time** (D-628, merged): `game.json`'s `content_bake` names the game's Nyx function the engine runs after it
   bakes `content.json`, at every start from the game's folder, in the content watcher and in `lantern bake`
   (`mist run bake`, run first by the test scripts and `package-game.sh`). `content.json` and the stores aren't
   committed, and a package ships the stores, not `content.json`.

## Open questions

- Whether the store is one file for every pack or one per pack. Proposed: one per pack (`content-german.store`), so a
  start opens only its own.
