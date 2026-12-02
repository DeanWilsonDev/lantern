# What the German pack needed

The German pack (`content/packs/german/`) is the test of whether the collector is content-neutral: A1 words to collect,
sentences with a gap to fill, two trainers, and a gym gate that needs eight of the valley's words used right at least once.
It plays on the same engine and the same game code as the example pack. Its only code is one rule set,
`pack-rules/german/gap-fill.nyx`.

This is every extension it needed, and where each one ended up.

## Moved into the contract

These were added for the German pack and turned out to be general, so they are now part of `content-contract.md` and the
example pack uses them too.

| Extension | Why the German pack needed it | Now |
| --- | --- | --- |
| `description` on a definition | The collection shows a word's English. | Every definition may have one; the example's creatures have a line of flavour. |
| `description` on a requirement | "Use 8 Wiesental words right in a sentence" can't be worked out from the fields. | Any requirement node. |
| `where` on an `owns` requirement | The gym asks for words used right, not words owned. | `where: { number, atLeast }` counts instances whose named number is high enough. |
| Per-instance numbers | Mastery belongs to the player's copy of a word, not the word. | `instances[].numbers` in the progress; a rule set changes them through `instanceChanges`. |
| `duplicatesAllowed` on the pack | Finding a word twice shouldn't give two of it. | A pack field, default true. |
| `introPages` on a session | A trainer teaches a grammar point before the questions. | Any rule set may fill it. |
| `promptDetail` on a session | The English under each sentence. | A line under the prompt, for any rule set. |
| `library` passed to `Begin` and `Apply` | The gym asks the questions of other challenges. | Every rule set gets the content library. |
| `expectedChoice` on a session | The tests have to pick right answers without knowing German. | Every rule set says which choice is best, or -1. |

## Kept in the pack

These are read only by the gap-fill rule set, or by nothing yet. The contract doesn't know them; they reach the rule set
through the challenge's `parameters` or the file's raw value.

| Field | Where | Read by | Meaning |
| --- | --- | --- | --- |
| `english` | Definition | nothing yet | The English for a word. Its `description` holds the same text, which is what the collection shows. |
| `gender` | Definition | nothing yet | `masculine`, `feminine` or `neuter`. The tags carry it too, for requirements. |
| `questions` | gap-fill parameters | gap-fill | Each: `sentence` with `___` for the gap, `english`, the accepted `answers`, the `choices` shown, `wordId` (the definition it practises), `grammarTag` and `why` (shown after a wrong answer). |
| `grammarTag` | a question | gap-fill | `vocabulary` when the gap is the word itself, else the grammar point (`articles`, `sein`). Only a `vocabulary` question hides a word the player hasn't found. |
| `questionChallengeIds` | gap-fill parameters | gap-fill | Other challenges whose questions are asked too. The gym lists the valley's sentences. |
| `lessonPages` | gap-fill parameters | gap-fill | Pages shown before the first question, through the session's `introPages`. |
| `misses` | gap-fill parameters | gap-fill | Wrong answers that lose the battle. |
| `rewardDefinitionId` | gap-fill parameters | gap-fill | Collected on a win. |
| `mastery` | per-instance number | gap-fill, the gym gate | +1 for each right answer about a word the player owns. |

The tags `word`, `wiesental`, `noun`, `masculine`, `feminine` and `neuter` mean nothing to the game. The gym gate selects
`wiesental`; nothing selects the others yet.

## Code outside the pack folder that knows about German

- `main.nyx` reads a `COLLECTOR_GERMAN` flag as a shortcut for `COLLECTOR_PACK=german`, because a test can set a flag but
  not a setting (see `gap-list.md`). It is the only German name outside `pack-rules/german/` and `content/`.
- `rules/rule-sets.nyx` lists the gap-fill rule set by id, as it lists every rule set.

## What German needed from the engine

Only text that can show `ä ö ü ß`. The 8x8 bitmap font couldn't, and the overlay's TrueType font support (D-296) arrived
while this pack was being written; the collector names Fira Sans in its `game.json`. Nothing in the engine knows the pack
is German.
