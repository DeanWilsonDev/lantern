# Onboarding: teach before you test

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

## The rules

1. **Teach before you test.** No question asks for something the game hasn't shown. A word is shown (German, English,
   and its article) the first time it is used, before it is asked.
2. **One new thing at a time.** Each new idea is one short card of two or three pages, given by a person in the world at
   the moment it matters, and kept in the field guide to read again.
3. **Recognise, then produce.** First what a German word means, then which German word means an English one, then its
   article, then its ending, then the word in a sentence, then building the sentence.
4. **Scaffolds fade.** Early questions carry a hint ("you met it as der Apfel"). The hint goes once that word reaches
   word level 2, so the player is weaned off it word by word.
5. **Games come in when their idea has been taught.** A minigame appears in the world only once the idea it practises
   has been introduced. Going back to an earlier area finds new people to play with.
6. **The schedule is data.** Question kinds, minigames and screen features are all opened by the same pack file, so a
   new minigame is one more entry in it.

## The mechanism (content-neutral)

### Introductions

A pack can have an `introductions.calamus` file: an ordered list of introductions. Each one has

| Field | What it is |
| --- | --- |
| `id` | `meaning`, `articles`, `word-quiz`, `choose-four-words`, ... |
| `title` | The card's title, also its line in the field guide |
| `speaker` | Who gives the card (a person in the world, or "" for the field guide itself) |
| `pages` | Two or three short pages |
| `opens` | What it opens: `question:<kind>`, `game:<kind>` and `feature:<name>` keys |
| `opensWhen` | Optional: a requirement (the same tree gates use: flag, owns, knows) that opens it on its own |
| `region` | The region it belongs to, for the content check and the docs |

An introduction is open once the progress has the flag `introduced:<id>`. It opens in one of three ways:

- a dialog effect `introduce` with the introduction's id (a teacher teaches it);
- its `opensWhen` holds, checked when an area is entered, a battle or table ends, or a monster levels up;
- a challenge that names it in `introduces` opens it when won (a school lesson).

When an introduction opens, its card shows as dialog pages, and a toast says what is new ("New: der, die, das").

A pack with no introductions has everything open, so the example pack plays as before.

### What reads the schedule

- **The move check.** Every `MoveQuestion` gets a `kind` (`meaning`, `translate`, `article`, `conjugate`,
  `adjective-gap`, `example`, `plural`, `accusative`, ...). The battle passes the set of open kinds to the check, which
  only asks open kinds. `meaning` is always open, so every word can always be asked something. A word's tier still
  rises with its level and the monster's stage, but a tier's questions are asked only once their kind is open.
- **The opponent's move.** `opponent-word` asks what the opponent's word means. `sentence-meaning` (the whole example
  sentence) opens later.
- **Verb subjects.** `conjugate` asks ich, du and er/sie/es. `conjugate-plural` adds wir, ihr and sie.
- **People in the world.** A map character can name an `introductionId`: until that introduction is open they aren't
  there. Hosts of minigames, German-only wanderers and sparring partners use it.
- **Features.** The game asks whether `feature:<name>` is open before it offers a key: choosing four words (W), the
  compendium (C), the items in battle, running, the map. A closed feature's key does nothing and isn't in the hints.
- **Hints.** The move check adds the hint line to a question while the word is below word level 2 and the
  introduction `hints-fade` isn't past.
- **The content check.** Every key named anywhere exists in the schedule; every question kind the pack's words use has
  an introduction; every introduction's region is no later than the first area its people stand in.

### The field guide

A page in the field guide lists every open introduction by title, newest first, and opens its card again.

## The schedule

Region 1 is A1.1: from nothing to simple sentences. Regions 2 and 3 take the rest of what region 1 holds today.

### Region 1, area by area

