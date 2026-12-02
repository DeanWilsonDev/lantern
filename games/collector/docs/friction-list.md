# Friction list

Things that worked but cost more than they should have while building the collector. None blocks anything, so none has
a card of its own; a few may be worth one later.

## Nyx

- **Permissions on data fields.** A `data` field must be declared `~` to be changed through a `~` binding
  (`BattleOutcome`'s fields, `Requirement`'s). The error at the write site names the binding, so it took a while to see
  the field was the problem.
- **`reduce` takes the function first.** `table.reduce((total, entry) -> …, 0)`; the initial value second is the
  opposite of most languages and was written wrong twice.
- **A view result has to be marked.** `Raw` returns a value from the library's array, which needs `-> :Json:::Value?`.
  The fix is one character, but nothing in the error points at it.
- **A failed call is held, then fails somewhere else.** A `Json:::asDouble` failure inside the content check surfaced as
  the check returning nothing, with the log line far from the cause.
- **`when` over an enum needs `<Type>` or full names.** Easy to forget in a long `when`, and the error is a plain
  unknown name.
- **Escaping JSON by hand.** `Quoted` in the save file exists only because there's no way to make a JSON string from a
  Nyx string (see the gap list).

## Nox

- **Template strings have no escapes.** A quote inside a template string can't be written; the bake builds its JSON
  with template strings only because names are checked to hold no quotes. Documented, so not a gap.
- **Template strings passed straight to a `string` parameter that is kept.** The test rig's `ExpectWithState` refused a
  template string argument (NOX0323) and needed it bound to a `string!` first. Correct, but surprising every time.
- **Ownership noise in Result handling.** `ResolvedValue` in the bake is mostly `delete` bookkeeping around three nested
  `when`s. A helper for "map the error message, prefixing the path" would halve it.

## Chaos and Cosmos

- **A component reads the game through the application.** `GameScreen` takes the application and reads
  `application.game.ui`; every screen goes through that chain. A `@provide` of the UI model would be tidier.
- **Class names leak a pack's words easily.** The battle screen's detail line was styled as `.question-english` until
  the docs pass caught it; nothing checks shared UI for pack words.

## Lantern

- **Hot reload of rules restarts the game.** Editing a rule set or a content file rebakes and restarts with the state of
  the last save, so testing a change mid-battle means starting the battle again. Fine for a prototype.
- **Tests drive the game by frames.** The rig holds a key for six frames and waits sixteen for a grid step. Changing the
  step time (`GridWalker.STEP_SECONDS`) would break the tests.
- **Debug values are the only way for a test to see game state.** Every fact a test checks is published as a
  `Collector/…` debug value, which is a lot of plumbing for each new check.
- **Each game keeps its own host surface copy** for nyx-lsp (see the gap list).
