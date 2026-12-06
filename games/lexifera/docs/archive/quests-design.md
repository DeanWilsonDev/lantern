# Quests that teach vocabulary

> **Archived 2026-12-06 (D-573): superseded.** Notice-board quests for twelve regions and badge letters are parked with regions 2 to 12 (D-496, D-535). The jobs left in the pack are content; the home town's German comes from the desk and the first friend's texts (`../home-town-routine-design.md`). See `../design-audit-2026-12-06.md`.

Dean (2026-12-05), after the learning-content audit: the game is meant to close a vocabulary gap (grammar around B1,
vocabulary behind), so teaching words in an enjoyable way comes first. The game should change a lot as the player goes:
harder language, less hand-holding, more interesting things to do and see. He suggested quests that give a stack of words
to learn, or send the player to do something specific and learn a topic's words on the way. Quests should be creative,
not mostly fetch quests, with unique rewards, and a character customisation and clothing system is coming that quests can
reward. Region 1 stays as it is: it still teaches, and it is the game's tutorial.

This note is the plan: why quests, what a quest is, the kinds of quest, how they change from region 1 to 12, rewards,
the word budget, and the mechanism.

## Why

The audit (project files `lexifera-learning-audit/2026-12-05-german-content-audit.md`) found:

- The lexicon is big enough: 10,562 words, and the lexicon with the learnset words covers about 78% of the 3,000 most
  common German lemmas.
- Hardly any of it reaches the player. Trainers teach 2 words, gym leaders 3 and scrolls 3, so a full run collects about
  850 lexicon words plus the 427 learnset words: an A2 vocabulary, while the grammar climbs to C2.
- Only 32 lexicon words have an example sentence, so most words are only ever asked on their own.

Quests fix the first and the third at once: each one hands out a set of words chosen for a reason, and puts them in a
situation where they mean something.

## What a quest is

A quest is pack content, like a challenge or a dialog. It has

- **a giver** (a person, a notice board, a letter) and a short German setup, glossed as much as the region allows;
- **a word stack**: the 8 to 25 lexicon words it is about, collected when the quest starts or as the player meets them
  along the way;
- **steps**, each one of a small set of kinds (below), done in order or in any order;
- **a finish** that asks for the words: some steps only pass when the player understands the German, and a word-stack job
  pays out once enough of its words are mastered;
- **rewards**, often unique to that quest.

Words are the point: every quest says which words it teaches, and the content check makes sure those words exist, fit the
region's band and aren't all already handed out elsewhere.

## Kinds of step

These are the building blocks. Most reuse what the game already has.

| Step | What the player does | Built on |
| --- | --- | --- |
| Talk | talks to a person, often to hear the next clue | dialogs, flags |
| Find | finds a thing in the world: a pickup, a person, a place | pickups, map positions |
| Name | stands at something (a market stall, a boat, a body part on a doctor's chart) and picks its German name | new, small: an inspect spot with a question |
| Understand | answers a question about German they just read or heard: a notice, a letter, a timetable, an announcement | gap-fill and quiz rule sets |
| Choose | picks what to say or do; choices can change the outcome | dialog choices |
| Play | wins a minigame built from the quest's words: a sort, a sentence table, a quiz | existing rule sets |
| Battle | wins a fight whose opponent uses the quest's words | monster-battle |
| Master | masters N of the stack's words (in battles, the vault or the quest's own practice) | word landings |
| Deliver | brings something back | items, flags |

## Kinds of quest

The point is variety. Fetching is one kind among many, and even errands get a twist.

### A1 to A2 (regions 1 to 4)

- **Errands with a twist.** Mama's shopping list in German; the shop labels its goods only in German; the baker in
  Mühlental sells only what you ask for by name. Food, household and shop words.
- **Lost and found.** "Ich habe meinen Schal verloren. Er ist rot und lang." The player picks the right one out of
  similar things: colours, sizes, materials, clothing. A natural fit with the clothing system.
- **Directions.** Someone gives the way in German (links, rechts, geradeaus, an der Kirche vorbei) and there's no marker.
  Later, the player gives a lost tourist the way, picking each step.
