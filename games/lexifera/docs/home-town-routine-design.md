# The home hub: a slow daily routine before the move

Dean (2026-12-06): Maplebrook should be slow. The player spends quite a while at home, living an ordinary life in
English, before the move to the German land even comes up. The pen pal is the reason to learn German, not random people
in town. A day has a routine: work, messages from the pen pal, errands, studying, then bed, and again. After a couple
of days the idea of moving to Deutschland opens up, which leads to signing up at a school, waiting for the letter of
acceptance and taking the train to the city to start school life.

Dean's answers and notes on the drafts (same day):

1. **Work is some kind of task, a café or similar**; not important yet. **The pen pal texts**: a modern pen pal, so
   the game needs a phone, its screen and its mechanic.
2. **One open hub.** The game has two hubs: home and Deutschland. All of region 1 becomes one open-world hub the
   player moves around freely; there is no separate errand area and direction doesn't matter. The player leaves it and
   spends most of the game in Deutschland, and may come back now and then to check in on people.
3. **Stats are needs**: sleep, hunger, fun and the like, which give the player a reason to be social and to keep a
   routine. Balancing work and school adds to it later.
4. **No closed roads.** The player leaves by train, and only once they have the school's letter of acceptance and are
   ready to move. Nothing after the train matters yet: the hub has to set up the rest of the game properly.
5. **Conversations at home are in English.** Talking with most people is ordinary English, and that is what teaches
   the conversation mechanics. One or two people know a little German and can give the player some words and phrases;
   they show how German fits into the same mechanic, because in Deutschland German takes it over.
6. **The day's German comes from studying.** Studying in your room is part of the routine, and the reason to do it is
   wanting to talk to your pen pal more in German.
7. **Time is something to spend.** The day as the unit is right, and it should open up into choosing how to spend
   your time, as something you consume.

This plan is about the home hub only. Decisions D-520 to D-524 record it.

## What the player does, in one paragraph

You wake in your bedroom in Maplebrook. Your phone buzzes: you've just signed up to a social app, and it suggests four
people for your first friend, who all happen to live in Sternheim. You pick one to text. You text in English at first; your pen
pal slips the odd German word in, and you want to answer in kind. You have a job at the café on the square. Each day
you choose what to spend your time on: the shift, friends, the cinema, a walk to Darkwood, an evening at your desk
learning the German you want to say tomorrow. You talk with people (in English: this is home), and one or two of them
know a little German and show you some. After a few days your pen pal asks why you don't come to Sternheim. You decide
to go, apply to a language school, wait, and one morning the acceptance comes. With it in your hand the ticket office
sells you a ticket, you say your goodbyes and take the train.

## Rules for the home hub

1. **English first.** Everything at home works in English, conversations included. German comes in small pieces, each
   glossed the first time, and the player never needs a German word they haven't learnt.
2. **The pen pal is the reason, the desk is the source.** The player learns German by studying in their room, because
   they want to write to their pen pal in German. One or two people at home know a little German too.
3. **About one new phrase a day.** An evening of study teaches one phrase and two or three words; the rest is
   repetition (texts, replies, the drill).
4. **Time is the currency.** A day has a few parts to spend, and the player chooses what to spend them on. Walking
   around and talking take none; activities take a part.
