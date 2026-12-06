# The home town: a slow daily routine in Maplebrook

Dean (2026-12-06): Maplebrook should be slow. The player spends quite a while in their home town, living an ordinary
life in English, before the move to the German land even comes up. The pen pal is the main source of German at the
start, not random people in town. A day has a routine: work, a few messages from the pen pal to answer, errands outside
town, then bed, and again. After a couple of days the idea of moving to Deutschland opens up, which leads to signing up
at a school, waiting for the letter of acceptance and taking the train to the city to start school life.

Then (same day, on how villagers teach): most German comes from the pen pal. Once the player has decided to move, and
before the acceptance letter comes, talking with people in town can lead them to mention that they know a little German
and try to teach some. Those talks start in plain English, so they double as the introduction to the conversation
mechanics, and they build the player's relationships with the town before they leave.

This changes the game's scope. Dean may cut the world down to the home town and its surroundings, then the big German
city and its surroundings, and grow it from there. **This plan is about the home town only.** Nothing here is built
yet; this is the design, the cards and the provisional decisions (D-519 to D-523), for Dean to approve before any code.

## What the player does, in one paragraph

You wake in your bedroom in Maplebrook. A letter from the Sternheim Pen-Pal Agency lies on the doormat, and you pick
someone to write to. You have a job at the village post office, mornings. The pen pal's letters come in through the post
you sort, written mostly in English with a little German, and in the evening you sit at the desk in your room and write
back with the German you have. Afternoons you run errands out west of the village, in English. Evenings are yours:
study, talk to people, help Mum. Then bed. After a few days your pen pal asks why you don't come to Sternheim, and once
you decide to, the village changes: people you have known all your life turn out to know a little German and want to
show you. You apply to a language school by letter, wait, and one morning the acceptance comes. You buy your ticket at
the halt, say your goodbyes and take the train.

## Rules for the home town

1. **English first, German as a gift.** Everything in Maplebrook works in English. German comes in small pieces, each
   one glossed the first time, and the player never needs a German word they haven't been given.
2. **The pen pal is the teacher.** Most early German comes through the pen pal's letters and the replies the player
   writes. Villagers teach only in the villager phase (below), and only a little each.
3. **One new phrase a day.** A day brings one new phrase and two or three words, no more. The rest is repetition: the
   letters reuse what came before, and the replies ask for it back.
4. **The day is the unit.** Time moves by what the player does (a shift, an errand, an evening at the desk, sleep), not
   by a clock running in the background. Within a part of the day the player can walk and talk as long as they like.
5. **Nothing is lost by being slow.** Missing work loses that day's pay and Mum notices; nothing else. Every step of the
   move can be done whenever the player gets to it.
6. **Region 1 only.** Everything here is built for Maplebrook and its new area out west. Later regions may break while
   this is built (the region-1-first rule, 2026-12-06).

## The day loop

Sonder's clock already has four parts of the day (`morning`, `afternoon`, `evening`, `night`) and seven weekdays
(`sonder/sonder-calendar.nyx`), and the game already moves it (`LexiferaGame.PassTime`,
`Relationships.SleepUntilMorning`, the `rest` effect). The routine is built on that clock, nothing new underneath.

