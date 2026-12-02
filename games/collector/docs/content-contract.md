# Content contract

This is the agreement between a content pack and the code that plays it. A pack that keeps to it plays on the same code
as every other pack. Nothing here says what a pack is about: the things a player owns could be animals, cards, words,
stamps or spells, and the code never knows which.

Where a pack needs more than this contract offers, it carries its own fields (see "Fields a pack adds") and a rule set
reads them. It never needs a change to the code outside its rule set.

## Vocabulary

| Term | Meaning |
| --- | --- |
| Pack | One folder of content the game plays, start to finish. The game plays one pack at a time. |
| Definition | Something a player can own. The pack's catalogue. |
| Instance | One owned copy of a definition, with numbers of its own. |
| Area | A place to walk: a tile map, the zones in it and, optionally, a gate. |
| Tile map | Rows of symbols and a legend saying what each symbol is. |
| Zone | A set of tiles with an encounter table that is rolled on every step onto one of them. |
| Encounter | What one roll gives: collect a definition, start a challenge, or show a dialog. |
| Challenge | A contest with an opponent, played by a named rule set with parameters only that rule set reads. |
| Rule set | Code that runs a challenge: it begins a session, lists the choices, and applies one. |
| Gate | A tile that blocks the way until its requirement holds and its challenge is won. |
| Requirement | A tree of conditions on what the player owns and which flags are set. |
| Dialog | Pages of text from a speaker, then effects. |
| Flag | A plain string in the player's progress. Content sets its own; the game sets `won:<challenge>` and `opened:<gate>`. |
| Progress | Everything a save keeps. |

## Where files go

```
content/
  bases/                      shared defaults, named with @base; never content on their own
    <file>.calamus
    <pack>/<file>.calamus     a pack's own bases
  packs/<pack>/
    pack.calamus              exactly one, @type Pack
    definitions/<id>.calamus  @type Definition
    areas/<id>.calamus        @type Area
    maps/<id>.calamus         @type TileMap
    challenges/<id>.calamus   @type Challenge
    gates/<id>.calamus        @type Gate
    dialogs/<id>.calamus      @type Dialog
    <anything>/<id>.calamus   any other type a rule set reads (the example pack's actions)
```

- Every file is Calamus. The build bakes the whole `content/` folder into `assets/content.json`, with each file's `@base`
  chain laid under its value; the game reads only that file.
- A file's id is its name without `.calamus`. Ids are unique per type within a pack, and the folder name doesn't
  matter to the game: lookups are by `@type` and id. The folders above are the convention.
- Names may not hold quotes, backslashes or control characters.
- Every file has `@version 1`. A file's version is the version of its own shape; bump it when a pack changes what a type
  means, so a rule set can tell old content from new.
- References between files are by id (`targetId : "spark"`), except an area's `mapPath`, which is the map's content
  path without the extension (`packs/<pack>/maps/<id>`).

A broken reference doesn't stop the game. It is listed by the content check at start-up (the debug window's
`Collector/ContentProblems`), and the thing that refers to it does nothing.

## Types

Defaults are in brackets. A field left out takes its default.

### Pack

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | The pack's name. |
| `description` | text | One sentence about it. |
| `startAreaId` | Area id | Where a new game starts. |
| `startingCollection` | list of Definition ids | What a new game owns. |
| `duplicatesAllowed` | bool [true] | False: collecting a definition already owned adds nothing. |

### Definition

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Its name. |
| `description` | text [""] | One line shown in the collection. |
| `meshPath` | asset path [""] | A model to draw it with; a coloured cube when empty. |
| `color` | hex RGB ["B0B0B0"] | The cube's colour. |
| `tags` | list of text | Words a requirement or a rule set can select it by. The game gives no tag a meaning. |
| `attributes` | map of text to number | Numbers a rule set reads. The game gives no attribute a meaning. |
| `actionIds` | list of ids | Things a rule set lets it do. The game gives them no meaning. |

### Area

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Shown when the area is entered. |
| `mapPath` | content path | Its tile map. |
| `zones` | list of Zone | Its encounter zones. |
| `gateId` | Gate id [""] | The gate in it, if any. |

