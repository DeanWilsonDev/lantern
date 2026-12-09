# Procedural conversations: finishing Sonder, then talking with it

Dean (2026-12-08), after playing: the player barely gets to say anything. Mia's texts can't be answered at all, and
Paulina's texts always offer the same four replies, which rarely fit. He wants a procedural response system: topics and
responses per person, so replies react to what was just said. This is the filler layer, and scripted conversations sit
on top. The goal is for Sonder and the social system to feel almost convincingly scripted, with enough systems and a
dense enough library to last.

This plan came out of a design session with Dean in the thread "Design procedural conversations". The engine-neutral
design lives with the rest of Sonder in fearless-hq, `projects/sonder-social-simulation-engine/`:

- `knowledge-and-gossip.md` (new): facts people hold, gossip, lies, bounded storage.
- `mood-and-plans.md` (new): mood for today, plans between people, clock time.
- `conversation-system.md` (new): speech acts, topic gravity, interest, the line library, talk and text as one.
- `overview.md`: a v4 milestone; `player-behaviour-digest.md`: attention per person.

This document is the Lexifera side: what is built, in what order, and what is Lexifera's own.

## What Dean decided (2026-12-08)

1. **Speech acts, not lines.** Every line is tagged with what it does (ask, share news, complain, joke, comfort,
   invite…). Replies follow natural pairs, weighted, matched with the topic.
2. **Topic gravity.** One topic map. Each person pulls talk toward their interests and personality, and closeness gates
   how deep it goes.
3. **Their life is the material.** Sonder events become news people carry and pass on.
4. **Open threads.** Loose ends get picked up later. An invitation is genuine: answer by phone or in person, then
   actually meet at the planned time. A no-show hurts. Hangouts themselves are a later system, sometimes scripted.
5. **A language you share with each person.** Each relationship builds its own vocabulary. Mia is trying hard to learn
   German: the player and Mia (and Paulina) teach each other, and mistakes become inside jokes.
6. **Style from personality.** Pools of lines per type, behaviour as the voice of personality.
7. **Whole lines.** The player picks whole lines, never an intent first. When the other person runs dry, the player
   can **take the lead** on a new subject. Keeping people engaged is almost a minigame.
8. **All hidden.** No meters or topic hints. It must feel like people, not a system.
9. **Gossip with consequences**, emerging from the system (Mia jealous that you text Paulina more). Authored events
   are added later, once the system is solid.
10. **Left on read matters.** Each person has a tolerance, then an annoyed follow-up, and it hurts the relationship.
11. **Talk and text are intertwined**, one relationship and one conversation through two channels.
12. **Interest fades** and you have to pay attention to notice. **Moods** shape talk.
13. **Plans mean clock time.** 24-hour time replaces morning, afternoon and evening. Tasks take set durations, or a
    range.
14. **Tokenised lines.** Lines are built from segments, so hybrid lines stitch together ("Morning!" + "Wie geht's?").
15. **Repetition is fine.** Never the silent treatment because the library is drained.
16. **Lying both ways.** People can lie to the player and the player can lie. You can't take everything at face
    value.
17. **The phone runs in real time.** It doesn't pause the clock, and the player can walk around while using it.
18. **Texts arrive when they arrive.** People check their phone when their schedule allows, then reply now, later,
    "forget", or ignore you, by personality.
19. **Group talks: roadmap only.** They need turns with momentum and jumping in, maybe in real time.
20. **Finish Sonder first**, then extend it with conversations. Everyone in the world is part of Sonder, so storage
    must stay bounded.

## Where the code goes

| Piece | Where | Why |
| --- | --- | --- |
| Clock, archetypes, knowledge, gossip, lies, mood, plans, digest | Nox, `engine/src/sonder/`, through the `lantern:::sonder:::World` host type | It runs over everyone in the world, on the background job. |
| Conversation core: acts, pairings, topic gravity, interest, line selection | Nox, `engine/src/sonder/conversation/` | It's content-neutral, and selection over a large library is hot. |
| Line library, topic map, act pairings, people's interests | Calamus content in the German pack, baked like everything else | Data, not code. Per person, it's data. |
| German rendering, shared vocabulary, teaching, phone and talk screens | Nyx, `games/lexifera/game/` and `modes/` | It's Lexifera's own. |

Sonder stays content-neutral: it knows segments have "forms" and that people have languages, never that one is German.

## The Lexifera layer

**Lines turn German as you learn.** A line segment has an English form and a German form. The player is offered a
segment's German form once they know its phrase, or all its words. Until then they get the English form. A whole line
can be mixed: "Morning!" in English, "Wie geht's?" in German. The German forms must pass the sentence index check, as
every German line does today.

**People speak at their level.** An NPC renders each segment in the language they speak with the player (their Sonder
language levels, `TalkLevel`), so Mia's German grows segment by segment as her classes go on.

