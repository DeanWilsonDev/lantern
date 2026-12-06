# German pack, take two: a first-gym world where words are moves

> **Archived 2026-12-06 (D-573): superseded.** The monster adventure (words as moves, the road to the first gym) is no longer the game. Read `../home-town-routine-design.md`, `../conversation-design.md` and `../deutschland-loop-design.md`. See `../design-audit-2026-12-06.md`.

Dean (2026-12-02, after the first slice): the slice was a step back in look and far too small. He asked for:

- a world on the scale of a classic monster game's first gym, but much denser;
- a lively world, because there is so much to learn before that first gym;
- words as moves: you collect monsters, and each one can learn certain words;
- a healthy mix of verbs, nouns and adjectives on each monster, and each monster's type is a topic;
- levelling up teaches a monster new words, which pushes you to catch more monsters and train them all, until together
  they know enough words to carry you through the first gym.

This note is the plan. Everything stays content-neutral in the code: monsters, topics, words, levels and lessons are pack
data, and what is German lives in the German pack and its rule set.

## The loop

1. You get a first monster in the home village. It knows two or three words.
2. Wild monsters live in tall grass. Battle one, weaken it, then throw a net to catch it.
3. In battle you attack by using a word your monster knows. Using it right makes it hit; using it wrong makes it miss and
   shows you the right answer.
4. Battles give experience. A monster that levels up learns its next word, with a one-page card that teaches it.
5. Different monsters learn different words, so to know enough words you need a team, and you need to train all of it.
6. Trainers on the roads, a school in the town and people everywhere teach the grammar the gym will test.
7. The gym leader's monsters are strong. You win by knowing enough words and enough grammar.

## How a word attacks (the main design choice)

When you pick a word as your move, you have to use it right to land it. What "right" means depends on the word:

| Word kind | The prompt | Example |
| --- | --- | --- |
| Noun | Pick its article, or fill it into a sentence | `___ Apfel` → der |
| Verb | Conjugate it for the subject shown | `du ___ (spielen)` → spielst |
| Adjective | Fill it into a sentence by meaning | `Der Kaffee ist ___ (hot)` → heiß |

- A right answer hits for the word's power, times the topic matchup, and adds 1 to that word's mastery on that monster.
- A wrong answer misses, and the box shows the right form and a one-line why.
- The opponent attacks with its own words. You see its sentence in German and pick what it means; understanding it halves
  the damage. So reading is practised as well as producing.
- Prompts are built from the word's data (article, plural, conjugation table, English, example sentences), so adding a word
  needs no new code.

Simpler choices that were considered:

- **The word just hits, no prompt.** Easiest, but nothing is learned in battle.
- **Gap sentences only (the current rule set).** Already there, but it doesn't tie damage to the word you chose.

## Topics as types

Each monster has one topic as its type, and each word has a topic. A word used against a topic it beats does double damage,
against a topic that resists it half. The chart is pack data.

| Topic | Strong against | Weak against |
| --- | --- | --- |
| Essen (food and drink) | Tiere | Zuhause |
| Tiere (animals) | Natur | Essen |
| Natur (nature and weather) | Stadt | Tiere |
| Stadt (town and travel) | Zuhause | Natur |
| Zuhause (home and things) | Essen | Stadt |
| Menschen (people and family) | none | none, but the gym leader's topic |

## Monsters

About 18 monsters, three per topic, each a small creature made of shapes (no external art yet). Each has a learnset of 8 to
12 words, about a third each verbs, nouns and adjectives, learned at set levels. Some words are shared between monsters, so
about 140 A1 words in all.

Example, a food monster:

| Level | Word | Kind |
| --- | --- | --- |
| 1 | der Apfel | noun |
| 1 | essen | verb |
| 4 | süß | adjective |
| 7 | das Brot | noun |
| 10 | trinken | verb |
| 13 | heiß | adjective |
| 16 | die Milch | noun |
| 19 | kochen | verb |

A monster knows its four latest words at a time, like moves, and you can teach an older word back at the inn.

## The world

Six outdoor areas, roughly the size of a classic first-gym stretch, and denser, plus small interiors.

| Area | Size (tiles) | What is there |
| --- | --- | --- |
| Ahornbach, the home village | 24 × 20 | Your house, the teacher who gives the first monster, neighbours, a pond |
| Feldweg, the first road | 20 × 40 | Grass, two trainers, a farmer who teaches food words |
| Lindenstadt, the market town | 40 × 36 | The inn (heals, stores monsters), a shop (nets, tea), the school (articles, sein, haben, verb endings), a market of signs, lots of people |
| Wiesenpfad, the second road | 20 × 50 | Grass, four trainers, a side path to a rare monster |
| Der Dunkelwald, the forest | 36 × 44 | A winding path, thick grass, rarer monsters, five trainers |
| Steinburg, the gym town | 40 × 36 | The gym (two trainers and the leader), an inn, a shop, a museum with signs |

Lively means:

- People who walk set routes, stand at stalls, sit on benches and say something new after you've learned a word.
- Signs, shop labels and posters in German everywhere, readable with E.
- Trainers who see you along their line and walk up to battle.
- Trees, hedges, fences, flowers, houses with roofs and windows, water, paths, lamps: built from the engine's shapes with
  proper materials, in daylight, not walls in a pit.

## Money, items and healing

- Trainers pay coins. The shop sells nets (to catch) and tea (to heal in the field).
- The inn heals your team for free and keeps monsters beyond the six you carry.

## The gym

The leader, Frau Steiner, uses Menschen monsters that know grammar-heavy words. She asks for sein and haben, articles and
verb endings, and her monsters are level 14 to 16. A team of three or four monsters around level 14 that know about 40 words
between them, and the grammar from the school, should get through.

## What the framework needs (content-neutral)

| Piece | Contract change |
| --- | --- |
| Monsters with levels | Instances get a level, experience, health and their known actions (moves) |
| Learnsets | A definition gets `learnset`: actions learned at levels |
| Action kinds and prompts | An action's data carries what a rule set needs; the German rule set builds prompts from it |
| Catching | An encounter can be caught; an item kind `catch` with a strength |
| Party and storage | Progress keeps a party of up to six and a box |
| Trainers | A character can be a trainer with a team, a line of sight and a reward |
| Items and money | Progress keeps coins and items; shops are characters with a stock list |
| Healing | A character can heal the party |
| Walking people | A character can have a route |
| Signs | A tile can be a sign with text |
| Scenery | A map's legend can name a scenery piece (tree, house, fence, flowers, water, lamp) built from shapes |

The example pack moves onto the same pieces, so the content-neutral claim keeps being tested.

## Order of work

1. Framework: monsters with levels, learnsets, catching, party, the words-as-moves rule set with prompts.
2. Look: scenery pieces, people and monsters from shapes, daylight, an open world without the pit walls.
3. Content: the six areas, interiors, monsters, words, lessons, trainers and the gym.
4. Tests for each loop, screenshots, then the PR.
