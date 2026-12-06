# What the German pack needed

> **Archived 2026-12-06 (D-573): superseded.** It describes the German pack as a four-gym monster adventure. The pack format is in `../content-contract.md`; the current game is in `../home-town-routine-design.md` and `../deutschland-loop-design.md`. See `../design-audit-2026-12-06.md`.

The German pack (`content/packs/german/`) is "Deutsch": a four-gym adventure where monsters
fight with German words. It plays on the same engine and the same game code as the example pack. Its own code is two
files in `pack-rules/german/`: `word-check.nyx`, the move check that turns a word into a question, and `gap-fill.nyx`,
the rule set for lessons, quizzes and gate guards. Its other minigames use the generic `sequence` and `sort` rule sets.
Play it with `mist run lexifera` (`mist run lexifera` does the same).

The design is in `german-adventure-design.md`. This note lists every extension the pack needed and where each one ended up.

## What the pack holds

- 81 monsters in 39 evolution lines across 13 topics: Essen, Tiere, Natur, Stadt, Zuhause, Menschen, Kleidung, Körper,
  Freizeit, Arbeit, Zeit, Reisen and Gefühle. A monster's type is its topic. The three starters evolve twice, the rest once, and a later
  stage learns harder words (compound nouns, separable and modal verbs, harder adjectives).
- 427 word moves (nouns, verbs and adjectives), each an Action file with a pool of 2,848 questions in all.
- The lexicon (`lexicon/<topic>-NN.calamus`): thousands more words, a few lines each, written one line per word in
  the project files' `lexifera/tools/lexicon/<topic>.txt` and expanded by `german_lexicon.py` (regular verb forms,
  participles and comparisons are worked out; irregular ones are written out). Each has a `level` from 1 (first words)
  to 5. The player collects them in that order (trainers and word scrolls teach them), and a monster uses the collected
  words of its topic up to its band (`player-lexicon-design.md`).
- A type chart: Essen beats Tiere beats Natur beats Stadt beats Zuhause beats Essen, and Kleidung beats Körper beats
  Freizeit beats Arbeit beats Kleidung (x2 one way, x0.5 the other), with a few cross matches. Reisen beats Zeit and Stadt, Gefühle beats Reisen and Menschen, and Arbeit, Natur and Menschen
  beat Gefühle or Reisen.
- Five regions and four caves, 74 maps: Ahornbach to Steinburg (gym 1, Frau Steiner); the Bergpass, Quellbad, the Uferweg and
  Nadelstadt (gym 2, Herr Faden); Sonnenfeld, Mühlental, Nebelmoor and Uhrenberg (gym 3, Frau Glocke); the Fernweg, the
  Herzsee, the Wolkenhang and the harbour town Möwenhafen (gym 4, Kapitänin Welle); the Gelehrtenpfad, the Ratswiese and the
  university town Weisenburg (gym 5, Professorin Weise, Feder-Abzeichen). A guard's gate and quiz stands between regions,
  and each wants the last gym won.
- Every outdoor area has its own look and weather (D-321): spring meadows in region 1 and a dark wood, a snowy
  Bergpass, steam over the Quellbad, rain on the Uferweg and in the harbour, golden wheat in Sonnenfeld, mist and dead
  trees in the Nebelmoor, dusk in Uhrenberg, a dusty heath, a pink evening lake, a cloudy slope, and autumn in region
  5. Four dark caves, one per later region (Kristallhöhle, Moorgrotte, Windhöhle, Runengewölbe), each hold tougher wild
  monsters, two trainers, a cave master, a gift and a Satzbau for the region's hardest grammar (the verb bracket,
  side clauses, relative clauses and zu, then Konjunktiv II, Passiv and Genitiv).
