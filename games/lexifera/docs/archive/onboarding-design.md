# Onboarding: teach before you test

> **Archived 2026-12-06 (D-573): superseded.** The introductions schedule and the minigames per region gave way to the home town's routine: English talks that teach the talk, and German from the bedroom desk (D-520, D-541, D-543). Read `../home-town-routine-design.md`. See `../design-audit-2026-12-06.md`.

Dean (2026-12-04): the game dumps a lot of information at the start and offers a large variety of minigames in the
first region. Spread the mechanics and their explanations over the first few regions. Region 1 should be very
hand-holding. Assume the player knows no German at all: introduce words, grammar and ideas slowly, so they can answer
correctly from the very start, and by the end of region 1 they answer simple German sentences. More minigames are
coming, so each minigame and mechanic needs a way to be introduced in a chosen region. That has to be data, not
one-off code.

This note is the plan: what goes wrong today, the rules the new onboarding follows, the mechanism, and the schedule of
what is introduced where.

## What goes wrong today

- **Frau Linde's first talk is eleven pages**: word moves, articles, endings, adjectives, six topics, level ups, choosing
  four words with W, harder words, effect adjectives, word levels, practice experience and word masters. All of it
  comes before the player has a monster.
- **The first battle asks what nobody has taught.** A noun asks for its article (der, die or das), a verb for its
  ending for a random subject (ich, du, er, wir, ihr or sie), and an adjective for a German sentence it fits. The
  opponent's word is a whole German sentence to translate. The school that teaches articles and endings is in the
  second town.
- **Harder questions open after three right answers.** A word's own level opens tier 2 (plural, accusative, possessive)
  once it has been landed three times, so plural and accusative questions show up on the first route.
- **The first route holds almost every kind of game**: nine trainers, a harvest sort, a word quiz, a sort by meaning, a
  sentence-building table and a German-only wanderer. Its sentence table starts with accusative (`Ich sehe einen
  Vogel`), verb-second (`Heute gehen wir ...`) and a question.
- **Lindenstadt adds the rest**: an article sort, an opposites quiz, a second word quiz and topic sort, a second
  sentence table, a shop sentence table, sparring at the inn and another German-only wanderer, all open at once.

Dean, later the same day: players have little reason to come back to region 1 once an idea has been introduced, so
keep every idea simple at the start and repurpose the minigames that don't fit, at least in the first region or two.
By Dunkelwald the player has met the last A1.1 idea. After that, each new grammar structure brings a new shape to the
minigames, in later regions, until the player builds whole German sentences.

## The rules

1. **Teach before you test.** No question asks for something the game hasn't shown. A word is shown (German, English,
   and its article) the first time it is used, before it is asked.
2. **One new thing at a time.** Each new idea is one short card of two or three pages, given by a person in the world at
   the moment it matters, and kept in the field guide to read again.
3. **Recognise, then produce.** First what a German word means, then which German word means an English one, then its
   article, then its ending, then the word in a sentence, then building the sentence.
