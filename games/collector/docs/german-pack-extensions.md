# What the German pack needed

The German pack (`content/packs/german/`) is "Deutsch A1: Der Weg nach Steinburg": a first-gym adventure where monsters
fight with German words. It plays on the same engine and the same game code as the example pack. Its own code is two
files in `pack-rules/german/`: `word-check.nyx`, the move check that turns a word into a question, and `gap-fill.nyx`,
the rule set for the school's lessons and the village gate.

The design is in `german-adventure-design.md`. This note lists every extension the pack needed and where each one ended up.

## What the pack holds

- 18 monsters, three per topic: Essen, Tiere, Natur, Stadt, Zuhause and Menschen. A monster's type is its topic.
- 161 word moves (nouns, verbs and adjectives), each an Action file. Each monster learns nine or ten of its topic's words,
  mixing nouns, verbs and adjectives, at levels 1, 1, 3, 5, 8, 11, 14, 17, 20 and 24; no two monsters share a word.
- A type chart: Essen beats Tiere beats Natur beats Stadt beats Zuhause beats Essen (x2 one way, x0.5 the other).
  Menschen is even against everything.
- Six areas: Ahornbach (the home village), the Feldweg, Lindenstadt (inn, shop, school, market, park), the Wiesenpfad,
  the Dunkelwald and Steinburg (inn, shop, museum, the gym), with twelve interiors. 13 trainers, about 50 people.
- Three school lessons (der, die, das; sein and haben; verb endings) and Herr Ahorn's greetings at the village gate.
- The gym: Frau Steiner's gate wants 20 different words used right in battle and all three lessons passed.
- Four items: Netz, Gutes Netz, Tee and Kakao.

All of it is written by `generate_german_pack.py`, `german_maps.py` and `german_words.py` in the project files
(`collector/tools/`); edit those and run them again rather than editing the 315 files by hand.

## Moved into the contract

These were added for the German pack and turned out to be general, so they are part of `content-contract.md` and the
example pack uses them too.

| Extension | Why the German pack needed it | Now |
| --- | --- | --- |
| Levels, experience, health and learnsets | Words are moves that monsters learn as they grow. | Every definition has a `learnset`; every instance a level. |
| Actions with a type and power | A word is a move. | `Action` files; the example's moves are plain names. |
| A type chart | A monster's topic is its type. | `type-chart.calamus`, optional. |
| Items, coins and shops | Nets to catch, tea to heal. | `Item` files and the `shop` dialog effect. |
| Wild battles and catching | Monsters are caught, not found. | The `wild` encounter kind and catch items. |
| A move check | A word lands only when used right. | `moveCheckId` on the pack; `MoveCheck` in `rules/`. |
| `knows` requirements | The gym counts words used right, not monsters owned. | Counts actions per `mastery:<actionId>`. |
| Trainers, routes, signs and buildings | The world has to feel lively. | TileMap fields any pack can use. |
| Once-only dialogs | A gift is given once. | `onceFlag` and `repeatLines`. |
| `description` on a definition or requirement, `introPages`, `promptDetail`, `expectedChoice` | From the first slice. | Unchanged. |

## Kept in the pack

These are read only by `word-check.nyx` or `gap-fill.nyx`.

| Field | Where | Read by | Meaning |
| --- | --- | --- | --- |
| `kind` | Action | word check | `noun`, `verb` or `adjective`: which question the word asks. |
| `article`, `noun`, `plural` | noun Action | word check | "___ Apfel" asks for `der`; the plural goes on the explanation. |
| `infinitive`, `forms` | verb Action | word check | `forms` has `ich`, `du`, `er`, `wir`, `ihr`, `sie`; the question asks for one subject's form. |
| `adjective`, `gaps`, `distractors` | adjective Action | word check | Each gap is a `sentence` with `___` and its `english`; the distractors are the wrong choices. |
| `english`, `example` | every word Action | word check | The meaning, and an example sentence (`de`, `en`) for the defence question and the lesson page. |
| `questions`, `lessonPages`, `misses`, `rewardCoins`, `questionChallengeIds` | gap-fill parameters | gap fill | A lesson's pages and its questions (`sentence`, `english`, `answers`, `choices`, `grammarTag`, `why`). |

The tags `monster` and the lower-case topic names mean nothing to the game. The village gate selects `monster`.

## Code outside the pack folder that knows about German

- `main.nyx` reads a `COLLECTOR_GERMAN` flag as a shortcut for `COLLECTOR_PACK=german`.
- `rules/rule-sets.nyx` and `rules/move-checks.nyx` list the gap-fill rule set and the word check by id, as they list
  every rule set and move check.

## What German needed from the engine

Only text that can show `ä ö ü ß` (Fira Sans, D-296), and nothing since. Nothing in the engine knows the pack is German.