| Area | Introduced | Who | What it opens |
| --- | --- | --- | --- |
| Ahornbach, home | Hallo | Mama | (greeting card only) |
| Ahornbach, lab | Words are moves | Frau Linde | `question:meaning`, `question:opponent-word`; the starter choice |
| Ahornbach, lab | First battle | Frau Linde | a practice battle against her own monster, level 2, that can't be lost |
| Ahornbach | Greetings | Herr Ahorn | the greetings lesson at the village gate (as now) |
| Feldweg, first steps | Say it in German | Jonas | `question:translate` |
| Feldweg, first wild monster | Catching | (field guide) | `feature:catching`, the Bag in battle |
| Feldweg, second monster caught | Your team | (field guide) | `feature:team` (Tab) |
| Feldweg | Word quiz | Sammlerin Ute | `game:word-quiz` (meaning and translate only) |
| Lindenstadt, school | der, die, das | Herr Becker | `question:article`, `game:article-sort` |
| Lindenstadt, school | sein and haben | Frau Ilse | `game:sein-haben` |
| Lindenstadt, school | Verb endings | Herr Kraus | `question:conjugate` (ich, du, er) |
| Lindenstadt, inn | Sparring | Wirtin | `feature:sparring`, `feature:storage` |
| Lindenstadt, first monster with five words | Choose four words | (field guide) | `feature:choose-four-words` (W) |
| Lindenstadt | Your word book | Forscherin Bea | `feature:compendium` (C), word colours in text |
| Wiesenpfad | Words in sentences | Oma Rosi | `question:example`, `question:adjective-gap` |
| Wiesenpfad | Sort by meaning | Rätselonkel Gerd | `game:topic-sort` |
| Wiesenpfad | Build a sentence | Tante Hilde | `game:satzbau` (subject, verb, the rest) |
| Wiesenpfad | Topics | Angler Udo | `feature:type-matchups` (strong and weak shown on moves) |
| Dunkelwald | Their whole sentence | Förster Holm | `question:sentence-meaning` |
| Dunkelwald | Bonus word and word levels | Studentin Nora | `feature:bonus-word`, `feature:word-levels` |
| Dunkelwald, first effect adjective | Words that don't hit | (field guide) | `feature:word-effects` |
| Dunkelwald | People who speak only German | Waldfee Lina | `game:german-only` (the wanderers of region 1 appear) |
| Steinburg | Verb second | Schreiberin Lore | `game:satzbau-verb-second` |
| Steinburg, shop | Shopping in German | Kassierer Kai | `game:shop-satzbau` |
| Steinburg, gym | Field skills | Gärtnerin Rosa | `feature:field-skills` (as now) |
| Steinburg, after the gym | Opposites | (Lindenstadt's opposites host appears) | `game:opposites` |

By the gym, a player has answered meaning and translation for every word, articles and the singular endings for every
noun and verb, filled words into simple sentences, built subject-verb sentences and verb-second ones, and understood
whole opponent sentences. The gym asks for those and nothing else.

**Region 1's sentence tables are rewritten to match:** Feldweg has none. Wiesenpfad's are subject, verb, object with
words the starters and route monsters know (`Ich esse Brot`, `Der Hund ist klein`), no accusative change. Dunkelwald
adds `nicht` and yes-no questions. Steinburg adds a time word first (`Heute spielt Mia`).

**Region 1's word quizzes** ask only meaning and translation of words the player can have met by then.

### Region 2: A1.2

| Introduced | Who | Opens |
| --- | --- | --- |
| Plural | Uferweg's plural sorter | `question:plural`, `game:plural-sort` |
| wir, ihr, sie | (on reaching Bergpass) | `question:conjugate-plural` |
| Numbers and prices | Quellbad | `game:numbers` |
| The body | Quellbad | `game:body-sort`, `game:doctor-satzbau` |
| Accusative | Nadelstadt school | `question:accusative`, `question:kein` |
| my, your | Nadelstadt school | `question:possessive` |
| Perfekt | Nadelstadt school | `question:perfekt`, `question:helper`, `game:helper-sort` |
| Family, clothes, colours | Nadelstadt | `game:family`, `game:clothes-sort`, `game:colours` |
| Café | Nadelstadt café | `game:cafe-satzbau` |
| Evolution | (when it first happens) | the evolution page (as now) |
| The bike | (when it is got) | `feature:bike` |

### Region 3: A2.1

| Introduced | Who | Opens |
| --- | --- | --- |
| Separable verbs | Nebelmoor | `question:separable`, `game:separable-sort` |
| Dative | Uhrenberg academy | `question:dative`, `game:case-sort` |
| Modal verbs | Uhrenberg academy | `question:modal`, `question:modal-form` |
| Adjective endings | Uhrenberg academy | `question:ending-der`, `question:ending-ein` |
| Comparing | (on reaching Sonnenfeld) | `question:comparative`, `question:superlative`, `question:opposite` |
| Commands | (on reaching Mühlental) | `question:imperative` |
| weil | Uhrenberg academy | `game:weil-satzbau` |
| Time and days | Uhrenberg station | `game:time` |

Regions 4 and later keep what they have; every minigame there names an introduction from regions 1 to 3, or a new one
of its own when it practises something new. A new minigame is a new introduction plus the people who host it.

## Choices made provisionally

- **Hidden until introduced.** A minigame's host isn't in the world until their game is introduced, rather than
  standing there and saying "come back later". The first region feels calm, and going back finds new people.
- **Hints fade at word level 2**, per word, not by region.
- **The practice battle can't be lost**: the player's monster can't fall below 1 health in it.
- **English stays the language of instructions in region 1.** German is always glossed there, as it is today.

## Order of work

1. This plan and the cards (lantern board, epic `collector-onboarding-teach-before-you-test`).
2. The mechanism: introductions in the contract, the `introduce` effect, open-kind gating in the move check, characters
   and features gated, the content check and tests. The German pack gets an empty schedule, so nothing changes yet.
3. Region 1: the schedule file, Frau Linde's short talk, the practice battle, the hosts tagged, the sentence tables and
   quizzes rewritten, the fading hints. Screenshots of the first hour.
4. The field guide's page of introductions.
5. Regions 2 and 3: tag their hosts and question kinds as above.