- **Word-stack jobs** on each town's board (the Schwarzes Brett): "Gärtnerei sucht Hilfe: 15 Pflanzenwörter". The job
  pays out when the words are mastered.
- **Naming the world.** A child at Möwenhafen asks what everything on the boat is called; a field guide page fills in as
  the player names things.

### A2 to B1 (regions 3 to 6)

- **A day at work.** Serve customers who order in German at the Mühlental bakery, the Nadelstadt clothes shop or the
  Hammerstadt smithy. Each order is a sentence to understand; the shift is a stack of job words.
- **Recipes.** Cook from a recipe in German: ingredients and kitchen verbs (schneiden, rühren, braten). The reward is a
  food item with a real effect.
- **Interpreter.** A tourist and a local can't understand each other at the doctor's, the station or the bank, and the
  player picks the right words both ways.
- **Timetables and announcements.** Which train, which platform, what changed (Gleiswechsel, Verspätung): the player has
  to understand the board and the announcement to catch the right train at Uhrenberg or Gastheim.
- **Festival chains.** A whole region gets ready for a festival (Erntefest, Weinfest in Kelterburg): several givers, one
  shared reward such as a festival costume.

### B1 to C2 (regions 5 to 12)

- **Mysteries.** Something went missing in Weisenburg's library. The player reads clues, questions German-only
  witnesses, checks alibis (times, places, descriptions) and names the culprit. A wrong accusation costs something.
- **Reporter.** Interview people about a town problem, choose the headline and build the article from sentence pieces;
  the town paper prints it. Society and politics words.
- **Research.** The museum or the library wants facts found in exhibit texts and books. Specialist words, and a natural
  lead-in to the legendaries' fields.
- **Debate** in Rechtsburg's Debattierklub: win an argument by choosing the right connectors, register and counterpoint.
- **Theatre** in Sternheim: learn lines, fill in missing words, and keep the play going when an actor forgets an idiom.
- **Riddles and treasure hunts.** German riddles lead to hidden places; later ones use wordplay and idioms.

### All the way through

- **A pen pal.** Someone the player met in region 1 writes after every badge. The letters grow with the player, from
  three-word sentences to a C-level letter, and each one brings a postcard and a few words. Replying is a choice of
  answers that also gets harder.

## From hand-holding to none

| Regions | Quest log | Way-finding | German in the setup | Shape |
| --- | --- | --- | --- | --- |
| 1 to 2 | the stack shown with English and pictures | a marker | glossed | one or two steps |
| 3 to 4 | English shown after a word is met | a hint ("near the bakery") | glossed on request | two or three steps |
| 5 to 8 | German only; English after the quest | none; German directions | German, simpler German to explain | several steps, choices |
| 9 to 12 | German only | none; notices, letters, overheard talk | German only | chains, choices with outcomes, failure possible |

Late regions lead by reading: a notice, a letter or an announcement says where to go next, and only understanding it
gets the player there. That is "less hand-holding, more to do and see" in one rule.

## Rewards

Rewards should be things the player can't get any other way:

- **Clothing and accessories** for the coming character customisation: a festival costume, a fisherman's jacket from
  Möwenhafen, a scholar's scarf from Weisenburg. Each piece has its German name, article and colour, so dressing up is
  vocabulary too.
- **Things for the monsters**: a monster that only joins after a quest, a cosmetic for a monster, an evolution item.
- **Ways around the world**: a ferry ticket, a train pass, a key to a closed garden, a shortcut.
- **Collections**: the pen pal's postcards, recipe cards, field guide pages, music for a jukebox, a title on the save card.
- **Learning rewards**: a scroll of a chosen topic, a word stack's words pre-landed once, a vault floor of the quest's
  topic.

## The word budget

To match the region labels, a player should have about 2,500 words collected by the end of region 6 (B1) and about 4,500
by the end of region 8 (B2). Trainers and scrolls give about 850 in a whole run, so quests need to hand out about 3,000 to
3,500 more:

| Source per region | Count | Words each | Words per region |
| --- | --- | --- | --- |
| Word-stack jobs | 6 to 8 | 15 to 20 | 100 to 150 |
| Story quests | 5 to 8 | 10 to 15 | 60 to 100 |
| Minigame prizes and people (the open story in the lexicon epic) | | | 30 to 50 |
| **Total** | | | **about 200 to 300** |

Words come from the frequency list first (`lexifera-learning-audit/2026-12-05-word-frequency-list.md`): the common words
of a quest's topic before the rare ones, and the common words the lexicon is still missing get written in as quests need
them. Every quest word gets an example sentence from its quest, which also closes the "words without context" gap.

Mastering 3,000 more words takes many more answers than the trainers give, so every word-stack job comes with its own
short practice (a sort, a quiz and a sentence table of its words) and the memory vault can build a floor from a stack.

## Learning all of it

Dean (2026-12-05): the aim is that a player can master every word in the lexicon, about 10,500, if learning them is
rewarding and easy enough. He is the first test: if he learns a lot from the game, it works.

- **Every word has a way in.** The quest budget above covers about 4,000 words by the end of the story. From Sternheim
  on, the town boards keep posting word-stack jobs from whatever is left of each topic, common words first, so the rest of
  the lexicon keeps arriving as jobs, not only as 400-coin scrolls.
- **Completion is visible.** Each topic shows how much of it is mastered. 25%, 50%, 75% and 100% of a topic each give a
  reward, and 100% gives something unique for that topic, such as a piece of clothing, a monster cosmetic or a title. The
  field guide shows the whole lexicon's progress.
- **The big reward.** Mastering every word of the lexicon is the condition for the word-building mythic in the endgame
  design, and gives a title on the save card.
- **Mastering has to be quick enough.** At 8 landings a word, 10,500 words is about 84,000 right answers, close to 190
  hours at 8 seconds each. Ways to bring that down: a stack's practice counts more than one landing per right answer,
  lexicon words master in fewer landings than learnset words, and the memory vault mixes due reviews with new words. This
  is an open decision on the board.

## The mechanism (content-neutral)

- A pack file type `Quest`: `id`, `title`, `giver`, `region`, `setup` pages, `words` (lexicon ids), `steps`, `rewards`,
  and `opensWhen` (the same requirements gates use).
- A step is a kind plus what it needs (`challengeId`, `areaId` and position, `itemId`, `count`, a question). Steps pass
  through flags (`quest:<id>:<step>`), so saves only gain flags and a list of active quests.
- Starting a quest collects its words with the source `quest:<id>`, through the same collection trainers use.
- A field guide tab lists active and finished quests, their words and how many are mastered.
- The content check: every quest's words exist, every step's challenge, item and place exists, every region has its
  quota, and no quest word is above the region's band.
- The German content stays in the generator scripts in project files (`collector/tools/`), as every other region's does.

## Built so far: notice-board jobs

The first kind is in the game: word-stack jobs on the notice boards of Lindenstadt, Steinburg, Quellbad, Nadelstadt,
Mühlental, Uhrenberg and Möwenhafen, 28 jobs and 417 words. Ahornbach, the tutorial village, has no board.

- **Contract.** `contract/job.nyx` holds `Job` and `JobReward`. A job has a board, an order, a giver, its note
  (`pages`), its words, `payShare` (0.6667), a pay and a mastered reward, `opensWhen`, and its practice (a rule set, a
  question count and how many landings a right answer is worth). Its state is three flags in order: `job:taken:<id>`,
  `job:paid:<id>` and `job:mastered:<id>`.
- **Story.** Every job tells three beats through its giver in the dialog box: `takenLines` (the hook, when it is taken),
  `paidLines` (the middle, when it pays) and `masteredLines` (the ending, when every word is mastered). Stories cross
  boards: Oma Hilde's brother Kalle sends a letter home to Lindenstadt from Möwenhafen, and the mill job in Mühlental
  leads into Oma Lene's cooking (D-444).
- **Board.** A dialog effect `jobs` with a `boardId` opens `modes/job-board-mode.nyx`: the open jobs and their status,
  then a job's note, its standing, and Take, Practise, Collect and See the words. `game/jobs.nyx` holds the rules.