- A steep ramp (D-323): each region adds levels to every wild monster and trainer (+2, +4, +7, +10 after region 1).
  Leaving a region needs its gym badge, its sentence-building games (its cave's too) and more words used right; from
  the second gate on, the guard's challenge is a Satzbau exam of the region's grammar with only two misses.
- Region 5 (B1.1) is where German-only speech starts (D-320, D-329): most of its people speak German with the English
  after it in brackets, and its lessons (der Genitiv, das Passiv, der Konjunktiv II, Relativsätze, um ... zu) explain in
  English with German examples. A child in the Ratswiese, a child, the shopkeeper and the innkeeper in Weisenburg speak
  only simple German. Its monsters (Wissen and Gesellschaft, six lines) use the lexicon words the player collects.
- Region 6 (B1.2, D-330), east of Weisenburg through Wächterin Frieda's gate: winter. The Frostweg, the Schneehain with
  its frozen pond, the factory town Hammerstadt and the Eisgrotte off the Frostweg. About four in ten of its people
  speak only German; the rest gloss their German in brackets. Hammerstadt's school and workshop teach das
  Plusquamperfekt, das Futur I, Verben mit Präpositionen, Konnektoren in zwei Teilen (sowohl ... als auch, weder ...
  noch, je ... desto) and Adjektivendungen, explained in simple German. Gym 6 is Meisterin Amboss (Hammer-Abzeichen).
  Six new monster lines of the Arbeit and Menschen types use collected lexicon words of levels 3 and 4.
- Region 7 (B2.1, D-331), north of Hammerstadt through Wächter Gerold's gate: late summer. The Rebenhang with rows of
  vines, the Auenwald on both banks of a river, the wine town Kelterburg (market stalls for its wine festival) and the
  Tropfsteinhöhle off the Rebenhang. More than half of its people speak only German, and its lessons are in German
  only: der Konjunktiv I, das Passiv mit Modalverben and das Zustandspassiv, Partizipien als Adjektive, indem, sodass,
  ohne dass, anstatt zu, falls and sofern, and Genitivpräpositionen with nouns made from verbs. Gym 7 is
  Kellermeisterin Traube (Trauben-Abzeichen). Six new monster lines of the Natur and Gefühle types use collected lexicon words
  of levels 4 and 5.
- Region 8 (B2.2, D-332), north of Kelterburg through Wächterin Helga's gate: the windy North Sea coast. The Dünenweg
  between the sea and the dunes, the Salzmarsch with its tidal channels, the lighthouse town Leuchtenburg at night in
  the rain and the Klippenhöhle off the Dünenweg. About seven in ten of its people speak only German, and its lessons
  are in German only: der Konjunktiv II der Vergangenheit, Modalverben für Vermutungen, lange Partizipialattribute,
  Passiversatz (sein zu, sich lassen, -bar) and zumal, es sei denn, wohingegen and je nachdem. Gym 8 is
  Leuchtturmwärterin Lumen (Leuchtturm-Abzeichen). Six new monster lines of the Tiere and Freizeit types learn lexicon
  words of levels 4 and 5.
- Region 9 (C1.1, D-333), west of Leuchtenburg through Wächter Bertram's gate: inland along the railway. The Bahndamm
  beside the tracks, the Kastanienhain in autumn with its mushroom ground, the food town Gastheim at dusk (market stalls
  and a station) and the old Bahntunnel off the Bahndamm. About 85% of its people speak only German, and its route
  trainers and Satzbau hosts do too; the word quiz, sorting and inn sparring extras stay out of the region. Lessons:
  Funktionsverbgefüge, das Futur II, als ob, Modalpartikeln and Nominalisierung. Gym 9 is Meisterköchin Würze
  (Löffel-Abzeichen). Six new monster lines of the Essen and Reisen types use collected lexicon words of levels 4 and 5.
- Region 10 (C1.2, D-334), west of Gastheim through Wächterin Brunhilde's gate: the spa country. The Kurpark with its
  fountain and flowerbeds, the allotments of the Gartenhang in soft rain, the spa town Heilbrunn in morning mist (with
  a pharmacy and a bathhouse) and the Quellgrotte off the Kurpark. Everyone speaks only German. Lessons: indirekte Rede
  with Konjunktiv II and würde as stand-ins, Partizipialsätze, gleichwohl, ungeachtet, wenngleich and insofern,
  da-words before a clause, and the order of the Mittelfeld. Gym 10 is Kurärztin Salvia (Quellen-Abzeichen). Six new
  monster lines of the Körper and Zuhause types use collected lexicon words of levels 4 and 5.
- Region 11 (C2.1, D-335), west of Heilbrunn through Wächter Leberecht's gate: the lake country. The Seenplatte with
  its lakes and research station, the Wacholderheide at dusk, the court town Rechtsburg in the rain (with a bookshop
  and a debating club) and the Silberstollen mine off the Seenplatte. Everyone speaks only German. Lessons: erweiterte
  Partizipialattribute, Genitiv prepositions of official German, the double infinitive, separable or inseparable
  prefixes, and idioms. Gym 11 is Oberrichterin Justa (Waage-Abzeichen). Six new monster lines of the Wissen and
  Gesellschaft types use collected lexicon words of levels 4 and 5.
- Region 12 (C2.2, D-336), the last, west of Rechtsburg through Wächterin Irmentraud's gate: the old road to the
  capital. The Zeitenweg under snow with its ruins, the Kanalviertel at night, the capital Sternheim under the stars
  (with a theatre) and the Katakomben off the Zeitenweg. Everyone speaks only German. Lessons: register, the
  Konjunktiv I of wishes and instructions, zu ... als dass and ohne dass, concessive clauses, and nominal style turned
  back into verbs. Gym 12 is Astronomin Vesper (Stern-Abzeichen, the twelfth). Six new monster lines of the Stadt and
  Zeit types use collected lexicon words of levels 3 to 5.
- From region 6 on, the minigame hosts' second line is German with an English gloss.
- Wanderers (D-329): two people in each of regions 1 to 12 speak only German, a level or two above their region, so
  they are hard to follow at first and easy when the player comes back. Their ids start `nur-deutsch-`.
- Schools in Lindenstadt, Nadelstadt, Uhrenberg and Möwenhafen with twelve lessons (the last three: war and hatte,
  wo or wohin with the nine two-way prepositions, and reflexive verbs), and minigame hosts in every town: Satzbau
  (word order, questions, directions, the doctor, the café, modal verbs, Perfekt, the station, weil and dass, travel, wenn-clauses, wo and wohin) and
  Sortieren (articles, topics, plurals, haben or sein, separable verbs, case, clothes or body, wo or wohin, pleasant or
  unpleasant feelings), plus quizzes on opposites, numbers, family, the time, travel and feelings. Every one can be played again.
- About 160 trainers: the hand-placed ones, two more in the tall grass of every outdoor area past Ahornbach, three
  more per area whose lines use the region's grammar (D-324), the four caves', and two sparring partners in every inn
  who can be fought again for coins. Every outdoor area also has a Satzbau host with five sentences of its own.
- A colours quiz and a shopping Satzbau in the shops.
- In every outdoor area past Ahornbach, a word quiz and a word sort built from the topics of that area's wild
  monsters: adjective gaps and German for English nouns and verbs, then a topic sort (or an article sort where the area
  has one topic).
- Items: Netz, Gutes Netz, Meisternetz, Tee, Kakao, Saft and Eintopf; the boosts Kraftmüsli (attack), Waldhonig
  (health) and Goldbrezel (a level); and the gear Laufschuhe (from Herr Leisten, the shoemaker in Ahornbach) and the
  Fahrrad (from Rita in Möwenhafen, the fourth region's port).
- Extras (`extras/<map>.calamus`): bags on the ground in every outdoor map, better ones the further the area is from
  the start, with the best behind bike ramps and ledges from the bike's region on.
- Field words (D-339): seven German verbs that open up the world, one per badge, each taught by a teacher standing
  in that gym with a three-gap lesson on the verb's forms. A word works once its badge and its lesson are both won.
  `schneiden` (badge 1, Gärtnerin Rosa) cuts the thorn bushes closing four hedged gardens; `leuchten` (badge 2,
  Laternenmacher Kai) lights the dark passages into every cave's deep hall, where its master waits; `schieben` (badge
  3, Steinmetz Bruno) pushes the boulders closing four rocky nooks; `schwimmen` (badge 4, Bademeisterin Flut) swims
  lakes and the sea; `erklimmen` (badge 6, Bergführerin Gemse) climbs the waterfalls into four cliff hollows;
  `fliegen` (badge 7, Ballonfahrer Wendelin) flies with F to any gym town already visited; `tauchen` (badge 8, Taucherin
  Thea) dives at dive spots. Each garden, nook and hollow holds a gift and the rarer monsters of its area. Nothing the
  story needs is behind a field word: the generator checks every map for that.
- Water: the Herzsee's lake and the Uferweg's lake can be swum, with water encounters, and the Herzsee has an island
  with a gift and a swimmer. Region 8, the coast, is the water region: the sea off the Dünenweg, the Salzmarsch's pools
  and its tidal flats, and the Leuchtenburg harbour are swimmable water full of sea monsters; east of Leuchtenburg lies
  the Inselmeer, a sea of four islands with three trainers, an inn-keeper who heals, and a pearl diver's gift; and the
  Klippenhöhle is a flooded sea grotto lit by its water and crystals instead of torches. From its pool, `tauchen` dives
  into the Unterwassergrotte, an underwater cave with three divers, a gift and the rarest sea monsters.

- Late grammar brought forward (D-427): region 4's school teaches the order of time, manner and place (Herr Ordnung,
  with Schüler Paul's sentence table); region 5's school the full Präteritum (Herr Damals), zu + infinitive (Herr
  Versuch) and the n-Deklination (Frau Kunde), with Märchenerzähler Jakob's fairy-tale sentences in the library;
  region 6's school temporal clauses (Frau Sobald), indirect questions (Herr Ob) and lassen and werden (Frau Lass), with
  Vorarbeiterin Greta's sentences in the Werkhalle. Written by `german_grammar_gaps.py`.
- Präteritum on every verb (D-434): all 1,542 verbs carry their Präteritum table, written by `german_praeteritum.py`
  from a strong and mixed verb table; the words book shows it beside the Perfekt. The same pass fixed wiederholen,
  durchsuchen, wiederkäuen, frönen and Oberst (`german_lexicon_fixes.py`).
- Grammar words (D-435): question words, small prepositions, jemand and niemand and the quantifiers, the object
  pronouns, ordinals and the two-part connectors (54 words in `lexicon/wissen-05.calamus`, plus wann) with example
  sentences and look-alikes, handed out by five jobs: Reporterin Frieda in Nadelstadt (Wer? Wie? Warum?), Kurgast
  Herr Irrweg in Quellbad (Aus, nach, zu, bis), Wachtmeisterin Spür in Uhrenberg (Niemand war es), Matrose Kalle in
  Möwenhafen (Mir oder mich?) and Märchenerzähler Jakob in Weisenburg (Der rote Faden, after the Präteritum lesson).
  Written by `german_grammar_words.py`.
- More to do in regions 5 to 12 (D-429): route trainers on every wild area, two trainers and a sentence table in
  every cave, two sparring partners in every inn, a word quiz on lexicon words of the area's topics, a meaning sort from
  region 9, an article sort in every town, and five C2.2 lessons with a sentence table in region 12's Zeitenweg,
  Kanalviertel and Katakomben. Written by `german_late_content.py`.

All of it is written by `generate_german_pack.py`, `german_maps.py`, `german_regions.py`, `german_minigames.py`,
`german_words.py`, `german_words_more.py`, `german_grammar.py`, `german_extras.py`, `german_caves.py`,
`german_biomes.py`, `german_looks.py`, `german_ramp.py`, `german_density.py`, `german_late_content.py`, `german_traversal.py`, `german_gear.py` and `german_grammar_gaps.py` in the project files (`lexifera/tools/`); edit those
and run them again rather than editing the files by hand. Then bake with the
`the-committed-baked-content-matches-the-calamus-files` test and `LANTERN_UPDATE_BAKED_CONTENT=1`.

## How a word is asked

A lexicon word has no `questions`: `pack-rules/german/word-questions.nyx` builds them from its fields. Tier 1 asks
what it means both ways (the wrong choices are other words of the same kind); tier 2 a noun's plural, a verb's Perfekt
participle and an adjective's comparative; tier 3 a noun's accusative and dative article, a verb's helper and an
adjective's superlative. From tier 2 every verb, hand-made or lexicon, may also be asked its Präteritum for a random
subject (kind `praeteritum`, D-434), once Herr Damals's lesson in Weisenburg is won; and a grammar word with
`confusables` is asked in its example sentence against those look-alikes (kind `look-alike`, D-435). Job practice asks
both in its third shape, and a vault memory's parry asks them, the fourth time typed. Every question offers four choices, one right (D-346); the content check reports a written one
with fewer. The rest of this section is about the hand-made words.

Each word's `questions` is a pool. Every question has a tier (`stage`):

- Tier 1: the word's example sentence with the word gapped, its translation, and the first question of its kind (a
  noun's article, a verb's form for a subject, an adjective in a sentence). A separable verb's prefix is tier 1 too.