A zone is `id`, `encounterRatePerStep` (0 to 1, the chance a step onto one of its tiles rolls the table) and `table`, a
list of encounter entries. An entry is `kind` (`collect`, `battle` or `dialog`), `targetId` (a Definition, Challenge or
Dialog id to match) and `weight` (a whole number, relative to the table's total).

### TileMap

| Field | Type | Meaning |
| --- | --- | --- |
| `rows` | list of text | One symbol per tile, row 0 at the north edge; a tile's column is its x and its row its z. |
| `legend` | list | What each symbol is: `symbol`, `kind`, and the fields its kind needs. |
| `spawn` | `x`, `z` | Where a new game stands in its start area. |
| `characters` | list | People standing on tiles: `id`, `displayName`, `x`, `z`, `color`, `dialogId`. |

Legend kinds: `floor` (walkable), `wall`, `zone` (walkable, with `zoneId`), `gate` (blocks until `gateId` is opened) and
`exit` (walkable; moves to `toAreaId` at `toX`, `toZ`). A symbol not in the legend, and anything off the map, is a wall.
A character blocks its tile. Talking to one faces it and shows its dialog.

### Challenge

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | The battle screen's title. |
| `opponentName` | text | Who or what the player is up against. |
| `ruleSetId` | text | The rule set that plays it. |
| `parameters` | anything | Read only by that rule set. |

### Gate

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Its name. |
| `requirement` | Requirement | What must hold before its challenge can start. |
| `challengeId` | Challenge id | Winning it opens the gate. |
| `unlocksAreaId` | Area id | The area it opens the way to. |
| `lockedDialogId` | Dialog id | Shown, followed by what is missing, while the requirement doesn't hold. |

### Requirement

A tree. Every node has a `kind` and an optional `description`, the line the gate shows while that node doesn't hold.

| `kind` | Fields | Holds when |
| --- | --- | --- |
| `all` | `children` | Every child holds. |
| `any` | `children` | At least one child holds. |
| `owns` | `definitionId` or `tag`, `atLeast` [1], optional `where` | At least `atLeast` distinct matching definitions are owned. |
| `flag` | `flag` | The progress has the flag. |

`where` is `number` and `atLeast`: only instances whose per-instance number of that name is at least that much count.
This is how a gate asks for skill and not just ownership.

### Dialog

| Field | Type | Meaning |
| --- | --- | --- |
| `speaker` | text | Shown above the text. |
| `lines` | list of text | One page each. |
| `effects` | list | Run in order once the last page closes. |

Effects: `setFlag` (`flag`), `collect` (`definitionId`), `startChallenge` (`challengeId`).

## The rules contract

A rule set is Nyx code that implements `RuleSet` (`rules/rule-set.nyx`) and is listed in `rules/rule-sets.nyx` under the
id content names. It never draws anything and never touches the progress directly.

| Call | Given | Returns |
| --- | --- | --- |
| `Id()` | | The id challenges name. |
| `Begin(challenge, progress, library)` | The challenge, what the player owns, all the pack's content | A session. |
| `AvailableActions(session)` | The session | This turn's choices, each an `id` and a `label`. Empty once finished. |
| `Apply(session, choice, library)` | The session and one choice | An outcome. |

A session (`BattleSession`, extended by the rule set with its own state) fills these for the battle screen:
`title`, `opponentName`, `introPages` (shown before the first choice), `playerLine` and `opponentLine` (one line about
each side), `prompt` and `promptDetail` (this turn's question), `expectedChoice` (the index of the best choice, or -1;
only tests and the debug window read it), `finished` and `won`.

An outcome lists `messages` (shown in order), `instanceChanges` (add `delta` to an instance's named number),
`collectDefinitionIds`, `setFlags`, `finished` and `won`. The game applies these to the progress itself, sets
`won:<challenge>` on a win, and opens any gate whose challenge it was.

## Progress and saves

The game saves one JSON file per slot (`collector-<pack>.json`) holding a type name, a save format version and the value.
The game reads the file's version first and starts a new game when the save is newer than it knows. The value is:

| Field | Meaning |
| --- | --- |
| `saveFormatVersion` | The same number as the file's `formatVersion`, kept in the value too. |
| `packId` | The pack it belongs to. A save is never loaded into another pack. |
| `instances` | Each owned instance: `definitionId`, `acquiredBy` and `numbers` (named numbers such as a mastery count). |
| `flags` | Every flag set. |
| `currentAreaId`, `tileX`, `tileZ` | Where the player stands. |
| `unlockedAreaIds` | Areas opened by gates. |
| `settings` | Text settings the player chose. |

Content never writes a save. A save whose `packId` isn't the pack being played is ignored. Nothing yet handles a save
that names a definition, area or flag the pack has since dropped; the instance is kept and the collection doesn't show it.

## Fields a pack adds

Any file may carry fields the contract doesn't name. They are baked with the rest, and the game keeps each file's whole
value (`Definition.source`, `ContentLibrary.Raw`) so a rule set can read them. A pack's added fields, and what reads
them, belong in the pack's own notes; the German pack's are in `german-pack-extensions.md`.

When a field turns out to be needed by more than one pack, it moves into this contract. `description` on definitions and
requirements, `expectedChoice` on sessions and the `library` argument to `Begin` and `Apply` all moved in this way while
the German pack was written.

## What the contract leaves out on purpose

- What any tag, attribute or action means. Those belong to rule sets.
- How a challenge is won. A rule set decides.
- How things look beyond a colour and an optional mesh.
- Anything about language, numbers of players, time or money.
