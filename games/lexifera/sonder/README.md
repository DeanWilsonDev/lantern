# Sonder in Lexifera

Sonder is the social simulation from `fearless-hq/projects/sonder-social-simulation-engine`: people with personalities,
how they feel about each other, and how that changes. It began here as a prototype in Nyx, and now runs as an engine
system in Nox (`engine/src/sonder/`, reached as the host type `lantern:::sonder:::World`, see `docs/game-api.md`). This
folder holds the game's side of it: `SonderWorld`, which keeps the names the game has always used and asks the engine
for everything, and the data types the game builds people and events from.

## Rules for this folder

- **Content-neutral.** Nothing here names a Lexifera person, place or language. People come from the game's data files;
  languages are short codes the game picks.
- **Imports nothing from the game.** The game will read Sonder through `SonderWorld`; Sonder never reads the game.
- **Coarse.** Sonder only works when the game calls it: an event, a change of area, a new part of the day. Never every
  frame. People away from the player are dormant and caught up in one step when needed.
- **Names start with `Sonder` where they could clash.** The game imports from the same search path, so a generic name
  such as `Person` would collide with the game's own (`world/people.nyx`).

## Files

| File | What it holds |
| --- | --- |
| `sonder-world.nyx` | `SonderWorld`: the one object a game talks to. Each call goes to the engine's world; it keeps the settings, the people as the game added them, and copies of the clock and the active area. |
| `sonder-person.nyx` | `SonderPerson` and `SimulationTier` (active or dormant). |
| `personality-profile.nyx` | `PersonalityProfile`, the nine dimensions every reaction is weighed by. |
| `language-level.nyx` | `LanguageLevel` and `SonderLanguages:::SharedLevel`, how well two people can talk. |
| `relationship-edge.nyx` | `RelationshipEdge` (affinity, trust, familiarity, exclusivity, kind, recent events) and `RelationshipKind`. |
| `interaction-event.nyx` | `InteractionEvent` and `InteractionKind`, what the game fires when something happens. |
| `conversation-tier.nyx` | `ConversationTier`: what a shared language level opens. |
| `edge-mutation.nyx` | `SonderEdges`: how an event changes an edge, how feelings fade, which kinds the numbers allow. The engine runs its own copy; this one is kept as the reference its port is checked against. |
| `sonder-calendar.nyx` | `SonderCalendar` and `SonderTime`: parts of the day and weekdays, read off one counter. |
| `scheduled-task.nyx` | `ScheduledTask` and `SonderSchedules`: a person's week, and which task covers a part of it. |
| `sonder-flags.nyx` | `SonderFlags` and the rules for which parts can be on together. |
| `attraction-profile.nyx` | `AttractionProfile` and `SonderAttraction`: what draws people to each other, contact likelihood, shifting taste. |
| `sonder-lives.nyx` | `SonderLives` and `SonderLifeEvent`: people's own lives, keeping company, temptation, guilt, finding out, breaking up. |

## How a game uses it

1. Make a `SonderWorld`, set its `flags`, `conversationTiers` and the player's languages.
2. `AddPerson` for everyone the game knows, then `EnterArea` with the player's area.
3. `Fire` an `InteractionEvent` whenever something happens between two people. The intensity is how much it mattered;
   for Lexifera, how well the player understood.
4. `AdvanceDayPart`, `AdvanceDayParts` or `AdvanceTo` (sleep until morning) when the game's clock moves on, and
   `EnterArea` when the player changes area. Someone with no schedule lives at home and is listed by area rather than
   placed for every part of the week, so a world of a thousand townsfolk costs no more to place than its few with a
   week. With people's own lives on, every area away from the player owes a round of them for each part of the day
   that passes (at most a week), and `Step(budgetMilliseconds)`, called once a frame, lives a few at a time; anything
   that asks about people lives the rest first, so the budget never changes what happens. What happens away is in
   `TakeAwayLifeEvents()`. An area the player comes back to a day or more after it last lived (the clock skipped ahead,
   or a save was loaded) lives one round of its own lives at once.
   People follow their schedules: `AreaNow`, `TaskNow` and `PeopleIn` say
   who is where, and `WillStopFor` whether someone would stop what they're doing to talk. After changing someone's
   schedule, call `ScheduleChanged` with their id. A task that `teaches` a language counts as a class: a person with
   `languageGrowth` gets better at it session by session (`LanguagesNow` reads where they are today).
