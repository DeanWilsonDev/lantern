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
| Definition | Something a player can own: a monster, in the packs so far. The pack's catalogue. |
| Instance | One owned copy of a definition, with its own level, experience, health, known actions and numbers. |
| Action | A move a definition can learn. |
| Item | Something in the player's bag: a way to catch, to heal, to make a monster stronger for good, or gear that changes how the player gets about. |
| Type chart | How much one type's actions hurt another type. |
| Area | A place to walk: a tile map and the zones in it. |
| Tile map | Rows of symbols, a legend saying what each symbol is, and the people, signs and buildings on it. |
| Zone | A set of tiles with an encounter table that is rolled on every step onto one of them. |
| Encounter | What one roll gives: a wild battle, a collected definition, a challenge, or a dialog. |
| Challenge | A contest with an opponent, played by a named rule set with parameters only that rule set reads. |
| Rule set | Code that runs a challenge: it begins a session, lists the choices, and applies one. |
| Move check | Optional pack code that asks a question before an action lands (the German pack's words). |
| Gate | A tile that blocks the way until its requirement holds and its challenge is won. |
| Requirement | A tree of conditions on what the player owns, has learned, and which flags are set. |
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
    type-chart.calamus        at most one, @type TypeChart
    world-map.calamus         at most one, @type WorldMap: where the field guide's Map page draws each outdoor area
    definitions/<id>.calamus  @type Definition
    actions/<id>.calamus      @type Action
    lexicon/<name>.calamus    @type Lexicon: many actions in one file
    fields/<id>.calamus       @type FieldLexicon: a field's words, taught by a vault archetype or a person
    items/<id>.calamus        @type Item
    areas/<id>.calamus        @type Area
    maps/<id>.calamus         @type TileMap
    extras/<id>.calamus       @type MapExtras: bags, bike ramps and people added to one tile map
    challenges/<id>.calamus   @type Challenge
    gates/<id>.calamus        @type Gate
    skills/<id>.calamus       @type FieldSkill
    dialogs/<id>.calamus      @type Dialog
    garments/<id>.calamus     @type Garment: a piece of clothing for the wardrobe
    pen-pals/<id>.calamus     @type PenPal: someone the pen-pal agency offers to write to
    schools/<id>.calamus      @type School: a language school the player can apply to
    people/<id>.calamus       @type Person: a school's teacher, rival or classmate
    backdrops/<id>.calamus    @type BattleBackdrop: what stands around the battle arena
```

- Every file is Calamus. The build bakes the whole `content/` folder into `assets/content.json`, with each file's `@base`
  chain laid under its value; the game reads only that file.
- A file's id is its name without `.calamus`. Ids are unique per type within a pack, and the folder name doesn't
  matter to the game: lookups are by `@type` and id. The folders above are the convention.
- Names may not hold quotes, backslashes or control characters.
- Every file has `@version 1`. A file's version is the version of its own shape; bump it when a pack changes what a type
  means, so a rule set can tell old content from new.
- References between files are by id (`targetId : "brotling"`), except an area's `mapPath`, which is the map's content
  path without the extension (`packs/<pack>/maps/<id>`).
- A big pack can be written by a script. The German pack's 315 files come from
  `generate_german_pack.py` and `german_maps.py`, and the example's from `generate_example_pack.py` (kept in the project
  files, not the repository); the files they write are ordinary content.

A broken reference doesn't stop the game: the thing that refers to it does nothing. The content check lists broken
references, and it runs when the content changes, not at every start, since it takes seconds:

- `mist run check-content` runs it on the example and German packs and fails on any problem. Run it after a content
  generator writes the pack.
- `LEXIFERA_CONTENT_CHECK=1 mist run lexifera` runs it at start, with the result in the debug window's
  `Lexifera/ContentProblems`.
- An engine test that reads `Lexifera/ContentProblems`, `FirstContentProblem` or `OldDesignReachable` calls
  `lantern:::testing:::CheckLexiferaContentOnNextStart()` before starting the game.

Without the check `ContentProblems` and `OldDesignReachable` read `unchecked`, and `FirstContentProblem` says the check
didn't run and how to ask for it.

## Types

Defaults are in brackets. A field left out takes its default.

### Pack

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | The pack's name. |
| `description` | text | One sentence about it. |
| `startAreaId` | Area id | Where a new game starts in the tests, and the area behind the title menu. |
| `wakeAreaId` | Area id | Optional. Where a player's new game wakes up (the bedroom at home); the start area when empty. |
| `startingCollection` | list of Definition ids | What a new game owns. |
| `selfDefinitionId` | Definition id [""] | The player's self: a pack with one plays it alone instead of a team of caught monsters. It fights with words of every topic (its band in each from the words of it mastered), has four word slots and one more per badge won (up to 16), picks up a word from each opponent it beats, and can't catch: a wild opponent it beats counts as overcome, and the compendium lists them as Leerstellen (by `leerstelleName` and `leerstelleDescription` where a definition has them). Empty for a collector pack. |
| `partySize` | whole number [6] | How many travel with the player; 1 for a self pack, whose team screen then has no inn storage, lead or swap. |
| `healthName` | text ["HP"] | What health is called on cards, in battle and on the team page ("Fassung"). |
| `loseLine` | text [""] | What losing a battle says; a standard line when empty. |
| `selfShown` | flag [false] | Whether the player meets the self (D-526). Off, the self still plays, but each text in `selfHiddenWording` is read as its hidden line, so nothing the player reads mentions it. |
| `selfHiddenWording` | list of `shown`, `hidden` [] | Whole texts (dialog and introduction lines, descriptions, gate lines, conversation answers, milestone set-off lines) read as `hidden` while `selfShown` is off; an empty `hidden` drops the line. |
| `startingLevel` | whole number [5] | The level of a definition collected without one. |
| `startingCoins` | whole number [0] | A new game's coins. |
| `startingItems` | list of `itemId`, `count` | A new game's bag. |
| `duplicatesAllowed` | bool [true] | False: collecting a definition already owned adds nothing. |
| `battleRuleSetId` | text ["monster-battle"] | The rule set wild battles use. |
| `moveCheckId` | text [""] | The move check that asks a question before each action lands; none when empty. |
| `regions` | list of `name`, `label`, `areaIds` [none] | The compendium's region filter. An area is in the region listing its id, or the longest id it starts with followed by `-` (`weisenburg-gym` is in the region listing `weisenburg`). `label` is shown beside the name ("Region 2 (A1.2)"). |
| `wordLevelNames` | list of text [none] | What the compendium calls each action `level`, level 1 first ("A1", "A2"). A level without a name is "Level 3". |
| `meaningSortKinds` | list of text [] | The `kind`s an item in a sort by meaning may be; any when empty. |
| `meaningSortAlsoAllowed` | list of text [] | Item texts a sort by meaning takes whatever their kind. |
| `meaningSortAmbiguous` | list of text [] | Item texts that fit more than one meaning, which no sort by meaning may use. |
| `topicIcons` | list of `{ topic, icon }` [] | Each topic's icon, by its name in the game's icons (`german/essen` is `icons/german/essen.png`). A chip in a row, card or button then shows just the icon, and a detail pane the icon and the name. |
| `topicShortNames` | list of `{ topic, short }` [] | A shorter name for a topic in the chips of rows, cards and buttons ("Gesell." for "Gesellschaft"). Detail panes show the whole name. |

### Definition

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Its name. |
| `description` | text [""] | One line shown on the team screen. |
| `type` | text [""] | Its type, for the type chart. |
| `look` | text ["round"] | How it is built from shapes: a body plan (`round`, `tall`, `long`, `winged`, `spiky`, `quadruped`, `serpent`, `bird`, `fish`, `insect`, `plant`, `blob` or `ghost`), optionally followed by features joined with "+" (`horns`, `ears`, `tail`, `crest`, `spots`, `antennae`, `shell`, `leaves`, `mane`, `bow`): "bird+crest+tail". |
| `color`, `accent` | hex RGB | Its body colour and the colour of its details. |
| `meshPath` | asset path [""] | A model to draw it with instead of shapes. |
| `tags` | list of text | Words a requirement or a rule set can select it by. The game gives no tag a meaning. |
| `attributes` | map of text to number | `health`, `attack` and `speed` at level 1, which grow with the level; a self may add `understanding` (Verständnis), which takes a share of the damage of words aimed at it. |
| `formParts` | list of `topic`, `feature`, `color` [none] | A self only: what each topic adds to its form, a figure feature ("horns", "leaves") and a colour. Its strongest topics shape it (game/self-form.nyx). |
| `ultimateName`, `ultimateLook`, `ultimateColor`, `ultimateAccent` | text [the definition's own] | A self only: its form once every lexicon word is mastered. |
| `learnset` | list of `level`, `actionId` | The actions it learns as it levels up, at levels from 1 to 100 (the level cap). An instance fights with up to four of everything it has learned: a new one takes a free slot, and the player chooses the four on the team screen. An instance can't reach the level of its next learnset action until it has mastered every learnset action it has; its experience waits there. |
| `catchRate` | number [0.5] | How easily a weakened one is caught. |
| `experience` | whole number [40] | Experience it gives when beaten at level 5; more at higher levels and from a trainer. |
| `stage` | whole number [1] | Its place in its evolution line, from 1. A move check may ask more of a later stage. |
| `evolvesTo` | Definition id [""] | What it becomes on reaching `evolveLevel`; none when empty. |
| `evolveLevel` | whole number [0] | The level it evolves at, at most 100. It keeps its level, experience, numbers and chosen moves; moves the new definition teaches by then take any free slots. |

A pack may give a definition fields of its own. The German pack gives every definition but its self a
`leerstelleName` (German, with its article: "Der Schalter") and a `leerstelleDescription` (one or two English
sentences): the Leerstelle, the blank in the player's German, that the definition stands in for until the Leerstellen get
their own look.

### Action

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | The name on the move button. |
| `type` | text [""] | Its type, for the type chart. |
| `power` | number [4] | How hard it hits. |
| `level` | whole number [1] | How advanced it is, from 1. A definition learns pool actions up to a level that grows with it. |
| `effect` | text [""] | Instead of hitting: `boost` (the user's attack up a stage), `weaken` (the target's attack down), `guard` (the user takes less damage), `heal` (the user gets back a quarter of its health) or `daze` (the target loses its next move). Stages last the battle. |

Anything else on an action (the German pack's word fields) is for the pack's move check.

### Lexicon

A lexicon file holds `words`: a list of actions, each the value an Action file would have plus its `id`. The library
reads every one as an Action, so a pack with thousands of actions needs a few lines for each instead of a file. The
lexicon's actions are also each type's **pool**: the player collects them (a trainer's first defeat, a `words` item),
in the order the lexicon lists them, and an instance uses every collected action of its definition's type whose
`level` is at most 1 + its level / 10 + its evolution stage - 1 (at most 5). Mastery of a pool action is the player's,
shared by every instance that can use it. The instance's usable pool actions are kept on it (`poolActionIds`), on top of
what its learnset teaches.

### FieldLexicon

A field lexicon holds the words of one field that the ordinary lexicon leaves out: a specialist field a person teaches
through Sonder, a close friend's or a partner's words, or the idioms and proverbs an archetype teaches in the vault's
depths. A field whose `teacher` is `archetype` or `person` has its words loaded as Actions too (in no pool): its
archetype teaches them (MemoryVault `archetypes`), or the person whose `teaches` names it (Person). So does a
`close-friend` or `romantic-partner` field: nobody's people file names it, and anyone whose relationship with the player
is of that kind teaches it, as its `lessons` say (`game/field-lessons.nyx`). A field's words are never pool words, so they are never collected or
asked until something teaches them, and the Schatten never fights with them: they are practised in the memory vault.

| Field | Kind | Meaning |
| --- | --- | --- |
| `displayName` | text | The field's name, which is also every word's `type` ("Erste Hilfe"). |
| `teacher` | text | Who teaches it: `person` (a specialist field), `close-friend`, `romantic-partner` or `archetype`. |
| `teachers` | text | Who could teach it, a suggestion until the people are settled. |
| `about` | text | One line on what the field covers. |
| `lessons` | object | For a `close-friend` or `romantic-partner` field: `tier` (1 to 4), `wordsPerLesson`, `minimumFamiliarity` (0 to 1), `minimumAffinity` (-1 to 1) and `offer`, as `contract/field-teaching.nyx` says. |
| `words` | list | Words written like a lexicon's, each with an `example`. |

On top of a lexicon word's fields, a field word can carry:

- `register`: how a close friend's or a partner's word sounds: `clinical`, `neutral`, `casual`, `rude` or `offensive`.
- `phrase`: for an idiom or a proverb, the `gap` a complete-the-phrase question blanks and the phrase `blanked`.
- `literal` (its word-for-word English) and `meaning` (what it means, in plain German), for an idiom or a proverb.

No field word is a headword of the lexicon, the pack's actions or another field; the generator refuses one that is.

### SentenceIndex

Optional, one per pack, at `content/packs/<pack>/sentences` (contract `contract/sentence.nyx`, D-492). Every sentence
the pack has in its language with its English, for conversations to find answers in. `sentences` lists objects with
`de`, `en`, `ids`, `source`, `topic` and `band`. `ids` holds one entry per space-separated token of `de`, separated by
spaces: the id of the action the token is a form of, `~` for a little word, `#` for a number and `=` for a name. The
pack's generator writes it; `ContentLibrary.SentenceCount` and `SentenceAt` read it one sentence at a time, and
`ContentCheck:::SentenceProblems` checks that every sentence has an id for each token and names only actions the pack
has. That check runs only with `LEXIFERA_SENTENCE_CHECK`, since it is too slow for every start.

### Phrase

Optional, at `content/packs/<pack>/phrases/<id>` (contract `contract/phrase.nyx`, D-512). A fixed chunk learned whole:
`german` and `english` (both with a `{word}` gap or neither), `situations` (when it is said: greet, introduce, ask-how,
ask-where, ask-back, like, thank, repair, farewell, ...) and `words` (the lexicon words in it, which must exist). The
player collects a phrase by saying it in a conversation.

### WordForms

Optional, one per pack, at `content/packs/<pack>/word-forms`. With it a text box colours each word by how well the
player's monsters know it (`game/word-colours.nyx`); a pack without it shows plain text.

- `forms` maps each written form of each action, folded, to the action's id (`isst : "essen"`, `gegessen : "essen"`).
  Folding takes off the punctuation around a word, lowers it, spells ä, ö, ü and ß as ae, oe, ue and ss, and writes a
  hyphen as `_`, so every form is a plain Calamus key. The game folds a word the same way before looking it up.
- `plain` holds the pack language's little words that aren't actions (`der : true`, `nicht : true`). They are never
  coloured, but they count as the pack's language.

A sentence is coloured only when at least half of its words are forms or little words, and never inside brackets, so
English pages and glosses stay plain. A word is **learnt** when a monster the player owns has it at the top word level,
**learning** when one knows it below that, **seen** when the player has met it before, and **unknown** otherwise. A
word is met when it is read in a text box, a battle's prompt, buttons or pages, a word game's tiles or a shop, by the
same rule (only in sentences in the pack's language), and when one of the player's monsters learns it. The pack's generator writes this file, so the game only looks words up.

### Item

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName`, `description` | text | Shown in the bag and the shop. |
| `kind` | `catch`, `heal`, `boost`, `gear` or `words` | Catch and heal items are used in battle; heal, boost and words items on the team screen (I); gear is never used up. A `words` item (a word scroll) teaches `strength` collected lexicon words of the chosen monster's topic, up to its band, and is spent only when it teaches one. |
| `effect` | text [""] | A boost's stat: `attack` or `health` (adds `strength` as a share, kept on the monster for good, at most a quarter each), or `level` (one level up). Gear's: `run` (holding Shift or X walks faster) or `ride` (B or R1 gets on and off the bike, which is faster again and goes up ramps). |
| `strength` | number | A catch item's multiplier on the catch chance; a heal item's health given back; a boost's share. |
| `price` | whole number | Its price in a shop. |
| `icon` | text [""] | The item's own drawing in the icon atlas (`items/netz` is `icons/items/netz.png`); "" uses its pocket's (`item-catch`). |

### Garment

A piece of clothing the player can own and wear. Clothing only changes how the player looks, and teaches its German name,
article and colour on the way. The wardrobe page in the field guide lists what the player owns, slot by slot.

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | The name without its article ("Mütze"). |
| `article` | `der`, `die` or `das` | Its article. A pair ("die Stiefel") is `die` with `plural` true. |
| `plural` | true or false [false] | It is a pair, said in the plural. |
| `english`, `description` | text | What it means, and a line about it for the wardrobe page. |
| `slot` | `hair`, `head`, `neck`, `top`, `legs` or `feet` | Where it is worn. One piece per slot is worn at a time; `hair`, `top` and `legs` are never empty. |
| `colour` | six hex digits | The colour the figure is drawn in ("3E7D4A"). |
| `colourWord` | text | The German colour word ("grün"). The wardrobe makes it a phrase with the right ending ("eine grüne Mütze"); `lila`, `rosa`, `beige` and `orange` don't change. |
| `shape` | text | The stand-in shape the figure is built with: `beanie`, `cap`, `sunhat`, `feathered-hat`; `scarf`; `shirt`, `jacket`, `coat`; `trousers`, `shorts`, `skirt`; `trainers`, `boots`; and `hair`. |
| `icon` | text [""] | The piece's drawing in the icon atlas, once there is one; "" uses the slot's. |
| `starter`, `wornAtStart` | true or false [false] | Owned from a new game, and worn then. Each slot has at most one `wornAtStart` piece, and the always-filled slots have one. |

A job's reward (`masteredReward` and the rest) may name a `garmentId`, given with the coins and items. The content check
lists a garment that breaks these rules, and a job, dialog or vault offer that names a garment that doesn't exist.

### PenPal

Someone in the pack's capital the player can write to. A new game opens the pen-pal agency, which asks whether the player
is a woman or a man and lists the pack's pen pals; the player picks one. A job with `penPal` set is that pen pal's
letter, and a notice board lists it only when it is from the player's pen pal. Letters of different pen pals may teach
the same words; the content check refuses any other job that shares a word.

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Their first name. |
| `sex` | `woman` or `man` | Who they are, for the agency's "she" or "he". |
| `age`, `headline` | whole number, text | The line beside their name in the agency's list ("19, café worker"). |
| `profile` | list of text | What the agency says about them, read as one paragraph. |
| `order` | whole number | Their place in the agency's list. |

A letter's `reading` may greet the player with `{Liebe Freundin|Lieber Freund}`: the first form for a woman, the second
for a man, and both for a save from before the agency.

### School

A language school in the pack's capital. After the pen-pal agency, a new game lists the pack's schools and the player
applies to one, for good (the flag `school:<id>`). A game without a school, new or saved before the schools, asks.

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName`, `headline` | text | Its name, and the line beside it in the list. |
| `kind` | `evening`, `academy` or `immersion` | How it teaches. |
| `profile` | list of text | Its letter, read as one paragraph, followed by its teacher, rival and classmates. |
| `teacherId`, `rivalId` | Person id | Its teacher and the player's rival, both of this school. |
| `experiencePercent` | whole number [100] | Experience from battles, in percent of the usual. |
| `tipWordLevel` | whole number [2] | A word's question shows its tip until the word reaches this level; above 2, a question without a tip shows the rule its kind tests. |
| `glossesUntilBadges` | whole number [-1] | Dialogs drop a line's last bracketed English gloss once this many badges are won; -1 never. |
| `allyBonusPercent` | whole number [100] | How strongly the player's ally helps in fights, in percent of the usual: it scales a rival's push and how much a friend takes off the opponent's words. |
| `classTime` | text | When its classes are held, once there are day parts. |
| `areaId` | Area id | Its building. |
| `order` | whole number | Its place in the list. |

### Person

Someone the player can get to know, in the shape Sonder reads its people in (game/relationships.nyx): someone from a
school, or someone `local` to the world, such as Ida. Everyone from a school stands in their school's building (a
MapExtras file), so the player can meet the other schools' people too.

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName`, `sex`, `age`, `headline` | text, `woman` or `man`, whole number (18 or more: everyone is an adult, D-603), text | Who they are. |
| `role` | `teacher`, `rival`, `classmate` or `local` | What they are at their school, or `local` for someone of the world. |
| `school` | School id | Their school; "" for someone local. |
| `languages` | object of whole numbers | Each language they know ("de", "en" …) at a half-CEFR level, 0 to 12; natives 12. |
| `germanOnly` | true or false [false] | Speaks only German with everyone (the immersion school). |
| `personality` | object of numbers | Sonder's nine personality values by name, 0 to 1 [0.5]. |
| `attraction` | object [none] | Whom they are drawn to: `traits` (their own trait tags, from `AttractionTags:::TRAITS` in contract/person-attraction.nyx), `likes` (tag to -1..1), `likesPersonality` (personality dimension to the value they like, 0 to 1; this is what they read of the player's Schatten), `receptivity` [0.5] and `romanticInterest` ("woman", "man"; empty when not looking for romance). |
| `homeAreaId` | Area id | Where they are found. |
| `scenes` | list | A rival's turns on the journey, in order: `id`, `areaId` ("" anywhere), `afterBadges`, `lines`. |
| `schedule` | list of tasks [none] | Their week; the first task that covers now is what they are doing (below). |
| `languageGrowth` | list | How they learn from classes: `language`, `classesPerStep` [8] (classes for each half-CEFR step), `cap` [12]. |
| `teaches` | object [none] | The specialist field they teach: `field` (a FieldLexicon whose `teacher` is `person`), `tier` [3] (the conversation tier it opens at, 1 "a few words" to 4 "anything"), `wordsPerLesson` [4] and `offer` (the German line they offer a lesson with; "" for the game's own). |
| `talks` | list [none] | Talks they have for the player as their own life moves on, in order, one new one a day at most (game/person-talks.nyx): `challengeId` (a conversation), `leadInDialogId` (said first), `betweenDialogId` (what they say until the next is ready), `language` and `level` (how well they must speak it now, grown by their classes) and `flagPrefix` (a progress flag the player must have, matched by its start). |
| `texts` | list [none] | What they text the player's phone after their talks (game/person-texts.nyx), shown in Messages as a conversation of their own: `afterTalk` (which talk, from 1, it waits for), `daysAfter` (days after that talk started, 0 the same day), `part` (0 morning to 3 night) and `text` (casual English, their own German glossed in brackets). |
| `practice` | list [none] | What they try out with the player once both know a phrase (game/person-practice.nyx): between their talks, on a day without one, the first entry whose `phraseId` is in the player's phrasebook and whose `language` and `level` they speak now opens its `dialogId`, once, one a day. |
| `usualOrder` | object [none] | What they order at the café when Sonder has them there (a schedule task with `activity` "cafe" in the shift's area) while the player works a shift: `line`, `plates` and `rightPlate` (from 0). Regulars are served before the day's turn of the café's own list. |
| `invitations` | list [none] | Where they ask the player to spend a part of the day with them (game/person-invitations.nyx): on a day without one of their talks, after any practice, the first entry the talks done have reached (`afterTalk`, from 1) that fits the `weekdays` and `dayParts` now ([] any) and that they haven't asked in the last `everyDays` days opens its `dialogId`, a dialog whose `spend` has `withPerson`. |
| `appearances` | list [none] | Where they turn up for events in the player's life (contract/person-appearance.nyx, game/person-appearances.nyx): from `daysAfter` days after the day kept in the first flag starting with `afterFlag`, until a flag starting with `untilFlag` is set, at one of `dayParts` ([] any), they stand at the map character `spot` in `areaId` instead of where their schedule has them, doing `doing`, and talking to them opens `dialogId`. The first that fits wins. |

A task has `weekdays` (`monday` … `sunday`; none for every day), `dayParts` (`morning`, `afternoon`, `evening`,
`night`; none for all), `areaId`, `spot` (the id of a map character in that area's map), `activity` (`class`, `work`,
`out`, `home` or `cafe`, a customer at a café), `doing` (what they're busy with in a few words, for when they're too busy to talk), `teaches` (the language a class teaches, ""), and `urgency` and `importance` (0 to 1 [0.5]: the higher
is how hard it is to pull them away to talk). A map character named as a spot stands there only while that task is the
person's task now; with no task covering now, they are at home and can't be met. Characters no schedule names are always
there. Talking to someone in class at the player's own school asks the player in; someone whose task won't let them
stop says they are busy. Time passes in parts of the day: a class takes one, and sleeping at home lasts until morning.

The latest scene not yet seen whose badges are won plays the next time the player arrives where it happens, and counts
every scene before it as seen (flags `rival:<id>`). The content check lists a school or person that breaks these rules.
`tools/schools.py` writes the German pack's schools, people (with their weeks), their dialogs and where they stand from
placeholder text.

Someone with `teaches` offers a lesson at the end of a conversation with them (a dialog with their `talkWith`), at most
once a visit to an area (taken or not), once the German the two share reaches the field's tier and they know (familiarity 20%) and like
(affinity 15%) the player (game/field-lessons.nyx). A lesson shows the next `wordsPerLesson` words of the field the
player doesn't have, one a page, and collects them with the source `person:<id>`. The content check reports a person
who teaches a field that doesn't exist or isn't a person's, a tier outside 1 to 4, someone no dialog talks with, and a
person's field nobody teaches, and a word of a field an archetype or a person teaches that is a lexicon word too.

### TypeChart

`matchups`, a list of `attacker`, `defender` and `multiplier`. A pair not listed is 1.

### Area

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Shown when the area is entered. |
| `mapPath` | content path | Its tile map. |
| `zones` | list of Zone | Its encounter zones. |
| `backdrop` | BattleBackdrop id | What its battles are fought in front of; "" lets the game choose (see BattleBackdrop). |

A zone is `id`, `encounterRatePerStep` (0 to 1, the chance a step onto one of its tiles rolls the table) and `table`, a
list of encounter entries. An entry is `kind`, `targetId`, `weight` (relative to the table's total) and, for `wild` and
`collect`, `minLevel` and `maxLevel`. Kinds: `wild` (a battle with one wild definition at a level in the range, which
can be caught), `collect` (the definition joins at once), `battle` (a Challenge id) and `dialog` (a Dialog id).

### BattleBackdrop

What stands around the round patch of ground a battle is seen on, so the fight looks like the place it started in. Every
part is a scenery piece a map's legend can name, so a backdrop is drawn in the areas' own look, coloured by the area's
look (its leaves, grass and water) and lit by its light and weather.

| Field | Type | Meaning |
| --- | --- | --- |
| `ground` | hex colour | The patch's colour; "" for the area's ground (its water on a `water` surface). |
| `surface` | text | "" for earth, `water` (glossy, the monsters on rafts) or `ice`. |
| `pad` | hex colour | The rings under the two monsters; "" for none. Default `C9B98A`. |
| `rings` | list | Pieces spread around the patch: `piece`, `color`, `count`, `distance`, `spread` (metres further out at most), `fromAngle` and `toAngle` (degrees; 0 east, 90 south; the camera sees about 200 to 380). |
| `patches` | list | Flat shapes on the patch: `round` (a disc, else a box), `x`, `z`, `width`, `depth`, `height`, `color` ("" for the ground, or the area's water on water) and `surface`. |
| `wallColor` | hex colour | Raises a hall's four walls; `map:wall` takes the area's wall colour. |
| `wallHeight` | number | Their height. Default 4. |
| `lamp` | hex colour | A light over the monsters where the area is dark. |

A ring's `piece` can also take from the area the battle started in: `map:wall` its walls, `map:scenery` the three pieces
it has most of, `map:light` its torches, crystals, lamps or mushrooms. A battle's backdrop is, in order: `water`,
`grotto` or `ice` when the player stood on a water, coral or ice tile; the area's `backdrop`; `hall` indoors, `cave`
somewhere dark, `town` in a haven; else `meadow`. A pack without the one chosen gets a meadow ringed with trees. The
content check wants every outdoor area that isn't dark or a town to name one, once a pack has backdrops.

### TileMap

| Field | Type | Meaning |
| --- | --- | --- |
| `rows` | list of text | One symbol per tile, row 0 at the north edge; a tile's column is its x and its row its z. |
| `heights` | list of text | Optional. How high the ground stands, one character per tile like `rows`; below. Without it the map is flat. |
| `legend` | list | What each symbol is: `symbol`, `kind`, the fields its kind needs, and how it looks (`piece`, `color`). |
| `spawn` | `x`, `z` | Where a new game stands in its start area. |
| `characters` | list | People (or monsters) standing on tiles; below. |
| `signs` | list of `x`, `z`, `text` | What reading the sign on that tile shows. |
| `buildings` | list | Houses raised over a rectangle of wall tiles: `x`, `z`, `width`, `depth`, `wallColor`, `roofColor` and `floors` [1], each floor with its own row of windows. A door is drawn wherever an exit tile is the doorstep just south of it. A building stands on the ground of its north-west tile. |
| `groundColor` | hex RGB ["7FAF5F"] | The ground under tiles that don't colour their own. |
| `indoors` | bool [false] | An interior. |
| `look` | object | Optional. The area's light, sky and weather; below. Without it the area has the default daylight. |

Legend kinds: `floor` (walkable), `wall`, `zone` (walkable, with `zoneId`), `gate` (blocks until `gateId` is opened) and
`exit` (walkable; moves to `toAreaId` at `toX`, `toZ`). A symbol not in the legend, and anything off the map, is a wall.
Any entry may also have `needs`: the id of a FieldSkill (below) the player must be able to use to walk on the tile,
whatever its kind. Swimmable water is a `floor` with `piece` `water` that needs a swimming skill, water with encounters
a `zone` with the same piece and need, and a dive spot an `exit` that needs a diving skill.
A `zone` tile is drawn as tall grass unless it names a `piece`: then that piece is drawn instead, on the map's ground,
so a cave floor (`bare`, nothing drawn), water or coral can roll encounters on every tile without grass in it.
A `needs` of `bike` is one the game knows itself, not a FieldSkill: the tile can be walked only while riding the bike.
A `piece` is one of `tree`, `pine`, `forest`, `bush`, `hedge`, `fence`, `water`, `wall`, `flowers`, `rock`, `lamp`,
`bench`, `stall`, `sign`, `barrel`, `well`, `counter`, `shelf`, `table`, `bed`, `plant`, `rug`, `statue`, `snowpine`,
`deadtree`, `autumntree`, `palm`, `boulder`, `cliff`, `ruin`, `torch`, `crystal`, `stalagmite`, `boat`, `reeds`, `wheat`,
`mushroom`, `stairs`, `darkness` (a pitch-black block over a passage), `thornbush`, `waterfall`, `divespot`, `coral` and
`bare` (nothing); `hedge`, `forest`, `wall`, `water`, `fence` and `cliff` are drawn as merged runs, so a long one costs a
few shapes.

Heights: each character of a `heights` row is the level of that tile's ground, `0` to `9`, then `a` to `z` (10 to 35),
then `A` to `Z` (36 to 61). A level is a quarter of a metre. A step may climb or drop one level; a step onto or off a
floor tile whose piece is `stairs` may climb or drop four, and a stairs tile is drawn as four steps climbing towards its
higher neighbour, so it stands halfway up its flight. Anything steeper can't be walked, and a trainer can't see past it.
Where open ground (floor, grass, an exit or a gate, not stairs or water) meets open ground one level higher, the
lower tile's corners that touch it, side-on or diagonally, rise to meet it, so every corner where tiles meet has one
height. Two corners up along one side make a slope, one or three a corner piece where a hillside bends, two opposite
corners a pinch, and all four lift the tile a level. Someone standing on a slope stands halfway up it.
Heights are the same across the world: the content check warns when an exit between two outdoor maps and the tile it
lands on are more than a level apart.

A `look` (`AreaLook`) holds, each optional with the default in brackets: `sky` ["9CC3E6"], `fogStart` [40] and `fogEnd`
[110] (metres), `fogColor` [the sky], `heightFog` [0, off; up to about 1], `sunColor` ["FFE6BE"], `sunHeight` [1, high
noon; 0.15 is a low evening sun], `skyAmbient` ["46566E"] and `groundAmbient` ["2A2418"], `exposure` [0.7],
`saturation` [1.35], `tint` ["FFF6EC"], `vignette` [0.18], `weather` (`rain`, `snow`, `leaves`, `steam`, `dust`, `mist`
or `motes`; none by default) with `weatherAmount` [0; 1 is a full shower], `wetness` [0], `dark` [false: a cave or a
deep wood, with the sky's light turned down, no sun shadows and a point light at every torch, crystal and mushroom],
`foliage` (leaf colours; the default greens if empty), `grass` (the tall grass's colour) and `water` ["3F7FC0"].

A character is `id`, `displayName`, `x`, `z`, `color`, `accent`, `hair`, `facing` (`north`, `east`, `south`, `west`) and
`dialogId`, plus any of:

- `challengeId`, `sightRange` and `afterDialogId`: a trainer. They battle once, when talked to or when the player walks
  into their line of sight, and say `afterDialogId` once beaten.
- `route`: a loop of tiles they walk, waiting when someone is in the way.
- `definitionId`: drawn as that definition instead of a person.
- `hideFlag`: gone once the progress has this flag.
- `showFlag`: there only while the progress has this flag (the rival of the player's school, `school:<id>`, or someone who comes once the story reaches them).
- `remembered` [false]: drawn pale, most of the way to the paper's white, as the memory vault's monsters are. Walking
  into one starts its challenge.

A tile map may also have `pickups`: bags lying on the ground, each `id` (unique in the map), `x`, `z`, `itemId` and
`count` [1]. Stepping onto one puts the items in the bag once and sets the flag `picked:<map>:<id>`.

A sign (`signs`: `x`, `z`, `text`, on a wall tile) with a `dialogId` opens that dialog when read, and its `text` is then
the hint, so a bed or a shelf can be used. `displays` are wall tiles (`x`, `z`, `room` [3]) where the player's keepsakes
stand on show, one small framed picture each, filled in the order the map lists them.

### MapExtras

Things added to one tile map by a file of their own, so a generator can place them without rewriting the map:
`mapPath` (the map), `pickups` (as above), `characters` (as above), and `ramps` and `ledges`, each a list of `x`, `z`.
A ramp or a ledge turns that tile into floor that needs the bike, drawn as a ramp of boards or a raised ledge. The
library folds them into the map when it is looked up.

### WorldMap

The field guide's journey map: `width` and `height` [2048, 1152] (the size of a background drawing for it), `townIcon`,
`routeIcon` and `caveIcon` [""] (the icon a visited place of that kind is drawn with; "" draws a plain mark), `pinIcon`
[""] (the you-are-here pin's drawing; "" draws a dot) and `places`, each an `areaId`, a `kind` ("town",
"cave" or [route]) and an `x`, `y` in pixels from the top left. Every outdoor area is placed once; rooms and buildings
aren't, and show as the town they open off. The routes between places come from the areas' exits.
`tools/lay-out-world-map.py <pack>` writes a first layout from the exits (an exit on an area's north edge puts its
neighbour to the north); after that the file is edited by hand, so rerunning it throws hand moves away. The German
pack's first region has been moved by hand.

### Challenge

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | The battle screen's title. |
| `opponentName` | text | Who or what the player is up against. |
| `ruleSetId` | text | The rule set that plays it. |
| `parameters` | anything | Read only by that rule set. |
| `badge` | text | Optional. The badge a win awards, such as a gym's. The game counts and lists the badges won. |

`monster-battle` reads `opponents` (a list of `definitionId`, `level`), `reward` (coins for a win), `wild` and
`lessonPages` (shown before the first turn). An opponent may be another speaker's self (a definition tagged `self`):
it also takes `words`, the actions it speaks in place of its learnset, and fights under the trainer's name ("Lisa's
Schatten"). The words it teaches when first beaten come from those words' topics. The German pack's trainers are all
selves (`schatten-muttersprachler`, `schatten-lernende`, `schatten-kind`, `schatten-amt`); a self definition is never
listed in the compendium.

`memory-recall` is the memory vault's battle (below): the player alone against one memory, typing its words (in a pack
with a self, the self stands on the player's side, and its health is never touched). It reads
`opponents` (one `definitionId` and its `words`), `keepsakes` and `currencyName` (what clearing it pays) and
`fokusMaximum`. Winning sets no flag.

`sequence` builds an ordered answer piece by piece. It reads `rounds` (each `pieces`, in order, plus `meaning` and
`why`), `joiner` [" "], `misses` [3], `rewardCoins` and `lessonPages`. Each turn shows the pieces still to place, at most
six, in a random order; a wrong pick costs a miss and places the right piece.

`sort` puts items into bins. It reads `bins` (at most six names), `items` (each `text`, `bin`, `meaning`, `why` and
`kind`), `count` (how many of the items one play uses, picked at random), `misses` [3], `coinsPerItem`, `rewardCoins`,
`lessonPages` and `sortsByMeaning` [false]. An item's `meaning` is shown only after the pick, right or wrong.
A sort by meaning has bins for what the items mean, such as food or animals, so a player must be able to place every
item from its meaning alone: the content check refuses an item with no `meaning`, one whose `kind` the pack's
`meaningSortKinds` doesn't allow (unless `meaningSortAlsoAllowed` names it), one the pack lists in
`meaningSortAmbiguous`, and one that goes in a different bin in another sort by meaning.

### Gate

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Its name. |
| `requirement` | Requirement | What must hold before its challenge can start. |
| `challengeId` | Challenge id | Winning it opens the gate. |
| `unlocksAreaId` | Area id [""] | The area it opens the way to. |
| `lockedDialogId` | Dialog id | Shown, followed by what is missing, while the requirement doesn't hold. |

### FieldSkill

Something the player can do out in the world once its requirement holds: cross water, light a dark passage, move a
boulder, fly. Tiles name it in their legend's `needs`.

| Field | Type | Meaning |
| --- | --- | --- |
| `displayName` | text | Its name, as the hints and messages show it. |
| `use` | text ["cross"] | `cross`: tiles that need it can be walked on while the requirement holds. `clear`: they block until the player uses it on them with E, then they are gone for good (`cleared:<area>:<x>:<z>`). `travel`: no tiles; the field key (F) offers its `destinations`. |
| `requirement` | Requirement | What must hold to use it; the missing lines show when the player can't. |
| `blockedLine` | text | What the player is told on walking into, or looking at, a tile they can't pass yet. |
| `usedLine` | text | The toast when it is used: on stepping onto its tiles, clearing one, or arriving somewhere. |
| `removesPiece` | bool [false] | Once one of its tiles can be passed (cleared, or the requirement holds), its scenery piece isn't drawn. |
| `ride` | bool [false] | On a tile that needs it, the player rides the first monster of their team instead of walking (swimming, diving). |
| `destinations` | list | A travel skill's places: `areaId`, `displayName`, `x` and `z` (the map's spawn tile when below 0). Only areas the player has been to are offered. |

### Requirement

A tree. Every node has a `kind` and an optional `description`, the line the gate shows while that node doesn't hold.

| `kind` | Fields | Holds when |
| --- | --- | --- |
| `all` | `children` | Every child holds. |
| `any` | `children` | At least one child holds. |
| `owns` | `definitionId` or `tag`, `atLeast` [1], optional `where` | At least `atLeast` distinct matching definitions are owned. |
| `knows` | `tag` (an action type, or "" for any), `atLeast`, optional `where` | The team has learned at least `atLeast` distinct actions. |
| `flag` | `flag` | The progress has the flag. |

`where` is `number` and `atLeast`: only instances whose per-instance number of that name is at least that much count. For
`knows` the number is per action, `<number>:<actionId>`; the German gym counts `mastery:<word>`, a word used right.

### Dialog

| Field | Type | Meaning |
| --- | --- | --- |
| `speaker` | text | Shown above the text. |
| `lines` | list of text | One page each. |
| `effects` | list | Run in order once the last page closes. |
| `onceFlag` | text [""] | Set after the effects run; once set, the dialog shows `repeatLines` and runs no effects. |
| `repeatLines` | list of text | What it says after `onceFlag` is set. |
| `talkWith` | Person id [""] | Makes the dialog a conversation with that person: how it goes changes how they feel, and once they are close enough they offer to help in fights. |
| `reply` | object | A question they ask in German after the last page: `prompt`, `choices` and `answer` (the right choice, from 0). Right brings them closer; wrong only a little. |
| `gift` | Item id [""] | Something they would like: when the player carries one, the dialog offers it by its name after the talk. |

Effects: `setFlag` (`flag`), `collect` (`definitionId`, `level`), `startChallenge` (`challengeId`), `heal` (the whole
team, and this spot becomes where the player wakes after losing), `giveItem` (`itemId`, `count`), `giveGarment` (`itemId`: a Garment, added to the wardrobe once), `giveCoins` (`count`),
`shop` (`itemIds` for sale, at `pricePercent` of their prices, 100 by default, rounded down but never below 1 coin unless it is 0), `team` (swap who travels with the player), `buy` (`count` coins for `label`, setting
`flag`; asked first, nothing runs when the player can't pay, and a dialog has at most one, with no `collect` or `startChallenge` beside it), `rest` (at home: the pack's health, Fassung for der Schatten,
comes back, the player sleeps until the next morning, and this spot becomes where the player wakes), `attendClass` (the
player joins the class going on here at their school, after a question, and a part of the day goes by; the game adds it
when the player talks to someone in class at their school), `spend` (an activity: `label`, `parts` of the day (0 takes
no time), `coins` and `needs`, an amount to fill for any of sleep, hunger, fun and social; asked first with what it
costs, paid as `buy` is, then the needs fill, the time goes by and a toast says `line`; with `withPerson`, a person id,
the time was spent with them and brings the two closer as a shared experience does), `keepsakes` (a page for each keepsake the player owns) and `introduce` (`introductionId`: opens that introduction, and its pages follow the dialog's own lines the first time).

### Introduction

One idea the game teaches once, and what it opens. A pack with none plays with everything open.

| Field | Type | Meaning |
| --- | --- | --- |
| `title` | text | The card's title, and its name in the toast. |
| `order` | number | Introductions are read in this order; each is unique. |
| `region` | number [1] | Where the pack means it to open, for the docs. |
| `speaker` | text | Who says the card. |
| `pages` | list of text | The card, one page each. |
| `opens` | list of text | Keys: `question:<kind>` (a kind of move question), `shape:<name>` (a minigame round, item or question that names it) and `feature:<name>` (a screen feature such as `bonus-word`). |
| `automatic` | yes or no [no] | Opens on its own when `opensWhen` holds, checked whenever the player is walking. Without it only an `introduce` effect opens it. |
| `opensWhen` | requirement | As a gate's. |

A key is closed while some introduction lists it and none listing it is open; a key nothing lists is open. Opening sets
the flag `introduced:<id>`.

### MemoryVault

The settings of a pack's memory vault, a dungeon the game builds itself, floor by floor, from the player's due review
words. One file, `vault/vault`. The game makes an area with the id `areaId` that no content file defines; an exit tile
anywhere may lead to it (`toX` and `toZ` are ignored: the player always starts in the floor's first room).

| Field | Type | Meaning |
| --- | --- | --- |
| `areaId`, `displayName` | text | The vault's area id (no Area may have it) and the name the HUD shows. |
| `exitAreaId`, `exitX`, `exitZ` | Area id, tiles | Where the way out of the first room leads. |
| `wordsPerFloor` | number [24] | How many due words one floor takes. |
| `wordsPerMemory`, `memoriesPerRoom` | number [3], [3] | The most words one memory holds, and the most memories in one room. |
| `restEvery` | number [3] | Every this many floors, one room is a rest room with a spring that refills the player's Fokus. |
| `paidPracticeFloors` | number [3] | Practice floors (no word due) a real day pays coins for, at half. Later ones pay none. |
| `keepsakesPerMemory`, `keepsakesPerBand` | number [10], [4] | A memory's keepsakes, the vault's own currency: the first, plus the second for each band of its words. Coins are never paid in the vault. |
| `currencyName` | text ["keepsakes"] | What the vault's currency is called. |
| `shopkeeper`, `shopLine` | text | Who keeps the shop in the vault's first room (none when empty), and what they say before it opens. |
| `offers` | list of `kind`, `id`, `level`, `price` | What the shop sells for keepsakes: an Item (`kind` "item"), a Definition joining at `level` (`kind` "monster") or a Garment (`kind` "garment"); a monster or a garment can be bought once. The shop lists them items first, then clothes, then monsters. A pack with a self may not offer monsters. |
| `ruleSetId` | text ["memory-recall"] | The rule set a memory's battle uses: `memory-recall`, the player alone, recalling the words. |
| `fokus` | number [10] | The player's Fokus on entering: a wrong answer costs one, the well and spring refill it, and at none the player wakes at the exit. |
| `wokeLine` | text | Shown on waking at the exit with no Fokus left. |
| `chestItemIds` | list of Item ids | One is picked for each floor's chest. No catch item in a pack with a self. |
| `stampRewards` | list of `stamps`, `itemId`, `count` | What reaching a stamp count gives. A stamp is given once a day, when no due word is left. No catch item in a pack with a self. |
| `archetypes` | list of `id`, `displayName`, `fieldId`, `firstFloor` [3], `every` [3], `teaches` [6], `keepsakes` [40], `greeting` | Archetypes of the deeper floors. On floor `firstFloor` of a visit and every `every`th after it, while the FieldLexicon `fieldId` (its `teacher` "archetype") has phrases the player hasn't collected, the archetype stands by the stairs with the next `teaches`; its battle (`memory-recall` with `teaching`) shows them and asks them back, and beaten it pays `keepsakes` and the player keeps them. |
| `looks` | list | A floor's look by the topic most of its words belong to: `topic`, `wallColor`, `floorColor`, `decoration` (a piece), `decorationColor`, `rugColor` and `look` (an AreaLook). |
| `defaultLook` | as one of `looks` | The look for a topic `looks` doesn't name. |
| `lights` | list of `piece`, `pieceColor`, `tint`, `exposure` | One is picked for each floor: the light piece and how it changes the look. |
| `entryLine`, `practiceLine`, `tomorrowLine` | text | Shown on arriving on a floor (`{floor}`, `{words}`), on a practice floor, and how many words are due tomorrow (`{count}`). |
| `wellLine`, `wellUsedLine`, `restLine`, `stampLine` | text | The first room's well (refills Fokus once a visit), once used, the rest room's spring, and a new stamp (`{stamps}`). |

### RoomTemplate

A room of the memory vault, in `vault/rooms/`: `rows`, a square of an odd size of at least 5 with one symbol per tile,
inside the room's walls. `.` is floor, `o` the floor look's decoration, `l` the floor's light, `r` rug, `m` a spot for
a memory, `c` the chest's spot and `s` the room's own (the well, the spring or the stairs down). The middle row and
column hold only `.` and `r`, because the doors open there. Each template needs a `c`, an `s` and at least
`memoriesPerRoom` `m`s. The game turns and mirrors a template at random.

## The rules contract

A rule set is Nyx code that implements `RuleSet` (`rules/rule-set.nyx`) and is listed in `rules/rule-sets.nyx` under the
id content names. It never draws anything and never touches the progress directly.

| Call | Given | Returns |
| --- | --- | --- |
| `Id()` | | The id challenges name. |
| `Begin(challenge, progress, library)` | The challenge, what the player owns, all the pack's content | A session. |
| `AvailableActions(session)` | The session | This turn's choices, each an `id` and a `label`, and optionally a `tag` (a topic chip), a `note` (a small badge such as "Lv 2") and a `kind` ("back" for the way out of a submenu, which Esc presses; "bonus"; or "fight", "bag", "team" and "run" for a main menu's coloured buttons; "typed" for an answer the player types on the keyboard or the on-screen keyboard, which reaches `Apply` with what was typed in `typed`). Empty once finished. |
| `Apply(session, choice, library)` | The session and one choice | An outcome. |

A session (`BattleSession`, extended by the rule set with its own state) fills these for the battle screen: `title`,
`opponentName`, `introPages`, `playerLine` and `opponentLine`, `playerHealth` and `opponentHealth` (0 to 1, for the
bars), the health cards' parts (`playerCardName`, `playerCardBadge`, `playerCardTag` and `playerCardHealth`, the same for
the opponent, `cardMeterLabel`, and `playerCardExperience`, 0 to 1 for the player's XP bar or below 0 for none; a rule set that leaves a card's name empty gets its line there, and a minigame can
call `ShowTally` to count down what is left and the misses still allowed), `playerDefinitionId` and `opponentDefinitionId` (who stands in the arena), `prompt` and `promptDetail`,
`expectedChoice` (the index of the best choice, or -1; only tests and the debug window read it), `expectedTyped` (the
answer a perfect player types, or ""), `finished` and `won`.

A minigame with no fighting in it is played at the study table instead of the arena. `ShowTally` sets `scene` to
"table" and fills the tally as numbers (`tallyDone`, `tallyTotal`, `tallyMissesLeft` and `tallyMissesAllowed`), which
the table screen draws as pips. A rule set that builds something piece by piece fills `placedPieces` (the pieces put down
this round) and `completedPieces` (a round just finished, shown in gold while its messages are read).

An outcome lists `messages`, `updatedInstances` (the team's instances as the battle left them), `caught` (definitions to
add at a level and health), `coinsDelta`, `itemChanges` (`itemId`, `delta`), `collectDefinitionIds`, `setFlags`,
`finished`, `won` and `defeated` (the whole team fainted: the player wakes at the last place they healed), and for word
rule sets `landedWords`, `collectWordIds` with the `collectWordSource` they are recorded as from, and `seenWordIds` (words
met and not understood). The game
applies these to the progress, sets `won:<challenge>` on a win against a trainer, opens any gate whose challenge it
was, and on the first win of a challenge with a `badge` says so in the battle text and with a toast back in the world.

The `conversation` rule set (`rules/conversation.nyx`, D-491) is a talk with a person instead of a fight
(`conversation-design.md`). Its parameters: `speaker` ("learner", "native", "official" or "shadow": at most 1,
2, 3 or 3 unknown words a sentence, or `unknownWords` to say), `exchanges` (each with `lines`, what the player may say:
`german`, `english` and `fits`, false for a line that falls flat; and `answers`, what the other person may say: `german`,
`english` and `simpler`, said again on "Wie bitte?"), `distractors` (wrong meanings by word id), `fassung` (wrong meanings
allowed, 4), `repairs` (times the player may ask again, 2), `introPages` and `rewardCoins`. A word of an answer is a
Leerstelle when the pack's WordForms table names it and the player hasn't collected it; the answer used is the one with
the most Leerstellen that doesn't pass the speaker's number. An exchange with no `lines` goes straight to the answer;
when that has no Leerstelle either, the player reads it and goes on. A word whose English meaning is written the same as the German ("in")
is never a Leerstelle. Both conversation rule sets set `scene` "conversation": the battle screen shows `opponentSaid`, what
the other person said last, in a speech bubble, the word asked about in [brackets] highlighted (D-504).

The `topic-talk` rule set (`rules/topic-talk.nyx`, D-494) is a conversation with no script: the other person brings a
topic, the player picks a move and fills its gap with one of their own collected words, and the other person answers
what was said. Its parameters are the conversation rule set's (`speaker`, `unknownWords`, `distractors`, `fassung`,
`repairs`, `introPages`, `rewardCoins`) plus `topics` (ConversationTopic ids, in the order they come up) and `turns` (the
most moves the player makes before the other person says goodbye, 12). Fassung, repair and the outcome are as in the
conversation rule set. All its lines are written by hand; nothing is generated while playing. `english` (true) offers
"In English: ..." on every turn of moves, the first move said in English: it always works and costs no Fassung, but
puts no phrase in the phrasebook, lands no word and brings the other person less close (`BattleOutcome.englishShare`,
D-597); a class talk at a German-only school sets it false.

Which line the other person says (`rules/talk-level.nyx`, D-595): among the lines that fit, those with at most
`unknownWords` words the player hasn't collected; of those, the one with the most words whose memory cards are due (today
or come round in game), then the most unknown words up to that number, then the one whose unknown word the next class
teaches (then its unit). Write several `opening` lines and several lines per `after`, with different words, so there is
something to choose from. Moves whose `phrase` is due are offered first. Understanding a line is the review of every due
word in it. The line's English shows under it only while any of its words is still learning (not yet past the 3-day
review), or is one the player has only just worked out or hasn't got; the same rule decides whether a move shows its
English (D-596).

A ConversationTopic (the German pack keeps them in `topics/`) has `opening` (lines the other person may open the topic
with), `lines` and `moves`. A line has `german`, `english`, `simpler` (said again on "Wie bitte?"), `move` (the id of the
move it makes, "" when it asks for nothing), `after` (the player's move it answers) and `words` (word ids: the line is
said only when the player's word was one of them, and is preferred over a line without `words`). `{word}` in a line is
the player's word. A move has `id`, `german` and `english` (with `{word}` for the gap), `after` (the other person's
moves it may follow; any when empty), `slotTopic` and `slotKind` (which collected words fill the gap: up to four, of
that topic and kind, as tiles; a move with a gap and no fitting words isn't offered), `end` (a goodbye that ends the
talk, won) and `phrase` (the Phrase it says: saying it puts the phrase in the player's phrasebook, as "Wie bitte?" puts
`wie-bitte` in, D-512). When nothing answers the player's move, or the other person's line asks for nothing, the next topic opens;
when none is left, the talk ends won.

A move check (`rules/move-check.nyx`, listed in `rules/move-checks.nyx`) gives `monster-battle` a `MoveQuestion` before
an action lands (`Attack`) and before the opponent's lands (`Defence`), a page explaining an action (`Lesson`) and a page
for an evolution (`Evolved`). A right answer to `Attack` lands the action and adds 1 to the instance's
`mastery:<actionId>`; a wrong one misses. A right answer to `Defence` halves the damage.

Each `MoveQuestion` has a `tier` from 1. `Attack` is told the highest tier it may ask (`opened`: the higher of the
monster's `stage` and the action's own level on that instance, 2 at a mastery of 3 and 3 at 8) and whether to ask the
hardest it has (`hardest`, for the turn's featured action). A landed action does 30% more damage per tier above 1, half
as much again when it was featured, and ×0.6 when it is the same action as the instance's last.

## Progress and saves

The game saves one JSON file per slot (`lexifera-<pack>.json`) holding a type name, a save format version (8) and the
value. A save from a newer game, or from before version 2, starts a new game; versions 2 and 3 load, and after any
load every owned monster counts as seen and caught and every word it has learned as met. The value is:

| Field | Meaning |
| --- | --- |
| `saveFormatVersion` | The same number as the file's `formatVersion`, kept in the value too. |
| `packId` | The pack it belongs to. A save is never loaded into another pack. |
| `instances` | Each owned instance: `id`, `definitionId`, `level`, `experience`, `health`, `knownActionIds` (the up to four moves it fights with), `acquiredBy` and `numbers`. |
| `party` | The instance ids that travel with the player, at most six. |
| `coins`, `items` | Money and the bag. |
| `flags` | Every flag set. |
| `seen` | Definitions met. |
| `caught` | Definitions ever owned, kept when one evolves. Missing before version 4. |
| `seenWords` | Actions the player has met, each with the area it was first met in (`"essen": "feldweg"`, or `""` when that isn't known). Before version 4 it was a list of action ids, read with no area. |
| `currentAreaId`, `tileX`, `tileZ` | Where the player stands. |
| `healAreaId`, `healX`, `healZ` | Where the player wakes after losing. |
| `unlockedAreaIds` | Areas opened by gates. |
| `settings` | Text settings the player chose. |
| `collectedWords`, `wordLandings` | The lexicon words collected, in order, and how often each was landed (version 5). |
| `wordReviewDue`, `wordReviewStep` | When each mastered word comes back for review, and its step in the gaps of 1, 3, 7, 14 and 30 days (version 5). |
| `wordReviewLapsed` | Due words missed in the memory vault: each dropped a step and stays due until it is landed again (version 6). |
| `memoryStamps`, `lastStampDay` | The memory calendar's stamps and the day the last one was given (version 6). |
| `vaultVisits` | How often the player has gone down into the memory vault (version 6). |
| `practiceDay`, `practiceFloorsPaid` | The day of the last paid practice floor and how many that day has paid (version 6). |
| `keepsakes` | The memory vault's own currency (version 7; an older save reads 0). |
| `wardrobe` | The clothes owned, in the order they came, each an object with `id` and `from` (`start`, `vault`, `job:<id>` or `gift:<dialog id>`) (version 8). An older save gets the pack's starter clothes. |
| `collectedPhrases` | The phrasebook: the phrases said, in order, each an object with `id` and `from` (`conversation:<challenge id>`) (version 14; an older save reads none). |
| `outfit` | What is worn: slot to garment id (version 8). An older save wears the `wornAtStart` pieces. |

Content never writes a save. A save whose `packId` isn't the pack being played is ignored.

## Fields a pack adds

Any file may carry fields the contract doesn't name. They are baked with the rest, and the game keeps each file's whole
value (`Definition.source`, `ContentLibrary.Raw`) so a rule set can read them. A pack's added fields, and what reads
them, belong in the pack's own notes; the German pack's are in `archive/german-pack-extensions.md`.

When a field turns out to be needed by more than one pack, it moves into this contract. `description` on definitions and
requirements, `expectedChoice` on sessions, the `library` argument to `Begin` and `Apply`, and later levels, learnsets,
items, the type chart and the move check all moved in this way while the German pack was written.

## What the contract leaves out on purpose

- What any tag means, or what an action's own fields mean. Those belong to rule sets and move checks.
- How a challenge is won. A rule set decides.
- How things look beyond a few named shapes, pieces, colours and an optional mesh.
- Anything about language, numbers of players or time.
