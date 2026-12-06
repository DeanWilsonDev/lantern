# Technical plan: der Schatten and Sonder

> **Archived 2026-12-06 (D-573): superseded.** The Schatten is hidden behind `selfShown` and parked (D-526); Sonder's build moved to `../sonder-in-nox-plan.md`. See `../design-audit-2026-12-06.md`.

This plan turns the direction in [story-and-world-design.md](story-and-world-design.md) into build work. It covers two
tracks: moving the game from a party of caught monsters to the player's own inner self, der Schatten, and the first
slices of Sonder for Lexifera's people. Nothing in it is built yet, and nothing should be until Dean has answered the
questions at the end.

Written 2026-12-05 against `nox-proto` at `b4e0e883` (save format 8, decisions up to D-438). The classmates section of
the story doc is in PR #370, still open when this was written; the plan assumes it lands.

## How large the shift is

The game's learning core stays: words as moves, the move check and its questions, topics and the type chart, mastery
and real-day reviews, the memory vault, jobs, milestones, the twelve regions, the map, the field guide and saves. What
changes is the layer on top that made it a monster collector: the party, the inn's storage, catching, per-monster
learnsets and evolution, the team screen, the compendium's monster half and the trainers' teams. That layer touches
about a fifth of the game's Nyx (about 4,300 of 21,000 lines are in `progress/`, `rules/monster-battle.nyx`,
`modes/team-mode.nyx`, `modes/compendium-mode.nyx` and their screens), though most of those lines keep working with a
party of one, and every definition and trainer in the German pack (177 definitions, about 740 challenges).

Sonder is new code, not a migration. Its first slice is small; the parts that make the world feel alive (schedules,
NPCs learning on their own, attraction) are what make it large.

In rough numbers: the Schatten track is 7 slices, about 9 to 11 pull requests; the Sonder track is 6 slices, about 7 to
9 pull requests. Two or three threads can work at once (see "What can run in parallel").

Size key used below: **S** is one pull request a thread finishes in a session; **M** is one or two pull requests, a
long session or two; **L** is three or more pull requests.

## Principles for every slice

- **The game stays playable after every merge.** Each slice ends with `mist run test` passing and the German pack
  playable from a new game.
- **Old saves are not migrated** (Dean, 2026-12-05: there are no saves that matter yet). S1 raises
  `SAVE_FORMAT_VERSION` to 9 and `OLDEST_LOADABLE_VERSION` with it, so an older save starts a new game, as a version 1
  save already does. Later slices bump the version when the shape changes, and the tests that load older saves for
  migrations (wardrobe, lexicon, word gates) are retired with the code they test.
- **The code stays content-neutral.** The contract (`contract/`) and the game code name no content. The Schatten is a
  pack setting, not a German special case, so the example pack can stay a monster collector on the same code until Dean
  decides otherwise (question 1).
- **Reserve save versions and decision ids up front.** Two threads bumping the save format at once is still a merge
  clash, even with no migrations. The slices below take versions in order: S1 is 9, P2 is 10, S4 is 11,
  S5 is 12, P3 is 13. A slice that turns out not to need its bump leaves the number unused. Decision ids are taken from
  `docs/decisions.md` when a pull request opens, as now.
- **Tickets first.** Each slice is a story on the story epic's board before its thread starts (Dean's standing rule).

## Track A: from a party to der Schatten

### Where things stand

