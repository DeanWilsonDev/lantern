# Conversations instead of word battles

Dean (2026-12-06): "I think we might need to consider a combat overhaul. I think we might need a more guided and
conversational approach instead of just clicking on random words and selecting its meaning." Beginner quests in a
bigger first town teach a starter set of words and phrases. In region 1 the player uses those phrases, and the other
person answers with sentences that are mostly understood, with one word missing that the player has to work out to keep
the conversation going. Understood words join the collection afterwards and can be used again. The player's moves are
chosen for them from the words they know and what the conversation needs. Misunderstanding too many words costs all
their composure, and the conversation is lost. Some people speak with too many unknown words, and failing them can hurt
how they feel about the player in Sonder. "We are naturally moving away from this idea of battling and are moving to
just conversing and having Sonder and the collection of words take the place of RPG elements."

This note is the design for that: what a conversation is, how a turn works, where the sentences come from, how it maps
onto what the game already has (the Schatten, Fassung, trainers, Leerstellen, the Shadow milestones, Sonder), the bigger
first town, and the slices to build it in. Dean approved the direction on 2026-12-06 and will adjust the details from
playing it. Story C1, the sentence index, is built (D-492, 6,478 sentences), and story C2, the conversation rule set (D-491), with
one test conversation that nothing in the world starts yet; the rest is not built. The provisional choices are recorded as D-486 to
D-490 in `docs/decisions.md`, the questions are on the stories of the epic
`lexifera-conversations-replace-word-battles`, and building waits for Dean's approval.

