# Endgame: legendary and mythic monsters, and the memory dungeon

> **Archived 2026-12-06 (D-573): superseded.** The legendary and mythic monsters are gone and the vault dungeon is parked for an endgame not designed yet (`../deutschland-loop-design.md`, "Parked"). Daily review is the Review app and the class warm-up (D-530, D-550). See `../design-audit-2026-12-06.md`.

> Superseded in part (2026-12-05): the story direction drops monster pets, so the legendaries and mythics below are
> replaced. The memory vault stays. See `story-and-world-design.md`, "The endgame".

Dean (2026-12-04): legendary and mythic monsters to catch that teach very specific fields, like music and space, as long
as the game doesn't cover them already; and a procedurally generated dungeon in the main city that helps with spaced
repetition reviews, by spawning only monsters that make you practise the words due for review, with an environment that
changes every time you enter.

Dean approved this design on 2026-12-04. The memory vault (Part 2) is built (D-412); the field lexicons, legendaries
and mythics are not yet. Everything stays content-neutral in the code, as the content
contract asks: fields, words, rooms and monsters are pack data, and the German pack's generator writes them.

## What is there today

The design builds on what the game already does:

- **Lexicon words are the player's** (D-358). They are collected from trainers and Wortrollen, used by monsters of their
  topic up to the monster's band, and mastered at 8 landings.
- **Reviews on real days** (D-360). A mastered word comes back after 1, 3, 7, 14 and then every 30 days. Landing it once
  while due passes the review. A miss changes nothing: the word just stays due.
- **Topic ranks** (D-359): 25 mastered words per rank, +2% attack per rank, up to 10.
- **Mastery gates** (D-361): monsters wait at evolve levels and every tenth level until their learnset words are
  mastered. The level cap is 100.
- **Sternheim** is the hub city, reachable early, with the thirteenth and last gym (D-338).
- **Towns are safe havens** (D-362). Gyms aren't havens, and the player opts into hidden grass and swimming water.
- **Battles ask four-answer questions** (D-346): your words when you attack, the opponent's words when it attacks.

Two gaps in the review system matter here:

1. **A due word can be impossible to review.** A monster only uses collected words of its own topic, up to its band. A
   due Kleidung word can't be reviewed unless a Kleidung monster with a high enough band is in the party. With 15
   topics and 6 party slots, most due words are stuck most of the time.
2. **A failed review costs nothing.** Missing a due word leaves it due, so the schedule never learns that the player
   forgot it.

The dungeon fixes both.

## Part 1: legendary and mythic monsters

### What the lexicon already covers

The lexicon has 11,714 lines over 15 topics. Dean's examples (music, space) were only examples: the brief is to find
useful holes and fill them. To find them, I wrote about 35 specialist words for each of 27 candidate fields and
counted how many are already lexicon headwords (`field_coverage.py` in the project files' `lexifera/tools`; a rough
count, since compounds and alternative spellings can be missed).