- **Practice.** `pack-rules/german/word-practice.nyx` asks quick questions about the job's words (meaning, which German
  word, and the article once articles are taught), unmastered words first. A right answer lands its word, through the new
  `BattleOutcome.landedWords`, so it counts toward mastery like a landing in battle. Jobs use 2 landings a right answer;
  Dean agreed to that (2026-12-05). Lexicon words master at 5 landings (Dean, 2026-12-05), and the pause list's
  Mastery line turns that between 3 and 10; learnset words stay at 8 (D-425).
- **Words come back in battle.** A trainer's or wild monster puts up to two of the player's collected words of its
  topic and band among its moves, due ones first, once bonus words are taught. Understanding one when it is used on
  the player lands it once, as using it would (Dean, 2026-12-05), so job words are practised in ordinary battles too.
- **Words come back in the vault.** A job's words are collected like any word, so once mastered they come up for
  review on the memory vault's floors (D-412). Before that, a practice floor (one with nothing due) takes the unmastered
  words of jobs taken and not finished first, so the vault helps finish a job (D-413). Defending against a memory's
  word lands nothing there: a vault review is passed or failed only by using the word.
- **Jobs that must be solved (D-424).** A job can carry `tasks`: questions about its `reading` (a menu, a timetable, a
  letter, a newspaper page) that its practice asks first, their choices mixed. Answering every one right sets
  `job:solved:<id>`, and a job with tasks pays only once it is solved. A job with `solvedInWorld` is a trail: its reading
  points to someone in the world, and a dialog of theirs sets the flag when the player finds them. The board shows the
  job as `kind: title`, offers Read it, and says what is still missing. These are the late game's way-finding: nothing
  marks the place, only the German.
- **Middle boards (D-430).** Regions 5 to 8 have two boards a town, 56 jobs and 820 words: Weisenburg and its library,
  Hammerstadt and its Werkhalle, Kelterburg and its Weinkeller, Leuchtenburg and its lighthouse. Most jobs have a reading
  and questions (an errand list, lost property, a shift, a recipe, interpreting, a timetable, a letter, a notice). Help
  fades: region 5 glosses every line, region 6 only the stories, regions 7 and 8 are German only and explain in simpler
  German. Lina writes once a region; Anton and Greta's 1925 letter, Jonas's apprenticeship and Kalle and Oma Hilde's
  story run across the towns. Rewards are keepsakes and clothing. The middle and late boards split the lexicon by
  level (D-431).
- **Late boards.** Every late board has eight jobs of about 200 words, in German only, and its stories run on from town
  to town: Lena Feder of the Sternheimer Rundschau reports in each one, and Ida the waitress from Gastheim moves to
  Heilbrunn to train as a nurse.
  - Gastheim (region 9, 192 words): the menu, a recipe-book riddle, the platform change, a traveller to find in the
    Kastanienhain, the chestnut festival, a complaint letter, the spice rack and the railway embankment.
  - Heilbrunn (region 10, 213 words): the doctor's waiting room, the cloudy spring (a building site's drilling), Lena's
    check of the spa water's claims, the Kurhaus house rules, the herb woman to find on the Gartenhang, Ida's flat
    hunt and move, and morning exercise in the Kurpark.
  - Rechtsburg (region 11, 210 words): two Debattierklub debates (a car-free old town, then the great debate on a
    citizens' budget, where the player builds the speech), the painted scales of Justitia, Lena's poll, a letter to the
    editor, the lost minutes of 1848 to find in the Wacholderheide, the town's history and the food bank.
  - Sternheim (region 12, about 200 words): the capital's landmarks, registering at the Bürgeramt, the diversion at
    the Hauptbahnhof, the town hall clock, Pjotr the violinist's lost music book (a trail to Geigerin Johanna in the
    Kanalviertel), the Zeitenweg, Lena's front page of the Rundschau and, once that is printed, the theatre premiere.
    Its keeper is Zeitungsverkäufer Gustav.