- Tier 2: a noun's plural, accusative (einen, den) and possessive; a verb's Perfekt participle and modal form; an
  adjective's opposite and comparative.
- Tier 3: kein and the dative after mit; the Perfekt helper, a modal sentence and the imperative; the superlative and
  adjective endings after ein and der.

The battle opens tiers up to the higher of the monster's evolution stage and the word's own level on that monster
(level 2 after three right answers, level 3 after eight), and asks any open question, so the same word comes back in
new sentences. A harder question does more damage, and each turn's bonus word always asks its hardest one.

## Moved into the contract

These were added for the German pack and turned out to be general, so they are part of `content-contract.md` and the
example pack uses them too.

| Extension | Why the German pack needed it | Now |
| --- | --- | --- |
| Levels, experience, health and learnsets | Words are moves that monsters learn as they grow. | Every definition has a `learnset`; every instance a level. |
| Actions with a type and power | A word is a move. | `Action` files; the example's moves are plain names. |
| A type chart | A monster's topic is its type. | `type-chart.calamus`, optional. |
| Items, coins and shops | Nets to catch, tea to heal. | `Item` files and the `shop` dialog effect. |
| Wild battles and catching | Monsters are caught, not found. | The `wild` encounter kind and catch items. |
| A move check | A word lands only when used right. | `moveCheckId` on the pack; `MoveCheck` in `rules/`. |
| `knows` requirements | The gym counts words used right, not monsters owned. | Counts actions per `mastery:<actionId>`. |
| Trainers, routes, signs and buildings | The world has to feel lively. | TileMap fields any pack can use. |
| Once-only dialogs | A gift is given once. | `onceFlag` and `repeatLines`. |
| `description` on a definition or requirement, `introPages`, `promptDetail`, `expectedChoice` | From the first slice. | Unchanged. |