| Piece | Today | File |
| --- | --- | --- |
| What the player owns | `Progress.instances`, an array of `OwnedInstance` (definition, level, experience, health, known words, per-instance numbers) | `progress/owned-instance.nyx`, `progress/progress.nyx` |
| Party and storage | `Progress.party`, up to `Growth:::PARTY_SIZE` (6) instance ids; the rest wait at the inn | `progress/progress.nyx`, `modes/team-mode.nyx` |
| Catching | wild battles; a `catch` item's chance from the definition's `catchRate`; `caught` list | `rules/monster-battle.nyx`, `progress/progress.nyx` |
| Learnsets | each definition's `learnset`; the last four learned are its moves | `contract/definition.nyx` |
| Lexicon words | already the player's (D-358): `collectedWords`, `wordLandings`, reviews; a monster uses the collected words of its own topic up to its band (`Growth:::PoolLevel`) | `progress/progress.nyx`, `progress/growth.nyx` |
| Evolution | `evolvesTo` at `evolveLevel`, held there until its learnset words are mastered (D-361) | `progress/growth.nyx` |
| Topic ranks | 25 mastered words a rank, up to 10, +2% attack a rank (D-359) | `progress/progress.nyx`, `progress/growth.nyx` |
| Battle | team against a wild definition or a trainer's team, with Team and forced-switch stages | `rules/monster-battle.nyx`, `modes/battle-mode.nyx` |
| Trainers | challenges with `opponents` (definition and level each), reward, words taught on first win | `content/packs/german/challenges/` |
| Compendium | monsters (seen, caught) and words (unknown, seen, learning, learnt) | `game/compendium-index.nyx`, `modes/compendium-mode.nyx` |

The good news is that the hardest part of the move has already happened: since D-358 the words are the player's, not
the monster's. The Schatten is, in code terms, the one instance that every collected word belongs to.

### The shape after the move

- The Schatten **is an `OwnedInstance`** of a pack definition named by a new pack field, `selfDefinitionId`. Keeping it
  an instance means battle, growth, saves, the team screen and the health card keep working while their monster-only
  parts are taken out one slice at a time. A pack with no `selfDefinitionId` is a collector, as today.
- The party is **one**: `party` holds the Schatten's id. The pack's `partySize` (new, default 6) is 1 for German.
- **Two kinds of growth run side by side** (Dean, 2026-12-05):
  - **Levels**, from experience as now, drive its **stats**. Health becomes **Fassung** (composure): the same number,
    renamed everywhere the player sees it. The other stats are Ausdruck, Verständnis and Tempo.
  - **Topic ranks**, from words mastered in each topic, drive its **look** and its **capacity**: a topic's rank decides
    how hard the words and concepts of that topic it can take on (its band in that topic), replacing today's band from
    level and evolution stage.
  - The player wants to level up and to rank up; neither replaces the other.
- The Schatten **has every topic**. It can use any collected word whose topic rank allows it. Its own defence type is
  question 3.