| Field | Already in the lexicon | Examples missing |
| --- | --- | --- |
| Periodensystem (the elements) | 13 of 38 | Helium, Lithium, Natrium, Magnesium, Silizium, Phosphor, Chlor, Kalium, Ordnungszahl, Edelgas |
| Chemie | 17 of 33 | Säure, Lauge, Gemisch, Oxidation, Verbrennung, Katalysator, Aggregatzustand, kondensieren, pH-Wert |
| Musiklehre (music theory) | 17 of 40 | Tonleiter, Dur, Moll, Akkord, Saite, Notenschlüssel, Oktave, Stimmgabel |
| Behörden und Amt (offices and forms) | 19 of 33 | Bürgeramt, Ausländerbehörde, Meldebescheinigung, Aufenthaltstitel, Personalausweis, Steuernummer, Bescheid, beglaubigen |
| Erste Hilfe und Notfall (first aid) | 19 of 31 | Rettungsdienst, Druckverband, stabile Seitenlage, Herzdruckmassage, Beatmung, Defibrillator, Unfallstelle |
| Erdgeschichte (geology and fossils) | 20 of 34 | Magma, Erdkruste, Erdmantel, Quarz, Fossil, Versteinerung, Eiszeit |
| Licht und Farbe (optics) | 21 of 30 | Prisma, Brechung, Spiegelung, Helligkeit, Laser, schimmern |
| Tiefsee (the deep sea) | 22 of 34 | Tiefsee, Meeresboden, Tang, Tauchgang, U-Boot, Echolot, Kiemen |
| Heilkräuter (healing plants) | 22 of 35 | Kräuter, Kamille, Arnika, Baldrian, Pollen, Tinktur, Mörser |
| Baukunst (architecture) | 22 of 34 | Gewölbe, Fassade, Mörtel, Giebel, Gotik, Fachwerk, Erker |
| Umwelt und Klima | 24 of 30 | Treibhausgas, Kohlendioxid, Naturschutz, Energiewende, Artensterben |
| Uhrwerk, Archäologie, Physik, Mathematik | 25 or 26 of about 33 | Zahnrad, Ausgrabung, Reibung, Magnetfeld, Dichte, Quotient, Potenz |
| Sternenkunde und Raumfahrt (space) | 26 of 35 | Lichtjahr, Raumanzug, Schwerelosigkeit, Zwergplanet |
| Ernährung | 26 of 30 | Nährwert, Mineralstoff |
| Recht, Wirtschaft und Geld, Arbeitswelt | 27 to 32 of about 33 | covered |
| Anatomie | 33 of 39 | covered (Hormon, Drüse, Knorpel, Speiseröhre missing) |
| Technik und Computer | 35 of 40 | covered (Arbeitsspeicher, Browser, Schnittstelle missing) |
| Psychologie, Medizin, Philosophie, Wetter, Sagen | 31 to 33 of 32 to 35 | covered |
| Redewendungen (idioms) | almost none | Daumen drücken, Schwein haben, auf dem Holzweg sein |

The everyday layer of most fields is already there: technology, anatomy, psychology, medicine, law, money and work are
all well covered. The real holes are the **elements and chemistry, music theory, the forms and offices of daily life
in Germany, first aid, geology and optics**. Idioms are almost entirely missing, and they suit the mythic tier (below).

A field's word list is checked by the generator: **no field word may already be a lexicon headword**, so the condition
"provided we haven't covered it" holds as words are added.

### The tiers

| Tier | How many | What they teach | Where they are | Level |
| --- | --- | --- | --- | --- |
| Legendary | 8 + 3 | One specialist field each (three of them plain-speech: slang, sexual health, hard topics), about 60 words, bands 4 and 5 | Sealed places in the world, opened after the Sternheim gym | 75 to 85 |
| Mythic | 3 | The German language itself: idioms, proverbs, how words are built | One in the vault, one roaming the world after the last gym, one for mastering every word | 90 |

Legendaries are about the world; mythics are about the language.

### The eight legendaries

Picked for the biggest holes that are also useful: what someone reading German news, a textbook or a letter from an
office meets. Each sits in a place that fits its field, behind a field word, so finding it uses what the player learned.