4. **Scaffolds fade.** A word's first questions carry a hint. The first time it is used, the hint shows the answer
   ("Apfel means the apple"); until its word level reaches 2, the hint gives the rule ("with du, the verb ends in
   -st"); after that, none.
5. **Minigames have shapes, and a shape comes with its idea.** Every minigame is a family of shapes: the sentence table
   builds `Ich esse Brot` before `Heute esse ich Brot` before `Ich habe Brot gegessen`. A round of a shape that hasn't
   been introduced is never played. Region 1's minigames all play their simplest shapes, so nothing there has to wait
   for a return visit; later regions bring new shapes of the same games as their grammar is taught.
6. **A1.1 ends at Dunkelwald.** Ahornbach to Dunkelwald introduce every A1.1 idea; Steinburg and its gym practise them
   and add nothing new.
7. **The schedule is data.** Question kinds, minigame shapes and screen features are all opened by the same pack files,
   so a new minigame, or a new shape of one, is one more introduction.

## The mechanism (content-neutral)

### Introductions

A pack can have files of type `Introduction`, one per introduction, played in `order`. Each one has

| Field | What it is |
| --- | --- |
| `id` | `meaning`, `articles`, `satzbau-verb-second`, `choose-four-words`, ... |
| `title` | The card's title, also its line in the field guide |
| `speaker` | Who gives the card (a person in the world, or "" for the field guide itself) |
| `pages` | Two or three short pages |
| `opens` | What it opens: `question:<kind>`, `shape:<shape>` and `feature:<name>` keys |
| `automatic`, `opensWhen` | It opens on its own once this requirement (the tree gates use: flag, owns, knows) holds |
| `region` | The region it belongs to, for the content check and the docs |

An introduction is open once the progress has the flag `introduced:<id>`. A dialog effect `introduce` opens it (a
teacher's own lines taught it), or the game opens it when `opensWhen` holds, checked whenever the player is back to
walking; then its card shows. A key no introduction lists is always open, so a pack with no introductions, like the
example pack, plays as before. A save from before the schedule opens every introduction when it loads, so nothing a
player already had goes away.

### What reads the schedule

- **The move check.** Every `MoveQuestion` gets a `kind` (`meaning`, `translate`, `article`, `conjugate`,
  `adjective-gap`, `example`, `plural`, `accusative`, ...). The battle passes the closed kinds to the check, which never
  asks them. `meaning` is always open, so every word can always be asked something. A word's tier still rises with its
  level and the monster's stage, but a tier's questions are asked only once their kind is open.
- **The opponent's move.** `opponent-word` asks what the opponent's word means; `sentence-meaning` (its whole example
  sentence) opens later.
- **Verb subjects.** `conjugate` asks ich, du and er/sie/es; `conjugate-plural` adds wir, ihr and sie.
- **Minigames.** Every round of a sentence table, every item of a sort and every question of a quiz can name its
  `shape`. A table, sort or quiz plays only the rounds whose shape is open, and says "come back when you know more"
  only if none is. Region 1's are written so that all their rounds are open when the player gets there.
- **Features.** The game asks whether `feature:<name>` is open before it offers something: choosing four words (W),
  the bonus word, the field guide's compendium.
- **The content check.** Every key named anywhere exists in the schedule; every question kind the pack's words use has
  an introduction; and every minigame in region 1 has all its rounds open by the area it stands in.

### The field guide

A page in the field guide, the Notes, lists every open introduction by title under its region, the latest first, shows
the card under the cursor in full, and shows it again in the dialog box on Enter (D-438).

## The schedule

The tables use the places' German names. In the game the English land's places have English names (D-442): Ahornbach
is Maplebrook, the Feldweg Field Lane, Lindenstadt Lindentown, the Wiesenpfad Meadow Path and the Dunkelwald Darkwood,
and in Maplebrook Mama is Mum, Herr Ahorn Mr Maple and Frau Linde Mrs Linden.

### Region 1: A1.1, from nothing to simple sentences

Every A1.1 idea is introduced by the end of Dunkelwald. Each area's minigames use only what is open when the player
arrives, so they are played on the way through, not saved for later.

| Area | Introduced (who) | Opens | The area's minigames play |
| --- | --- | --- | --- |
| Ahornbach | Hallo (Mama); Words are moves (Frau Linde); Greetings (Herr Ahorn) | `question:meaning`, `question:opponent-word`; a practice battle that can't be lost | the greetings quiz |
| Feldweg | Say it in German (Jonas); Catching (first wild monster); Your team (second monster) | `question:translate`, `shape:quiz-meaning`, `shape:sort-meaning`, `feature:team` | a word quiz of meanings, the harvest and topic sorts with pictures-in-words (Apfel, Hund, Baum); no sentence table yet |
| Lindenstadt | der, die, das (Herr Becker); ich bin, du bist, ich habe (Frau Ilse); ich, du, er endings (Herr Kraus); Choose four words (first monster with five words) | `question:article`, `question:conjugate`, `shape:sort-article`, `shape:quiz-sein-haben`, `feature:choose-four-words` | the article sort, a word quiz of meanings and articles, a sentence table of three-word sentences (`Ich bin Mia`, `Das ist Brot`) |
| Wiesenpfad | Words in sentences (Oma Rosi); Building a sentence (Tante Hilde); nicht (Angler Udo) | `question:example`, `question:adjective-gap`, `shape:satzbau-svo`, `shape:satzbau-nicht`, `feature:bonus-word` | sentence tables of subject, verb and the rest (`Der Hund ist klein`, `Ich schwimme nicht`), quizzes with adjectives in sentences |
| Dunkelwald | Their whole sentence (Förster Holm); Asking (Studentin Nora): yes-no questions and wer, was, wo; Words that don't hit (first effect adjective) | `question:sentence-meaning`, `shape:satzbau-question`, `feature:word-effects`, `feature:word-levels` | everything above, and sentence tables with questions (`Ist der Wald dunkel?`, `Wo ist der Hund?`) |
| Steinburg | nothing new | | every A1.1 shape mixed; the gym asks for them |

By the gym a player has answered meaning and translation for every word, articles and the singular endings for every
noun and verb, filled words into simple sentences, built subject-verb sentences, negated them with nicht, asked yes-no
and W-questions, and understood whole opponent sentences.

What moves out of region 1, because it isn't A1.1:

- Accusative (`einen Vogel`), verb-second after a time word (`Heute gehen wir`), plurals and possessives: region 2.
- The opposites quiz in Lindenstadt: its shape (`shape:quiz-opposites`) opens in region 3 with comparing.
- The shop's shopping table: its region 1 rounds become `Ich möchte Brot` and `Das ist Tee`; prices and accusative
  rounds open in region 2.
- German-only wanderers stay: they are meant not to be understood yet (D-329).

### Later regions: new shapes as the grammar grows

Each grammar lesson opens its question kinds and a new shape of the minigames that already exist, so the same games grow
with the player until they build whole sentences.

| Region | Grammar introduced | New question kinds | New minigame shapes |
| --- | --- | --- | --- |
| 2, A1.2 | wir, ihr, sie; plural; accusative and kein; my and your; verb second after a time or place | `conjugate-plural`, `plural`, `accusative`, `kein`, `possessive` | `sort-plural`, `satzbau-verb-second`, `satzbau-accusative`, `quiz-numbers`, `quiz-prices`, shop rounds with einen and prices |
| 3, A2.1 | Perfekt; separable verbs; dative; modal verbs; adjective endings; comparing; commands | `perfekt`, `helper`, `separable`, `dative`, `modal`, `modal-form`, `ending-der`, `ending-ein`, `comparative`, `superlative`, `opposite`, `imperative` | `sort-helper`, `sort-separable`, `sort-case`, `satzbau-perfekt`, `satzbau-modal`, `satzbau-separable`, `quiz-opposites`, `quiz-time` |
| 4, A2.2 | relative clauses; zu with an infinitive; wo or wohin; wann, wie, wo | | `satzbau-relative`, `satzbau-zu`, `sort-wo-wohin`, `satzbau-wechsel`, `satzbau-tekamolo` |
| 5, B1.1 | Genitiv, Passiv, Konjunktiv II, relative clauses, um ... zu | | `satzbau-relative`, `satzbau-passive`, ... (region 5's lessons) |
| 6 onward | as each region's lessons teach | | each region's sentence tables name the shape of their lesson |

Regions 4 onward already teach their grammar in their own lessons; the work there is to name the shape on each round,
so a shape is never played before its lesson.

Built for regions 2 to 4 (D-437): every round and grammar sort there names its shape. Verb-last clauses (weil, dass,
wenn, `satzbau-subordinate`) open with the Nadelstadt badge, at the start of region 3, because region 3's route tables
are made of them; `sort-helper`, `sort-separable` and `sort-case` open with the Perfekt, separable verbs and the Dativ.
The four route tables on the way to Nadelstadt got three easy rounds each, so they have something open when the player
passes. `german_round_shapes.py --arrival` (project files, `collector/tools`) lists what each table has open on arrival.

## Choices made provisionally

- **Every minigame host stands in the world from the start**, playing only open shapes: a returning player knows region
  1's words already, so no word practice is held back for a return visit. What rewards going back stays as it is: places
  behind field-skill words (cut, swim, ...) and the German-only wanderers, who make sense once the player knows more.
- **Hints fade at word level 2**, per word, not by region.
- **The practice battle can't be lost**: the player's monster can't fall below 1 health in it.
- **English stays the language of instructions in region 1.** German is always glossed there, as it is today.

## Order of work

1. This plan and the cards (lantern board, epic `collector-onboarding-teach-before-you-test`).
2. The mechanism: introductions in the contract, the `introduce` effect, closed question kinds in the move check, shapes
   in sentence tables, sorts and quizzes, features gated, older saves opening everything, the content check and tests.
3. Region 1: the introductions, Frau Linde's short talk, the practice battle, every region 1 minigame rewritten to its
   simple shapes, the fading hints. Screenshots of the first hour.
4. The field guide's page of introductions.
5. Regions 2 and 3: their lessons open the shapes above, and their minigames' rounds are tagged.
6. Regions 4 onward: tag every round with the shape of the lesson that teaches it.