- **Its form depends on how the player played** (Dean, 2026-12-05). There is no evolution line. The form has three
  layers: a core from the strongest of the 13 topics, accents from the second and third, and a temperament from the
  personality from play (S7).
  - It has a **stage per Shadow milestone** (12), which sets how developed the form is.
  - **Within a stage it shifts live** whenever the strongest topics change: subtly at early stages, when the self is
    not yet developed, and drastically at the last.
  - **Mastering every word in the lexicon unlocks the ultimate Schatten**, a unique form as a reward (proposed name:
    das Selbst, Jung's whole Self). It replaces the endgame's word-building mythic, which no longer makes sense without
    monsters to collect.
- **Word slots grow with it**, past four, shown in an ability list (one row per word, scrolling, grouped by topic)
  instead of the two-by-two grid. Four, plus one a milestone, up to sixteen.
- **No catching.**
- **Leerstellen** are the existing definitions with new names and descriptions: a wild encounter is a Leerstelle, beaten
  rather than caught. Beating one counts it as overcome.
- **Other learners and natives** fight with a Schatten of their own: a trainer's `opponents` become one self-definition
  each, with a level and the words it speaks.

### The slices

**S1. A party of one (M, save version 9).** The pack names its self; a new German game starts with the Schatten and
nothing else.
- Contract: `Pack.selfDefinitionId` and `Pack.partySize`; `content-contract.md` says what they mean.
- German pack: one `schatten` definition (base numbers between today's stage-1 and stage-2 monsters, no learnset, no
  evolution); the starter dialog gives the Schatten instead of a monster, with a few lines that introduce it.
- Battle: with a party of one, no Team entry in the menu and no forced switch; losing is the existing blackout to the
  last heal point, reworded (question 5).
- Team screen: shows the Schatten alone; the inn pages and swap disappear when `partySize` is 1.
- Gates: 29 German gates ask that the team `Knows` enough mastered words and one asks that the player `Owns` a
  monster (the village gate, "take a partner from Frau Linde"). `Knows` and `Owns` count the Schatten only; the village
  gate asks for the flag the starter dialog sets.
- Saves: version 9; an older save starts a new game.
- Fassung: the health card, battle text and team screen say Fassung; the code keeps `health` underneath.
- Tests: a new game starts with the Schatten; a version 8 save starts a new game; every `Knows` gate opens for a
  Schatten that has the words; the example pack still starts with its starter creatures.

**S2. The Schatten carries every word; ranks gate words (M).** Words stop belonging to topics of monsters.
- The band a word must be within comes from the Schatten's rank in that word's topic, not its level and stage
  (`Growth:::PoolLevel` becomes a per-topic band); any collected word of any topic within its band can go in a slot.
- Slots past four and the ability list that shows them: a new Chaos list screen replacing the four-word chooser, with
  the battle's Fight menu scrolling the same list.
- The learnset list on the team screen (D-350) becomes the Schatten's word list by topic; learnsets stay in the
  contract for the example pack.
- The +2% per topic rank applies to a word of that topic, not to the monster's own type.
- Tests: a word of each topic can be equipped; the bonus follows the word's topic.

**S3. A form built from how you played (M, art-dependent).** Evolution is replaced by a form recomputed from play.
- Levels keep driving stats with no evolution: `evolvesTo`, `evolveLevel` and the D-361 hold do nothing for a self.
  Mastery still gates progress at the milestone: a milestone needs enough of the region's words mastered, as the region
  gates' `Knows` requirements already ask.
- Form: the stage comes from the milestones passed. The layers (core, accents, temperament) are worked out from the
  current topic ranks and the personality from play whenever a rank changes, so the form shifts within a stage. How far
  one shift can move the look grows with the stage: a small weight at stage 1, the whole look at stage 12. The stage and
  layers are saved, so loading shows the same form.
- The ultimate form: once every lexicon word is mastered, the Schatten takes a unique form of its own, whatever its
  layers were. The endgame's word-building mythic (`endgame-design.md`) is retired with it. The rest of the endgame
  is reworked in Track C below.
- Look: until Dean's art exists, `world/figures.nyx` builds the Schatten from its shapes, one part per layer and rank
  band (a placeholder that shows growth, not a design). The rules live in pack data (topic, rank band, part), so the art
  replaces the parts without code.
- Tests: two players with different strongest topics get different cores; the core changes within a stage when the
  strongest topic changes, by less at stage 1 than at stage 12; every lexicon word mastered gives the ultimate form.

**S4. Catching becomes collecting words; the compendium's Leerstellen (M, save version 11).** Dean settled Leerstellen
on 2026-12-05 (item 5): the existing monsters are reused as placeholders, none is deleted, and some may go unused for
now. Their real look (demons and shadowy figures) comes much later with Dean's art.
- Wild encounters stop offering catch: beating a Leerstelle records it as overcome (the existing `caught` list, read as
  "overcome" for a self pack) and the words the player landed in the fight count as seen, as now.
- Catch items: none are sold, found or given in the German pack; the item kind stays in the contract for the example
  pack.
- Compendium: the monsters half becomes Leerstellen (met, overcome) for a self pack, with the same filters.
- Content: no definition is deleted and their shapes stay as they are. Every German definition gets a Leerstelle name
  and description, the blank in someone's German it stands for
  (the counter at the Bürgeramt, the fast talker, the phone call). This is a writing pass over 177 files; a generator
  script, as the quest boards had, keeps it reviewable. It can run as its own thread once S1 merges (it touches content
  only).
- Tests: a wild Leerstelle can't be caught and counts as overcome; the compendium lists Leerstellen met.

**S5. Other learners fight with their own Schatten (L, save version 12 only if trainer state changes).**
- Contract: a challenge opponent may be a self (`definitionId` of a self definition, a `level`, and `words`, the words
  it speaks). The monster battle reads one opponent self the same way it reads one wild definition.
- Content: one self definition per kind of speaker (another learner, a native, a child, an official), coloured by the
  person; every trainer challenge in the German pack moves to one self with words drawn from the topics its old team
  had, at its old team's highest level. Done by a script over the ~740 challenge files, reviewed in batches by region
  (the map-review check from earlier PRs, diffing every challenge's words before and after, applies).
- Gym leaders keep their challenges until the Shadow milestones feature replaces them; S5 only changes how they fight.
- Tests: the existing "a German trainer is beaten with words used right" and "the German gym wants words used right"
  pass against selves; a script check that no trainer lost words it used to teach.

**S6. Take out the party for a self pack (S).** Once S1 to S5 are merged and the game has been played through, the
code paths a self pack no longer reaches (inn storage, swapping, leading, the per-monster evolution prompt) are guarded
by `partySize > 1` everywhere and their German-only content (nets in shops, inn signs) is removed. If Dean retires the
example pack's collecting too (question 1), this slice deletes the party code instead.

**S7. The Schatten's personality from play (M, after S2 and P2).** Sonder's player has no profile; the Schatten does,
built from what the player does in German. A digest in the shape of Sonder's player behaviour digest: counts of what
the player does (topics used, who they talk to, choosing German over shared English) decay over real days and map onto
a few personality dimensions (question 9 of the story doc). NPCs' attraction reads it in P6. Saved as part of P2's
Sonder state, so no extra bump.

### Order

S1 → S2 → (S3 and S4 in parallel) → S5 → S6. S7 waits for S2 and P2. S4's content pass can start as soon as S1 is
merged.

## Track B: Sonder for Lexifera's people

### Where it lives

Sonder's design is game-agnostic and engine-neutral: a layer between engine and game that a game turns parts of on and
off. Dean settled this on 2026-12-05 (item 6): Sonder is a prototype that lives with the game for now and is extracted
later. His longer-term pattern is to prototype systems in Nyx and, once they settle, rewrite them in Nox as reusable
engine systems. So:

- **Nyx, content-neutral, in its own folder: `games/lexifera/sonder/`.** It names no Lexifera content, imports nothing
  from `game/` or `modes/`, and the game reads it through a small contract, the way the rules contract works today.
  Nyx because all game code is Nyx, the cast is small (tens of named people, not thousands), hot reload matters while
  tuning numbers, and the design's types are plain data that translate one to one.
- **Not the Nox engine, yet.** Once Sonder's shape settles, it is rewritten in Nox as a reusable engine system. Keeping
  the folder content-neutral and its contract small is what makes that rewrite a port rather than a redesign.
- **Performance, watched from the start** (Dean is concerned about Sonder's cost in Nyx):
  - The simulation is coarse: it runs when an event happens (a talk, a gift, a letter, a class) and when a day part
    changes, never per frame.
  - Sonder's tiers: only people in the player's area are active; everyone else is dormant and caught up in one step
    when the player arrives (the design's time-skip resolution).
  - A timing check: a test runs a day-part change and a burst of events over a made-up cast of a few hundred people
    and fails if it takes longer than a set budget (a few milliseconds), so a cost problem shows up as a red test, not
    as a hitch in play. The budget and cast size are written in the test and raised only on purpose.
- **Data in Calamus, baked** like every other content type (the asset rule): `content/packs/german/people/*.calamus`.

### Data model

Names follow the Sonder design docs so the code and the design read the same.

| Type | Fields | Notes |
| --- | --- | --- |
| `Person` | `id`, `displayName`, `personality: PersonalityProfile`, `languages: Array<LanguageLevel>`, `languageGrowth: LanguageGrowth`, `school`, `homeAreaId`, `preferences: Preferences`, `schedule: Array<ScheduledTask>` | content; named people only in the first slices |
| `PersonalityProfile` | the nine floats of `personality-system.md` | hand-authored for named people (question 10) |
| `LanguageLevel` | `language` ("de", "en", "ja" …), `level` (half-CEFR steps 0 to 12, A1.1 = 1 … C2.2 = 12; natives 12) | question 8 |
| `LanguageGrowth` | how many steps a week of classes adds, and its cap | P4 |
| `RelationshipEdge` | `from`, `to`, `affinity`, `trust`, `familiarity`, `exclusivity`, `kind`, `significantEventLog` (last 8) | state; only edges that moved from the default are saved |
| `InteractionEvent` | `instigator`, `target`, `kind` (Conversation, Gift, SharedExperience, Conflict, …), `intensity`, `when` | fired by the game, never stored beyond the log |
| `SonderState` | edges, each person's current language levels, the clock, the player digest (S7) | the saved part |

The player is a node with no personality, as in the design; the Schatten's personality (S7) stands in for it where the
design's attraction model asks.

### The rules that make it Lexifera's

- **Closeness costs German.** A conversation event's intensity is how well the player understood: a right answer to
  the question the person asks lands full intensity, a wrong one a little familiarity and no affinity. A gift needs its
  word: giving Kastanien means the word is collected and the item was bought by name.
- **The shared level caps the relationship.** `SharedLevel(a, b)` is the highest, over the languages both know, of the
  lower of the two levels. Conversation tiers unlock by shared level (a first sketch: small talk at A1.1, plans at A2.1,
  feelings at B1.1, a confession at B2.1), and familiarity can't pass the ceiling of the highest tier open. A kind
  transition (`Acquaintance → Friend → Romantic`) needs both the edge's thresholds and the tier.
- **The player's German level** is the number of Shadow milestones passed (question 8), so it is visible and stable.
- **Everyone learns at their own pace** (P4): a classmate's German rises a step every so many classes attended, by their
  `languageGrowth`, whatever the player does. Studying together is a `SharedExperience` that adds to both.
- **The immersion school speaks only German:** a person flag, `germanOnly`, makes `SharedLevel` ignore other languages.
- **Help is offered, not bought** (the design's fix 1): an ally's assist (P5) is offered by the person when their edge
  and personality say so; gifts raise affinity but never unlock help directly.

### Time

Today the game has real days only (word reviews, `progress/calendar.nyx`) and no clock of its own. Schedules need one.
The recommendation (question 6) is Persona-style day parts: morning, afternoon, evening, night, advanced by what the
player does (a class, an outing, sleeping at home or the inn), with a weekday. Real days keep driving reviews; the day
parts drive where people are. P1 and P2 don't need any clock.

### The slices

**P1. Sonder core (M).** Unblocked (Dean settled where Sonder lives on 2026-12-05). `games/lexifera/sonder/`: the types above, `MutateEdge` with personality weighting and the
familiarity multiplier, kind eligibility, `SharedLevel` and the tier ceiling, feature flags as in the design (the first
slice turns on personality and relationships only). Unit tests in `engine/tests/lexifera` that use made-up people, no
game, and the timing check above. No game changes.

**P2. The first vertical slice (M, save version 10).** Two people the player already meets: Ida (a native, full
German) and the rival (a classmate learning at the player's pace; met early on the road). Both need a `people` file.
- Talking to either fires a conversation event whose intensity comes from a question they ask in German (the dialog
  box asks yes-or-no questions today; this adds a multiple-choice reply checked like a move); a gift needs its word.
- A People page in the field guide lists who the player knows, the kind of relationship, and a plain-words hint of
  where it stands and what holds it back ("You can only talk about simple things together yet").
- Paulina's letters stay as they are; her edge exists and her letters raise familiarity when read (letters as the
  journal, the design's own example).
- Saved as `sonder` in the save.
- Tests: talking and answering right raises the edge more than answering wrong; the rival can't become a friend past
  the shared level; a save round-trips the edges.

**P3. Day parts and schedules (M, save version 13).** The clock above, a weekday, and `ScheduledTask`s for the named
people (`where` is an area and a tile, `activityTag` is class, work, home, out). `world/people.nyx` places scheduled
people where their task says; unscheduled people behave as today. Interruption is talking to them, compared by
priority. The school's classes are the first scheduled activity, so the player can attend.

**P4. Classmates who learn alongside you (S).** Language growth from classes attended, the immersion school's German
only, shared English as a temptation the digest notices (S7), and the moment of a first real conversation marked once.
Needs P3 for classes and the schools feature for who the classmates are.

**P5. Allies who assist (M, needs S1 and P2).** One ally slot in battle; what the ally gives depends on the kind of
relationship (the story doc's table: a native friend halves damage from the opponent's turn, the rival gives bonus
experience, a mentor hints, a partner takes a hit). The ally offers; the player accepts or not before a fight.
Milestones stay solo.

**P6. Attraction and preferences (M, later).** Each person's own preferences (the social attraction system's
preference profile, without its generated physical traits for named people), romance as an optional kind every person
decides for themselves, and preferences that can shift later. Reads the Schatten's personality (S7). Needs the cast
from the schools and pen-pal features.

### Order

P1 → P2 → (P3, P5 in parallel) → P4 → P6.

## Track C: the endgame without monsters

Dean settled the endgame on 2026-12-05 (his item 7; `story-and-world-design.md`, "The endgame", and
`endgame-design.md`). The memory vault stays as the game's flashcard engine; no legendaries or mythics are monsters;
das Selbst is the ultimate reward (S3). The specialist fields and the taboo words are taught by people, through Sonder;
idioms and proverbs come from archetypes in the vault's depths.

**E1. The vault without monsters (S, after S1).** Each memory today is a pale monster of its topic at the party's
average level (`game/memory-vault.nyx`), and the vault shop can sell a monster. Memories become Leerstellen of their
topic at the Schatten's level (the existing definitions, as S4 uses them), and the German pack's vault shop drops its
monster rewards; the `monster` reward kind stays in the contract for the example pack. Tests: the existing vault tests
pass against a Schatten.

**E2. Specialist fields taught by people (M, after P2).** A person can carry a field lexicon (Erste Hilfe with Ida,
Behörden with a Bürgeramt clerk, Musiklehre, Erdgeschichte, Umwelt und Klima, Licht und Farbe, Chemie). Once their
edge and the shared language tier allow, they offer to teach it, a few words at a time, the way trainers teach words
today; the words join the player's lexicon and its reviews. Needs the field lexicons written (content, can be written
in parallel) and P2's people model. Contract: `Person.teaches` (a lexicon id and the tier it opens at). Built: D-479
(`game/field-lessons.nyx`, `contract/field-teaching.nyx`), with seven teachers and four words a lesson.

**E3. Words that come from closeness (S, after E2 and P6).** The same mechanism keyed on the relationship's kind:
slang and swearing from close friends, relationship and sex words from a romantic partner. A person teaches them only
when the relationship is that kind, so they can't be farmed. Built: D-481 (a `lessons` block on each closeness field, read by
`game/field-lessons.nyx`; any friend or partner teaches, by the relationship's kind).

**E4. Archetypes in the vault's depths (M, after E1).** Deep vault floors end in an archetype (the Trickster, the Wise
Old Man) fought as a self, which teaches idioms and proverbs on its first defeat. Needs the idiom and proverb lexicons
written.

Order: E1 beside or after S4; E4 after E1; E2 after P2; E3 last.

## What can run in parallel

| Thread | Slices | Can start | Shares files with |
| --- | --- | --- | --- |
| Schatten | S1, S2, S3, S6 | after Dean answers questions 1 to 5 | battle, growth, progress, team screen |
| Leerstellen content | S4 content pass, then S5's challenge script | after S1 merges | content only (S5's contract change goes in the Schatten thread) |
| Sonder | P1, P2, P3, P4 | P1 now (no game changes); P2 after questions 6 to 10 | dialogs, field guide, save file |
| Endgame | E1, then E4 | E1 after S1 merges | `game/memory-vault.nyx`, vault content |
| Story writing (no code) | pen-pal profiles, three schools, English town names, Shadow milestones | any time | content and docs |

Three code threads at most, matching the limit Dean set for agents. The Schatten and Sonder threads both touch
`progress/save-file.nyx` and the field guide; the reserved save versions and landing order (S1 before P2) keep them from
clashing. S5 and P5 both change `rules/monster-battle.nyx`, so they shouldn't run at the same time.

## Risks

- **Battle balance with one fighter.** Numbers were tuned for six monsters sharing damage and switching. The Schatten
  needs its own health curve and heal pacing, or a region's trainers become a wall. Mitigation: S1 sets base numbers
  from today's party totals, and every region's gym and route trainers are played in a test with a Schatten at the
  level a player would have there (the existing test rigs can do this).
- **Losing the collection's pull.** Catching gave a reason to wander; the replacement is collecting words, overcoming
  Leerstellen and the Schatten's look changing. If the look is placeholder for long, the game loses its visible reward.
  S3's look should land early, even as placeholder parts.
- **A big content migration.** 177 definitions and ~740 challenges move by script. Mitigation: scripts in the
  repository, region by region pull requests, and a check that no word taught by any trainer disappears.
- **Two growth systems confusing players.** Levels and ranks both go up from the same play. Mitigation: the ability
  list and the Schatten's page show each plainly (level for stats, rank for which words it can take on), and a
  rank-up gets its own moment, separate from a level-up.
- **Sonder scope creep.** The full design (tiers, propagation, towns, relocation) is far more than Lexifera needs.
  Mitigation: feature flags off for everything outside the slice in hand; each slice is judged by whether it makes a
  person feel more real in play.
- **Example pack drift.** Keeping the collector path for the example pack keeps the code content-neutral but doubles
  some paths. Question 1 settles it.
- **Naming.** The design doc uses Persona and Three Houses as references; the code and content must name none of them
  (the game must not resemble or name another series).

## Questions only Dean can answer

Each has a recommendation; threads will take the recommendation provisionally where it doesn't block.

1. **The example pack: stay a monster collector, or move to a self too?** Recommended: keep it a collector for now, so
   the code stays content-neutral with two shapes, and decide at S6.
2. ~~Old saves~~ Answered (Dean, 2026-12-05): no migration; older saves start a new game.
3. **The Schatten's defence type.** Recommended: neutral, so every word hits it normally; type advantage comes from
   the player choosing words against the opponent's type. Alternatives: its strongest topic, or a topic the player
   picks.
4. **How many word slots the Schatten has.** Answered in part (Dean, 2026-12-05): more than four, in a Persona-like
   ability list. Being confirmed: four plus one a milestone, up to sixteen.
5. **Losing a fight.** Recommended: the existing wake-up at the last heal point, reworded as falling silent, with no
   coins lost.
6. **The clock for schedules.** Recommended: day parts advanced by activities, with weekdays. Alternatives: a real-time
   clock, or no schedules until later.
7. ~~Where Sonder lives~~ Answered (Dean, 2026-12-05): with the game, in content-neutral Nyx in `games/lexifera/sonder/`,
   as a prototype to be rewritten in Nox as an engine system once it settles.
8. **How German level is measured.** Recommended: half-CEFR steps 0 to 12, and the player's level is milestones
   passed. Alternative: from mastered word counts.
9. **The first slice's two people.** Recommended: Ida and the rival. The rival doesn't exist yet; their name, school
   and look are part of the schools feature.
10. **Named people's personalities.** Recommended: hand-authored for every named person; archetypes with variance only
    for unnamed townsfolk later.
11. ~~Trainers~~ Answered by the agreed design (`story-and-world-design.md`, "Fighting"): every speaker has a Schatten,
    so each trainer fights as one Schatten, natives with fully grown ones.
12. ~~Nets a save already holds~~ Answered: no migration, so no refund is needed.

Settled by Dean on 2026-12-05 (the story thread's item 4): levels drive stats (Fassung, Ausdruck, Verständnis,
Tempo), topic ranks drive the look and which words each topic can take on, the form has three layers with a stage per
milestone and shifts within a stage (subtle early, drastic late), a unique ultimate form for mastering every lexicon word,
four word slots plus one a milestone up to sixteen in an ability list, no catching, no save migration. The ultimate form
replaces the word-building mythic. Dean asked for building to start on this (2026-12-05): S1, S2 and S3 are
unblocked, taking the recommendations for questions 1, 3 and 5 provisionally. Leerstellen (item 5) reuse the existing
monsters as placeholders, none deleted, so S4 and its content pass are unblocked; S5 follows S4, since question 11 is answered by the agreed design. Sonder
(item 6) lives with the game as a Nyx prototype for a later Nox rewrite, so P1 is unblocked, taking questions 8 and 10's
recommendations provisionally; P2 needs the rival (question 9 and the schools feature).

The story doc's own open questions (the twelve milestones, the look, the personality dimensions, the pen pals, the
schools, the English land, the house, the title) stay open; slices S3, S7, P4 and P6 need their answers before they
finish, not before they start.
