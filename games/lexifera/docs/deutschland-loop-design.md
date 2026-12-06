# Deutschland: the daily loop in Sternheim, and how lessons teach

Dean (2026-12-06): "I wanted to build this game so I could actually study German ... I would like to settle on the
gameplay loop asap so we can build Deutschland and the lessons so I can actually do the learning."

This plan is the main loop of the game: life in Sternheim after the train. The home hub (Maplebrook,
`home-town-routine-design.md`) teaches how the game is played in English; Deutschland is where the player lives in
German, goes to school, works, meets people and keeps what they learn. It covers the city's day, how a class is built,
how classes feed conversations, the phrasebook and the words, how spaced repetition makes the German stick, the
difficulty ramp from zero German, and the first slice to build. Decisions D-547 to D-554 record it.

Dean approved it (2026-12-06): "Everything is sounding good ... lets do it." He accepted the five recommendations
(answers at the end) with one change of emphasis: the game must be fun and immersive, never a chore, so real days must
never block or slow the player's progress (below, "Real days never block play"). The target is a real week of content
at one in-game day per real day, as an MVP he plays for a week and then iterates on.

Scope: Deutschland is the second hub and much larger than the home town (Dean): a big city with surrounding areas. The
MVP is Sternheim's existing quarters and A1 week one; the surroundings and the rest of the course grow from it. Region-1
style (small, fast slices; later regions may break). Not covered: regions 2 to 12, the Schatten (hidden), the endgame, the house in the Brunnengasse.

## The test this design has to pass

Dean is the first player and the reason the game exists. His grammar is about B1 and his vocabulary is behind it
(audit, 2026-12-05). So the loop is judged by one thing: **after a week of playing, does he still know what the week
taught?** Every rule below serves that, and the first slice ends with a way to measure it (the Review app's retention
line, below).

## What the player does, in one paragraph

You step off the train at Sternheim Hauptbahnhof and your friend from the phone is on the platform. They walk you to
your room in a shared flat (a WG) near the market, where two flatmates live: one German, one learning like you. On
Monday you start at your language school. Each weekday has a class, and each class gives you a short scene to follow,
one piece of grammar, a handful of words and a phrase or two, which you practise and then use with a classmate. The
teacher sets homework: a page at your desk, and a task out in the city ("ask two people where they're from"). Out
there the city speaks German to you: the baker, your flatmates, the woman at the Rathaus who needs your Anmeldung,
people at the café where you work a few afternoons. They use the German you've been taught, with one or two words you
haven't, which you work out from what's going on. The words you're due to review come up in their sentences, so
remembering them is how you get through the day. Your phone holds your friends, your feed and the Review app, which
brings back whatever is due today. You spend your day's parts on class, work, homework, friends and fun, and your
needs and your rent tell you when you're overdoing one of them. On Friday there's a short test; at the end of the term,
a certificate.

## The rules

1. **Class gives, the world uses, Review keeps.** New German comes mostly from class (and some from the world, as
   Leerstellen). Using it with people in the city is the practice. The Review app and the class warm-up bring it back
   on real days, so it stays.
2. **Everything the player learns is one kind of thing to remember.** Words, phrases and grammar points are all
   **memory cards** with one schedule on real days (D-550).
3. **The world speaks your due German.** When a person picks what to say, they prefer words and phrases the player is
   due to review, and the next class's words for the Leerstelle (D-551). A conversation is a review.
4. **Nothing is gated by grinding.** Skipping class, homework or reviews makes life harder (more unknown words, a
   cooler teacher, a worse test) and never locks the story.
5. **Real days never block play.** Memory is scheduled on real days, but nothing waits for one: classes always teach,
   the story always moves. A long sitting is turned into spaced practice inside the game, and a long break is met with
   an honest but gentle catch-up (D-550).
6. **Time is still the currency** (D-521): the day has four parts to spend, and class, work and homework all want them.
7. **Same systems as home.** The phone, needs, the desk, conversations, the phrasebook and Sonder all carry over. What
   changes is the language: German takes over the conversation mechanic, the app and need names switch to German
   (already built), and school arrives.

## The city

Sternheim already exists as four quarters (Mitte, Markt, Bahnhof, Hafen) with 18 interiors, among them the
Hauptbahnhof, a school (`sternheim-schule`), the Volkshochschule (`sternheim-vhs`), a café, a bakery, the Rathaus, the
library, a Kaufhaus and a home (`sternheim-zuhause`). Like Maplebrook, it becomes one open hub, walked freely in the
follow view; joining its quarters into one world is the true-3D plan's V5 work, and exits do the job until then.