5. **Nothing is lost by being slow.** Every step of the move can be done whenever the player gets to it.
6. **The hub sets up the game.** Every system the hub introduces (the phone, time and needs, relationships, studying,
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
  at different times of day, and talking to them is ordinary English (below).
- **Coming back later.** The hub stays in the game after the move: the player can take the train home to check in on
  people. Not built now, but nothing here should assume the player never returns.

## Time to spend

Sonder's clock already has four parts of the day (`morning`, `afternoon`, `evening`, `night`) and seven weekdays
(`sonder/sonder-calendar.nyx`), and the game already moves it (`LexiferaGame.PassTime`,
`Relationships.SleepUntilMorning`, the `rest` effect). The routine runs on that clock.

| Part | What usually happens |
| --- | --- |
| Morning | Breakfast; on working days the shift at the café |
| Afternoon | Free |
| Evening | Free: often the desk, friends, the phone |
| Night | Bed. Sleeping ends the day, refills sleep and saves. |

- **Spending it.** Each activity costs a part of the day: a shift, an evening of study, a film, going out with
  someone, a meal out, a long walk. Walking, talking and texting cost none. Every activity says what it costs before
  the player commits ("Study until bedtime? This takes the evening.").
- **The choice is the game.** Work pays, study gives German, fun and friends fill needs and build relationships. There
  is never time for everything, which is what makes the choice mean something. In Deutschland, school becomes one more
  thing that wants the player's time.
- **Opening it up.** The first slices spend whole parts of the day. Later, the day can break into finer pieces (hours,
  so a film takes two and a coffee one), shown on a day planner in the phone, so the player plans their day the way
  they would spend money.
- **Work days.** The café wants the player a few mornings a week (Monday to Friday to begin with). Missing a shift
  loses its pay.
- **The look follows the time.** Evening and night have their own looks (built in H1). A HUD line names the time.

## The phone

The player's phone is how the pen pal reaches them, and the first screen of the game after waking.

- **Opening it.** A key (and a pad button) opens the phone over the world; it closes with the same key or Esc. A
  notification slides in at the edge of the screen when a message comes, and the phone shows unread counts.
- **Apps**, starting small and growing in later slices:
  - **Messages**: conversations, one per person, newest first; a conversation shows the bubbles, the German in them
    glossed on demand, and a reply bar.
  - **Social** (a general social media app; working name): on day 1 you sign up (a woman or a man, as the agency
    asked before) and it suggests four people as your first friend, the four pen pals, who all happen to live in
    Sternheim (D-439). Choosing one adds them as a friend and opens your conversation in Messages. It replaces the
    agency's start screen. A person's handle unlocks as soon as you MEET them, whatever the relationship (even a bad
    one), and a **feed** shows what has been happening in their lives: since Sonder changes people's lives over time,
    the feed is how the player keeps up with people at home and, later, from Deutschland, and sees how things have
    affected them. Whether a person posts in English or German depends on who they are and, for a student, where they
    are in their own language learning. The feed starts with the first friend's posts (text first, photo posts later);
    other people's handles come with meeting them in later slices.
  - **Review** (a flashcard app over the memory vault's spaced repetition, which already exists): what is due today,
    reviewed in a minute or two anywhere, on the bus or waiting for a shift. It only brings back what the player has
    already learned; new German still comes from the desk. Reviewing is free (Dean): it takes no part of the day, so a
    player with a lot due can do it whenever they like, and studying stays the thing time is spent on.
  - **Later**: a day planner (time to spend, the shift days), the needs at a glance, the phrasebook, a camera (the photo
    mode already exists), the map.
- **Icons, then German names (Dean).** Every app has its own icon, so the player knows it by sight. At home the apps
  have English names; once the player has moved to Deutschland they switch to their German names (Nachrichten,
  Wiederholen, ...), all at once, not word by word as they are learned. Swapping the names on icons the player already
  knows teaches those words without a lesson. The same goes for the needs' names, and for other labels the player has
  learned by sight.
- **Built as a game screen** (a Chaos UI in the field guide's look family, but a phone shape), not a field guide page,
  so it can open anywhere, including while walking.
- **Built (H2, H11).** The phone opens with P or the pad's View button over the world, with Messages and Social
  (D-529). The Review app shows each due word, reveals its English and an example, and the player says whether they
  knew it; nothing moves the clock (D-530). The app names, the phone's title included, turn German once the flag
  `moved:deutschland` is set: Nachrichten, Wiederholen, and Social stays Social (D-531).

## The pen pal's texts

Badges are gone. The pen pal's twelve German letters were tied to them, so they wait for whatever takes their place out
of the school in Deutschland (something similar is coming), and they are written for later. The hub needs a run of
**home texts** of its own.

- **A day's texts.** The pen pal texts a few times a day at set parts of the day: good morning, something about their
  day, a question. A text arrives when the clock reaches its part, so the phone buzzes during the shift or on a walk.
- **English, with a hook.** The texts are casual English. The pen pal drops the odd German word or greeting, glossed,
  and says how nice it would be to talk in German one day. That is the hook: the player wants to answer in German.
- **They follow the player's German.** The pen pal writes back in the German the player has used: once the player has
  studied "Wie geht's?" and texted it, the pen pal answers "Gut, danke! Und dir?" and keeps using it. So the texts grow
  more German at the player's own pace.
- **Same story, different voices.** Each pen pal has their own run in their own voice (Paulina's café and cat, Ruben's
  bakery, Selin's cello, Fabian's old houses). The German they mirror is the same for all four.
- **They react.** A text answers the player's reply and what they did ("You went to the cinema? What did you see?").
- **They carry the story.** The texts are the player's first picture of Sternheim, and they plant the idea of moving.
- **Photos.** Friends send pictures now and then: photos of Sternheim, selfies, their cat or their dog. The social app's
  feed has photo posts too. A text or post line `photo: <shoot> | <caption>` shows as a captioned print (D-532), and
  each pen pal has one photo post to start.
- **Rendered by the engine (Dean).** A photo is a shoot staged in the game world: a `PhotoShoot` in
  `content/packs/german/photos/` names the area, the part of the day, the camera and the people in frame.
  `engine/tools/render-lexifera-photos.sh` renders each one through the photo studio mode and the picture bake turns it
  into `photos/<shoot>` for the phone (D-542). Pets wait for animal models.

### Replying

The reply bar offers lines, not a keyboard:

- **Each reply is an English line or a German phrase the player has learnt**, with its gap filled from words they
  have learnt (the phrasebook's `{word}` slots). A reply can be two or three bubbles.
- **German pleases the pen pal.** Answering in German, above all with what was studied the night before, raises
  closeness (Sonder affinity, closeness costs German). There is no wrong reply, only a warmer or cooler one; a phrase in
  the wrong place gets a gentle correction ("haha I think you mean Guten Abend, it's evening!").
- Writing a phrase collects it (as saying one does, D-512); writing a word makes it understood.

## Studying in your room

The desk in the bedroom is where the player's German comes from.

- **Why.** The pen pal is the reason: a text the player wants to answer in German, or a question in it, shows a small
  "learn how to say this" note, and the desk's lesson for tonight is chosen from what the pen pal has been talking
  about (greetings first, then how are you, then where are you from, food, work, plans).
- **A lesson takes the evening** (or any free part of the day): one phrase and two or three words, shown with English,
  heard, and then practised in a short drill (from the memory vault's review engine, which also brings back what is
  due). The phrase and words go into the phrasebook and the player's words, ready to text.
- **Repetition comes for free.** The next day's texts use the phrase, the reply bar offers it, and the drill and the
  phone's Review app bring it back. Skipping study means texting in English; nothing breaks.
- **About eight lessons before the move** gives about 8 to 15 phrases and 25 to 35 words, close to the first chapter
  of the phrasebook (39 phrases exist; region 1's core is 10 to 20). The lessons reuse the existing region 1 phrases.

## Needs

The routine's other stats are needs, in the spirit of life simulations: things that run down and give the player
reasons to go and do things, and to see people.

| Need | Runs down | Fills up | When low |
| --- | --- | --- | --- |
| **Sleep** | each part of the day awake | sleeping (bed at home; a nap on a bench a little) | the player yawns; at empty they fall asleep where they are and wake at home |
| **Hunger** | each part of the day | a meal at home, the café, the bakery, a picnic | at empty, Fassung starts lower in talks |
| **Fun** | work, studying | the cinema or arcade, a walk in the woods, a game with a friend, a photo | at empty, the player won't study ("too bored") |
| **Social** | each day without talking to someone | talks, going out, texting (a little) | at empty, fun fills slower |

- **Shown simply**: four small meters on the HUD (and in a phone app later), each with an icon, named in English at
  home. Once the player has moved, the names switch to German (Schlaf, Hunger, Spaß, Kontakte), like the phone's apps.
- **Gentle.** Needs nudge and never trap: nothing in the move needs a need to be full, and a need at empty has one mild
  effect, never a game over.
- **Work and school.** Later, school in Deutschland is a second thing that takes time, so balancing work, school,
  study and needs becomes the game's daily puzzle. The hub only introduces the needs.
- **Levels, experience and the battle stats stay parked**, as they are.
- **Money.** Shifts pay coins; meals, fun and the ticket cost them.

## The bedroom

The house gains a bedroom upstairs (built in H1): the bed sleeps until morning, refills sleep and saves; the desk is
where the player studies; the pinboard will hold the Moving checklist; the shelf shows keepsakes (D-457).

## Work: the café

A job is some kind of task. The recommendation is the café on Maplebrook's square (Mr Becker's bakery café): a shift is
a short English task (take orders and serve them), a few minutes of play, paid at the end. Its exact shape can change
later.

## Conversations at home

Conversations use the conversation screen (C3), in the world where the person stands (C14).

- **Most talks are English.** Ordinary conversations with the people of the hub: their day, the weather, the player's
  job, gossip about the village. The player picks what to say. This is where the conversation mechanics are learnt,
  with nothing at stake: choosing lines, reading the other person, Fassung, keeping a talk going. And it builds
  relationships before the move (Sonder).
- **One or two people know a little German.** Recommended: Mrs Summer next door, who grew up in the German land, and
  Mia, who has started German at school. A talk with them starts in English, and when it comes up they show the player
  some German: a phrase or two, glossed, fitted into the same screen, the player trying it back. That is the first
  taste of how German takes over the mechanic in Deutschland, where the other person's lines become German and
  unknown words are worked out from context.
- **What happens to what is built.** Maplebrook's taught phrase talks (D-510, D-511, C13) and Field Lane's German topic
  talks (D-513) were written for a German-speaking start. Most become English conversations (their speakers' lines
  rewritten in English); Mrs Summer's and Mia's stay taught German talks; the German content (phrases, topics) is kept
  for the lessons at the desk and for Deutschland.
- **Built (H9a, D-541).** Maplebrook's talks are English, each teaching one part of talking (choosing a line, working
  out a local word such as "parky", asking again with "Sorry?"). Mrs Summer and Mia start in English and then show a
  little German, with one German word to work out from context. Mia learns German at school and dreams of living in
  Sternheim: **an idea for later** is a scripted event where she moves to the city too (card H9c).

## From the idea to the train

| Step | When (at the earliest) | What happens |
| --- | --- | --- |
| 1. The idea | day 4 or 5 | The pen pal: "Why don't you come to Sternheim? There are language schools here." |
| 2. The decision | whenever the player chooses | Nobody asks: the player goes to Mum and tells her they want to go (Dean). That starts the Moving checklist on the pinboard. Until then the game waits. |
| 3. The schools | the next day | The three schools' brochures (today's school screen, moved here from a new game's start). |
| 4. Applying | any time | A short form, paid from savings, sent. |
| 5. The wait | three days | Life goes on. The pen pal is excited. People hear the news and talk about it. |
| 6. The acceptance | after the wait | The letter of acceptance, a keepsake. The player checks in at the post office each day until it has arrived (Dean); nobody else knows when it will come. |
| 7. The ticket | whenever the player chooses | The ticket office sells a ticket only to someone with the acceptance letter. Buying it is the second choice the player makes (Dean): it starts the moving events. |
| 8. Goodbyes | after the ticket | The moving events and a going-away party; people the player got close to say goodbye. |
| 9. The train | the morning after | The train leaves for Sternheim. The slice ends here with a card for now. |

No road is closed: the player can walk anywhere in the hub; the train is simply the only way to Deutschland, and it
needs the acceptance.

## Days 1 to 5

| Day | What happens | German (if the player studies) |
| --- | --- | --- |
| 1, Monday | Wake in the bedroom. The phone: sign up to the social app, pick a first friend, first texts in English. Breakfast with Mum. The café offers a job. Walk the hub. | the pen pal's "Hallo!" and "Tschüss!" |
| 2, Tuesday | First shift. Texts through the day. Evening: first lesson. | **Hallo, ich heiße ...**, **Tschüss**; two words |
| 3, Wednesday | Shift. A free afternoon somewhere in the hub. Mrs Summer shows some German. | **Guten Morgen**, **Gute Nacht**; `ja`, `nein` |
| 4, Thursday | Shift. A photo from Sternheim. | **Wie geht's? Gut, danke. Und dir?** |
| 5, Friday | Shift, pay for the week. The idea of moving; the player can tell Mum when they're ready. | **Ich komme aus ...** |
| 6 onward | The weekend, the schools, the wait, the acceptance, the train | **Danke**, **Bitte**, **Ich möchte ...**, **Ich verstehe nicht**, **Auf Wiedersehen** |

## What is kept, parked or breaks

**Kept and reused**: Sonder's clock, schedules and relationships; the pen-pal agency's four pen pals (now the social
app's suggested friends); phrases, the phrasebook and collecting by saying; the conversation screen, taught conversations and talk temper;
all region 1 maps, people and 3D work (D-505 to D-518, V5 for the open hub); the schools and their brochures;
keepsakes; the photo mode; the memory vault's review engine (the desk's drill).

**Parked**: regions 2 to 12 and the pen pals' later letters (until Deutschland is planned); the Schatten (hidden by its
switch); Mrs Linden's practice battle; levels and experience.

**Breaks, and changes in the slices**

- **A new game's start**: no agency or school screens before play; the agency becomes the phone's social app, the schools to the
  chain. Tests that set `LEXIFERA_AGENCY` or rely on those screens move with them.
- **The village gate**: its requirement goes; region 1 is open.
- **Maplebrook's phrase quests and Field Lane's German talks** become English conversations, except Mrs Summer's and
  Mia's; their tests change with them. Mum's greetings quest goes.
- **The save**: needs, the day's time, studied lessons and the message history need a save format bump.

## Slices

Small, region-1-only PRs, each on its own branch from `nox-proto`, each running only its affected tests (the reviewer
runs the whole suite). Stories on the board (epic `lexifera-home-town-daily-routine`).

| Story | Slice | Size |
| --- | --- | --- |
| H0 | This plan, the cards, D-520 to D-524 | S |
| H1 | The day on the clock and the bedroom: the HUD time line, the bedroom upstairs, the bed, the looks by part of the day | M |
| H2 | The phone: opening it, notifications, Messages, and the social app (sign up, first friend, their feed) replacing the agency's start screen | M |
| H3 | Home texts: English texts arriving by part of the day, the pen pal mirroring the player's German, Paulina first | M |
| H4 | Studying at the desk and replying: the evening lesson, the drill, the reply bar with studied phrases | M |
| H5 | Work: a shift at the café | S |
| H6 | The open hub: the gate goes, a use for each area, a new game starting in the bedroom | M |
| H7 | Time to spend and needs: activities that say what they cost, sleep, hunger, fun and social on the HUD | M |
| H8 | The idea, the decision, the Moving checklist | S |
| H9 | Conversations at home: English talks with most people, German with Mrs Summer and Mia | M |
| H10 | The schools, applying, the wait, the acceptance, the ticket, the goodbyes, the train | M |
| H11 | Phone extras: the Review app, German app names after the move, photo posts, photos rendered by the engine | M |

Order: H1, H2, then H3 and H4 (the German), H5 to H7 (the life), H8 to H10 (the move).

## Open questions

Answered by Dean (2026-12-06): where the player works (a café or similar, not important yet); the errand area (none:
one open hub); the stats (needs); the road north (open; the train needs the acceptance); who teaches German at home
(one or two people; most talks English); where the day's German comes from (studying, for the pen pal); time (a
resource to spend).

Still open, each on its story with a recommendation:

1. **Which needs?** Answered (Dean): sleep, hunger, fun and social to start. Still open: whether there should be
   more, or an adjacent mechanic that nudges the player to use the game's existing systems (the café, the desk, the
   cinema, talking to people). (H7)