| Field | Legendary | Where | Opened by |
| --- | --- | --- | --- |
| Periodensystem (all 118 elements are too many: the first 36, plus the well-known heavy ones, and the table's own words) | Elementarphönix, a firebird whose feathers are element tiles | The Kristallhöhle's crystal chamber | `leuchten` |
| Chemie | Reagenzlurch, a newt with a glass flask for a body | The deepest gallery of the Silberstollen | `leuchten` and `schieben` |
| Musiklehre | Akkordaar, an eagle whose wings are organ pipes | The Windhöhle's organ hall | `leuchten` |
| Behörden und Amt | Antragsgreif, a griffin of stamped forms | A sealed archive in the Katakomben | `leuchten` |
| Erste Hilfe und Notfall | Rettungshirsch, a stag with a red cross on its brow | A hedged garden in Heilbrunn's Kurpark | `schneiden` |
| Erdgeschichte | Ammonitan, a giant spiral fossil come to life | The Tropfsteinhöhle's deep hall | `leuchten` and `schieben` |
| Licht und Farbe (optics) | Prismafalter, a moth with prism wings | The Wolkenhang summit, with an old observatory | `fliegen` |
| Umwelt und Klima | Gezeitenwal, a whale with a coral reef on its back | The bottom of the Unterwassergrotte | `tauchen` |

The names are new compounds in the pack's style. Tiefsee, Heilkräuter and Baukunst are the reserves if Dean wants to
swap one out. Technology, anatomy and psychology were checked and are already well covered, so they aren't on the list.

Before the Sternheim gym is beaten, each place is there but sealed, with a German sign that hints at what sleeps
inside. Beating the last gym wakes them all; the Sternheim librarian hands the player a list of the eight places.

### The plain-speech legendaries

Dean (2026-12-04): typically taboo things still need coverage, such as sex and relationships and swear words. A
learner meets them in films, on the street and at the doctor's, and textbooks skip them. The coverage check:

| Field | Already in the lexicon | Examples missing |
| --- | --- | --- |
| Umgangssprache und Schimpfwörter (slang and swearing) | 8 of 34 | Scheiße, verdammt, Arschloch, bescheuert, labern, pennen, besoffen, Knast, geil, krass |
| Körper und Sexualität (sexual health and identity) | 15 of 35 | Sex, Verhütung, Kondom, Menstruation, Geschlechtskrankheit, Einvernehmen, schwul, lesbisch, queer |
| Körperfunktionen (the body, plainly) | 15 of 27 | pinkeln, furzen, rülpsen, Durchfall, Rotz, Blähungen |
| Schwere Themen (death, addiction, violence) | 22 of 34 | Suizid, Drogen, Entzug, Missbrauch, Mobbing, obdachlos |
| Beziehungen und Liebe | 31 of 34 | covered (fremdgehen, Date, Ex missing) |

So relationships are covered, and the holes are swearing, sexual health and the body, and the hard topics. Three more
legendaries take them, as a group of their own:

| Field | Legendary | Where | Opened by |
| --- | --- | --- | --- |
| Umgangssprache und Schimpfwörter, with body functions | Gossenrabe, a scruffy raven with a sharp beak | Under the bridges of the Kanalviertel | `tauchen` |
| Körper und Sexualität | Herzschlange, a pair of twined snakes | The Moorgrotte's warm spring | `leuchten` |
| Schwere Themen | Nebelhund, a quiet grey dog | The heart of the Nebelmoor | `schneiden` |

How they teach, on top of the usual questions:

- **Register.** Every slang word and swear word carries a register, and a question asks how strong it is: harmless,
  casual, rude or offensive. Knowing that "Mist" is fine at work and "Arschloch" is not is the useful part.
- **Plain, adult and clinical words side by side** for sexual health and the body (Scheide and its everyday and
  medical names), so the player can talk to a doctor as well as understand a film.
- **The hard topics are taught in the words people use to get help**: Notruf, Beratungsstelle, Telefonseelsorge,
  Entzug, Anzeige erstatten, next to the words for the problem.
- Insults are only ever taught as words to understand and recognise; a battle never has the opponent insult the player.

These three can be turned off in the settings (a "Klartext" switch), which starts on in a new game (Dean, 2026-12-04, on
a decision card).

### How a legendary is caught

A legendary isn't met in grass. It stands in its place, like a trainer who doesn't move.

1. **The lesson.** Talking to it starts a three-page lesson that teaches six of its field's words, then a short
   minigame (a sort or a sequence) with them. This is the existing lesson and minigame machinery.
2. **The battle.** The legendary attacks with its field's words, so the player has to read them (defence questions). Its
   field words are **lent** to the player's active monster for this battle, shown as bonus words, so the player has to
   use them too.
3. **Respect, not weakness.** A legendary's catch chance starts near zero and rises with each lent field word the player
   lands, up to a high cap. Weakening it helps a little. The player catches it by speaking its language, not by
   grinding it down.
4. **Losing or fainting it.** It returns the next real day, the same rhythm as the reviews.

One of each per save. Nets work as normal; the Sternennetz and Meisternetz help but are never certain.

### What a legendary gives

- **Its type is its field.** Eight new types, neutral in the type chart (1x both ways), so they fit any team and don't
  reshuffle the existing chart.
- **A learnset of 12 field words** to Lv 100. Legendaries don't evolve; they wait at every tenth level until their
  learnset words are mastered (D-361's rule for final forms), so the player has to master the field to raise one.
- **The rest of the field** (about 50 more words) is collected as lexicon words: from a Fachbuch for that field, which
  the Stadtbibliothek sells once its legendary is caught (three words each, like a Wortrolle), and from the dungeon's
  chests.
- **A field rank**, like a topic rank, with the same 25 words per rank (so 2 or 3 ranks per field).
- **Field words get reviews** like any lexicon word, so they feed the dungeon.

### The three mythics

Dean (2026-12-04) chose the language itself, with each mythic found a different way:

| Field | Mythic | How it is found |
| --- | --- | --- |
| Redewendungen (idioms) | Redensartrabe, a raven made of speech bubbles | **In the vault.** It waits in the last room of the floor where the due words run out, once the player has 40 words at the 14-day review step or later. |
| Sprichwörter (proverbs) | Spruchdrache, a dragon whose scales are written lines | **Roaming.** After the last gym it lives in one random outdoor area, and moves to another random one every time the player enters a new area. |
| Wortbildung (how words are built: Vorsilbe, Wortstamm, Lehnwort, Umlaut, compounds) | Silbenschlange, a snake whose segments are syllables | **The reward for every word.** It comes to the player once every lexicon and field word in the game has been mastered at least once. |

**The vault mythic.** The 14-day step can't be reached in less than 11 real days (1 + 3 + 7), so it rewards real
review over weeks. It is caught the same way as a legendary, with its idioms lent.

**The roaming mythic.** It is a wild encounter, not a figure: each step onto grass or water in its current area has a
small extra chance to meet it. The field guide's map shows which area it is in once the player has met it. In battle it
flees after three turns, keeping the damage it took, and moves on; a net only lands while its lent proverbs are being
landed, so the player still catches it by speaking. It never roams into havens or caves.

**The last mythic.** "Mastered at least once" counts words that have reached mastery even if a review has since come
due, so a fading word doesn't take the reward away. The compendium's word page shows the count towards it. It arrives
with a letter at the player's home in Ahornbach, where the game began.

Idioms and proverbs need a new kind of question: "complete the phrase" (Ich drücke dir die ___ → Daumen) and "what it
means" (four plain-German meanings). Wortbildung uses the existing kinds plus "which prefix makes this word".

### How field content is authored

**As built (D-452):** the lists live in the project files' `collector/tools/lexicon/fields/<field>.txt` and
`german_field_lexicons.py` writes them as `FieldLexicon` files in `content/packs/german/fields/` (the contract is in
`content-contract.md`). Since 2026-12-05 people, close friends, a partner and archetypes teach them, not legendaries or
mythics. The plan below is how it was first designed.

The same way as every lexicon word, by hand (Dean's licence rule: word lists are reference only):

- One file per field in the project files' `lexifera/tools/lexicon/fach/<field>.txt`, in the lexicon's line format,
  starting `# topic: <Field>` and `# field: true`, with bands 4 and 5 only.
- Idioms and proverbs use the `~` line kind with a new `| gap: <word>` part that names the word the question gaps.
- A generator module, `german_endgame.py`, writes the field types, the legendary and mythic definitions, their learnsets,
  lessons, minigames, signs, the sealed places and the Fachbücher. It refuses a field word that is already a lexicon
  headword.
- About 60 words per legendary field and 40 per mythic field: roughly 600 new words.

## Part 2: the memory dungeon

### Where it is and how it fits the safe-haven rule

The Gedächtnisgewölbe (the vault of memory) lies under the Stadtbibliothek in Sternheim's upper town. The librarian
guards the stairs. The library stays a haven; the vault is its own area, which is not a haven, just as gyms aren't
(D-362). The player opts in by going down the stairs, as with hidden grass and swimming water, and nothing in it
ambushes: the monsters stand in the rooms and a battle starts only when the player walks into one. The first room is
always safe, with the way out and a well that refills Fokus once per visit.

### What spawns: only the words that are due

1. Each floor takes the player's next due words (`DueReviews`, every collected word whose review day has come,
   whatever its topic), oldest due first, **up to 24 per floor** (Dean, 2026-12-04). A player who wants only a handful
   does one floor and leaves; one who wants to grind takes the stairs down, and the next floor is built fresh from the
   next 24. The vault is meant to be a place to grind.
2. It groups them by topic and gives each group of one to three words of the same topic to one **memory monster**: an existing monster of
   that topic, drawn as a pale, inked "remembered" version, at the party's average level.
3. **The player goes in alone** (Dean, 2026-12-05, D-414). The team waits upstairs: no monster of theirs fights, gains
   experience or loses health in the vault, so the vault can't over-level a team. The player has **Fokus** in place
   of health (10 on entering); a wrong answer costs one, the well and the rest spring refill it, and at none the
   player wakes in the library. Reviews passed stay passed and a missed word stays lapsed. No bag, no catching.
4. A memory battle (rule set `memory-recall`) has the player **recall** each of the memory's words: it shows the
   English and the player types the German, a noun with its article (D-415). A keyboard types directly (ae, oe, ue
   and ss stand for ä, ö, ü and ß); a controller or the mouse uses the on-screen keyboard. Almost right (the right
   noun with the wrong article, or one letter off) costs nothing and fails nothing, but the word comes round again.
   A memory is drawn faded and gets its colour back a strand (a word) at a time, whole once every word is recalled.
   Between recalls the memory **says a word** and the player parries by picking its meaning or its article, or by
   typing its article in the accusative or dative. The memory is won once every word is recalled, so every battle is
   exactly the due words, no more.
5. **Passing and failing.** Recalling a word passes its review. Missing it fails it: the word drops one review
   step (14 days becomes 7, for example; Dean agreed, 2026-12-04), comes back later in the same memory and once more
   on the next floor to be relearned. This is
   the fix for gap 2, and how card-based review apps treat a lapse.

The vault pays no coins, so it doesn't replace the routes for money. It pays its own currency, **keepsakes**, spent at
the shop the Archivarin keeps in the first room (D-416): word scrolls and packs, and late-game monsters that join at
level 1, each once, for 1500 to 3500 keepsakes. Unique clothing joins the shop once the wardrobe exists.

### Generation: different every time

- **Seed.** Each floor takes a new seed from the save, the real day, how many times the player has entered and the
  floor's number, so a floor is never the same twice.
- **Floors without end.** The stairs always lead down to a new floor. Floors keep taking due words while there are
  any, then become practice floors (below).
- **Size.** Up to 24 words in groups of one to three makes 8 to 24 memory monsters. A battle room holds up to three of
  them, so a floor has 3 to 8 battle rooms, a chest room and the stairs room: 5 to 10 rooms.
- **Layout.** Each floor is a random walk on a 5 by 5 grid of cells that makes a tree of rooms (no unreachable rooms),
  plus one extra link for a loop on bigger floors. The stairs down are in the room furthest from the entry.
- **Rooms** come from hand-drawn **room templates**, the same way the routes are hand drawn (D-363): small tile maps in
  sizes (corridor, small, hall, crossing) with doors on marked edges. The generator picks a template that fits each
  cell's doors, and may mirror or rotate it.
- **Room kinds.** Battle rooms (up to three memory monsters each), a chest room per floor, a rest room on every
  third floor (heals once), and the stairs room.
- **The look follows the words.** Each floor takes its look from the topic most of its words belong to: a pantry for
  Essen, roots and moss for Natur, bookshelves for Wissen, platforms for Reisen, and so on for all 15 topics plus the
  fields. The light also varies per floor (torches, crystals, water light, the paper-lantern glow), through the
  existing area looks and weather (D-321, D-369).

Rooms and looks are baked content; the game only assembles them. That keeps the asset rule: the game binary never reads
Calamus, it reads the baked templates.

### When no words are due

Once the due words run out, on entry or further down, floors become **practice floors**: memory monsters built from
collected words that aren't mastered yet (so practice still moves words towards mastery), with no review credit. They
give normal experience, and half coins on the first three practice floors of a real day, nothing after that, so the
grind is for words and levels, not money. The librarian says how many words are due tomorrow. The vault never pulls
reviews forward, because reviewing early weakens the spacing.

### Rewards

| What | Reward |
| --- | --- |
| A memory monster beaten | Keepsakes: 10 plus 4 per band of its words |
| A chest | A Wortrolle of a topic with due words, an item, or a Fachbuch page (once a legendary is caught) |
| Every due word of the visit passed | A stamp on the Gedächtniskalender, shown in the field guide |
| Stamps | 7 give a Goldbrezel, 30 two Wortpakete, 100 five Wortpakete (nets until E1, D-461). Missing a day never takes stamps away. |

The stamp calendar never punishes missed days, so the vault rewards coming back without making a skipped day hurt.

### When it opens

**As soon as the player reaches Sternheim** (Dean, 2026-12-04, on a decision card). Reviews start within the first hours
(the first mastered word is due the next day), and the hub is reachable early, so the vault helps from the middle of
the game, with mythics as its endgame.

## Economy and pacing

- **Coins.** A floor of 24 due words is 8 to 24 monsters, about 200 to 400 coins: a little less than a route at the
  same level. Practice floors pay half on the first three of a day, then nothing, so the vault is for memory, not money.
- **Experience.** Normal on every floor. The vault is meant to be a grind, so a player can train a team there for as
  long as they like.
- **Levels.** Legendaries at 75 to 85 meet a post-game team; mythics at 90.
- **Topic ranks.** The vault keeps mastered words mastered (a due word doesn't count towards a rank, D-360), so it
  protects ranks rather than adding new words.
- **Mastery gates.** Legendaries and mythics wait at every tenth level for their field words, so raising one to 100
  means mastering its whole learnset.

## What it needs from the engine and the code

| Piece | What changes |
| --- | --- |
| Generated areas | `ContentLibrary` takes an area and tile map built at run time (today both come only from baked JSON). |
| Room templates | A new content type, `RoomTemplate`: a small tile map with door edges and a size class. |
| Lent words | `monster-battle` takes a list of words lent to the player for one battle, shown as bonus words. |
| Lapse | `Progress.ReviewMissed` drops a due word one step and requeues it. |
| Respect catch | A catch rule on a definition: chance from lent words landed. |
| Field types | Types with no chart entries already count as neutral; the team screen and compendium need the eight field names. |
| Phrase questions | `word-questions.nyx` builds "complete the phrase" and "what it means" for `~` words with a `gap`. |
| Stamps | `Progress` keeps the stamp count; save format 6. |

## Decisions to make

Decided by Dean on 2026-12-04:

- The vault opens on reaching Sternheim.
- The mythics teach the language itself: one in the vault, one roaming, one for mastering every word.
- The Klartext switch starts on.
- A missed due word drops one step.
- 24 due words per floor, with new floors built fresh for as long as the player keeps going down.

Still to confirm: the eight fields (Tiefsee, Heilkräuter and Baukunst in reserve).

## Order of work

1. Cards on the board (this epic).
2. Engine: generated areas, room templates, lent words, lapse.
3. The vault: generator, entrance, practice floors, rewards, stamps.
4. Field content: the eight field lexicons, the overlap check, phrase questions.
5. Legendaries: definitions, sealed places, lessons, respect catch.
6. Mythics: idiom, proverb and word-building content, the vault's deep room, the roamer, the every-word reward.
7. Tests, screenshots of the vault on two different entries and of each legendary's place.