## Kept in the pack

These are read only by `word-check.nyx` or `gap-fill.nyx`.

| Field | Where | Read by | Meaning |
| --- | --- | --- | --- |
| `kind` | Action | word check | `noun`, `verb` or `adjective`: which question the word asks. |
| `article`, `noun`, `plural` | noun Action | word check | "___ Apfel" asks for `der`; the plural goes on the explanation. |
| `infinitive`, `forms` | verb Action | word check | `forms` has `ich`, `du`, `er`, `wir`, `ihr`, `sie`; the question asks for one subject's form. |
| `adjective`, `gaps`, `distractors` | adjective Action | word check | Each gap is a `sentence` with `___` and its `english`; the distractors are the wrong choices. |
| `english`, `example` | every word Action | word check | The meaning, and an example sentence (`de`, `en`) for the defence question and the lesson page. A lexicon word's example also has `gap` (the word's form in the sentence) and `blanked` (the sentence with `___` there), asked as a tier 1 question of kind `example`, and shown in the words book, the word chooser and after a vault recall. |
| `questions` | every word Action | word check | The pool: each has a `stage` (its tier), `kind`, `prompt` with `___`, `detail`, `answer`, `choices` and `why`. |
| `examples` | word Action | word check | More example sentences, each with the `stage` the opponent needs to use it. |
| `perfekt`, `separablePrefix`, `comparative`, `superlative`, `opposite` | word Action | the generator | Grammar facts the questions were built from, kept for future rule sets. |
| `praeteritum` | verb Action | word check, words book | The Präteritum for `ich`, `du`, `er`, `wir`, `ihr` and `sie`, a separable prefix at the end (`fuhr ab`). Written beside `perfekt` by `german_praeteritum.py`. |
| `confusables` | lexicon word | word check | Three look-alikes that don't fit the word's example sentence (`Wenn`, `Wann`, `Ob` for als), capitalised as the gap is; the wrong choices of its `look-alike` question. Written by `german_grammar_words.py`. |
| `evolutionPage` | Definition | word check | The page shown when a monster evolves into it. |
| `questions`, `lessonPages`, `misses`, `rewardCoins`, `questionChallengeIds` | gap-fill parameters | gap fill | A lesson's pages and its questions (`sentence`, `english`, `answers`, `choices`, `grammarTag`, `why`). |

The tags `monster` and the lower-case topic names mean nothing to the game. The village gate selects `monster`.

## Code outside the pack folder that knows about German

- `main.nyx` reads a `LEXIFERA_GERMAN` flag as a shortcut for `LEXIFERA_PACK=german`.
- `rules/rule-sets.nyx` and `rules/move-checks.nyx` list the gap-fill rule set and the word check by id, as they list
  every rule set and move check.

## What German needed from the engine

Only text that can show `ä ö ü ß` (Fira Sans, D-296), and nothing since. Nothing in the engine knows the pack is German.
