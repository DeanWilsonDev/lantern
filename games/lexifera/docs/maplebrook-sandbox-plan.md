# Maplebrook as an open sandbox

Dean (2026-12-08): the home land still feels like the old routes. Many people on it still belong to older designs
(battles, the Schatten, gyms, quiz hosts), people speak German the further you walk from Maplebrook, and the last town
has a name too close to Sternheim's. Start the first map fresh: Maplebrook is the small town the player and Mia grew up
in, with some countryside around it and a bigger town and a city the player can visit and maybe work in. Keep the map
fairly small, keep every activity the player has now, and flesh it out later.

Decisions: D-630 to D-636 in `docs/decisions.md`. Board: epic `lexifera-maplebrook-as-an-open-sandbox`.
Region 1 only (standing rule): nothing here changes Deutschland.

## What is wrong now

- **It is a corridor.** The six outdoor maps chain north from Maplebrook (Field Lane, Lindentown, Meadow Path, Darkwood,
  Steinburg), each joined to the next by one exit pair: a world 53 squares wide and 252 long. They were laid out as the
  collector's routes, and walking the world still means walking one road.
- **Old people.** Of about 80 people on those maps, most were made for the collector: route trainers, the word-game
  hosts on every map (`wortquiz`, `sortierer`, `satzbauer`), hide-and-seek hosts, the Steinburg gym, a guard, a child,
  "German only" walkers. The audit (D-573, R1 to R7) stopped their battles; it did not give them a place in this game.
- **German leaks out.** Past Maplebrook, region 1's talks were written for the German-speaking start (D-442 left them
  alone), signs fade from English to German on the way to Steinburg, and Lindentown and Steinburg have German job
  boards.
- **Steinburg** sits too close to Sternheim, and its gym, guard and road north belong to the old regions.

## The new home land

Dean chose the layout on a card (2026-12-08): two rows of three with Maplebrook in the middle.

One open world (`worldId` "home", D-580), six outdoor maps laid edge to edge in a grid of two rows and three columns,
each about 40 squares wide and 36 deep. The world is about 120 by 72 squares (8,600, against 13,300 today): smaller,
but walkable in every direction. Neighbouring maps meet along whole edges, open fields and lanes running
across, never one gate.

```
                                    == the line north, to the German land
 +----------------+----------------+=STATION========+
 | Ashwood        | Beacon Hill    | Kingsford      |
 | woods, stream, | open hill, the | the city: high |
 | quiet walks    | picnic spot,   | street, museum,|
 |                | the view       | pub, the river |
 +----------------+----------------+----------------+
 | Brook Farm     | MAPLEBROOK     | Lindentown     |
 | fields, farm,  | home, green,   | market town:   |
 | the brook,     | café, post     | cinema, inn,   |
 | the mill pond  | office, hall   | shops, park    |
 +----------------+----------------+----------------+
```

- **Maplebrook** (area `ahornbach`, kept so saves, flags and tests keep working) is rebuilt as a small village around a
  green, in the middle of the land: the player's home and bedroom, Mrs Summer next door, Mia's house, the village hall
  where Mia has German class, Mr Becker's café, Mr Fern's post office and Mrs Penny's shop. No station: Maplebrook's
  halt goes (Dean, 2026-12-08).
- **Brook Farm** (new, west): fields, a farmyard, the brook and the mill pond. Takes over the Field Lane walk.
- **Ashwood** (new, north-west): woodland and a stream. Takes over Darkwood's explore spot.
- **Beacon Hill** (new, north): open hill with the picnic spot and a view over the land. Takes over the Meadow Path
  picnic.
- **Lindentown** (`lindenstadt`, kept, redrawn, east): the market town: cinema, inn, shop, a bench in the park, its
  house. The school building goes.
- **Kingsford** (new, north-east): the city of the home land, bigger and busier: a high street, the museum, a pub, the
  river and the railway station on its north edge, where the line leaves for the German land. No track crosses the
  rest of the land. Replaces Steinburg, whose gym, guard,
  house and road north go with it.
- **Leaving.** Dean (2026-12-08): the station is in Kingsford, not Maplebrook. Mrs Signal, the ticket, the platform
  goodbye (Mia's appearance) and the train all move to Kingsford station; the train is still the only way out (D-544),
  and the moving chain only changes where it happens. No gates, no roads that close.
- **Work.** The café shift stays the job. Lindentown and Kingsford each get a place that could take the player on
  (the shop, a bookshop): shown, not yet playable, so a second job is a later slice.

## People

Every person in the home land is an English-speaking adult with a Sonder life and person-file talks (D-583, D-603),
built from systems, not per-person code.

- **Kept:** Mum, Mia (and her appearances at the post office and the platform), Mrs Summer, Mr Becker, Mr Fern,
  Mrs Penny, Mrs Signal, Mr Maple, Mr Last. Their roles do not change; Mr Becker's "Guten Appetit!" becomes
  English, since he is not one of the German speakers below.
- **Gone from region 1:** every route trainer, word-game host, hide-and-seek host, gym person, guard, child and German
  walker on Field Lane, Lindentown, the Meadow Path, Darkwood and Steinburg, and Mrs Linden's lab. Their files stay for
  the later regions that still use the same ids; region 1's maps simply stop placing them. Tests about them are
  deleted or moved to people who still exist.
- **New:** a small cast per area, about 25 people across the land (a farmer and farmhand, a dog walker on the hill, a
  ranger in Ashwood, shopkeepers, the cinema's projectionist, the museum guide, the pub landlady, commuters, students
  home from university...). Each has a schedule (where they are each part of the day), an English talk or two that
  open as their life moves on, and some knowledge of the village to share. Their writing starts as placeholder for
  Dean to read, as Mia's did.

## German stays inside the lines

At home, German comes only from the pen pal (texts, Social), the desk, Mrs Summer and Mia. Everything else in region 1
is English: talks, signs (the "English (German)" fade goes, D-442's sign rule ends at the border of the home land),
job boards (Lindentown's and Steinburg's German boards are parked for Deutschland), and place names. The content check
enforces it: a region 1 dialog or talk in German fails unless its speaker is on the allowed list (Mrs Summer, Mia,
the pen pals).

## Slices

| Story | What | Decisions |
| --- | --- | --- |
| MS0 | This plan and the board | D-630 |
| MS1 | The new world: six maps generated from one layout script, Maplebrook rebuilt with all its places and interiors, old areas retired, the bake redone, the world tests moved | D-631, D-632 |
| MS2 | The places: café, desk, kitchen, cinema, inn, shop, bench, walk, picnic, explore and museum spots in their new homes; Lindentown and Kingsford interiors laid in | |
| MS3 | The new cast: about 25 English-speaking people with Sonder schedules and talks | D-633, D-634, D-635 |
| MS4 | English only: signs, job boards parked, the region 1 German check, the map page and world map | D-636 |
| MS5 | Playtest pass: screenshots, a run on Dean's Mac, frame times, fixes | |

Each story is one or two small pull requests, tested with `mist run test-affected`; the reviewer runs the full suite.

## Open questions

- **Names.** Brook Farm, Ashwood, Beacon Hill and Kingsford are working names; Dean can rename any of them.
- **A second job.** Which of the shop or the bookshop becomes playable first, and when. Later.
