# Mia, the childhood friend the early game bounces off

Dean, 2026-12-07, after playing Mia's talks: "She should be like the childhood friend, so most of the early game should
bounce off of her." She is the player's age (D-603), on the lane in the morning, at German class in the village hall on
weekday afternoons and back out in the evening (D-602). This plan routes the home hub's systems through her. It covers
the home town (region 1) only and changes nothing in Deutschland.

## The rule: systems first, Mia is their first user

Dean, 2026-12-06: "every NPC should create their own content to have more to share with you everyday just from going
about their routine." Everything below is a generic mechanism on a person file or in Sonder, with Mia's content as the
first content on it. Nothing in `game/` names Mia. The test for every slice is the same as for her talks (D-583): could
Mrs Summer or Mr Becker use it by adding lines to their own files?

## Who teaches what: Mia, the pen pal and the desk

The early German has three sources. Each has its own job, so they don't compete.

| Source | Job | How the German reaches the player |
| --- | --- | --- |
| **The desk** | The source. One phrase and two or three words an evening (D-524). | Studied, practised in a drill. |
| **The pen pal** | The reason. They live in Sternheim, plant the idea of moving and mirror the German the player has used. | Read and written in texts. |
| **Mia** | The voice. She learns the same first chapter in her class, a step every two classes, and says it out loud. | Heard and tried back in talks, in person. |

- **Mia hears what you've studied.** When the player has learnt a phrase at the desk that Mia's level has also reached,
  her next talk or between line uses it, and the player can answer with it. Her talks stop teaching a phrase the player
  already has and use it as practice instead ("You know this one!").
- **Mia's own class runs a little ahead.** What she shows is from her level, which grows whether or not the player
  studies. A player who never studies still hears some German from her; one who studies can answer her.
- **The pen pal stays the hook.** Their texts still bring the odd glossed word and mirror what the player has used.
  Mia knows the player has a friend in Sternheim and asks about them, which links the two.

## Through the day with Mia

| System | What Mia does | Generic mechanism |
| --- | --- | --- |
| **Waking, the phone** | After the player picks a first friend on Social, Mia is the first person outside. Her first talk asks who they're texting. | None new: her talks (D-583). |
| **Messages** | Mia texts too: short English texts with a word of her class German, about her day and plans to meet. | A person file's `texts`, opened by talks done and language level, like talks. Today only pen pals text (H3). |
| **Social** | Her posts follow her life: after a class step, a post in her new German. | Social posts gated by level or flag as well as day. |
| **The café shift** | She is a regular. On the mornings her Sonder schedule puts her in the café, she is one of the shift's customers and orders. | Shift customers come from the people Sonder puts in the café, not from a fixed list. |
| **Studying** | The evening after a lesson, she wants to hear what the player learnt (above). | A talk or line that needs a phrase in the player's phrasebook. |
| **Time together** | On a free afternoon or the weekend she asks the player to the cinema in Lindentown or a walk in Darkwood. It takes a part of the day, fills fun and social, and brings them closer. | An invitation: a person close enough asks the player to spend a part of the day with them at a place. |
| **The idea of moving** | After the pen pal plants the idea, Mia's next talk is about it. She thinks the player should go, and her aunt lives there. | Her talks gated by a flag (D-583's `flagPrefix`). |
| **The move** | Telling her is a required step (built, D-583). She waits at the post office with the player one day, and comes to the going-away party. | People at the party come from closeness (built); a scripted spot for a day's event. |
| **The train** | She is on the platform the morning the player leaves. | An event spot: a person stands at a place for one part of the day, overriding their schedule. |

The idea card **H9c** (Mia moves to Sternheim too, later) stays an idea. Everything here keeps it possible: she learns
German, her aunt lives there, and she says she'll come one day.

## Slices

Each slice is a small PR. Only the affected tests run. Writing is placeholder until Dean reads it.

| Slice | What | Generic piece |
| --- | --- | --- |
| **MF0** | This plan, and its board cards. | |
| **MF1** | Mia texts the player. | A person's `texts` in Messages, opened by talks done and language level. |
| **MF2** | Mia's Social posts follow her class. | Posts gated by level or flag. |
| **MF3** | Mia hears what the player studied, and her talks use known phrases as practice. | Talk lines that need a phrase; a taught phrase already known becomes practice. |
| **MF4** | Mia is a café regular. | Shift customers from the people Sonder puts in the café. |
| **MF5** | Mia asks the player out: cinema, a walk. | Invitations to spend a part of the day with someone. |
| **MF6** | Mia through the move: she talks about the idea, waits at the post office, is at the party and the platform. | Event spots that override a schedule for one part of the day. |

The order follows what the player meets first: texts and posts on day 1, then the café and studying from day 2, then
invitations, then the move.

Built on 2026-12-07 as D-605 to D-610: people's `texts`, posts gated by `level` and `flagPrefix`, `practice`,
`usualOrder` with the "cafe" activity, `invitations` with `spend`'s `withPerson`, and `appearances`. Two pieces needed
nothing new: Mia's talk about the idea is her fourth talk, which waits for the decision, and the going-away party already
takes the people the player is close to.

## Questions for Dean (recommended answers taken provisionally)

1. **Does Mia have a job?** Recommended: no. She is between things, taking the German class because she wants to leave
   Maplebrook one day too. That keeps her free in the mornings and evenings.
2. **Does Mia introduce the Social app?** Recommended: no, the phone still opens on waking (D-529). Mia reacts to the
   first friend instead, so day 1 still starts in the bedroom.
3. **Who hosts the going-away party?** Recommended: Mum, as built. Mia is the last to say goodbye there.
