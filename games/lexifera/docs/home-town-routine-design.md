# The home hub: a slow daily routine before the move

Dean (2026-12-06): Maplebrook should be slow. The player spends quite a while at home, living an ordinary life in
English, before the move to the German land even comes up. The pen pal is the main source of German at the start, not
random people in town. A day has a routine: work, messages from the pen pal to answer, errands, then bed, and again.
After a couple of days the idea of moving to Deutschland opens up, which leads to signing up at a school, waiting for
the letter of acceptance and taking the train to the city to start school life.

On villagers (same day): once the player has decided to move, and before the acceptance letter comes, talking with
people can lead them to mention that they know a little German and try to teach some. Those talks start in plain
English, so they double as the introduction to the conversation mechanics, and they build the player's relationships
before they leave.

Dean's answers to the first draft (same day):

1. **Work is some kind of task, a café or similar**; not important yet. **The pen pal texts**: a modern pen pal, so
   the game needs a phone, its screen and its mechanic.
2. **One open hub.** The game has two hubs: home and Deutschland. All of region 1 becomes one open-world hub the
   player moves around freely; there is no separate errand area and direction doesn't matter. The player leaves it and
   spends most of the game in Deutschland, and may come back now and then to check in on people.
3. **Stats are needs**: sleep, hunger, fun and the like, which give the player a reason to be social and to keep a
   routine. Balancing work and school adds to it later.
4. **No closed roads.** The player leaves by train, and only once they have the school's letter of acceptance and are
   ready to move. Nothing after the train matters yet: the hub has to set up the rest of the game properly.

This plan is about the home hub only. Decisions D-520 to D-524 record it.

## What the player does, in one paragraph

You wake in your bedroom in Maplebrook. Your phone buzzes: the Sternheim Pen-Pal Agency's app wants to know a little
about you, then shows you four people in Sternheim, and you pick one to text. You have a job at the café on the square.
Your pen pal texts through the day, mostly in English with a little German, and you answer with the German you have.
Between shifts you go where you like across the home land: Maplebrook, the fields, Lindentown, the meadows, the woods,
Steinburg. You eat, you see friends, you have some fun, you sleep. After a few days your pen pal asks why you don't
come to Sternheim, and once you decide to, people you have known all your life turn out to know a little German and
want to show you. You apply to a language school, wait, and one morning the acceptance comes. With it in your hand the
ticket office sells you a ticket, you say your goodbyes and take the train.

## Rules for the home hub

1. **English first, German as a gift.** Everything at home works in English. German comes in small pieces, each glossed
   the first time, and the player never needs a German word they haven't been given.
2. **The pen pal is the teacher.** Most early German comes through the pen pal's texts and the player's replies.
   People at home teach only in the villager phase, a little each.