Places with a use in the loop:

| Place | Use |
| --- | --- |
| The WG (`sternheim-wg`, a door in the Marktviertel, D-561) | Your room: bed (sleep, save), desk (homework, self-study), kitchen (meals, flatmate talks) |
| Your school (one of three) | Class, the teacher, classmates, the Friday test, the notice board |
| Café am Markt | Your part-time job; a place to meet people |
| Bäckerei, Kaufhaus, Wochenmarkt | Food and errands; ordering, numbers, prices |
| Rathaus | The Anmeldung (week one's hard errand) |
| Bibliothek | A quiet place to study (desk elsewhere), a reading corner later |
| Hauptbahnhof | Arrival; the S-Bahn to the day-trip area; the train home later |
| Kneipe or Stammtisch room | A weekly language exchange evening: social, practice with patient speakers |
| The day-trip area | A lake village one stop away (reuse an adjacent map): weekend outings with friends |

## The week

The calendar keeps Sonder's four parts of the day and seven weekdays.

| | Morning | Afternoon | Evening | Night |
| --- | --- | --- | --- | --- |
| Monday to Friday | Class (Akademie, Sprachhaus) | Work (two or three days), errands, free | Class (Volkshochschule), homework, friends, Stammtisch on Wednesdays | Sleep |
| Saturday | Wochenmarkt | Free, outings | Free, going out | Sleep |
| Sunday | Free; shops are shut | Free, outings | Free | Sleep |

- **Class** takes the part of the day it is in. Missing one loses its new German (it can be caught up at the desk, at
  the cost of a part of the day, from the class notes).
- **Work** pays the rent and food. Rent is weekly. The savings from home cover the first two weeks, so money is a
  gentle push to take shifts, never a trap (a short week means cheaper food, not eviction).
- **Homework** takes a part at the desk (below).
- **Needs** carry on as at home (D-523), with one change: talking to people in German fills social more than texting
  in English, so being out in the city is its own reward.
- **Sunday** is a small lesson in itself: the shops are shut, the town is quiet, and people go for walks. The game
  never explains it; the player finds a closed door with a sign on it.

## A class

A class is one part of the day at the school, a few minutes of play. It is built from a **course unit** (one topic,
one week, five classes) and follows the same six steps every time, so the player knows where they are.

1. **Warm-up (about a minute).** The teacher asks the class something from earlier units, and the player answers a few
   of their **due cards** (D-550), in the room, as quick exchanges with the teacher or a classmate. This is the
   Review app's queue, done in the fiction.
2. **Input.** A short scene: a dialogue or a text (a menu, a message, a sign, a form), heard and read, at i+1: every
   word is known or new in this class. New words are highlighted, and the English is there on demand.
3. **Notice.** One grammar point, shown with the scene's own sentences: a small table, one rule, and two or three
   examples ("Ich **komme** aus ..., du **kommst** aus ..."). A grammar point is a card too.
4. **Practice.** Three or four short drills with the rule sets the game already has: choose the meaning, fill the gap
   (gap-fill), put the words in order (sequence), sort by article or ending (sort), and the move check's question kinds
   (article, conjugation, case). Mistakes are cheap and explained.
5. **Use.** A short conversation with a classmate on the unit's topic, with the topic-talk engine (D-494): the player
   builds their lines from the new phrase and words. A classmate at the player's level speaks the easiest German in the
   game (story doc, "Classmates learning alongside you").
6. **Homework.** The teacher sets it: a page for the desk and, most days, a task in the city.

New in a class: **one or two phrases, one grammar point and six to eight words**. Five classes make a unit of about 35
words, eight phrases and four grammar points, with the unit's topic as its theme. Words are picked by frequency from
the lexicon's topic (the frequency list from the 2026-12-05 audit), so the most useful words come first.

### Homework

- **The page** (at the desk, one part of the day): writing practice on the week's German. Build sentences from tiles,
  answer a message, fill in a form, translate a short line. Typed answers start in the second unit, with the on-screen
  keyboard the vault already has. A noun is typed with its article.
- **The task** (in the city, no time of its own): a conversation goal, set by the teacher and checked off when done.
  "Ask two people where they come from." "Buy something at the bakery saying Ich hätte gern." "Tell your flatmate what
  you did yesterday." Tasks send the player to use the class's German with real people, which is the step that makes it
  stick, and they give the city's people something to talk about.
- **Handed in** at the next class: the teacher notices (a word of praise, or a gentle correction on one mistake), and
  done homework counts towards the Friday test. Undone homework is simply undone.

### The Friday test and certificates

- **Friday's class ends with a short test** of the unit: ten questions from its cards, with no help. It gives a mark
  (sehr gut to nicht bestanden), which the teacher, classmates and the pen pal react to, and it is itself a review
  (each right answer is a successful review of that card).
- **A certificate at the end of each half-level** (A1.1, A1.2, ...): a longer exam at the school, then the certificate
  by post a few days later, a keepsake. This is the "milestone awards from the school" Dean asked for in place of
  badges, and what the old badge-tied things (the pen pal's letters, later regions' requirements) hang on.

### One curriculum, three schools (D-548)

The three schools teach **the same course units**: one curriculum to write, test and tune. They differ in what the
story doc already gives them:

| School | Class time | How it teaches | People |
| --- | --- | --- | --- |
| Volkshochschule | evenings | as written; classmates offer help sooner (ally bonus) | workers, older learners |
| Akademie Grammatica | mornings | an extra rule tip in each Notice and Practice step | ambitious students |
| Sprachhaus am Markt (immersion) | mornings | no English on demand in class from unit 2; classmates only speak German | travellers, artists |

## How classes feed the rest of the game

| What class teaches | Where it goes |
| --- | --- |
| Phrases | The phrasebook, the player's lines in conversations (D-487), the phone's reply bar |
| Words | The player's words (source `class:<unit>`), the tiles of topic talks, the reply bar's gaps |
| Grammar points | The move check's question kinds open in order (the introductions schedule): once the class has taught the accusative, conversations ask the player to choose the article in their own line |
| The unit's topic | People in the city start talking about it: each unit opens topics (herkunft, essen, wohnen, ...) that city people bring up (D-494) |
| The next class's words | The Leerstellen people use: the unknown word in a sentence is preferably one the next class teaches, so the player meets it in the world first and class confirms it (D-551) |
| Homework tasks | Conversation goals with the city's people |

The desk keeps its home role too: **self-study** at the desk teaches extra units outside class (the class notes of a
missed class, or the next home-style lesson), for a player who wants more.

## Remembering: one memory model on real days (D-550)

The game already has the parts: the Calendar counts **real days** (`progress/calendar.nyx`), a mastered word comes back
after 1, 3, 7, 14 and then every 30 days (`Growth:::ReviewGapDays`), a missed review drops a step, and the vault and the
phone's Review app (built: today's due words, one card at a time, the player says whether they knew it) review what is
due. This plan makes that the spine of learning and closes two gaps.