2. **How fast do needs run down?** Answered (Dean): start with hunger and sleep emptying in about a day, fun and
   social in about two, and tune by playing. (H7)
3. **How finely is time spent?** Answered (Dean): whole parts of the day to start; Deutschland may change the
   schedule (hours on a day planner, or other parts). (H7)
4. **Replies.** Answered (Dean): lines from learnt phrases or English, no free typing. (H4)
5. **Which one or two people know German?** Answered (Dean): Mrs Summer and Mia. Idea for later: a scripted
   event where Mia eventually moves to the city too, so a friend from home turns up in Deutschland. (H9)
6. **How soon the idea of moving comes.** Answered (Dean): start with day 4 or 5 and a three-day wait for the
   acceptance, then tune by playtesting. It can be very slow: with enough content the prologue in the home town could
   run a whole in-game month, and how fast it goes may depend on the player's choices. (H8, H10)
7. **Who starts the move.** Answered (Dean): the player. Nobody asks; the player tells Mum they want to go, which
   starts the Moving checklist. Later, buying the ticket is what starts the moving events and the going-away party.
   (H8, H10)
8. **Does Mum know German?** Answered (Dean): no. (H6)
9. **The acceptance: email or letter?** Answered (Dean): a paper letter (a keepsake). The player checks in at the
   post office each day until it arrives; the pen pal doesn't know when it will come. (H10)
10. **Arriving.** Answered (Dean): an end card for now. A later design session covers Deutschland, where the game opens up and becomes the main loop; get the starter area working well first. (H10)
11. **The social app's name, and what unlocks a handle.** Answered (Dean): "Social" is fine. A handle unlocks as
    soon as you meet the person, so even with a negative relationship you can check in on their life and see how
    things have affected them; their posts follow Sonder's life changes. Posts are in English or German depending on
    who the person is and, for a student, where they are in their language learning. (H2, later slices)
12. **The Review app's cost.** Answered (Dean): free. Reviews take no part of the day, whenever the player likes,
    however many are due; new German comes only from the desk. (H4)