**Shared vocabulary per relationship.** Each edge with the player keeps a short list of words and phrases used across
it: German the player used, words they taught each other, mistakes that stuck. A person prefers lines whose German they
share with the player, so German takes over person by person. Lexifera keeps this in the game's save next to the edges,
not in Sonder.

**Teaching each other.** The acts `AskHowToSay` and `Teach`. Mia asks how to say something, and the player answers
from their collected words. A right answer grows her Sonder German. A wrong one goes into shared vocabulary as a
mistake, and becomes a running joke she brings back. The player can ask too. Paulina corrects the player's German,
kindly or teasingly depending on her personality.

**What the player knows.** The player is a listener like anyone else: facts told to them become the player's knowings.
These are never listed. They only decide which lead lines the player is offered.

## Data and budget

- Facts live in one pool. People hold references, with a cap of 48 per person.
- Small talk expires in days, big news in weeks, and dormant areas keep only big news.
- Told facts and open threads are short lists on edges (the last 16 told, the open threads).
- Target: under 1 MB of Sonder state for 1,000 people. A test checks it after a simulated month.
- The save grows by told lists, threads and shared vocabulary per player edge only. NPC-to-NPC knowledge is rebuilt
  by replaying, as the clock already is.

## Testing

- **Rules in isolation** (Nox tests): share likelihood, lie likelihood, mood, plan resolution, act reweighting, line
  lookup fallback, all deterministic from seeds.
- **Storage budget**: a 1,000-person town lives a month, and the fact pool and knowings stay within budget.
- **Emergence tests**: scripted setups that must produce an outcome with no authored content. For example, a person who
  is told a secret passes it on within a week, a caught lie lowers trust, and Mia's affinity drifts down when the
  player gives Paulina most of their attention.
- **Transcript tests**: a fixed seed, a scripted run of player picks, and the conversation transcript compared with a
  golden. Read changed goldens, never accept them blindly.
- **Coverage report**: `mist run check-content` lists every act and topic key that falls back further than "any
  voice", so we know where the library is thin.
- Gameplay checks join the checklist suites (`docs/checklist-tests.md`). Threads run `mist run test-affected`.

## Build order

Sonder first (Dean). Each slice is one small PR. Region 1 only. Maplebrook's maps and areas belong to the sandbox
rebuild (PR #571 onward), so these slices only touch people files and talk and phone code there.

| Story | Slice | Needs |
| --- | --- | --- |
| PC0 | This plan, the Sonder design docs and the board | |
| PC1 | Clock time: Sonder's clock in minutes; tasks with a start and duration (or range); 24-hour display; day parts derived from the hour until each user is moved; needs and activities in minutes | |
| PC2 | The twelve archetypes, a factory with variance, nearest-archetype lookup; world people built from archetypes | |
| PC3 | Knowledge: the fact pool, facts from life and interaction events, knowings, the player as a listener, the budget test | PC1 |
| PC4 | Gossip: spreading along edges in lives rounds, distortion, told lists | PC3 |
| PC5 | Attention digest and jealousy drift | PC3 |
| PC6 | Mood, and the need state's missing terms | PC1 |
| PC7 | Plans: propose, answer, schedule, resolve; NPCs' own plans; avoidance | PC1, PC3 |
| PC8 | Conversation core: acts, pairings, the line library format, selection, transcript tests, coverage report | PC2, PC6 |
| PC9 | Topics and gravity, interest, lead lines, open threads | PC3, PC8 |
| PC10 | Text channel: async replies, phone checks, left on read. Replaces the fixed reply list for Mia and Paulina | PC7, PC9 |
| PC11 | Talk channel: overworld talks run on the same core; today's person talks become scripts that take over and hand off | PC9 |
| PC12 | Lexifera language layer: German segments, hybrid lines, shared vocabulary, teaching each other, running jokes | PC10 |
| PC13 | Lies, both ways, and getting caught | PC4, PC9 |
| PC14 | Content: the generic library, Mia's and Paulina's voices first, then the rest of Maplebrook's cast | PC8 onward |
| PC15 | Group conversations | Roadmap (priority 5) |
| PC18 | Building blocks: statements from subject, verb and object, rendered per language (`conversation-blocks-plan.md`) | PC12, PC17 |

The first slice Dean can feel is PC10 (answering Mia's and Paulina's texts properly). Everything before it is Sonder.

## Questions

- **Does time flow while the player walks around?** Dean (2026-12-08): **yes**. The clock flows while the player
  moves around and pauses in talks and menus. Activities jump it by their length. The rate is tuned by playing.
  The **phone does not pause** time (Dean, same day): it opens over the world in real time and the player can walk
  around while using it, so replies arrive while it's open.
- **Where the conversation core lives** (provisional: Nox, in Sonder). Moving it to Nyx would make iteration faster but
  selection slower.
- **Archetypes are hidden.** A person's voice is their nearest archetype. Named people can be given one in their file.

## Decisions

D-645 (this plan) and D-646 (clock time) are written into `docs/decisions.md`. Later slices take the next free
numbers when they land.