5. Read how someone feels with `EdgeBetween` (its `kind`, `familiarity` and `affinity` say how close two people are, and
   `firstRealConversationDayPart` when they first talked properly),
   and what their relationship could become with `EligibleKinds`. `ChangeKind` is the moment it does.

6. With social attraction on, give each person a `sex` and an `attraction` profile, and the player a `playerProfile`
   (and, if the game has them, `playerTraits` and `playerSex`). Strangers in the player's area may start talking when the
   clock moves (`firstContacts` says who; each person weighs at most `strangersPerPart` strangers a time), only someone who `CouldFallFor` another can become their partner, and a
   partner's taste drifts toward the one they are with.

7. With lives of their own on (`flags.enableLivesOfTheirOwn`), people in the player's area keep company, free friends
   become couples, and someone with a partner may stray when it is in them: a promise is not a guarantee. Straying
   leaves guilt (for those who care about others), shifts how strictly they keep to one partner, and keeps a secret that
   a partner may catch or be told; a betrayed partner may end it, and their friends take their side. `lifeEvents` says
   what happened at the last move of the clock, `PartnerOf` who is with whom, `TemptationToward` how tempted someone
   is. A game reports the player's own moments with `Strayed` (a date with someone who isn't free), `FoundOut` and
   `EndRelationship`.

8. To save, copy what `AllEdges` returns (or the edges an event changed) into the game's own save, and put each back
   with `RestoreEdge` after adding the people when a game loads (`RelaxEdge` lets it fade for the time since it was
   kept). With lives of their own, keep each person's `GuiltOf`, `SecretsOf` and `ProfileOf(...).partnerExclusivity`
   too, which straying changes, and put them back with `RestoreConscience` and `AddSecret`.

9. What Sonder changes as time passes lives in the engine, so read it through `SonderWorld`, never from `people`:
   `EdgeBetween` (a copy, so read it again after the world moves), `TierOf`, `LanguagesNow`, `ProfileOf`, `GuiltOf`,
   `SecretsOf`, `PartnerOf`, `KnowPlayer()`. `people` holds each person as the game added them (name, home, week,
   attraction). Settings are fields, as before, and are sent to the engine before any call whose answer depends on
   them.

## How Lexifera uses it

`game/relationships.nyx` is the one place the game talks to Sonder: it builds the world from the pack's people files and
pen pals, fires a conversation when the player answers someone's German question, a gift when they give what someone
wanted, a conversation when they read a letter from their pen pal, and a shared experience with everyone in a class the
player joins, and copies each changed edge into the progress for the save. The clock is saved too (save format 13): a
class takes a part of the day and sleeping at home lasts until morning. People's weeks come from their files, and a map
character named as a task's spot stands there only while that task is theirs. A loaded game replays the clock from the
start before putting the edges back, so what classmates learned needs no save data. An acquaintance who gets close
enough becomes a friend, or a real rival when they are the player's rival, and a friend or rival who likes the player
offers after a talk to help in fights: the one ally, saved as `sonder.ally`, helps by the kind of the relationship in
every battle but a milestone. Everyone's people file says whom they are drawn to; the player is read by the Schatten's
personality alone, and a close friend who could fall for the player asks them out: three dates and they are a couple.
A partner's changed taste is saved as `sonder.tastes`. The field guide's People page reads it, listing everyone in
`KnowPlayer()`. Everyone else on the maps joins too (`game/world-people.nyx`): every map character who isn't a people-file
person or a creature becomes a Sonder person keyed `<area>/<character id>`, with a personality, attraction and languages
generated from that key, and a starting web of the people beside them on their map, rebuilt on each load with the
save's changes laid over it. Speaking to one is small talk that counts.

## What isn't here yet

Away areas living on a background job (they live a little each frame on the main thread today), strangers meeting away
from the player, the background and warming-up tiers, saving who met whom among the
people of the world, a sex or traits for the player, pen pals who could fall for the player, and propagation between
towns. The plan is
`games/lexifera/docs/archive/technical-plan-schatten-and-sonder.md`.

## Tests

`engine/tests/lexifera/sonder-*` run Sonder through `SonderWorld` on a bare Nyx runtime with the engine's Sonder host type
registered, with made-up people (`engine/tests/support/sonder` and `sonder-nyx`). One of them times a town of 300 people against a
budget, and a thousand townsfolk who keep no week. The `sonder-in-nox-*` tests check the Nox port: its rules against
the Nyx ones kept here, the game's `SonderWorld` against the engine's world driven directly, and its time on its own.