3. **One new phrase a day.** A day brings one new phrase and two or three words, no more. The rest is repetition.
4. **The day is the unit.** Time moves by what the player does (a shift, a meal, a night's sleep), not by a clock in
   the background. Walking around and talking take no time.
5. **Nothing is lost by being slow.** Every step of the move can be done whenever the player gets to it.
6. **The hub sets up the game.** Every system the hub introduces (the phone, the clock and needs, relationships,
   phrases, conversations) carries on in Deutschland, so the hub is where the player learns how the game is played.
7. **Region 1 only.** Later regions may break while this is built (the region-1-first rule, 2026-12-06).

## The home hub

Region 1's six outdoor areas (Maplebrook, Field Lane, Lindentown, Meadow Path, Darkwood, Steinburg) and their
interiors become one hub, the home land. It is all English (D-442's names), open from the start, and walked freely in
the follow view.

- **Open.** The village gate's requirement goes: every area is reachable from day 1. Joining the six outdoor maps into
  one world without loading stops is the true-3D plan's V5 (D-500), built by that work; until then the exits between
  areas do the job.
- **Places with a use.** Each area gets something the routine needs: Maplebrook home, the café and the square;
  Lindentown shops, a cinema or arcade (fun), a park; the fields and meadows for walks and picnics (fun, quiet);
  Darkwood a place to explore; Steinburg the station and the border town. The train leaves from the station.
- **People with lives.** Everyone in the hub is already a Sonder person (P8) with a schedule; the routine shows them
  at different times of day. Field Lane's learners keep their German topic talks for the villager phase (below).
- **Coming back later.** The hub stays in the game after the move: the player can take the train home to check in on
  people. Not built now, but nothing here should assume the player never returns.

## The day loop

Sonder's clock already has four parts of the day (`morning`, `afternoon`, `evening`, `night`) and seven weekdays
(`sonder/sonder-calendar.nyx`), and the game already moves it (`LexiferaGame.PassTime`,
`Relationships.SleepUntilMorning`, the `rest` effect). The routine runs on that clock.

| Part | What usually happens |
| --- | --- |
| Morning | Breakfast; on working days the shift at the café |
| Afternoon | Free: errands, friends, places across the hub |
| Evening | Free: dinner, friends, studying, the phone |
| Night | Bed. Sleeping ends the day, refills sleep and saves. |

- **What moves the clock.** Activities take a part of the day: a shift, a meal out, a film, an evening of study, going
  out with someone, sleeping (to the next morning). Walking, talking and texting take none.
- **Work days.** The café wants the player a few mornings a week (the shift days are a setting of the job, Monday to
  Friday to begin with). Missing a shift loses its pay; the café owner notices.
- **The look follows the time.** Evening and night use the night look and lamps; morning and afternoon the day look.
- **A HUD line names the time**: "Tuesday, afternoon".

## The phone

The player's phone is how the pen pal reaches them, and the first screen of the game after waking.

- **Opening it.** A key (and a pad button) opens the phone over the world; it closes with the same key or Esc. A
  notification slides in at the edge of the screen when a message comes, and the phone shows unread counts.
- **Apps**, starting small and growing in later slices:
  - **Messages**: conversations, one per person, newest first; a conversation shows the bubbles, the German in them
    glossed on demand, and a reply bar.
  - **Pen Pal** (the Sternheim Pen-Pal Agency's app): the agency's questions on day 1 (woman or man) and the four
    profiles (D-439). Choosing one opens their conversation in Messages. It replaces the agency's start screen.
  - **Later**: a clock and calendar with the shift days, the needs at a glance, the phrasebook, a camera (the photo
    mode already exists), the map. The school's acceptance comes as an email in a Mail app.
- **Built as a game screen** (a Chaos UI in the field guide's look family, but a phone shape), not a field guide page,
  so it can open anywhere, including while walking.

## The pen pal's texts

The pen pal's twelve letters start after the first badge and are written for later. The hub needs a run of **home
texts** before them, written for someone with no German at all.

- **A day's texts.** The pen pal texts a few times a day at set parts of the day: good morning, something about their
  day, a question. A text arrives when the clock reaches its part, so the phone buzzes during the shift or on a walk.
- **Mostly English.** Texts are short and casual: English with German sprinkled in, a greeting, the day's phrase, a
  sign-off. Each German piece is glossed the first time (tap or hover to see the English).
- **One phrase and two or three words a day**, using everything before it again. Over about eight days that is about
  15 phrases from the pen pal.
- **Same German, different voices.** As with the letters, day N of every pen pal teaches the same phrase and words, in
  their own voice (Paulina's café and cat, Ruben's bakery, Selin's cello, Fabian's old houses).
- **They react.** A text answers the player's reply and what they did ("You went to the cinema? Kino!"). What the
  player did that day chooses which of a few words the next text teaches.
- **They carry the story.** The texts are the player's first picture of Sternheim, and they plant the idea of moving.
- **Photos.** Now and then the pen pal sends a photo of Sternheim (a picture of the city), and the player can send one
  back from the photo mode.

### Replying

The reply bar offers lines, not a keyboard:

- **Each reply is a phrase the player owns**, with its gap filled from words they own (the phrasebook's `{word}` slots),
  or an English line. A reply can be two or three bubbles.
- **The texts ask things back.** Answering in German pleases the pen pal more (Sonder affinity, closeness costs German).
- **There is no wrong reply**, only a warmer or cooler one; a phrase in the wrong place gets a gentle correction
  ("haha I think you mean Guten Abend, it's evening!").
- Writing a phrase collects it (as saying one does, D-512); writing a word makes it understood.

## Needs

The routine's stats are needs, in the spirit of life simulations: things that run down and give the player reasons to
go and do things, and to see people.

| Need | Runs down | Fills up | When low |
| --- | --- | --- | --- |
| **Sleep** | each part of the day awake | sleeping (bed at home; a nap on a bench a little) | the player yawns; at empty they fall asleep where they are and wake at home |
| **Hunger** | each part of the day | a meal at home, the café, the bakery, a picnic | at empty, Fassung starts lower in talks |
| **Fun** | work, studying | the cinema or arcade, a walk in the woods, a game with a friend, a photo | at empty, the player won't study ("too bored") |
| **Social** | each day without talking to someone | talks, going out, texting (a little) | at empty, the pen pal's texts get a "you seem quiet" line, and fun fills slower |

- **Shown simply**: four small meters on the HUD (and in a phone app later), named in English at home; German names can
  come in Deutschland as the player learns them.
- **Gentle.** Needs nudge and never trap: nothing in the move needs a need to be full, and a need at empty has one mild
  effect, never a game over.
- **Work and school.** Later, school in Deutschland is a second thing that takes time and fills nothing, so balancing
  work, school and needs becomes the game's daily puzzle. The hub only introduces the needs.
- **Levels, experience and the battle stats stay parked**, as they are.
- **Money.** Shifts pay coins; meals, the cinema and the ticket cost them.

## The bedroom

The house today is one room (`ahornbach-home`). It grows a bedroom upstairs, a second interior reached by stairs:

- **The bed**: sleep until morning (the `rest` effect), refill sleep, save.
- **The desk**: study (a short phrase drill over the phrasebook, from the memory vault's review engine), which takes the
  evening. Studying is optional: the pen pal is the teacher; the desk is for practice.
- **The pinboard**: the Moving checklist once the player decides to move.
- **The shelf**: keepsakes, as the Brunnengasse home shows them (D-457).

## Work: the café

A job is some kind of task. The recommendation is the café on Maplebrook's square (Mr Becker's bakery café):

- **A shift** is a short task in English: take orders and serve them (match the order to the plate), a few minutes of
  play. Its exact shape can change later.
- **Pay** at the end of the shift.
- **German at work?** None needed. A German tourist ordering in German can come in the villager phase.

## The villager phase

Once the player has decided to move, talking to people can bring it up. Word gets round that the player is moving to
the German land, and some people turn out to know a little German:

1. **The talk starts in English**, a normal conversation through the conversation screen (C3, in the world as C14
   puts it): the player picks what to say. That teaches the screen, the choices and Fassung with nothing at stake.
2. **Then they try their German.** "Oh, the German land? My gran was from there. She always said ..." The rest of the
   talk is a taught conversation (D-510): a phrase or two, glossed, the player tries it back.
3. **It builds the relationship.** A person who shared their German is closer afterwards (Sonder), and says goodbye.

Maplebrook's existing taught conversations (D-510, D-511, C13) become these talks, and Field Lane's learners (D-513)
are the hub's first people to talk with in German. Who knows German, and why:

| Person | Why | What they teach (existing phrases) |
| --- | --- | --- |
| Mrs Summer, next door | she grew up in the German land | Wie geht's? Gut, danke. Und dir? |
| Mr Becker, the café | his gran's recipes are in German | Ich möchte ..., bitte |
| Mia | she started German at school this year | Wie bitte? Noch einmal, bitte. Ich verstehe nicht. |
| Mr Maple | he once walked to the German land | Wo ist ...? da links, da rechts, geradeaus |
| Mrs Penny, at the market | she sells to German tourists | Das kostet ... Das ist teuer. Ich nehme das. |
| Mrs Signal, at the halt | she sells tickets to Sternheim | Eine Fahrkarte nach ..., um ... Uhr |
| Field Lane's learners (Lena and others) | learning German themselves | their topic talks (C6) |

All are optional; the pen pal's German is enough on its own. Mum doesn't know German: she is the anchor at home, and
the one who has to be told.

## From the idea to the train

| Step | When (at the earliest) | What happens |
| --- | --- | --- |
| 1. The idea | day 4 or 5 | The pen pal: "Why don't you come to Sternheim? There are language schools here." |
| 2. The decision | that evening, or any later evening | At dinner the player tells Mum: "I want to go" or "Not yet" (asked again later). The Moving checklist goes on the pinboard. |
| 3. The villager phase | from the next day | People can bring up the move (above). |
| 4. The schools | the next day | The three schools' brochures (today's school screen, moved here from a new game's start) come by email, or by post. |
| 5. Applying | any time | A short form, paid from savings, sent. |
| 6. The wait | three days | Life goes on. The pen pal is excited. |
| 7. The acceptance | the morning after the wait | The letter of acceptance. A keepsake. |
| 8. The ticket | any time after | The ticket office sells a ticket only to someone with the acceptance letter. |
| 9. Goodbyes | the last evening | People the player got close to say goodbye. |
| 10. The train | the morning after | The train leaves for Sternheim. The slice ends here with a card for now. |

No road is closed: the player can walk anywhere in the hub; the train is simply the only way to Deutschland, and it
needs the acceptance.

## Days 1 to 5

| Day | What happens | German (new) |
| --- | --- | --- |
| 1, Monday | Wake in the bedroom. The phone: the agency's app, pick a pen pal. Breakfast with Mum. The café offers a job. Walk the hub. First texts in the evening. | **Hallo**, **Tschüss** |
| 2, Tuesday | First shift. Texts through the day. | **Ich heiße ...**, **danke**; two words |
| 3, Wednesday | Shift. A free afternoon somewhere in the hub. | **Guten Morgen**, **Gute Nacht**; `ja`, `nein`, a word from the day |
| 4, Thursday | Shift. A photo from Sternheim. | **Wie geht's? Gut, danke.** |
| 5, Friday | Shift, pay for the week. The idea of moving; the decision at dinner. | **Und dir?**, **Ich komme aus ...** |
| 6 onward | The weekend, the villager phase, the schools, the wait, the acceptance, the train | **Bitte**, **Ich möchte ...**, **Ich verstehe nicht**, **Auf Wiedersehen**, plus the villagers' |

By the train the player has about 15 phrases from the pen pal, more from the people who shared theirs, and 30 to 40
words.

## What is kept, parked or breaks

**Kept and reused**: Sonder's clock, schedules and relationships; the pen-pal agency and the four pen pals (now in the
phone); phrases, the phrasebook and collecting by saying; the conversation screen, taught conversations, topic talks and
talk temper (the villager phase); all region 1 maps, people and 3D work (D-505 to D-518, V5 for the open hub); the
schools and their brochures; keepsakes; the photo mode; the memory vault's review engine.

**Parked**: regions 2 to 12 and the pen pals' later letters (until Deutschland is planned); the Schatten (hidden by
D-526's switch); Mrs Linden's practice battle; levels and experience.

**Breaks, and changes in the slices**

- **A new game's start**: no agency or school screens before play; the agency moves into the phone, the schools to the
  chain. Tests that set `LEXIFERA_AGENCY` or rely on those screens move with them.
- **The village gate**: its requirement goes; region 1 is open.
- **Maplebrook's phrase quests** stop being needed for anything and move to the villager phase. Mum's greetings quest
  goes.
- **The save**: needs, the routine's day and the message history need a save format bump (the next free one).

## Slices

Small, region-1-only PRs, each on its own branch from `nox-proto`, each running only its affected tests (the reviewer
runs the whole suite). Stories on the board (epic `lexifera-home-town-daily-routine`).

| Story | Slice | Size |
| --- | --- | --- |
| H0 | This plan, the cards, D-520 to D-524 | S |
| H1 | The day on the clock and the bedroom: the HUD time line, the bedroom upstairs, the bed, the look by part of the day | M |
| H2 | The phone: opening it, notifications, Messages, and the Pen Pal app replacing the agency's start screen | M |
| H3 | Home texts: the content, Paulina first then the other three, arriving by part of the day | M |
| H4 | Replying with phrases, collecting by writing, the pen pal reacting | M |
| H5 | Work: a shift at the café | S |
| H6 | The open hub: the gate goes, a use for each area, a new game starting in the bedroom | M |
| H7 | Needs: sleep, hunger, fun, social, on the HUD; meals, fun places | M |
| H8 | The idea, the decision, the Moving checklist | S |
| H9 | The villager phase | M |
| H10 | The schools, applying, the wait, the acceptance, the ticket, the goodbyes, the train | M |

Order: H1, H2, then H3 and H4 (the German), H5 to H7 (the life), H8 to H10 (the move).

## Open questions

Answered by Dean (2026-12-06): where the player works (a café or similar, not important yet); the errand area (none:
one open hub); the stats (needs); the road north (open; the train needs the acceptance).

Still open, each on its story with a recommendation:

1. **Which needs?** Recommended: sleep, hunger, fun, social to start. (H7)
2. **How fast do needs run down?** Recommended: hunger and sleep empty in about a day, fun and social in about two.
   Tuned by playing. (H7)
3. **How much German a day?** Recommended: one phrase and two or three words. (H3)
4. **Replies.** Recommended: lines from owned phrases, no free typing. (H4)
5. **How soon the idea of moving comes.** Recommended: day 4 or 5; a three-day wait for the acceptance. (H8, H10)
6. **Saying "Not yet".** Recommended: allowed; asked again at dinner every other day. (H8)
7. **Does Mum know German?** Recommended: no. (H6)
8. **The acceptance: email or letter?** Recommended: a paper letter by post (a keepsake), announced by a text from the
   pen pal. (H10)
9. **Arriving.** Recommended: an end card for now. (H10)