Written 2026-12-06 against `nox-proto` at `baf8532c` (save format 13, decisions up to D-482 merged; PR #407 holds
D-482 and D-483, PR #408 holds D-484 and PR #411 holds D-485).

## Why the word battle stops working

The word battle was a monster battle with a quiz bolted to each move: pick a word, answer a question about it, deal
damage. The story has since moved under it.

- **The player was never talking to anyone.** A trainer's "move" was a word with no sentence around it, and the
  player's answer was a question about their own word. Nothing in the fight was a conversation, although the story says
  every fight is two selves talking.
- **Words had no context.** Clicking "Käse" and naming its article teaches the article, not when anyone says Käse.
- **The RPG layer is now the odd one out.** No party, no catching, no evolution (S1 to S6). What is left of the monster
  battle is levels, damage numbers and stat stages, and they no longer mean anything in the story. Sonder and the word
  collection already carry the growth the story is about.
- **The learning model is right underneath.** Comprehensible input (Krashen's i+1) says learners acquire language from
  messages they understand, with a little just beyond them. A sentence where everything is known but one word, in a
  situation that makes it guessable, is exactly that. The game already has most of what it needs to build such
  sentences (below).

## What a conversation is

A **conversation** (ein Gespräch) replaces a fight with a person. It is a new rule set, `conversation`, beside
`monster-battle`, `gap-fill`, `sort` and the rest (`rules/rule-sets.nyx`), so it plugs into the battle framework the
same way every other rule set does: a challenge names it, the battle screen shows it, and the outcome goes through
`BattleOutcome`.

A conversation has:

- **Someone to talk to**, with a `speaker` kind (child, learner, native, official, the player's own Shadow) that sets
  how they talk, and, for a named person, their Sonder id.
- **A situation** (`context`): meeting, asking the way, at the bakery, small talk about the weather, a complaint. The
  situation decides what the player's lines may be and makes the missing words guessable.
- **A number of exchanges**, each one the player's line and the other person's answer. Three to five in region 1.
- **Fassung**, the player's composure, which misunderstanding costs. At zero the player freezes and the conversation
  is lost (as the story already defines Fassung: "losing it means freezing and falling silent").
- **Understanding** (Verstehen), a second bar that fills as the conversation goes well. A conversation is won when the last
  exchange's answer has been worked out (right or wrong) with Fassung still above zero; a wrong last answer that takes
  Fassung to zero loses it.

### One exchange

1. **The player's line.** The game offers two or three lines the player could say now, built from the phrases and
   words they know and fitting the situation (D-487). The player picks one. Lines are German with the English under them
   while the phrase is new, then German only. A line that doesn't fit what was just said ("Tschüss!" when asked your
   name) is possible: it doesn't cost Fassung, but the other person is puzzled and Understanding doesn't move.
2. **Their answer.** The other person answers in German. Every word the player has collected is shown plainly; the one
   word they haven't is the **Leerstelle**, shown as a highlighted gap or as the unknown word itself, depending on the
   kind of question (below).
3. **Working it out.** The player answers what the Leerstelle means, from four choices. Right: Understanding rises,
   the word is marked understood, and the conversation moves on. Wrong: Fassung falls, the right meaning is shown in
   context ("Bäckerei: the bakery. She said: the bakery is over there."), and the conversation still moves on, so a
   mistake never blocks the story of the talk.
4. **Repair.** Instead of guessing, the player can say a repair phrase they know: "Wie bitte?", "Noch einmal, bitte",
   "Langsamer, bitte", "Was bedeutet ...?" (D-488). The other person says it again in a simpler way, with the
   Leerstelle swapped for a word the player knows or explained in other words. Repair costs a little Fassung, less than a
   wrong guess, and some people's patience (from Sonder's personality) runs out after a repair or two.

### Winning, losing and what is kept

- **Won** (the last exchange's answer worked out with Fassung left): every understood word is collected (it joins the
  collection if new, and counts one landing towards mastering it); every word the player said counts a landing too.
  With a named person, the talk is a Sonder interaction event: they like the player more, more the more was understood.
- **Lost** (Fassung reaches zero): the player falls silent and the talk ends politely ("Kein Problem. Tschüss!"). The
  words they did understand are still collected, so a lost conversation still teaches. The words they missed are
  **seen** (as words in a fight are today) and come back sooner. With a named person, Sonder records an awkward moment:
  a small fall in liking, more with an impatient person (D-489). The player stays where they are; there is no blackout to
  the last heal point (the old "losing" was the monster battle's).
- **Too many Leerstellen.** Some speakers say sentences with two or three unknown words. Each is asked in turn, so a
  sentence of three Leerstellen can cost three misses. Officials, fast natives and people in a hurry talk like this, which
  is why they are hard and why repair phrases matter. A sentence where the player can't follow anything (every content
  word unknown) asks for the meaning of the whole sentence instead, as the opponent's `sentence-meaning` question does
  today.

### Fassung

Fassung stays the one meter the player sees and the same number underneath (`health`). It falls on a wrong guess (a
quarter of a region-1 bar), on a repair (a tenth) and on a line that falls flat (nothing). It comes back with rest at
home, at an inn, with tea, and slowly over a part of the day. Its size grows with each Shadow milestone. There is no
damage formula, no attack, no defence and no type chart in a conversation.

## Where the sentences come from

Everything hangs on finding answers that are **known but for N words** for this player right now. The game already has
the pieces:

- **Lexicon example sentences.** 3,869 sentences (one or more per word, with English, a gap and a blanked form).
- **`word-forms.calamus`** maps 21,760 inflected forms to their word ids, so "gegessen" counts as "essen".
- **Grammar words are collectable** (D-435), so articles and pronouns can be known or unknown like any word.
- **Quest boards, letters and dialogs** are more German text, already tied to regions.

A check over the lexicon's example sentences (2026-12-06, a throwaway script) found that, with the word-forms table,
106 sentences resolve every token to a word id, 1,108 leave one token unresolved and 1,771 two. The unresolved tokens
are almost all articles, pronouns and their forms (die, der, das, ich, wir, ein, den, im, du, nicht, war ...). So a
table of about 200 function-word forms makes nearly the whole corpus countable.

That gives a **sentence index** (slice C1): every German sentence the pack has, as tokens with word ids, its English,
its region and topic, and which situations it fits. It is built by a content tool, as the other generated content is,
and baked into `content.json`. At run time, picking an answer is a search: among the sentences that fit this
situation and this speaker, take one whose unknown words for this player number exactly N, preferring the unknown word
that the region teaches next.

What the index can't do alone is region 1: a player who knows twenty words matches almost no lexicon sentence. So
region 1 and 2 conversations are **written**, as short scripts per situation with slots (`Ich heiße {name}.`, `Die
{place} ist {direction}.`), and the slot is where the Leerstelle goes. The written scripts are a few dozen per region;
from region 3 the index takes over and the scripts only give the situation's shape.

## Phrases

A phrase is a fixed chunk learned whole before its parts: "Wie geht's?", "Ich heiße ...", "Woher kommst du?",
"Entschuldigung, wo ist ...?". A beginner talks in phrases long before grammar, and the player's lines are built from
them.

- **Phrase** becomes a content type: its German, English, the situations it fits (greet, introduce, ask-name,
  ask-how, ask-where, thank, apologise, repair, farewell, agree, refuse, order), its slots and the words in it.
- **The phrasebook** is the player's collection of phrases, a page in the field guide beside the words, grouped by
  situation. Phrases are collected the same way words are: taught by a person, or understood in a conversation and
  then used.
- **The player's lines** in a conversation are the phrases that fit the situation, with their slots filled from words
  the player has collected (D-487).

The existing word slots (four, plus one a milestone, up to sixteen) and the ability list stop mattering: the game picks
from the whole collection by situation. The question is on story C10.

## How it maps onto what exists

| Today | In conversations |
| --- | --- |
| Monster battle with trainers (`monster-battle`, 428 German challenges) | `conversation` rule set; the trainer is a person to talk to, their challenge names a situation, a speaker kind and their topic words. The example pack keeps the monster battle. |
| Schatten, levels, experience, four stats | The Schatten stays, as the self that speaks: its look still comes from topic ranks and play. Levels, experience, Ausdruck, Verständnis and Tempo have nothing to drive in a conversation (question on C10). |
| Fassung (health) | Fassung, composure, the one meter (above). |
| Word slots, ability list | The phrasebook and the whole collection; lines chosen for the player. |
| Move check (`german-words`) and its question kinds | Kept, and used inside the exchange: the meaning of a Leerstelle is a `meaning` question; later regions ask the player's own line with a grammar gap (article, ending, case), so the introductions schedule (onboarding design) still opens kinds in order. |
| Bonus word, repeat penalty, word effects | Retired for the German pack: there is nothing to boost or daze in a conversation. Repair phrases take the place of tactics. |
| Topic ranks | Still from mastery; they open harder words of a topic, so which Leerstellen a person may use with the player. |
| Leerstellen (S4, the wild monsters as placeholders) | The Leerstelle is now literally the gap in a sentence. Wild encounters become short overheard moments (question on C9); the compendium's Leerstellen page lists the words that were missing and how often. |
| Allies (P5) | Still assist, never speak for the player: a friend softens a miss, a mentor keeps the English under lines longer, a rival adds a bonus to Understanding, a partner takes the first miss. No ally at a milestone. |
| Shadow milestones (PR #407) | An inner conversation with that part of the Shadow (the fear of sounding stupid, homesickness, ...), at the region's hardest words, faced alone. The certificate still comes by post. |
| Sonder (P1 to P8) | Every person on the maps is someone in Sonder (#408), so every conversation with them is an interaction event; how well the player understood feeds familiarity and liking; the conversation tiers (small talk, plans, feelings) decide which situations a person will talk about. |
| Quests, jobs, minigames | Unchanged. Sorts, sentence tables and quizzes stay as practice; jobs stay as the main source of coins. |
| Coins from trainers | Question on C6: people don't pay you for talking. |

## The first town grows

Maplebrook (Ahornbach) is where the player learns their first German, before the gate. Today it has Mum, Mr Maple,
Mrs Linden, Mia, Frau Sommer next door and a shoemaker, the practice battle and Mr Maple's greetings gap-fill at the
gate. The new version is a little bigger and is the phrasebook's first chapter (slice C5, D-490):

- **The map grows by about half**, with a small square, a bakery, a train halt and the road north. The English land
  stays English: the German comes from people who moved here from the German land, or who learnt German, and teach the
  player a few phrases each.
- **Six small quests**, each a person, a few phrases and one taught conversation where every word is glossed:
  1. Mum: Hallo, Tschüss, Guten Morgen, Gute Nacht (greet, farewell).
  2. Mrs Linden: Ich heiße ..., Wie heißt du?, ja, nein (introduce, ask-name), and the Schatten.
  3. Frau Sommer, from the German land: Wie geht's?, Gut, danke, Und dir? (ask-how).
  4. The baker: Bitte, Danke, Ich möchte ..., ein Brot, ein Brötchen (order, thank).
  5. Mr Maple: Wo ist ...?, hier, da, links, rechts (ask-where).
  6. Mia: Wie bitte?, Noch einmal, bitte, Ich verstehe nicht (repair).
- **About 20 phrases and 30 words** by the gate, which asks for the phrasebook's first chapter instead of the greetings
  gap-fill. Mr Maple's greetings become the last taught conversation: a whole talk with nothing glossed.
- **The first conversation outside** (Field Lane's first walker) uses only those words and phrases plus one new word a sentence, the Leerstelle: a
  word guessable from the situation (a cognate first: Haus, Hund, Name).

A sample from Field Lane, Lena, a learner (placeholder writing):

> **You** (greet): Hallo!
> **Lena:** Hallo! Ich heiße Lena. Wie heißt du?
> **You** (introduce): Ich heiße Sam.
> **Lena:** Ich wohne in Lindenstadt. Und du?   *Leerstelle: wohne. Choices: live, work, eat, sleep*
> **You** (answer): Ich wohne in Ahornbach.
> **Lena:** Ahornbach ist **klein**, oder?   *Leerstelle: klein. Choices: small, old, cold, far*
> **You** (agree): Ja!
> **Lena:** Tschüss, Sam! Bis bald!   *Leerstelle: bald. Repair: "Wie bitte?" makes her say "Bis morgen!"*

Won: wohnen, klein and bald are collected; Lena knows the player a little.

## Mockup

`conversation-mockup.png` beside this note (also in project files, `lexifera-conversations/`) is a first look at the
screen, drawn over today's battle screen: the other person's line in a speech bubble with the Leerstelle highlighted,
the four meanings, the player's lines as phrase cards, and Fassung and Understanding as two bars. A mockup, not a
design.

## Dynamic conversations: topics and building your own reply

Dean (2026-12-06), after C2: "the person you are talking to might bring a topic to the table, and you have your pool of
words to help you build a sentence, and then the person responds to it, and you have to understand it and then respond
again." This replaces C2's fixed list of exchanges with a small engine. Dean chose it (2026-12-06), and was clear that
it is game AI in the older sense: rules over hand-written content, fully offline, with no language model anywhere.

- **Topics.** A person has topics they like (from Sonder's personality and their job: the baker likes food, the
  neighbour the weather), and a situation adds its own (meeting someone: names, where from). They open with a line on
  one of them and may move to another when a topic runs dry.
- **Moves.** A topic is a small map of moves, each with what it asks for: *ask* (Woher kommst du?), *tell* (Ich komme
  aus ...), *opinion* (Das ist lecker), *agree* and *disagree*, *ask back* (Und du?), *change topic* and *goodbye*. Each
  move names the moves that may follow it.
- **Building the player's reply.** The player first picks what to do (one of the moves that may follow), then fills its
  slots from their own collected words as tiles: `Ich mag [food]`, `Ich komme aus [place]`, `Das ist [adjective]`. A
  slot names a kind and a topic, so only fitting words of the player's collection are offered, already in the right
  form. The words the player knows decide what they can say.
- **The other person reacts to what was said.** Their answer is chosen by the move the player made and the word in
  its slot (its topic and tags: bread, cold, far away), from lines written per topic and move, with slots of their own.
  Among the lines that fit, the one whose unknown words come closest to the speaker's N (C2) is said, so the
  Leerstellen stay one or two a sentence. Working them out is C2's step, unchanged.
- **The end.** A conversation ends with a goodbye from either side, when the person's topics run out, or when Fassung
  does. Fassung, repair, understanding and what is kept stay as C2 has them. A long, varied talk counts for more in
  Sonder (C7).
- **Where the lines come from.** Written by hand per topic and move, in the content, and checked by the sentence index
  tool (C1): every word known to the pack, grammar in the forms the pack has. The game picks among them by rules at run
  time. No language model is used, neither in the game nor to write the lines, and nothing needs a network.

Slice C12 builds it, on top of C2 (whose fixed exchanges stay as the "script" mode for taught conversations). C3's
screen needs the tiles for it. **Built 2026-12-06 (D-494):** the `topic-talk` rule set, two topics (herkunft, essen)
and Lena's test talk `feldweg-plaudern-lena`; until C3 the moves and tiles show as battle choices.

## Slices

**Region 1 first (Dean, 2026-12-06).** While the design is still moving, every slice is built for region 1 only (the
English road and Maplebrook up to the first German conversations), in small, fast steps. Later regions may break and
are fixed only once Dean is happy with region 1; then the changes are pushed out region by region. So:

- C3 (screen), C4 (phrases), C5 (Maplebrook), C6 (trainers), C7 (Sonder) and C12 (topics) are built for region 1's
  people and places only.
- C8 (Shadow milestones), C9 (wild encounters) and C11 (regions 2 to 12) wait until region 1 is settled.
- No random encounters any more (Dean, 2026-12-06): the player talks to people they can see in the world, which is moving
  to a free-moving 3D camera. C9's wild encounters retire; a conversation starts by walking up to someone.
- C10 (retiring levels, experience, stats and word slots) may be done early if region 1 needs it. Until the later
  regions move to conversations it breaks their monster battles: trainers there would fight with no levels or stats
  behind them. That is accepted.
- Nothing built so far breaks a later region: the conversation rule sets sit beside the monster battle, and no content
  outside the test talks uses them yet.

| Slice | What | Size | Can start before approval? |
| --- | --- | --- | --- |
| C1 | Sentence index: function-word forms, a content tool that tokenizes every German sentence the pack has, `Sentence` in the contract, a content check that every token resolves | M | Yes: content and a tool only, nothing plays differently |
| C2 | The `conversation` rule set, content-neutral: exchanges, Fassung, Understanding, N unknown words, repair, the outcome; one test challenge | M | Yes, behind a rule set no content names yet |
| C3 | The conversation screen (Chaos): speech bubbles, the gap, line cards, the two bars; screenshots. Built 2026-12-06 (D-504): bubble and talk panel; the "You said" card waits for C4 | M | After C2 |
| C4 | Phrases: the content type, the phrasebook (save format, next free version), its field guide page, repair phrases | M | After Dean's answers on C4. Content type and phrasebook built 2026-12-06 (D-512): ten region 1 phrases, collected when said in a talk, save format 14, and a Phrases tab in the field guide |
| C5 | Maplebrook grows: the map, six phrase quests, taught conversations, the gate | M | After Dean's answers on C5 |
| C6 | Region 1's trainers become conversations (written scripts per situation, a conversion script for the challenges) | L | After C2 to C5. Field Lane built 2026-12-06 (D-513): all seven people start topic talks on hand-written topics when you walk up to them |
| C7 | Sonder: conversations as interaction events, the awkward moment on a loss, patience for repair, tiers decide situations | M | After C2. Events and the awkward moment built 2026-12-06 (D-514): a talk with someone on the map brings them closer by how much was understood, and a lost one is a little conflict. Patience and closeness built too (D-517): an impatient person allows one repair fewer, a patient one one more, and a friend gives more Fassung |
| C8 | Shadow milestones as inner conversations | M | After C6 and PR #407 |
| C9 | Wild encounters and the Leerstellen page | S | After Dean's answer on C9 |
| C10 | Retire what conversations leave behind in the German pack: levels, experience, stats but Fassung, word slots, bonus word and effects | M | Last, after Dean's answers on C10 |
| C12 | Dynamic conversations: topics and moves as content, the player's reply built from word tiles, replies chosen by move and word, the conversation ending on a goodbye; Lena's test talk as a topic talk | L | After C2 (built 2026-12-06) |
| C11 | Regions 2 to 12: written scripts per situation for region 2, then the sentence index from region 3, region by region | L | After C6 |

C1 and C2 are safe to start straight away: neither changes how the game plays, and both are needed whatever Dean
decides about the questions. C3 follows C2. Everything that changes what the player meets waits for approval.

At most three code threads at once, as before. C2 and C10 both touch `rules/monster-battle.nyx`'s neighbours and the
battle mode; don't run them together.

## Questions for Dean

Each is also on its story. Questions 1 to 6 and 10 are answered provisionally with the recommendation (D-487 to D-490); questions 7, 8, 9, 11 and 12 (on C10, C9, C6 and C8) stay open with no provisional answer, because they retire or reshape things already built.

1. **Do players pick their line, or is it picked for them?** Recommended: the game offers two or three lines that fit,
   and the player picks one (D-487). Picking keeps the player speaking and lets later regions test grammar on their own
   lines. Alternative: the game says the best line on its own and the player only works out the answers. (C2)
2. **What a missing word asks.** Recommended: its meaning from four English choices in regions 1 and 2, then the German
   word itself from four German choices (which word fits the gap), then, in later regions, typed. (C2)
3. **How many unknown words a speaker uses.** Recommended: children and learners one, natives one or two, officials and
   fast talkers two or three, milestones the region's hardest. (C2)
4. **When a word is kept.** Recommended: at the end of the conversation, won or lost, every understood word is
   collected (Dean's own words), and missed words are seen. (C2)
5. **Repair phrases.** Recommended: yes, as moves that cost a little Fassung and patience. (C4)
6. **Losing.** Recommended: no blackout; the talk ends politely where it happened, Fassung recovers with rest, and a
   person the player knows likes them a little less (more if impatient). A stranger can be talked to again later. (C7)
7. **Levels, experience and the four stats.** Recommended: retire levels, experience, Ausdruck, Verständnis and Tempo
   for the German pack; keep Fassung, growing per milestone. The collection, topic ranks and Sonder are the growth.
   Alternative: keep levels for a sense of growth, driving Fassung's size. (C10)
8. **Word slots and the ability list.** Recommended: retire them; the phrasebook replaces the ability list. (C10)
9. **Wild encounters.** Recommended: tall grass and its random encounters go; their place is taken by overheard moments
   (an announcement, a sign, two people talking: one sentence to understand, nothing lost but a little Fassung).
   Alternative: keep random encounters as quick two-line exchanges with passers-by. (C9)
10. **Maplebrook.** Recommended: half again as big, six phrase quests as listed above, the gate asking for the first
    chapter of the phrasebook. (C5)
11. **Coins.** Recommended: people stop paying the player for talking; coins come from jobs, and a person who likes the
    player may give a small gift instead. (C6)
12. **Milestones.** Recommended: each is an inner conversation with that part of the Shadow, in German at the region's
    level, with no repair phrases (it is your own voice). (C8)