**Gap 1: mastery by landings can be crammed.** Today a word is mastered after five landings, which can all happen in
one sitting, and only then do reviews start. Five correct answers in ten minutes don't mean it will be there next week.

**Gap 2: only lexicon words are reviewed.** Phrases and grammar are not on the schedule.

**The model.**

- **A card** is anything the player learns: a word, a phrase or a grammar point. Each has a **step** and a **due day**
  (a real date).
- **New → learning.** A card enters when class (or a Leerstelle, or the desk) teaches it. In the class it needs one
  right answer in Practice or Use. Its first review is **the next real day**.
- **Learning → review.** Passing that first review starts the ladder: 1, 3, 7, 14, 30, then 60 and 120 days. A pass
  moves it up a step; a miss drops it one step and it is due again tomorrow.
- **Mastered.** A card past the 30-day step counts as mastered (the collection's "mastered"). This is not what makes
  a word followable in a sentence: any **collected** card (taught, even in this sitting) counts as known for that, as
  the conversation rules already do. Landings still count, as today,
  for the collection and topic ranks; they no longer decide the schedule.
- **A review is any use on or after the due day**: the Review app, the class warm-up, the Friday test, or using the
  card right in a conversation, a reply or homework. Only the first review of a card on a day counts, so cramming adds
  nothing. Using a card before it is due still counts as a landing, not a review.
- **The review gets harder as the card climbs**: recognise it (German to English, four choices) at the first steps,
  recall it (English to German, four choices) next, then produce it (typed, with the article for a noun, the right
  form for a grammar card) from the 7-day step.
- **Grammar cards** are short sentences to complete or change ("Ich ___ aus Polen." → komme; "der Tisch → Ich sehe
  ___ Tisch." → den), several per grammar point, one asked per review.

### Real days never block play

Dean (2026-12-06): "I want the game to be fun, something you can just immerse yourself into and enjoy, not a chore in
video game form. If I play for 5 hours in one sitting and then don't come back for a week, I do need my due words to
reflect that but I'm hoping this ends up being more efficient than just regular SRS." So the real-day schedule only
decides *what comes back*, never *whether the player may go on*.

- **No cap, no waiting.** Every class teaches its new German whenever the player gets to it, however many in-game days
  they play in one sitting. There is no review class forced by a count, and no screen that says "come back tomorrow".
- **A long sitting is spaced inside the game.** Until a new card's first real-day review, it has **in-game steps**: it
  comes back in the next part of the day and the next in-game day, through the world (a person says it, the reply bar
  offers it, the class warm-up asks it). Five hours of play is many in-game days, so the day's new German is used again
  and again in context before the player stops. Those in-game steps don't move the real-day ladder; they make the
  first real-day review much more likely to pass.
- **The real days stay honest.** Whatever was learnt in the sitting is due on the real days the ladder says. After a
  week away, what's due is what is really at risk.
- **Coming back after a break is gentle.** The first class back opens with a short "where were we" warm-up of the
  cards most at risk, and the city's people lean on due German for the first in-game day or two, so most of the
  backlog is cleared by playing. The Review app shows the honest number, takes the most at-risk cards first, and is
  never required: nothing in the story asks the queue to be empty.
- **Why this beats plain SRS.** A plain flashcard deck reviews a card only in the deck. Here every use counts: a word
  understood in a talk, a phrase said to a flatmate or a line in homework is that card's review, in context, with no
  extra time spent. And the game previews the next class's words as Leerstellen before class names them. So most
  reviews happen while playing, and the Review app only mops up what the world didn't bring back.
- **Too much new at once is softened, not stopped.** When a sitting has taught a lot (about 25 new cards since the last
  real-day boundary, a setting), the world leans harder on the day's German, and the teacher's homework turns to using
  it; new classes still teach. The number tunes how much the game recycles, never what the player may do.

**The Review app** (free, D-521) grows from today's self-graded cards into the three review kinds above, takes phrases
and grammar cards too, and adds one line of truth for
Dean's test: **"This week you remembered 87% of what came back."**

Built in DL2 (D-563, D-564): the app asks instead of self-grading. A word or phrase at step 0 is recognised (German,
four meanings), from step 1 recalled (English, four German choices), and a grammar card asks one gap sentence a day
from its point's `cards`. The wrong choices are the player's own collected words or phrases first. From step 2 (the
7-day review) the answer is typed on the phone's keyboard, a noun with its article, checked leniently for case,
punctuation and umlaut spellings. The queue is the due cards, most at risk first, then those come round in game; every pick goes
through `LexiferaGame.UseCard`. The retention line counts every real-day review of the last seven days, wherever it
happened.

## The world speaks your German (D-551)

Conversations in the city use the topic-talk engine (D-494) and the conversation rules (D-491), with German taking
over the mechanic. When a person picks a line from the ones that fit the move and topic:

1. **It must be followable.** Every word but N is collected by the player, at any step (N from the speaker kind,
   below).
2. **Among those, prefer due cards.** A line using a word or phrase the player is due to review is chosen first, and
   understanding it (or using it in the player's own line) is that card's review.
3. **The Leerstelle is preferably the next class's word**, then the current unit's topic, then any word of the topic
   (frequency first). The player meets it in context before class names it.
4. **The player's own lines prefer due phrases too**, so the line cards are review as well.

This is where Sternheim's conversations lean on the sentence index (D-492) as the conversation design planned from
region 3: written lines per topic and move, checked against the pack, and picked at run time by these rules. No
language model, offline, as before.

## The ramp from zero German (D-552)

A player arrives with between zero and about 15 phrases and 35 words, depending on how much they studied at home.
Sternheim has to work from zero.

- **The first day is held by hand.** The friend meets the player at the station and speaks mostly English, with the
  German the player has. The flatmate who is learning shares English. Week one's officials (the Anmeldung) are hard
  on purpose, and the friend can come along as an ally (allies assist, never speak for you).
- **Speakers set N, the unknown words in a sentence:** classmates and the teacher 1, shop staff and flatmates 1, people
  in the street 1 or 2, officials 2 or 3. In unit 1 every speaker but officials is at 1.
- **Glosses fade per card, not per region.** The English under a German line shows while any of its words is still
  learning, and goes once all its cards are past the 3-day step. A known sentence is German only.
- **English is a fallback, never a wall.** Many people in Sternheim speak some English. Answering in English always
  works and costs nothing, but it fills less social, raises no card and brings people less close. The one exception
  is the Sprachhaus's own classes from unit 2 (its teacher and classmates in class talks), where English isn't
  offered; outside class its classmates still only speak German, and repair phrases are the way through.
- **The repair phrases** (Wie bitte?, Noch einmal, bitte, Langsamer, bitte) come in unit 1, so the player has them
  from day one.
- **The question kinds ramp with the units**: meanings (four English choices) in unit 1, which German word fits from
  unit 2, articles and verb forms in the player's own lines as grammar points are taught, typed answers from unit 3.

## The A1 course

Eight units make the first term (A1.1 is units 1 to 4, A1.2 units 5 to 8), at a unit a week: about two months of
in-game life and about 280 words, 60 phrases and 30 grammar points. The order follows the usual A1 progression, written
for Lexifera's own people and city.

| Unit | Topic | Grammar | Errand or event in the city |
| --- | --- | --- | --- |
| 1 | Kennenlernen: names, where from, languages | sein, regular verbs (ich, du, Sie), W-questions, verb second | Meeting flatmates and classmates; the Anmeldung |
| 2 | Zahlen und Zeit: numbers, times, days, the phone | haben, yes/no questions, nicht | A phone contract; the shift rota |
| 3 | Essen und Einkaufen | the accusative (ein, einen), möchte, plurals | The supermarket, the bakery, the Wochenmarkt |
| 4 | Wohnen: the flat, the room, furniture | adjectives after sein, es gibt, possessives | A WG house meeting; a flatmate's problem |
| 5 | Mein Tag: the daily routine | separable verbs, time expressions, word order after a time | The first full week of work |
| 6 | Freizeit: hobbies, plans, likes | gern, können, wollen | The Stammtisch; a weekend outing |
| 7 | In der Stadt: places, the way, transport | the dative after in, an, mit, zu; the imperative | Directions for a lost visitor; the S-Bahn |
| 8 | Was hast du gemacht? the weekend, the past | the Perfekt with haben and sein | The A1 exam; a letter to someone back home |

Units 2 to 8 are written after the slice has been played, with a content tool (templates per class step, hand-tuned
per unit, as the quest spine does), and checked by the sentence index.

## The first playable slice (D-553)

**The arrival and the first school week: unit 1, days 0 to 7, in Sternheim only.** It is done when Dean can play a
real week of it, an in-game day a real day, and the Review app on the eighth day shows how much of unit 1 he kept.

| Day | What happens |
| --- | --- |
| 0, Sunday | The train arrives (replacing the end card). The friend meets the player on the platform and walks them to the WG; the flatmates; the room. Shops are shut. |
| 1, Monday | First class (unit 1, class 1: Hallo, ich bin ..., woher, sein). Afternoon: the Anmeldung at the Rathaus, with the friend. Evening: homework, the phone. |
| 2 to 4 | Classes 2 to 4. A trial shift at the café. The bakery and supermarket (with what unit 1 gives: numbers wait for unit 2, so prices are shown). Wednesday's Stammtisch. |
| 5, Friday | Class 5 and the first Friday test. The friend asks how it went. |
| 6 and 7 | The weekend: the Wochenmarkt, a walk, meeting the friend's friends. Unit 2 starts on Monday (the slice ends with a card saying so). |

What the slice needs:

- **The memory model** (cards on real days, in-game steps for a long sitting, the gentle return) and the phone's **Review app** asking
  instead of self-grading.
- **The course unit** as content (classes with their scene, grammar point, words, phrases, drills, homework), and unit 1
  written: five classes, about 35 words, 8 phrases, 4 grammar points.
- **The class** in the school, with its six steps, at the right part of the day for the player's school.
- **Homework**: the page at the WG desk and the tasks in the city.
- **The arrival**: the platform, the friend, the WG, two flatmates.
- **The city's week**: the schedule, Sunday, rent and the café shift in German.
- **Six to eight Sternheim people** with topic talks on unit 1's topics (herkunft, sprachen, studium) and the selection
  rules (due first, next class's Leerstellen).
- **The Friday test.**

Not in the slice: certificates, units 2 to 8, the day-trip area, the Stammtisch as more than one talk, the
Brunnengasse house, hours on a day planner.

## What is kept, parked or changes

**Kept and reused:** Sternheim's maps and interiors; the three schools, their people and the rival (D-448 to D-451);
the topic-talk and conversation rule sets, phrases and the phrasebook; the move check's question kinds and the
introductions schedule; the sentence index; gap-fill, sequence and sort rule sets for drills; the Calendar, review gaps
and the vault's typing; the phone, needs, the desk and the reply bar; Sonder's people and schedules; the four friends.

**Changes:** mastery no longer decides the review schedule (D-550); the desk's lessons (D-543) become the first cards;
the move to Deutschland's end card becomes the arrival; the school's `classTime` (waiting for P3) is the class's part
of the day; the old field lessons and Sternheim's trainers are not used in the city (they stay in the pack for later
regions).

**Parked:** the Shadow milestones, levels and stats (left alone, as Dean asked), regions 2 to 12, the vault as a
dungeon (the Review app and the warm-up take its daily role; the vault stays for the endgame).

## Slices

Stories on the board, epic `lexifera-deutschland-the-main-loop`, feature `sternheim-school-week-one`. Small PRs on
branches from `nox-proto`, each running only its affected tests (the reviewer runs the whole suite).

| Story | Slice | Size |
| --- | --- | --- |
| DL0 | This plan, the cards, D-547 to D-554 | S |
| DL1 | Memory cards on real days: words, phrases and grammar points, in-game steps until the first real-day review, reviews counted once a real day, at-risk order for a return, never blocking, save format bump | M |
| DL2 | The Review app grows: phrases and grammar cards, the three review kinds (recognise, recall, typed) in place of self-grading, the retention line | M |
| DL3 | Course units as content (`CourseUnit`, `CourseClass`, `GrammarPoint`), the content check, unit 1 written | M |
| DL4 | The class: the six steps at the school, at the school's part of the day, the "where were we" warm-up after a break | L |
| DL5 | Homework: the page at the desk, the city tasks, handing it in | M |
| DL6 | The arrival: the platform, the friend, the WG and two flatmates, replacing the end card | M |
| DL7 | The city week: Sternheim's open hub, the schedule, Sunday, rent, the café shift in German | M |
| DL8 | Sternheim people talk German: topic talks for unit 1, due cards first, the next class's Leerstellen, gloss fade per card, English fallback | L |
| DL9 | The Friday test | S |
| DL10 | Units 2 to 8 (after the slice has been played) | L |
| DL11 | Certificates at each half-level | S |
| DL12 | The day-trip area and weekend outings | M |

Order, at most three build threads at once:

- **Wave 1, in parallel:** DL1 (memory cards; game/progress code), DL3 (course content types and unit 1; contract and
  content) and DL6 (the arrival and the WG; Sternheim maps, people and the end of the move chain). They touch
  different files.
- **Wave 2:** DL2 after DL1 (the Review app reads the cards), DL4 after DL3 (the class plays the units; it reads due
  cards from DL1 if merged, else stubs the warm-up), DL7 after DL6 (the city week builds on the arrival's flags).
- **Wave 3:** DL5 and DL9 after DL4; DL8 after DL1 and DL3 (its line choice needs cards and unit 1's words).

DL10 to DL12 wait for Dean's week with the slice.

## Dean's answers (2026-12-06)

Dean approved the plan and accepted the recommendations: "lets do it".

1. **How he plays.** About one in-game day per real day to start, and a real week of content as the MVP, which he plays
   for a week and iterates on. Long sittings and long breaks must both work: real days never block play (above).
2. **Testing out of a unit.** No skipping, but a unit's Friday test can be taken on Monday; 90% or more marks its cards
   learnt (they still come back for review) and moves the player on.
3. **First home.** A WG room with two flatmates (one German, one learner); the Brunnengasse house later.
4. **The friend.** They meet the player on the platform when they arrive.
5. **Typing.** From a card's 7-day step and in homework from unit 2, with the on-screen keyboard.
6. **The size of Deutschland.** A new hub much larger than the home town: a big city with surrounding areas. The MVP
   is Sternheim's quarters for week one; the city and its surroundings grow from there.
