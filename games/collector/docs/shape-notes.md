# Shape notes

What building the collector says about the shape a game takes on Lantern, and the shape the engine should take to carry
games like it. The collector is exploration, not course code: these are findings, not rules yet.

## The game in one picture

```
content/*.calamus ──bake──▶ assets/content.json ──▶ ContentLibrary ──▶ contract types (Definition, Area, Gate, …)
                                                                           │
                       Progress ◀── outcomes ◀── RuleSet (Begin, AvailableActions, Apply) ◀── Challenge
                          │                                                                     ▲
                    lantern:::save                   modes: Explore ─▶ Battle / Dialog / Collection
                                                                           │
                                                     CollectorUiModel (@signal fields) ──▶ .chaos screens
```

| Folder | Holds | Knows about |
| --- | --- | --- |
| `contract/` | One Nyx type per content type. | Nothing but itself. |
| `library/` | Reading the baked content into contract types, and the content check. | `contract/`. |
| `rules/` | The rules contract and the stat-and-tag rule set. | `contract/`, `progress/`. |
| `pack-rules/<pack>/` | A pack's own rule sets. | The same as `rules/`. |
| `progress/` | What a save keeps, and the save file. | `contract/`. |
| `world/` | The tile area as cubes, grid walking, encounters, gate checks, the camera. | `contract/`, the engine's world API. |
| `game/` | `CollectorGame`: one playthrough, the glue between all of the above. | Everything. |
| `modes/` | One mode per screen of play. | `game/`, `ui/`. |
| `ui/` | The UI model and the Chaos screens. | Only the UI model. |

## What held up

- **Content as plain data, rules as code.** Every pack difference that wasn't data went into a rule set, and a rule set
  needed only four calls. The German pack's whole game is one 190-line file.
- **A mode stack.** Explore, battle, dialog and collection are separate modes, each with its own input. A dialog that
  starts a battle pops itself and then pushes, and the engine applies the changes between hooks, so no mode is ever
  entered halfway through another's update. This shape suits any game with menus over play.
- **A UI model between the game and the screens.** Modes write `@signal` fields on one `CollectorUiModel`; the screens
  only read it and send back a picked choice. The screens never call game code, so a screen can be rewritten without
  touching rules.
- **Flags as the shared currency.** Dialogs set them, rule sets set them, the game sets `won:` and `opened:`, and
  requirements read them. One mechanism covered every "has this happened yet".
- **Baking.** Calamus with `@base` keeps the content files short (a word is ten short lines), and the game reads one JSON file.
  The bake is cheap enough to run on every start and every content change.

## What strained

- **One class, `CollectorGame`, knows everything.** It is the right place for the progress and the scene, but it also
  shows toasts and counts battles for the debug window. A second game would want the reusable part (progress, content,
  mode stack, save) pulled out from the presentation.
- **Requirements are a class, not data,** because a data type can't hold itself. That makes them the only contract type
  with handle semantics, which is surprising when copying a gate.
- **The rule set registry is a `when` over ids.** Adding a rule set means editing `rules/rule-sets.nyx`. A pack that
  ships its own rules folder could register itself, but Nyx has no way to find classes by name or interface at run time.
- **Grid movement over a free-movement engine.** The engine's character controller wasn't used; the walker moves a cube
  between tile centres itself and asks the tile map what's walkable. Fine for a top-down grid, and a sign that the
  engine's movement pieces assume a platformer.
- **Tests see the game only through debug values.** It works, but every new check needs a new published value.

## Engine pieces the collector added

| Piece | Why |
| --- | --- |
| `lantern:::modes` (D-297) | A host base class modes extend, and a stack the engine drives. |
| `lantern:::save` (D-298) | One file per slot with a type name and a format version, values as JSON text. |
| The content bake (D-299) | Calamus for authoring, JSON for the game. |
| `lantern:::files:::ReadText` | The game reads its baked content. |
| Skipping hooks a mode doesn't define (D-300) | A mode only writes the hooks it needs. |

## What the next game should try

- Pull the reusable half of `CollectorGame` into a game library and build a second, different game on it.
- A rule set with real-time input, to see whether `AvailableActions` and `Apply` still fit.
- A definition with a real mesh (`meshPath`), and an area authored in the world editor in place of a symbol map.