- **Paulina's letters (D-432).** The pen pal writes from Sternheim after every badge. Each letter is a `Brief` job on
  the board of the town the player reaches next, opening with the badge, about ten words and as hard as that board
  (the first is held to band 2). All twelve are in: letters 4 to 7 are on the Weisenburg, Hammerstadt, Kelterburg and Leuchtenburg boards. Mastering
  the last one gives Paulina's bundle of letters, a keepsake.
  - Rewards are unique: clothing (a chef's apron, a conductor's cap, a straw garden hat, a bathrobe, a judge's robe, a
    speaker's scarf, a feathered theatre hat, pilgrim's boots) and keepsakes (a return ticket, a postcard, a press card, a bottle of spring water, a newspaper
    cutting, Ida's spare key, a ballot, a copy of the 1848 minutes) in a new Keepsakes pocket of the bag.
  - Their words never repeat a middle board's: levels 1 to 3 go to the regions 5 to 8 boards first, and the late
    generator picks its fill again when one of its frozen stacks shares a word with them.
- **Learning every word (D-433).** After the last badge every town board posts Wörterbuch jobs from the lexicon words no
  other job uses, about 8,400 in 280 jobs of about 30, each topic on the board of the town that fits it, common words
  first. Milestones at 25, 50, 75 and 100% of each topic and of the whole lexicon are announced when the player is back
  in the world: coins, nets, a dictionary page, then a piece of clothing and a title. The player card shows the lexicon
  mastered and the title. The generator is `collector/tools/german_lexicon_rest.py`.
- **Content check.** Every board has jobs and a dialog that opens it, every job has a title and words, its pay share is in
  (0, 1], its rule set and reward items exist, and no word is unknown, above the board's band or in two jobs.

### The quest spine (generator)

Jobs are not written by hand one by one. `collector/tools/german_jobs.py` in project files is the spine:

- `KINDS` maps each quest kind to a template that fills in everything a kind shares: the note's shape, the pay share,
  the practice, the rewards from the board's rates and the order each job opens in. The late kinds live in
  `german_quest_kinds.py` beside it: `raetsel`, `fahrplan`, `reportage`, `brief`, `spur`, `debatte`, `theater` and
  `aushang`. Late words are picked by `german_job_words_late.py`: each quest names a few anchor words and its topics, the
  rest are filled by frequency from the lexicon words no other job uses, and the pick is frozen in
  `german_job_words_late.json` (delete a quest's entry to pick again).
- `BOARDS` holds each town's keeper, band, pay and reward items. Later boards live in `german_job_boards_more.py`,
  `german_job_boards_middle.py` and `german_job_boards_late.py` beside it, and the script writes every board in region order.
- Each quest is a short entry: its kind, title, giver, words and its three story beats. Anything else a quest sets
  overrides the template (`apply_overrides`), which is where hand tweaks go to make a quest unique.
- Run it from the lantern checkout's root, as `python3 /mnt/project-files/collector/tools/german_jobs.py games/lexifera/content/packs/german`
  (the script lives in project files, not in this repository), then re-bake the content.

## Decisions to make

- **Decided (Dean, 2026-12-05):** a word-stack job pays out in full once about two thirds of its words are mastered, and
  gives a separate mastered reward when all of them are, so players keep going to 100%.
- **Decided (Dean, 2026-12-05):** a right answer in a job's practice counts double, and lexicon words master at 5
  landings, with a setting to turn it up or down.
- Can quests be failed? Recommended: early quests never; from region 5 a quest with choices can end badly but can be
  tried again another way.
- Should the clothing system come before or with the first quests? Recommended: quests first with other rewards, clothing
  rewards added when the customisation epic lands.

## Order of work

1. This plan and the cards (lantern board, epic `lexifera-quests-that-teach-vocabulary`; the gaps from the audit are in
   epic `lexifera-learning-gaps-from-the-2026-12-05-audit`, clothing in `lexifera-character-customisation-and-clothing`).
2. The mechanism: `Quest` in the contract, steps, the quest log tab, the content check, tests.
3. Word-stack jobs on every town board, regions 1 to 4, with their practice minigames.
4. Story quests for regions 1 to 4, then the middle and late kinds region by region.
5. Reading-led way-finding in regions 9 to 12.
6. Post-game boards and topic completion rewards, so the whole lexicon can be mastered.
7. The pen pal, then rewards as customisation arrives.