| Part | Weekdays | Weekend |
| --- | --- | --- |
| Morning | Breakfast with Mum, then the shift at the post office (sorting the post). The day's letter from the pen pal turns up in the sorting. | Free |
| Afternoon | The delivery round: errands in the area out west, in English | Free (Mum's errands, a walk west) |
| Evening | Free: the desk in your room (write back, study), people in the village, Mum | Free |
| Night | Bed. Sleeping is the only way to end the day, and where the game saves. | Bed |

- **What moves the clock.** Finishing the shift moves morning to afternoon; finishing the round moves afternoon to
  evening; an evening activity at the desk (writing a reply, studying) or going out with someone takes the evening;
  going to bed moves to the next morning. Skipping something is allowed: going to bed early skips what is left.
- **People live on the same clock.** Villagers already have Sonder schedules (P3, P8): the baker is at the bakery in the
  morning, Mia is at school until the afternoon, people are home in the evening. The routine makes those schedules
  visible for the first time, because the player now sees the same village at different times of day.
- **The look follows the time.** Evening and night use the night look and lamps; morning and afternoon the day
  look. (A small engine-facing slice: the game picks the look from the part of the day.)
- **A HUD line names the time**: "Tuesday, afternoon", with what is next ("The round: 3 deliveries left").

## The house and the bedroom

The house today is one room (`ahornbach-home`: Mum, a table, a bed). It grows:

- **Downstairs**: the kitchen and living room, where Mum is in the morning and evening. Breakfast is where Mum mentions
  the day ahead.
- **Upstairs, the player's bedroom**: a bed, a desk, a shelf, a window over the village and a pinboard.
  - **The bed**: sleep until morning (the `rest` effect already does this), and save.
  - **The desk**: the evening's activity (below). The pen pal's letters are kept in a drawer to read again.
  - **The pinboard**: the "Moving" checklist once the player decides to move (below), so the next step is always on
    the wall as well as in the field guide.
  - **The shelf**: keepsakes, as the Brunnengasse home shows them (D-457), so the player can take something from home
    with them.

The bedroom is a second interior reached by stairs (an exit inside the house), so it needs nothing new from the map
format.

### Studying at the desk

An evening at the desk is one of:

| Activity | What it does | Stat |
| --- | --- | --- |
| **Write back** (when a letter waits) | The reply builder (below): answers the pen pal with the phrases the player has. Writing a phrase collects it, as saying one does (D-512). | Ausdruck |
| **Read the letters again** | Every letter so far, with the German glossed on demand rather than always. A word read without its gloss counts as understood. | Verständnis |
| **Practise phrases** | A short drill over the phrasebook: German to English, then English to German, from the memory vault's review engine (due words first). | Verständnis |

Each takes the evening. The player picks one; the rest wait for tomorrow.

## The pen pal

The pen pal agency stays, but moves into the world: on day 1 its letter is on the doormat instead of opening the game as
a screen. The choice is the same (woman or man, then one of four profiles, D-439), and so are the four pen pals.

### The home letters

The pen pals' twelve letters today start after the first badge and are written for region 2 and later. The home town
needs a run before them: **the home letters**, about eight short letters from each pen pal, written for someone with
no German at all.

- **Mostly English.** A home letter is a few lines of English with German sprinkled in: a greeting, the day's phrase in
  a sentence of its own, a sign-off. Each German piece is glossed the first time.
- **Each letter brings one phrase and two or three words**, and uses everything before it again.
- **The letter answers the player's reply.** A letter picks up what the player wrote ("You work at the post office? I
  work in a café!") and what they did that day ("You went to the farm today? On a farm in German there is a Kuh, a
  cow."). That second hook is how the errands drip their German in: the day's errand chooses which of a few words the
  next letter teaches, while all the German still comes from the pen pal.
- **The letters carry the story.** The pen pal's life in Sternheim (Paulina's café and cat, Ruben's bakery, Selin's
  cello, Fabian's old houses) is the first picture the player gets of the German land, and the letters are what plant
  the idea of moving.
- **Same words, different voices.** As with the later letters, home letter N of every pen pal teaches the same phrase
  and words, so the content check and the drip stay one schedule.

### Writing back

The reply builder is a small screen at the desk: a letter in progress, a few lines, each a choice.

- **Each line is a phrase the player owns, with its gap filled** from words they own (the phrasebook's `{word}` slots),
  or an English line. "Hallo Paulina! Ich heiße Sam. I work at the post office. Danke für deinen Brief! Tschüss!"
- **The letter asks for things back.** A home letter ends with a question or two ("Wie heißt du? What do you do?"); a
  reply that answers them in German pleases the pen pal more (Sonder affinity, P2's closeness costs German).
- **There is no wrong reply**, only a warmer or cooler one. German used right is the warm part; a phrase used in the
  wrong place gets a gentle note in the next letter ("I think you meant Guten Abend, it was evening!").
- Writing a phrase collects it; writing a word makes it understood.

### Postcards

Between letters, the pen pal sometimes sends a postcard: one German line and a picture of Sternheim, no reply needed.
They turn up during the round or in the morning post, so German reaches the player during the working day too.

## Work: the post office

The player works mornings at the village post office for Mr Fern (who is already there, from the C13 errands).

- **The shift** is a sorting minigame in English: letters and parcels into pigeonholes by street and house. It uses the
  sort minigame the game already has, with a new English shape. A few minutes of play.
- **The pen pal's letter turns up in the post.** The player sorts it to their own house, and Mr Fern lets them take it
  at the end of the shift.
- **Pay**: coins at the end of each shift, the savings for the move (the ticket, the school's fee).
- **The round** in the afternoon delivers what the player sorted: parcels and letters to the area out west, with small
  errands attached ("Mrs Hale needs her parcel and asks you to pick up eggs from the farm on the way back").

## The area out west

A new area west of the village, joined to Maplebrook by a lane (the map's west edge is trees today, so the exit is new).
All English. A working name: **Willow End**, a farm lane and a cluster of houses along the brook.

- A farm, a garden centre, three or four cottages, a pond, a bus shelter and a footpath back to the village.
- About six people with errands, each with an English line of life: the farmer, a retired teacher, a family with a new
  baby, someone fixing a fence. They are Sonder people like everyone else, so they know the player more each time.
- Errands are deliveries plus one small thing each: carry the eggs, find the dog, read a letter to someone whose eyes
  are bad (English).
- Built for the follow view from the start: an authored tile map, hand-placed hills (D-516), people who stroll (D-518).
- Each errand has a word hook (`kuh` at the farm, `garten` at the garden centre, `hund` for the dog), which the next
  home letter can choose from.

## The village before and after the decision

**Before the decision**, Maplebrook is English and stays that way: no phrase quests, no gate quests, no German on the
signs. People talk about their lives, the weather, the player's job and their mum. This is where the player gets to
know them, so the goodbyes later mean something.

**After the decision (the villager phase).** Once the player has decided to move, talking to people can bring it up.
Word gets round that the player is moving to the German land, and some villagers turn out to know a little German:

1. **The talk starts in English**, a normal conversation through the conversation screen (C3): the player picks what to
   say, the other person answers. That teaches the screen, the choices and Fassung with nothing at stake.
2. **Then they try their German.** "Oh, the German land? My gran was from there. She always said ..." The rest of the
   talk turns into a taught conversation (D-510): a phrase or two, glossed, the player tries it back.
3. **It builds the relationship.** A villager who shared their German is closer afterwards (Sonder), and says goodbye
   at the halt.

The existing Maplebrook taught conversations (D-510, D-511, the C13 errands) become these talks. Who knows German and
why (all English people, except Mrs Summer, who came from the German land):

| Person | Why they know some German | What they teach (existing phrases) |
| --- | --- | --- |
| Mrs Summer, next door | she grew up in the German land | Wie geht's? Gut, danke. Und dir? |
| Mr Becker, the baker | his gran's recipes are in German | Ich möchte ..., bitte (an existing phrase) |
| Mia | she started German at school this year | Wie bitte? Noch einmal, bitte. Ich verstehe nicht. |
| Mr Maple | he once walked the road north | Wo ist ...? da links, da rechts, geradeaus |
| Mrs Penny, at the market | she sells to German tourists | Das kostet ... Das ist teuer. Ich nehme das. |
| Mrs Signal, at the halt | she sells tickets to Sternheim | Eine Fahrkarte nach ..., um ... Uhr |

Mrs Signal's talk is the one the move needs (the ticket). The others are optional: each is worth doing, and a player
who skips them still gets all the pen pal's German. Mum doesn't know German: she is the anchor at home, and the one
who has to be told.

## Stats come back, as a life

Dean (2026-12-06): the routine is where stats can possibly come back. Levels, experience and the four stats were
left in place when conversations came in (D-487 to D-490 left C10 open). The routine gives them something to mean.

The recommendation (D-522, provisional): **three routine stats in the spirit of Persona's social stats**, each a German
word the player learns, each with five ranks, shown on the You page.

| Stat | Grows from | What a rank opens (examples) |
| --- | --- | --- |
| **Verständnis** (understanding) | reading letters, studying at the desk, understanding a Leerstelle | rank 2: letters show German without glosses until asked; rank 3: postcards get a second line |
| **Ausdruck** (expression) | writing replies, saying phrases in talks | rank 2: the reply builder offers a free line; rank 3: the pen pal writes longer |
| **Mut** (courage) | talking to people, trying German out loud, the villager phase | rank 2: Fassung one wrong answer bigger; rank 3: you can start German with a villager yourself |

- **Fassung** stays the conversation meter (D-487); Mut makes it bigger.
- **Nothing in the move needs a stat.** Ranks open extras and make things easier, never the way forward (rule 5).
- **Levels and experience stay parked**, as Dean asked (left as they are, not retired).
- Coins from work are the savings: the ticket and the school's fee are paid from them.

## The trigger chain: from the idea to the train

| Step | When (at the earliest) | What happens | Built on |
| --- | --- | --- | --- |
| 1. The idea | home letter 4 (day 5) | The pen pal: "Why don't you come to Sternheim? There are language schools here." | home letters |
| 2. The decision | the evening of that day, or any evening after | At dinner the player tells Mum. A choice: "I want to go" or "Not yet" (asked again later). The "Moving" checklist goes up on the pinboard and in the journal. | a dialog with a choice, a flag |
| 3. The villager phase | from the next day | Villagers can bring up the move (above). | taught conversations (D-510), Sonder |
| 4. The schools' letters | the next morning's post | Three schools' letters (today's school screen, which moves here from the start of a new game) | `modes/school-mode.nyx` |
| 5. Applying | an evening at the desk, then posting it at the post office | The application is a short form in English with the German the player has (name, where they are from, why). Paying the fee from savings. | the reply builder, `school:<id>` flag |
| 6. The wait | three days | Life goes on: work, letters, the villager phase. The pen pal is excited. | |
| 7. The acceptance | the morning post after the wait | The letter of acceptance, in German with an English sheet clipped to it. A keepsake. | an item of kind keepsake |
| 8. The ticket | any time after | Mrs Signal at the halt: the ticket talk. Paid from savings. | her taught conversation |
| 9. Goodbyes | the last evening | Everyone the player got close to comes by, or is at the halt in the morning. Packing a keepsake from the shelf. | Sonder relationships |
| 10. The train | the next morning | The train leaves Maplebrook halt for Sternheim. For now the slice ends here with a card ("School life starts here"); arriving in the city is the next plan. | |

So the earliest a player leaves is about day 9; a player who takes their time can stay as long as they like.

## Days 1 to 5

The first week, for a player who does everything as it comes. German in **bold** is new that day.

| Day | Morning | Afternoon | Evening | German that day (new) |
| --- | --- | --- | --- | --- |
| 1, Monday | Wake in the bedroom. Mum at breakfast. The agency's letter on the doormat: pick a pen pal, write a first note in English, post it. Mr Fern offers the job. | Walk round the village, meet people (English). | Dinner with Mum. Bed. | **Hallo**, **Tschüss** (from the pen pal's profile card) |
| 2, Tuesday | First shift. Home letter 1 turns up in the post. | First round out west: three deliveries. | Desk: write back. | **Ich heiße ...**, **danke**; words `brief`, `freund` |
| 3, Wednesday | Shift; home letter 2. | Round: the farm. | Desk: study, or write back. | **Guten Morgen**, **Gute Nacht**; `ja`, `nein`, a word from the errand (`kuh`) |
| 4, Thursday | Shift; home letter 3 and a postcard. | Round: the garden centre. | Desk; or talk to Mrs Summer (English only, still). | **Wie geht's? Gut, danke.**; `gut`, `garten` |
| 5, Friday | Shift; home letter 4: the idea of moving. Pay for the week. | Round. | Dinner: the decision. | **Und dir?**, **Ich komme aus ...** |
| 6-7, weekend | Free | Free: Mum's errands, a walk west, the villager phase begins | Desk, friends | the villagers' phrases, one or two per talk |
| 8 onward | the schools' letters, applying, the wait, the acceptance, the ticket, the goodbyes, the train | | | home letters 5 to 8: **Bitte**, **Ich möchte ...**, **Ich verstehe nicht**, **Auf Wiedersehen** |

By the train the player has about 15 phrases from the pen pal, up to 10 more from villagers, and 30 to 40 words, close
to the "first chapter" Maplebrook already holds (39 phrases exist; region 1's 10 to 20 are the core). A player who skips
the villagers still has the pen pal's 15.

## What is kept, parked or breaks

**Kept and reused**

- Sonder's clock, day parts, schedules and relationships (P1 to P8, now in Nox, D-509): the routine runs on them.
- The pen-pal agency and the four pen pals (D-439 to D-441), moved into the world on day 1.
- Phrases, the phrasebook and collecting by saying (D-512); writing a phrase now collects it too.
- The conversation screen, taught conversations and topic talks (D-504, D-510, D-494): the villager phase.
- Talk temper and Sonder talks (D-514, D-517).
- The Maplebrook map, its bakery, square, post office and halt (D-511), the C13 errand givers (Mrs Penny, Mr Fern,
  Mrs Signal), all region 1 3D work (D-505 to D-508, D-515, D-516, D-518).
- The memory vault's review engine, for practising at the desk.
- The schools and their letters (D-448), moved from the start of a new game to step 4 of the chain.
- Keepsakes and their display (D-457), for the bedroom shelf and the acceptance letter.

**Parked (kept in the data, not reachable in the home-town slice)**

- **The road north.** The village gate stays shut ("the road north is closed"); the player leaves by train. Field Lane,
  Lindentown, Meadow Path, Darkwood and Steinburg, with the Field Lane topic talks (D-513) and their 3D work, wait for
  Dean to decide what the surroundings are (question 7).
- **Regions 2 to 12**, and the pen pals' twelve later letters: untouched; they wait until the city is planned.
- **The Schatten** (being hidden behind a switch in another thread) and Mrs Linden's talk about the shadow at your feet.
- **Mrs Linden's practice battle** and the onboarding schedule's region 1 introductions after Maplebrook.
- **Levels and experience** (left as they are).

**Breaks, and must be changed in the slices**

- **A new game's start.** It no longer opens the agency screen and the schools' letters before play; tests that set
  `LEXIFERA_AGENCY` or rely on the school screen at the start move to the new steps.
- **The gate.** Its requirement (the six phrase quests and `met-linde`) goes; the gate becomes a locked road.
- **Maplebrook's phrase quests** move from "before the gate" to the villager phase, and their gate descriptions go.
  Mum's greetings quest goes (Mum knows no German); its phrases come from the pen pal.
- **Tests that walk from Maplebrook to Field Lane** (the rig's new-game paths) need a start that puts them past the
  home town, as tests already skip onboarding.
- **The save.** Routine stats, the day of the routine and the reply history need a save format bump (15, or the next
  free one).

## Slices

Small, region-1-only PRs, each on its own branch from `nox-proto`, each running only its affected tests (the reviewer
runs the whole suite). Stories H0 to H10 on the board (epic `lexifera-home-town-daily-routine`).

| Story | Slice | Size |
| --- | --- | --- |
| H0 | This plan, the cards, D-519 to D-523 | S |
| H1 | The day on the clock: a HUD line for the time, the bedroom upstairs (bed sleeps and saves), the look by part of the day, routine state saved | M |
| H2 | The agency in the world: day 1 doormat letter, the first note, a new game starting in the bedroom; the old start screens retired | S |
| H3 | Home letters (content type or `Job` kind, Paulina first, then the other three) and the letter drawer at the desk | M |
| H4 | The reply builder, writing collects phrases, the pen pal's next letter reacting | M |
| H5 | Work at the post office: the shift, the English sorting shape, the letter in the post, pay | M |
| H6 | Willow End: the area, its people, the round and errands, the errand word hooks | L |
| H7 | Studying at the desk and the routine stats on the You page | M |
| H8 | The idea, the decision, the Moving checklist; the gate becomes a closed road | S |
| H9 | The villager phase: English talks that turn to German, the existing taught talks moved into it | M |
| H10 | Applying, the wait, the acceptance letter, the ticket, the goodbyes, the train and the end card | M |

Order: H1 and H2 first (the frame), then H3 and H4 (the German), H5 and H6 (the day's content), H7, then the chain (H8
to H10). Screenshots of each slice go to project files `lexifera-home-town/`.

## Open questions

Each is on its story with a recommendation; the provisional answers are in D-519 to D-523.

1. **Where does the player work?** Recommended: the post office, because the pen pal's letters come through it and the
   round takes the player out west. Alternative: the bakery. (H5)
2. **West or east, and its name?** Recommended: west, "Willow End" as a working name. (H6)
3. **The stats.** Recommended: Verständnis, Ausdruck and Mut, five ranks, opening extras only; levels stay parked.
   Alternative: bring back levels and experience as the routine's reward. (H7)
4. **The week.** Recommended: Sonder's week, Monday to Sunday, work Monday to Friday, weekends free. (H1)
5. **How long?** Recommended: the idea at home letter 4 (day 5), a three-day wait for the acceptance, leaving about day
   9 at the earliest. Dean's "a couple of days" may want it sooner. (H8, H10)
6. **How much German a letter carries.** Recommended: one phrase and two or three words a letter, the rest English.
   (H3)
7. **The road north.** Recommended: the gate stays shut and the train takes the player to Sternheim; the Field Lane to
   Steinburg areas wait until the surroundings are planned. Alternative: they become the home town's surroundings.
   (H8)
8. **Replies.** Recommended: choose lines from phrases you own, no free typing. (H4)
9. **The villager phase.** Recommended: six villagers know some German (the table above), only Mrs Signal's ticket is
   needed to leave. (H9)
10. **Arriving.** Recommended: for now an end card, then the existing Sternheim for testing; school life in the city is
    the next plan. (H10)
11. **Does Mum know German?** Recommended: no; her greetings quest goes and the pen pal teaches its phrases. (H2, H9)
12. **Can the player say "not yet" to moving?** Recommended: yes; the question comes back at dinner every other day.
    (H8)
