# Audit: old collector talk in Lexifera's lines

Dean, 2026-12-06, playtesting: many people in the first towns still talk about collecting monsters. This audit lists every
line in the German pack, English and German text alike, that still talks about the old collector mechanics: owning,
training, catching or collecting monsters, trainers, a team of many, wild monsters, nets as capture, evolving and monster
types. The game has moved on to one Schatten (party of one, S1, S6), Leerstellen in the grass with no catching (S4), nets
turned into food (S4), trainers fighting as one Schatten each (S5), Sonder, and Shadow milestones in place of gyms (PR #407).

Board: feature `sweep-old-collector-talk-out-of-what-people-say` under `lexifera-story-and-world-moving-to-the-german-land`,
stories O1 to O6. Badge, gym, arena and Abzeichen wording is story M3
(`shadow-milestones-replace-gyms-and-badges/m3-sweep-badge-gym-and-arena-wording-out-of-the-german-pack`, on PR #407) and is
only counted here, not listed.

## How it was found

A scan script reads every Calamus file in `content/packs/german` (except `lexicon/`, the word forms, the type chart
and the world map), walks every string value that a player can read (ids, flags, tags, conditions and word lists left out;
in `maps/` only sign text and people's names), and matches English and German patterns: monster, creature, Kreatur, catch,
caught, fangen, gefangen, net, Netz, wild monsters, trainer, Trainerin, team, Team, party, evolve, monster type, Monstertyp,
badge, gym, arena, Orden, Abzeichen. Every hit was then sorted by hand into the categories below. Files are mapped to regions
by their area prefix (`pack.calamus` regions); files with no area prefix (jobs, introductions, items, people, gym challenges)
are region 0, "everywhere". Line numbers for open hits are as of this PR; fixed hits use `nox-proto` at `baf8532c`.

The example pack (`content/packs/example`) is a plain collector by design and is not audited.

## Fix categories

| Category | Meaning | Story |
| --- | --- | --- |
| A | Repeated line, mechanical rewrite | O2 |
| B | Nets handed out or sold | O4 |
| C | Tutorial or system text | O3 |
| D | One-off line needing new writing | O5 |
| G | In a file PR #407 rewrites | M3 / PR #407 |
| M3 | Badge, gym or arena wording (story M3) | M3 |
| F | Not old-mechanic talk | none |

## Counts

1054 matches in all. 239 were not old-mechanic talk (vocabulary drills such as das Monster,
die Party, das Team, anfangen, fish and ferries being caught, net curtains). 474 are badge, gym and arena
wording for M3. That leaves 341 lines of old collector talk: **227 fixed in this PR** and **114 still open**.

| Region | Level | Old talk found | Fixed here | Open B | Open C | Open D | Open G | M3 matches |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| everywhere |  | 38 | 18 | 0 | 7 | 1 | 12 | 382 |
| Region 1 | A1.1 | 44 | 44 | 0 | 0 | 0 | 0 | 14 |
| Region 2 | A1.2 | 30 | 22 | 3 | 0 | 5 | 0 | 6 |
| Region 3 | A2.1 | 33 | 27 | 3 | 0 | 3 | 0 | 6 |
| Region 4 | A2.2 | 30 | 23 | 6 | 0 | 1 | 0 | 7 |
| Region 5 | B1.1 | 33 | 13 | 3 | 0 | 16 | 1 | 9 |
| Region 6 | B1.2 | 25 | 17 | 2 | 0 | 6 | 0 | 7 |
| Region 7 | B2.1 | 22 | 13 | 1 | 0 | 7 | 1 | 6 |
| Region 8 | B2.2 | 22 | 14 | 2 | 0 | 6 | 0 | 10 |
| Region 9 | C1.1 | 12 | 9 | 2 | 0 | 1 | 0 | 9 |
| Region 10 | C1.2 | 14 | 9 | 3 | 0 | 2 | 0 | 4 |
| Region 11 | C2.1 | 15 | 9 | 4 | 0 | 2 | 0 | 5 |
| Region 12 | C2.2 | 23 | 9 | 11 | 0 | 3 | 0 | 9 |
| **All** | | **341** | **227** | **40** | **7** | **53** | **14** | **474** |

By kind of talk, before this PR (a line can match more than one):

| Kind | Lines |
| --- | --- |
| owning or collecting monsters | 239 |
| party and team of monsters | 64 |
| catching and nets | 63 |
| monster types | 40 |
| trainers | 27 |
| wild monsters | 4 |
| evolving | 1 |

## Recommended order

1. **Done here: O2, the repeated lines** (category A). The inn keepers and guests, the inn sparring partners, the
   word-quiz people and their lesson pages, and the topic sorts say the same few lines in every town, so one placeholder
   each cleared most of the talk in one go. Repeated person lines ("Mein Monster ist klein, aber stark", "Mit meinem
   Monster bin ich nie allein", the relative-clause and Präteritum example lines) became Schatten lines with the grammar
   point kept.
2. **Done here: O3, the catching tutorial.** The automatic "Catching monsters" introduction fires right after Mr Maple's
   greeting in Maplebrook, so every new game saw it. It is now "Leerstellen". The grammar introductions now say
   "battles ask for ..." and three item descriptions talk about der Schatten.
3. **Done here: region 1's one-off lines** (the first slice of O4 and O5), since that is where Dean is playing: Mr Maple's
   gate, Mia, Ben and Jonas on Field Lane, Greta, Förster Holm, Gärtner Paul, the Lindentown shop and its sign, Herr Fels,
   Wächter Otto and one sentence-building round.
4. **Next: O4, nets handed out** (category B, regions 2 to 12). Each line can name the food the dialog really gives,
   listed below. The Sternheim net sellers (Netzhändler Olaf, the Kaufhaus net department and its sign, Fischhändler
   Hinnerk) need Dean's idea of what they sell now.
5. **Then: O5, one-off lines in regions 2 to 12** (category D), region by region in play order. Most become "mein
   Schatten"; route gates that let through "trainers who have beaten" a leader should follow M3's milestone wording, so do
   those after M3 settles it.
6. **With M3: category G.** The gym leaders' lesson pages and lines are in files PR #407 rewrites; fold them into M3's
   sweep rather than racing it. The other people in the gyms (Meister in Hammerstadt, Fass and Korken in Kelterburg,
   Ewald in Rechtsburg) are ordinary category D lines.
7. **Last: O6 and the net items.** The six net items are unreachable since S4; reword or retire them with any cleanup
   of `items/`. Code strings: see below.

## Open hits

### B: Nets handed out or sold (O4, 40 lines)

| Region | File:line | Text | Suggested fix |
| --- | --- | --- | --- |
| 2 | `dialogs/kristallhoehle-geschenk.calamus:6` | Hier unten habe ich viele Netze gefunden. (Down here I've found lots of nets.) Nimm drei! | Name what it gives now: 3 x Currywurst |
| 2 | `dialogs/nadelstadt-shop-kunde.calamus:6` | Ein Meisternetz ist teuer, aber gut. (A master net is expensive but good.) | Talk about food or the shop's real stock |
| 2 | `dialogs/quellbad-kraft-quellbad-kraft-host.calamus:7` | Here, take my old master net. A Meisternetz holds almost anything. | Name what it gives now: 1 x Käsespätzle |
| 3 | `dialogs/muehlental-house-muehlental-house-host.calamus:7` | War is the past of ist: ich war, du warst, er war. Here, take some nets. | Name what it gives now: 3 x Currywurst |
| 3 | `dialogs/sonnenfeld-versteck-schneiden.calamus:7` | Here, three good nets. Viel Glück! | Name what it gives now: 3 x Currywurst |
| 3 | `dialogs/uhrenberg-house-uhrenberg-house-host.calamus:7` | Here, three master nets. In the moor, the rare ones are hard to hold. | Name what it gives now: 3 x Käsespätzle |
| 4 | `dialogs/fernweg-versteck-schieben.calamus:7` | Nimm diese Netze. (Take these nets.) | Name what it gives now: 3 x Currywurst |
| 4 | `dialogs/herzsee-anglerin.calamus:7` | Hatte: the past of habe. Here, two master nets. The dreamers by the lake are slippery. | Name what it gives now: 2 x Käsespätzle |
| 4 | `dialogs/herzsee-insel-greta.calamus:7` | Hier, ein Meisternetz. (Here, a master net.) Only the island monsters are worth it. | Name what it gives now: 1 x Käsespätzle |
| 4 | `dialogs/moewenhafen-house-moewenhafen-house-host.calamus:7` | War and hatte: that's how we tell old stories. Here, take these nets, dear. | Name what it gives now: 5 x Käsespätzle |
| 4 | `dialogs/moewenhafen-shop-kunde.calamus:6` | Frischer Fisch? Nein, nur Netze. (Fresh fish? No, only nets.) | Talk about food or the shop's real stock |
| 4 | `dialogs/windhoehle-geschenk.calamus:6` | Der Wind hat mir dieses Netz gebracht. (The wind brought me this net.) Es ist ein Meisternetz! | Name what it gives now: 1 x Käsespätzle |
| 5 | `dialogs/gelehrtenpfad-wanderer-gustav.calamus:7` | Hier, nimm diese Netze. Ich brauche sie nicht, weil ich nur Bücher sammle. (Here, take these nets. I don't need them, because I only collect books.) | Name what it gives now: 3 x Käsespätzle |
| 5 | `dialogs/weisenburg-haus-weisenburg-haus-host.calamus:7` | Wenn ich noch einmal jung wäre, würde ich auch Monster sammeln. Hier, nimm diese Netze. (If I were young again, I'd collect monsters too. Here, take these nets.) | Name what it gives now: 5 x Käsespätzle |
| 5 | `dialogs/weisenburg-shop-kunde.calamus:6` | Die Netze, die hier verkauft werden, sind die besten des Landes. (The nets sold here are the best in the land.) | Talk about food or the shop's real stock |
| 6 | `dialogs/frostweg-fernfahrer-holger.calamus:7` | Nimm diese Netze. Ich werde sie heute nicht mehr brauchen. (I won't need them any more today.) | Name what it gives now: 3 x Käsespätzle |
| 6 | `dialogs/hammerstadt-schmiede-hammerstadt-schmiede-host.calamus:7` | Weil du so fleißig bist, schenke ich dir ein paar Netze. (Because you work so hard, here are some nets.) | Name what it gives now: 5 x Käsespätzle |
| 7 | `dialogs/rebenhang-wanderin-renate.calamus:7` | Nimm diese Netze. Falls du einen fängst, grüß ihn von mir. (If you catch one, say hello from me.) | Name what it gives now: 4 x Käsespätzle |
| 8 | `dialogs/duenenweg-muschelfrau-greet.calamus:7` | Nimm trotzdem ein paar Netze. Die sind nachweislich nützlich. | Name what it gives now: 4 x Käsespätzle |
| 8 | `dialogs/leuchtenburg-rathaus-leuchtenburg-rathaus-host.calamus:7` | Nimm diese Netze. Sie sind unverkäuflich, also verschenke ich sie. | Name what it gives now: 6 x Käsespätzle |
| 9 | `dialogs/bahndamm-bahnwaerter-ewald.calamus:7` | Nimm diese Netze. (Take these nets.) Ich werde sie in meinem Ruhestand wohl kaum noch brauchen. | Name what it gives now: 4 x Käsespätzle |
| 9 | `dialogs/gastheim-rathaus-gastheim-rathaus-host.calamus:7` | Nimm diese Netze als Zeichen unserer Gastfreundschaft. | Name what it gives now: 6 x Käsespätzle |
| 10 | `dialogs/heilbrunn-rathaus-heilbrunn-rathaus-host.calamus:7` | Nehmen Sie diese Netze, gewissermaßen als Kurtaxe in umgekehrter Richtung. | Name what it gives now: 6 x Käsespätzle |
| 10 | `dialogs/kurpark-parkgaertner-wenzel.calamus:7` | Nimm diese Netze. Ich habe sie hinter der Laube gefunden, und niemand vermisst sie. | Name what it gives now: 4 x Käsespätzle |
| 10 | `dialogs/kurpark-parkgaertner-wenzel.calamus:14` | Genau genommen sind die Netze ja Fundsachen. Aber wer wird schon so pingelig sein? | Name what it gives now: 4 x Käsespätzle |
| 11 | `dialogs/rechtsburg-rathaus-rechtsburg-rathaus-host.calamus:7` | Nehmen Sie diese Netze zwecks erfolgreicher Fortsetzung Ihrer Reise. | Name what it gives now: 6 x Käsespätzle |
| 11 | `dialogs/rechtsburg-rathaus-rechtsburg-rathaus-host.calamus:14` | Ein Antrag auf weitere Netze ist schriftlich einzureichen. | Name what it gives now: 6 x Käsespätzle |
| 11 | `dialogs/seenplatte-fischer-hartmut.calamus:7` | Nimm diese Netze. Für Fische taugen sie nichts mehr, für Monster vielleicht schon. | Name what it gives now: 4 x Käsespätzle |
| 11 | `dialogs/seenplatte-fischer-hartmut.calamus:14` | Den Nagel auf den Kopf getroffen hast du mit diesen Netzen, oder? | Name what it gives now: 4 x Käsespätzle |
| 12 | `dialogs/sternheim-hafen-fischhaendler-hinnerk.calamus:6` | Moin! Ich verkaufe Netze. Fischernetze, Monsternetze, ist doch alles dasselbe. | Talk about food or the shop's real stock |
| 12 | `dialogs/sternheim-kaufhaus-kundin-sabine.calamus:6` | Entschuldigung, wo finde ich die Netze? Ach, hier. Und wo ist die Kasse? Ach, überall. Wie praktisch. | Talk about food or the shop's real stock |
| 12 | `dialogs/sternheim-kaufhaus-netze-herr-maschen.calamus:6` | Willkommen in der Netzabteilung! Von klein bis ganz groß: wir haben jedes Netz. | Sell food or something else; Dean's writing |
| 12 | `dialogs/sternheim-kaufhaus-verkaeufer-lukas.calamus:6` | Kann ich Ihnen helfen? Suchen Sie etwas Bestimmtes? Möchten Sie es anprobieren? Ach, es ist ein Netz. | Talk about food or the shop's real stock |
| 12 | `dialogs/sternheim-markt-netzhaendler-olaf.calamus:6` | Netze, Netze, Netze! Ein Stadtnetz für den Anfang, ein Seidennetz für die Feinschmecker. | Talk about food or the shop's real stock |
| 12 | `dialogs/sternheim-markt-netzhaendler-olaf.calamus:4` | Netzhändler Olaf | Sell food or something else; Dean's writing |
| 12 | `dialogs/sternheim-rathaus-sternheim-rathaus-host.calamus:7` | Nehmen Sie diese Netze. Möge Ihnen kein Monster mehr entwischen, wohin Sie auch gehen. | Name what it gives now: 3 x Currywurst |
| 12 | `dialogs/zeitenweg-wegwirtin-gundula.calamus:7` | Nimm diese Netze. Ein Gast hat sie dagelassen, anstatt seine Rechnung zu begleichen. | Name what it gives now: 4 x Käsespätzle |
| 12 | `dialogs/zeitenweg-wegwirtin-gundula.calamus:14` | Wie dem auch sei, die Netze gehören jetzt dir. | Name what it gives now: 4 x Käsespätzle |
| 12 | `maps/sternheim-markt.calamus:179` | Netzhändler Olaf | Sell food or something else; Dean's writing |
| 12 | `maps/sternheim-markt.calamus:324` | Kaufhaus Sternheim. Drei Abteilungen: Netze, Essen, Getränke. | Sell food or something else; Dean's writing |

### C: Tutorial or system text (O3, 7 lines)

| Region | File:line | Text | Suggested fix |
| --- | --- | --- | --- |
| all | `items/gutes-netz.calamus:5` | A finer net that holds better. | Unreachable since S4 (no net is sold or given); reword or retire with the items |
| all | `items/gutes-netz.calamus:4` | Gutes Netz | Unreachable since S4 (no net is sold or given); reword or retire with the items |
| all | `items/meisternetz.calamus:5` | A master's net. Almost nothing slips out. | Unreachable since S4 (no net is sold or given); reword or retire with the items |
| all | `items/netz.calamus:5` | A light net for catching a weakened monster. | Unreachable since S4 (no net is sold or given); reword or retire with the items |
| all | `items/seidennetz.calamus:5` | A silk net. Light, strong and dear. | Unreachable since S4 (no net is sold or given); reword or retire with the items |
| all | `items/stadtnetz.calamus:5` | A city net, a little finer than a plain one. | Unreachable since S4 (no net is sold or given); reword or retire with the items |
| all | `items/sternennetz.calamus:5` | The capital's finest net. Hardly anything slips out. | Unreachable since S4 (no net is sold or given); reword or retire with the items |

### D: One-off line needing new writing (O5, 53 lines)

| Region | File:line | Text | Suggested fix |
| --- | --- | --- | --- |
| 2 | `dialogs/bergpass-versteck-schneiden.calamus:7` | Tee für deine Monster. (Tea for your monsters.) | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 2 | `dialogs/nadelstadt-herr-grenze.calamus:7` | The guard only lets through trainers who have beaten Herr Faden. | Gate: 'people who have faced ...', match M3's milestone wording |
| 2 | `dialogs/nadelstadt-ost-locked.calamus:6` | Halt! Only trainers who have beaten Herr Faden may pass. | Gate: 'people who have faced ...', match M3's milestone wording |
| 2 | `dialogs/quellbad-kraft-quellbad-kraft-host.calamus:6` | Hallo! Ich bin Frau Kraft. Ich war früher Trainerin. (I used to be a trainer.) | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 2 | `dialogs/quellbad-kraft-quellbad-kraft-host.calamus:14` | Train your monsters until they evolve. Their words get harder, and stronger! | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 3 | `dialogs/moorgrotte-knut.calamus:6` | Wenn es dunkel wird, kommen die Monster heraus! (When it gets dark, the monsters come out!) | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 3 | `dialogs/uhrenberg-herr-fern.calamus:7` | Wächterin Ilka only lets through trainers who have beaten Frau Glocke. | Gate: 'people who have faced ...', match M3's milestone wording |
| 3 | `dialogs/uhrenberg-ost-locked.calamus:6` | Halt! Only trainers who have beaten Frau Glocke may pass. | Gate: 'people who have faced ...', match M3's milestone wording |
| 4 | `dialogs/windhoehle-ronja-after.calamus:6` | Ich habe vergessen, meine Monster zu trainieren. (I forgot to train my monsters.) | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `challenges/weisenburg-inn-uebungskampf-2.calamus:4` | Übungskampf mit Trainer Moritz | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 5 | `challenges/weisenburg-inn-uebungskampf-2.calamus:5` | Trainer Moritz | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 5 | `challenges/weisenburg-inn-uebungskampf-2.calamus:15` | Trainer Moritz: Ein Übungskampf! So oft du willst. (A practice battle, as often as you like.) | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 5 | `dialogs/gelehrtenpfad-nur-deutsch-mira.calamus:6` | Meine Doktorarbeit beschäftigt sich mit der Frage, ob Monster Sprachen lernen können. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `dialogs/gelehrtenpfad-studentin-ida.calamus:6` | Das Buch, das ich gerade lese, handelt von Monstern. Willst du sehen, was ich gelernt habe? (The book I'm reading is about monsters. Want to see what I've learned?) | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `dialogs/gelehrtenpfad-versteck-schieben.calamus:6` | Hinter dem Felsen findet man die seltensten Steine. Und die seltensten Monster. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `dialogs/gelehrtenpfad-wanderer-gustav.calamus:14` | Wenn ich jünger wäre, würde ich auch Monster fangen. (If I were younger, I'd catch monsters too.) | Catching or collecting -> learning or meeting words |
| 5 | `dialogs/gelehrtenpfad-weg-heiko.calamus:6` | Dieser Weg wird von den besten Trainern des Landes benutzt. (This path is used by the best trainers in the land.) | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 5 | `dialogs/ratswiese-journalist-kai-after.calamus:6` | Schlagzeile: Trainer, dessen Monster stark sind, gewinnt auf der Ratswiese. (Headline: trainer whose monsters are strong wins on the Ratswiese.) | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 5 | `dialogs/ratswiese-kind-lotte.calamus:7` | Die Monster hier heißen auch so. Lustig, oder? | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `dialogs/ratswiese-politikerin-vera.calamus:6` | Wählt mich! Wenn ich Bürgermeisterin wäre, gäbe es mehr Monster für alle! (Vote for me! If I were mayor, there'd be more monsters for everyone!) | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `dialogs/ratswiese-unterwegs-cordula.calamus:6` | Weißt du, wessen Monster das stärkste ist? Meins! (Do you know whose monster is the strongest? Mine!) | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `dialogs/weisenburg-inn-uebungskampf-2.calamus:6` | Ich bin Trainer Moritz. Lust auf einen Übungskampf? (Fancy a practice battle?) | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 5 | `dialogs/weisenburg-inn-uebungskampf-2.calamus:4` | Trainer Moritz | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 5 | `jobs/weisenburg-semester.calamus:19` | Meine Studie hat sich als richtig erwiesen: Monster lernen Wörter schneller, wenn man sie benutzt! (My study proved to be right: monsters learn words faster when you use them!) | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 5 | `maps/weisenburg-inn.calamus:92` | Trainer Moritz | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 6 | `dialogs/hammerstadt-gym-hammerstadt-gym-meister.calamus:6` | Ich habe weder Angst vor dir noch vor deinen Monstern. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 6 | `dialogs/hammerstadt-kind-jonas.calamus:6` | Mein Papa sagt, ich werde mal Ingenieur. Ich werde aber Monstertrainer! | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 6 | `dialogs/hammerstadt-schule-frau-morgen-after.calamus:6` | Du wirst eine gute Trainerin oder ein guter Trainer werden! | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 6 | `dialogs/schneehain-erzaehler-bodo.calamus:6` | Es war einmal ein Trainer, der nie verloren hatte. Das bin ich! (That's me!) | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 6 | `dialogs/schneehain-rentner-fritz.calamus:6` | Früher hatte ich viele Monster gefangen. (I used to have caught lots of monsters.) Heute habe ich nur noch zwei. | Catching or collecting -> learning or meeting words |
| 6 | `dialogs/schneehain-weg-anja.calamus:6` | Je kälter es wird, desto stärker werden meine Monster! | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 7 | `dialogs/auenwald-biologin-hanna.calamus:6` | Laut meinen Daten gewinnen Trainer häufiger, sofern sie ihre Monster gut kennen. Mal sehen. | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 7 | `dialogs/auenwald-unterwegs-kunigunde-after.calamus:6` | Ein geschlagener Trainer geht still nach Hause. | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 7 | `dialogs/kelterburg-gym-kelterburg-gym-fass.calamus:6` | Indem ich Fässer baue, trainiere ich meine Arme. Und meine Monster! | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 7 | `dialogs/kelterburg-gym-kelterburg-gym-korken.calamus:6` | Der hier servierte Wein ist zwanzig Jahre alt. Meine Monster sind jünger, aber stärker. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 7 | `dialogs/rebenhang-weg-edith-after.calamus:6` | Die gezähmten Monster haben verloren. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 7 | `dialogs/rebenhang-weg-edith.calamus:6` | Die hier lebenden Monster sind wild. Meine auch. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 7 | `dialogs/rebenhang-winzerin-gerda-after.calamus:6` | Meine Trauben müssen besser gepflegt werden. Und meine Monster auch. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 8 | `dialogs/duenenweg-unterwegs-magdalena.calamus:6` | Du dürftest der Trainer sein, von dem alle reden. | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 8 | `dialogs/duenenweg-vogelwart-henning.calamus:6` | Die hier brütenden Vögel sind streng geschützt. Meine Monster leider nicht. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 8 | `dialogs/leuchtenburg-inselmeer-segler-fiete.calamus:6` | Mein Boot ist gekentert, aber meine Monster sind trocken geblieben! | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 8 | `dialogs/salzmarsch-forscherin-ott-after.calamus:6` | Deine Monster sind ebenso faszinierend, wie ich befürchtet hatte. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 8 | `dialogs/salzmarsch-weg-maren-after.calamus:6` | Die nicht zu unterschätzenden Monster haben verloren. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 8 | `dialogs/salzmarsch-weg-maren.calamus:6` | Die von mir trainierten Monster sind nicht zu unterschätzen. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 9 | `dialogs/bahndamm-weg-olga.calamus:6` | Nimm doch Rücksicht auf meine Monster. Die sind halt empfindlich. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 10 | `dialogs/gartenhang-rentner-alfons.calamus:6` | Mein Nachbar behauptet, mein Rasen sei zu hoch. Ich behaupte, sein Monster sei zu schwach. Und deins? | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 10 | `dialogs/gartenhang-unterwegs-bruno.calamus:6` | Durch den Kurpark spazierend, traf ich schon viele Trainer. Keiner war wie du. | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 11 | `dialogs/rechtsburg-gym-rechtsburg-gym-ewald.calamus:6` | Ich bin Laie, aber ich habe eine Stimme. Und ein Monster. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 11 | `dialogs/silberstollen-henrike-after.calamus:6` | Älter vielleicht, aber nicht stärker als deine Monster. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 12 | `dialogs/sternheim-bahnhof-zeitungsverkaeufer-gustav.calamus:6` | Extrablatt! Extrablatt! Neue Monster am Auenwald gesichtet! Lesen Sie alles darüber! | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| 12 | `dialogs/zeitenweg-unterwegs-mathilde.calamus:6` | Möge der bessere Trainer gewinnen! | Trainer -> person or Schatten (S5: every trainer is one Schatten) |
| 12 | `dialogs/zeitenweg-weg-gitte.calamus:6` | Man nehme ein Monster, man gebe ihm einen Befehl, man gewinne. | Monster -> Schatten (der Schatten: er, seinen, meinen) |
| all | `jobs/amt-einladung.calamus:49` | deine Monster | Monster -> Schatten (der Schatten: er, seinen, meinen) |

### G: In a file PR #407 rewrites (M3 / PR #407, 14 lines)

| Region | File:line | Text | Suggested fix |
| --- | --- | --- | --- |
| 5 | `dialogs/weisenburg-gym-weisenburg-gym-leader.calamus:8` | Du sprichst jetzt so gut Deutsch, dass du überall zurechtkommst. Fang alle Monster und benutze jedes Wort richtig! (Your German is now good enough to get by anywhere. Catch every monster and use every word right!) | Left to PR #407 / M3, which rewrites this file |
| 7 | `dialogs/kelterburg-gym-locked.calamus:7` | Ein guter Wein braucht Zeit, ein guter Trainer auch. (Good wine takes time, and so does a good trainer.) Das hier fehlt dir noch: | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-amboss.calamus:15` | Meisterin Amboss: Meine Monster kennen die Wörter der Arbeit und der Menschen. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-faden.calamus:15` | Herr Faden: My monsters are dressed in their finest words. Their nouns want den and einen. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-glocke.calamus:15` | Frau Glocke: My monsters are on time, every time. Their words want the dative and modal verbs. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-justa.calamus:15` | Oberrichterin Justa: Meine Monster kennen Wörter des Wissens und der Gesellschaft, die man in Gesetzen findet. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-lumen.calamus:15` | Leuchtturmwärterin Lumen: Meine Monster kennen Wörter, die selbst manche Muttersprachler nachschlagen müssten. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-salvia.calamus:15` | Kurärztin Salvia: Meine Monster kennen Wörter des Körpers und des Hauses, die man nur im Fachbuch findet. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-steiner.calamus:15` | Frau Steiner: Menschen monsters fight evenly against every topic. Only your words can win this. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-traube.calamus:15` | Kellermeisterin Traube: Meine Monster kennen Wörter der Natur und der Gefühle, die selbst Muttersprachler | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-vesper.calamus:15` | Astronomin Vesper: Meine Monster kennen Wörter der Stadt und der Zeit, die selbst Dichter nachschlagen. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-weise.calamus:15` | Professorin Weise: Meine Monster kennen schwere Wörter. Sie wollen den Genitiv, das Passiv und den Konjunktiv. (My monsters know hard words. They want the genitive, the passive and the Konjunktiv.) | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-welle.calamus:15` | Kapitänin Welle: My monsters have sailed every sea. Their words want the past and the right case. | Left to PR #407 / M3, which rewrites this file |
| all | `challenges/gym-wuerze.calamus:15` | Meisterköchin Würze: Meine Monster kennen Wörter aus Küche und Fernweh, die man selten hört. | Left to PR #407 / M3, which rewrites this file |

### O6: game code strings

Fixed here: the rest toasts (`game/lexifera-game.nyx` `WellAgainLine`, used by the hurried-back rest and
`modes/dialog-mode.nyx`'s heal effect) now say "Your Fassung is whole again." in a self pack, and a word taught by an
opponent with no name now comes from "Your opponent" instead of "The trainer". Still open, all in paths a self pack never
reaches today: the Bag's "Nets" pocket and its catch notice (`modes/bag-mode.nyx`), "Enter: give it to a monster"
(`modes/bag-mode.nyx`), the vault shop's monster offers (`modes/vault-shop-mode.nyx`) and the compendium's catch hint
(`modes/compendium-mode.nyx`). The game's own engine words (`monster-battle`, `monsterTypes`, `OwnedInstance`) are
names in code, not text, and stay.

## Fixed in this PR

All placeholder writing for Dean's pass, applied by `collector/tools/german_no_monster_talk.py` in the project files
(hooked into `generate_german_pack.py` last, so a regenerated pack keeps them).

| Category | Region | File:line (before) | Old text |
| --- | --- | --- | --- |
| A | 1 | `challenges/dunkelwald-gebiet-wortquiz.calamus:9` | Studentin Nora: Every monster around here knows words about Natur (nature), Tiere (animals), Zuhause (home). Do you know them too? |
| A | 1 | `challenges/feldweg-gebiet-wortquiz.calamus:9` | Sammlerin Ute: Every monster around here knows words about Tiere (animals), Essen (food), Natur (nature). Do you know them too? |
| A | 1 | `challenges/lindenstadt-gebiet-wortquiz.calamus:9` | Forscherin Bea: Every monster around here knows words about Stadt (town), Zuhause (home), Menschen (people). Do you know them too? |
| A | 1 | `challenges/steinburg-gebiet-wortquiz.calamus:9` | Reporterin Sanne: Every monster around here knows words about Stadt (town), Menschen (people). Do you know them too? |
| A | 1 | `challenges/wiesenpfad-gebiet-wortquiz.calamus:9` | Dichterin Vera: Every monster around here knows words about Essen (food), Tiere (animals), Natur (nature). Do you know them too? |
| A | 1 | `dialogs/dunkelwald-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 1 | `dialogs/feldweg-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 1 | `dialogs/lindenstadt-inn-gast.calamus:7` | If your whole team faints, you wake up at the last place you rested. |
| A | 1 | `dialogs/lindenstadt-inn-sparring-1.calamus:7` | Mein Team ist leichter als die Monster draußen. (My team is a bit weaker than the monsters outside.) |
| A | 1 | `dialogs/lindenstadt-inn-sparring-2.calamus:7` | Mein Team ist schwerer als die Monster draußen. (My team is stronger than the monsters outside.) |
| A | 1 | `dialogs/lindenstadt-inn-wirtin.calamus:7` | Ruh dich aus. (Have a rest.) Your team is well again. |
| A | 1 | `dialogs/lindenstadt-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 1 | `dialogs/steinburg-inn-gast.calamus:7` | If your whole team faints, you wake up at the last place you rested. |
| A | 1 | `dialogs/steinburg-inn-sparring-1.calamus:7` | Mein Team ist leichter als die Monster draußen. (My team is a bit weaker than the monsters outside.) |
| A | 1 | `dialogs/steinburg-inn-sparring-2.calamus:7` | Mein Team ist schwerer als die Monster draußen. (My team is stronger than the monsters outside.) |
| A | 1 | `dialogs/steinburg-inn-wirtin.calamus:7` | Ruh dich aus. (Have a rest.) Your team is well again. |
| A | 1 | `dialogs/steinburg-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 1 | `dialogs/wiesenpfad-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 2 | `challenges/bergpass-gebiet-themen.calamus:353` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 2 | `challenges/bergpass-gebiet-wortquiz.calamus:9` | Tante Erna: Every monster around here knows words about Körper (body), Natur (nature), Stadt (town). Do you know them too? |
| A | 2 | `challenges/nadelstadt-gebiet-themen.calamus:245` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 2 | `challenges/nadelstadt-gebiet-wortquiz.calamus:9` | Dichterin Vera: Every monster around here knows words about Kleidung (clothes), Menschen (people). Do you know them too? |
| A | 2 | `challenges/quellbad-gebiet-themen.calamus:263` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 2 | `challenges/quellbad-gebiet-wortquiz.calamus:9` | Sammlerin Ute: Every monster around here knows words about Körper (body), Zuhause (home). Do you know them too? |
| A | 2 | `challenges/uferweg-gebiet-themen.calamus:317` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 2 | `challenges/uferweg-gebiet-wortquiz.calamus:9` | Forscherin Bea: Every monster around here knows words about Freizeit (free time), Kleidung (clothes), Tiere (animals). Do you know them too? |
| A | 2 | `dialogs/bergpass-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 2 | `dialogs/nadelstadt-inn-gast.calamus:7` | If your whole team faints, you wake up at the last place you rested. |
| A | 2 | `dialogs/nadelstadt-inn-sparring-1.calamus:7` | Mein Team ist leichter als die Monster draußen. (My team is a bit weaker than the monsters outside.) |
| A | 2 | `dialogs/nadelstadt-inn-sparring-2.calamus:7` | Mein Team ist schwerer als die Monster draußen. (My team is stronger than the monsters outside.) |
| A | 2 | `dialogs/nadelstadt-inn-wirtin.calamus:7` | Ruh dich aus. (Have a rest.) Your team is well again. |
| A | 2 | `dialogs/nadelstadt-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 2 | `dialogs/quellbad-inn-gast.calamus:7` | If your whole team faints, you wake up at the last place you rested. |
| A | 2 | `dialogs/quellbad-inn-sparring-1.calamus:7` | Mein Team ist leichter als die Monster draußen. (My team is a bit weaker than the monsters outside.) |
| A | 2 | `dialogs/quellbad-inn-sparring-2.calamus:7` | Mein Team ist schwerer als die Monster draußen. (My team is stronger than the monsters outside.) |
| A | 2 | `dialogs/quellbad-inn-wirtin.calamus:7` | Ruh dich aus. (Have a rest.) Your team is well again. |
| A | 2 | `dialogs/quellbad-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 2 | `dialogs/uferweg-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 3 | `challenges/muehlental-gebiet-themen.calamus:257` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 3 | `challenges/muehlental-gebiet-wortquiz.calamus:9` | Reporterin Sanne: Every monster around here knows words about Essen (food), Körper (body). Do you know them too? |
| A | 3 | `challenges/nebelmoor-gebiet-themen.calamus:311` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 3 | `challenges/nebelmoor-gebiet-wortquiz.calamus:9` | Tante Erna: Every monster around here knows words about Zeit (time), Arbeit (work), Stadt (town). Do you know them too? |
| A | 3 | `challenges/sonnenfeld-gebiet-themen.calamus:311` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 3 | `challenges/sonnenfeld-gebiet-wortquiz.calamus:9` | Studentin Nora: Every monster around here knows words about Arbeit (work), Freizeit (free time), Natur (nature). Do you know them too? |
| A | 3 | `challenges/sonnenfeld-themen.calamus:293` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 3 | `challenges/uhrenberg-gebiet-themen.calamus:335` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 3 | `challenges/uhrenberg-gebiet-wortquiz.calamus:9` | Sammlerin Ute: Every monster around here knows words about Zeit (time), Menschen (people), Stadt (town). Do you know them too? |
| A | 3 | `dialogs/muehlental-inn-gast.calamus:7` | If your whole team faints, you wake up at the last place you rested. |
| A | 3 | `dialogs/muehlental-inn-sparring-1.calamus:7` | Mein Team ist leichter als die Monster draußen. (My team is a bit weaker than the monsters outside.) |
| A | 3 | `dialogs/muehlental-inn-sparring-2.calamus:7` | Mein Team ist schwerer als die Monster draußen. (My team is stronger than the monsters outside.) |
| A | 3 | `dialogs/muehlental-inn-wirtin.calamus:7` | Ruh dich aus. (Have a rest.) Your team is well again. |
| A | 3 | `dialogs/muehlental-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 3 | `dialogs/nebelmoor-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 3 | `dialogs/sonnenfeld-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 3 | `dialogs/uhrenberg-inn-gast.calamus:7` | If your whole team faints, you wake up at the last place you rested. |
| A | 3 | `dialogs/uhrenberg-inn-sparring-1.calamus:7` | Mein Team ist leichter als die Monster draußen. (My team is a bit weaker than the monsters outside.) |
| A | 3 | `dialogs/uhrenberg-inn-sparring-2.calamus:7` | Mein Team ist schwerer als die Monster draußen. (My team is stronger than the monsters outside.) |
| A | 3 | `dialogs/uhrenberg-inn-wirtin.calamus:7` | Ruh dich aus. (Have a rest.) Your team is well again. |
| A | 3 | `dialogs/uhrenberg-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 4 | `challenges/fernweg-gebiet-themen.calamus:305` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 4 | `challenges/fernweg-gebiet-wortquiz.calamus:9` | Forscherin Bea: Every monster around here knows words about Reisen (travel), Gefühle (feelings), Stadt (town). Do you know them too? |
| A | 4 | `challenges/herzsee-gebiet-themen.calamus:329` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 4 | `challenges/herzsee-gebiet-wortquiz.calamus:9` | Dichterin Vera: Every monster around here knows words about Gefühle (feelings), Reisen (travel), Menschen (people). Do you know them too? |
| A | 4 | `challenges/moewenhafen-gebiet-themen.calamus:329` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 4 | `challenges/moewenhafen-gebiet-wortquiz.calamus:9` | Reporterin Sanne: Every monster around here knows words about Reisen (travel), Gefühle (feelings), Menschen (people). Do you know them too? |
| A | 4 | `challenges/moewenhafen-themen.calamus:305` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 4 | `challenges/wolkenhang-gebiet-themen.calamus:347` | Only the meaning counts. The boxes have the same names as monster types, but this isn't about monsters: Apfel is an apple, so it goes in Essen. The English comes after each pick. |
| A | 4 | `challenges/wolkenhang-gebiet-wortquiz.calamus:9` | Studentin Nora: Every monster around here knows words about Reisen (travel), Gefühle (feelings), Natur (nature). Do you know them too? |
| A | 4 | `dialogs/fernweg-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 4 | `dialogs/herzsee-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 4 | `dialogs/moewenhafen-inn-gast.calamus:7` | If your whole team faints, you wake up at the last place you rested. |
| A | 4 | `dialogs/moewenhafen-inn-sparring-1.calamus:7` | Mein Team ist leichter als die Monster draußen. (My team is a bit weaker than the monsters outside.) |
| A | 4 | `dialogs/moewenhafen-inn-sparring-2.calamus:7` | Mein Team ist schwerer als die Monster draußen. (My team is stronger than the monsters outside.) |
| A | 4 | `dialogs/moewenhafen-inn-wirtin.calamus:7` | Ruh dich aus. (Have a rest.) Your team is well again. |
| A | 4 | `dialogs/moewenhafen-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 4 | `dialogs/wolkenhang-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 5 | `challenges/gelehrtenpfad-gebiet-wortquiz.calamus:9` | Tante Erna: Every monster around here knows words about Zuhause (home). Do you know them too? |
| A | 5 | `challenges/gelehrtenpfad-wortschatz.calamus:9` | Wortsammlerin Irma: Die Monster hier kennen Wörter zu Wissen, Gesellschaft und Zuhause. Kennst du sie auch? (Do you know them too?) |
| A | 5 | `challenges/ratswiese-gebiet-wortquiz.calamus:9` | Sammlerin Ute: Every monster around here knows words about Menschen (people). Do you know them too? |
| A | 5 | `challenges/ratswiese-themen.calamus:203` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 5 | `challenges/ratswiese-themen.calamus:204` | (Sort each word by what it means, not by monster type. The English comes after each pick.) |
| A | 5 | `challenges/ratswiese-wortschatz.calamus:9` | Lexikograf Benedikt: Die Monster hier kennen Wörter zu Gesellschaft, Wissen und Menschen. Kennst du sie auch? (Do you know them too?) |
| A | 5 | `dialogs/gelehrtenpfad-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 5 | `dialogs/ratswiese-wortquiz.calamus:7` | Want to try my word quiz about the monsters here? |
| A | 5 | `dialogs/weisenburg-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. (If your whole team faints, you wake up where you last rested.) |
| A | 5 | `dialogs/weisenburg-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. (My team is a bit weaker than the monsters outside.) |
| A | 5 | `dialogs/weisenburg-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. (My team is stronger than the monsters outside.) |
| A | 5 | `dialogs/weisenburg-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| A | 6 | `challenges/frostweg-gebiet-themen.calamus:173` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 6 | `challenges/frostweg-gebiet-themen.calamus:174` | (Sort each word by what it means, not by monster type. The English comes after each pick.) |
| A | 6 | `challenges/frostweg-gebiet-wortquiz.calamus:9` | Forscherin Bea: Every monster around here knows words about Arbeit (work), Menschen (people). Do you know them too? |
| A | 6 | `challenges/frostweg-wortschatz.calamus:9` | Rätselfreundin Hilde: Die Monster hier kennen Wörter zu Arbeit und Menschen. Kennst du sie auch? (Do you know them too?) |
| A | 6 | `challenges/schneehain-gebiet-themen.calamus:173` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 6 | `challenges/schneehain-gebiet-themen.calamus:174` | (Sort each word by what it means, not by monster type. The English comes after each pick.) |
| A | 6 | `challenges/schneehain-gebiet-wortquiz.calamus:9` | Dichterin Vera: Every monster around here knows words about Menschen (people), Arbeit (work). Do you know them too? |
| A | 6 | `challenges/schneehain-themen.calamus:173` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 6 | `challenges/schneehain-themen.calamus:174` | (Sort each word by what it means, not by monster type. The English comes after each pick.) |
| A | 6 | `challenges/schneehain-wortschatz.calamus:9` | Sprachforscher Volkmar: Die Monster hier kennen Wörter zu Menschen und Arbeit. Kennst du sie auch? (Do you know them too?) |
| A | 6 | `dialogs/frostweg-wortquiz.calamus:7` | Willst du mein Wortquiz über die Monster hier probieren? (Want to try my word quiz?) |
| A | 6 | `dialogs/hammerstadt-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. |
| A | 6 | `dialogs/hammerstadt-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. (My team is a bit weaker than the monsters outside.) |
| A | 6 | `dialogs/hammerstadt-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. (My team is stronger than the monsters outside.) |
| A | 6 | `dialogs/hammerstadt-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| A | 6 | `dialogs/schneehain-wortquiz.calamus:7` | Willst du mein Wortquiz über die Monster hier probieren? (Want to try my word quiz?) |
| A | 7 | `challenges/auenwald-gebiet-themen.calamus:209` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 7 | `challenges/auenwald-gebiet-wortquiz.calamus:9` | Reporterin Sanne: Every monster around here knows words about Natur (nature), Gefühle (feelings). Do you know them too? |
| A | 7 | `challenges/auenwald-themen.calamus:209` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 7 | `challenges/auenwald-wortschatz.calamus:9` | Übersetzer Kasimir: Die Monster hier kennen Wörter zu Natur und Gefühle. Kennst du sie auch? |
| A | 7 | `challenges/rebenhang-gebiet-themen.calamus:281` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 7 | `challenges/rebenhang-gebiet-wortquiz.calamus:9` | Studentin Nora: Every monster around here knows words about Natur (nature), Gefühle (feelings), Arbeit (work). Do you know them too? |
| A | 7 | `challenges/rebenhang-wortschatz.calamus:9` | Wortkundlerin Almut: Die Monster hier kennen Wörter zu Natur, Gefühle und Arbeit. Kennst du sie auch? |
| A | 7 | `dialogs/auenwald-wortquiz.calamus:7` | Willst du mein Wortquiz über die Monster hier probieren? (Want to try my word quiz?) |
| A | 7 | `dialogs/kelterburg-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. |
| A | 7 | `dialogs/kelterburg-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. |
| A | 7 | `dialogs/kelterburg-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. |
| A | 7 | `dialogs/kelterburg-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| A | 7 | `dialogs/rebenhang-wortquiz.calamus:7` | Willst du mein Wortquiz über die Monster hier probieren? (Want to try my word quiz?) |
| A | 8 | `challenges/duenenweg-gebiet-themen.calamus:311` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 8 | `challenges/duenenweg-gebiet-wortquiz.calamus:9` | Tante Erna: Every monster around here knows words about Tiere (animals), Freizeit (free time), Natur (nature). Do you know them too? |
| A | 8 | `challenges/duenenweg-wortschatz.calamus:9` | Vokabelfee Liesel: Die Monster hier kennen Wörter zu Tiere, Freizeit und Natur. Kennst du sie auch? |
| A | 8 | `challenges/salzmarsch-gebiet-themen.calamus:203` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 8 | `challenges/salzmarsch-gebiet-wortquiz.calamus:9` | Sammlerin Ute: Every monster around here knows words about Tiere (animals), Freizeit (free time). Do you know them too? |
| A | 8 | `challenges/salzmarsch-themen.calamus:203` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 8 | `challenges/salzmarsch-wortschatz.calamus:9` | Wörterbuchmacher Egon: Die Monster hier kennen Wörter zu Tiere und Freizeit. Kennst du sie auch? |
| A | 8 | `dialogs/duenenweg-wortquiz.calamus:7` | Willst du mein Wortquiz über die Monster hier probieren? (Want to try my word quiz?) |
| A | 8 | `dialogs/leuchtenburg-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. |
| A | 8 | `dialogs/leuchtenburg-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. |
| A | 8 | `dialogs/leuchtenburg-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. |
| A | 8 | `dialogs/leuchtenburg-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| A | 8 | `dialogs/salzmarsch-wortquiz.calamus:7` | Willst du mein Wortquiz über die Monster hier probieren? (Want to try my word quiz?) |
| A | 9 | `challenges/bahndamm-wortschatz-themen.calamus:185` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 9 | `challenges/bahndamm-wortschatz.calamus:9` | Leserin Charlotte: Die Monster hier kennen Wörter zu Reisen und Freizeit. Kennst du sie auch? |
| A | 9 | `challenges/kastanienhain-themen.calamus:245` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 9 | `challenges/kastanienhain-wortschatz-themen.calamus:245` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 9 | `challenges/kastanienhain-wortschatz.calamus:9` | Dolmetscherin Ines: Die Monster hier kennen Wörter zu Essen und Reisen. Kennst du sie auch? |
| A | 9 | `dialogs/gastheim-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. |
| A | 9 | `dialogs/gastheim-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. |
| A | 9 | `dialogs/gastheim-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. |
| A | 9 | `dialogs/gastheim-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| A | 10 | `challenges/gartenhang-themen.calamus:215` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 10 | `challenges/gartenhang-wortschatz-themen.calamus:215` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 10 | `challenges/gartenhang-wortschatz.calamus:9` | Wortjägerin Frieda: Die Monster hier kennen Wörter zu Zuhause und Körper. Kennst du sie auch? |
| A | 10 | `challenges/kurpark-wortschatz-themen.calamus:215` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 10 | `challenges/kurpark-wortschatz.calamus:9` | Buchhändler Arnold: Die Monster hier kennen Wörter zu Körper und Zuhause. Kennst du sie auch? |
| A | 10 | `dialogs/heilbrunn-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. |
| A | 10 | `dialogs/heilbrunn-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. |
| A | 10 | `dialogs/heilbrunn-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. |
| A | 10 | `dialogs/heilbrunn-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| A | 11 | `challenges/seenplatte-wortschatz-themen.calamus:185` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 11 | `challenges/seenplatte-wortschatz.calamus:9` | Wortsammlerin Irma: Die Monster hier kennen Wörter zu Wissen und Gesellschaft. Kennst du sie auch? |
| A | 11 | `challenges/wacholderheide-themen.calamus:185` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 11 | `challenges/wacholderheide-wortschatz-themen.calamus:185` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 11 | `challenges/wacholderheide-wortschatz.calamus:9` | Lexikograf Benedikt: Die Monster hier kennen Wörter zu Gesellschaft und Wissen. Kennst du sie auch? |
| A | 11 | `dialogs/rechtsburg-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. |
| A | 11 | `dialogs/rechtsburg-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. |
| A | 11 | `dialogs/rechtsburg-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. |
| A | 11 | `dialogs/rechtsburg-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| A | 12 | `challenges/kanalviertel-themen.calamus:173` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 12 | `challenges/kanalviertel-wortschatz-themen.calamus:173` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 12 | `challenges/kanalviertel-wortschatz.calamus:9` | Sprachforscher Volkmar: Die Monster hier kennen Wörter zu Stadt und Zeit. Kennst du sie auch? |
| A | 12 | `challenges/zeitenweg-wortschatz-themen.calamus:173` | Es zählt nur, was das Wort bedeutet, nicht, welcher Monstertyp es kennt. |
| A | 12 | `challenges/zeitenweg-wortschatz.calamus:9` | Rätselfreundin Hilde: Die Monster hier kennen Wörter zu Zeit und Stadt. Kennst du sie auch? |
| A | 12 | `dialogs/sternheim-inn-gast.calamus:6` | Wenn dein ganzes Team umfällt, wachst du dort auf, wo du dich zuletzt ausgeruht hast. |
| A | 12 | `dialogs/sternheim-inn-uebungskampf-1.calamus:7` | Mein Team ist etwas schwächer als die Monster da draußen. |
| A | 12 | `dialogs/sternheim-inn-uebungskampf-2.calamus:7` | Mein Team ist stärker als die Monster da draußen. |
| A | 12 | `dialogs/sternheim-inn-wirt.calamus:7` | So, dein Team ist wieder gesund und munter. |
| B | 1 | `dialogs/dunkelwald-foerster.calamus:7` | Wild monsters here are tough. Take these good nets: they hold better. |
| B | 1 | `dialogs/feldweg-jonas.calamus:10` | Here, five more nets. Viel Glück! (Good luck!) |
| B | 1 | `dialogs/lindenstadt-shop-kunde.calamus:6` | Ein Netz kostet zwanzig Münzen. (A net costs twenty coins.) |
| B | 1 | `dialogs/wiesenpfad-versteck-schneiden.calamus:7` | Hier, zwei gute Netze. (Here, two good nets.) |
| B | 1 | `maps/lindenstadt.calamus:312` | Shop: nets and tea (Laden: Netze und Tee). |
| C | all | `challenges/school-articles.calamus:12` | Your monsters' noun moves land only when you pick the right article. Practise here first! |
| C | all | `challenges/school-endings.calamus:12` | Your monsters' verb moves land only when you conjugate them right. |
| C | all | `introductions/articles.calamus:11` | Now your monsters ask for a noun's article too. The first times, the answer is written under the question. |
| C | all | `introductions/catching.calamus:9` | Out on Field Lane, wild monsters hide in the tall grass. |
| C | all | `introductions/catching.calamus:10` | Weaken one with your words, then open the Bag in the battle and throw a Netz. The weaker it is, the likelier it stays caught. |
| C | all | `introductions/catching.calamus:11` | Each monster learns different words, so a bigger team knows more German. |
| C | all | `introductions/catching.calamus:4` | Catching monsters |
| C | all | `introductions/plural-subjects.calamus:9` | Past Steinburg, your monsters ask for every ending: wir spielen, ihr spielt, sie spielen. |
| C | all | `introductions/plural.calamus:10` | Learn each plural with its noun. Your monsters ask for them from now on. |
| C | all | `introductions/say-it-in-german.calamus:10` | From now on your monsters also ask it the other way round: the English, and you pick the German word. |
| C | all | `introductions/topics.calamus:9` | Every monster and every word has a topic. Essen beats Tiere, Tiere beat Natur, Natur beats Stadt, Stadt beats Zuhause, Zuhause beats Essen. |
| C | all | `introductions/verb-endings.calamus:10` | -e for ich, -st for du, -t for er, sie and es. Now your monsters ask for those endings. |
| C | all | `introductions/whole-sentences.calamus:9` | The monsters in this forest are tougher. When they use a word, you see their whole sentence: Ich esse einen Apfel. |
| C | all | `introductions/your-team.calamus:9` | You have two monsters now! Press Tab to see your team. |
| C | all | `introductions/your-team.calamus:4` | Your team |
| C | all | `items/goldbrezel.calamus:5` | A golden pretzel. A monster that eats it grows a level. |
| C | all | `items/kraftmuesli.calamus:5` | Raises a monster's attack by 5% for good (up to 25%). |
| C | all | `items/waldhonig.calamus:5` | Raises a monster's health by 5% for good (up to 25%). |
| D | 1 | `challenges/steinburg-satzbau-weg.calamus:36` | I have a monster. |
| D | 1 | `challenges/steinburg-satzbau-weg.calamus:35` | Monster. |
| D | 1 | `dialogs/ahornbach-gate-locked.calamus:6` | Stop! The grass out there is full of wild monsters. |
| D | 1 | `dialogs/ahornbach-mia.calamus:7` | My big brother says every monster knows different words. The more you train them, the more they learn! |
| D | 1 | `dialogs/dunkelwald-extra-hanna.calamus:6` | Mein Monster ist müde, aber mutig. (My monster is tired but brave.) |
| D | 1 | `dialogs/dunkelwald-weg-lars-after.calamus:6` | Dein Monster ist toll! (Your monster is great!) |
| D | 1 | `dialogs/dunkelwald-weg-lars.calamus:6` | Das ist mein Monster. Es heißt Bello. (It's called Bello.) Und dein Monster? |
| D | 1 | `dialogs/feldweg-ben.calamus:6` | Ich fange Monster! (I'm catching monsters!) |
| D | 1 | `dialogs/feldweg-ben.calamus:7` | A tired monster is easier to catch. Its health bar has to be low. |
| D | 1 | `dialogs/feldweg-jonas.calamus:8` | Du hast ein Monster! (You have a monster!) |
| D | 1 | `dialogs/feldweg-jonas.calamus:9` | Wild monsters jump out of the tall grass. Weaken one, then throw a Netz from your bag. |
| D | 1 | `dialogs/feldweg-jonas.calamus:17` | Catch monsters of different topics. Each one learns different words! |
| D | 1 | `dialogs/feldweg-nur-deutsch-greta.calamus:8` | Hast du schon ein Monster? Ich habe drei! |
| D | 1 | `dialogs/feldweg-weg-anja.calamus:6` | Hallo! Ich bin Anja. Mein Monster ist klein, aber stark. (My monster is small but strong.) |
| D | 1 | `dialogs/lindenstadt-weg-ferdi-after.calamus:6` | Dein Monster ist toll! (Your monster is great!) |
| D | 1 | `dialogs/lindenstadt-weg-ferdi.calamus:6` | Das ist mein Monster. Es heißt Bello. (It's called Bello.) Und dein Monster? |
| D | 1 | `dialogs/steinburg-herr-fels.calamus:8` | Your monsters' words count once you've landed each one at least once. |
| D | 1 | `dialogs/steinburg-nord-locked.calamus:6` | Halt! Only trainers who have beaten Frau Steiner may pass. |
| D | 1 | `dialogs/steinburg-weg-maren.calamus:6` | Hallo! Ich bin Maren. Mein Monster ist klein, aber stark. (My monster is small but strong.) |
| D | 1 | `dialogs/wiesenpfad-extra-leon.calamus:6` | Mit meinem Monster bin ich nie allein. (With my monster I'm never alone.) |
| D | 1 | `dialogs/wiesenpfad-weg-gesa.calamus:6` | Hallo! Ich bin Gesa. Mein Monster ist klein, aber stark. (My monster is small but strong.) |
| D | 2 | `dialogs/bergpass-weg-quirin.calamus:6` | Mit diesem Monster habe ich schon zehn Kämpfe gewonnen. (I've already won ten battles with it.) |
| D | 2 | `dialogs/uferweg-weg-wolf.calamus:6` | Mit diesem Monster habe ich schon zehn Kämpfe gewonnen. (I've already won ten battles with it.) |
| D | 3 | `dialogs/muehlental-extra-emil.calamus:6` | Mit meinem Monster bin ich nie allein. (With my monster I'm never alone.) |
| D | 3 | `dialogs/nebelmoor-extra-nele.calamus:6` | Mein Monster ist müde, aber mutig. (My monster is tired but brave.) |
| D | 3 | `dialogs/nebelmoor-weg-holger-after.calamus:6` | Seitdem ich mein Monster habe, kämpfe ich jeden Tag. (Since I've had my monster I battle every day.) |
| D | 3 | `dialogs/nebelmoor-weg-holger.calamus:6` | Als ich jung war, hatte ich noch kein Monster. (When I was young, I didn't have a monster yet.) |
| D | 3 | `dialogs/sonnenfeld-weg-britta-after.calamus:6` | Seitdem ich mein Monster habe, kämpfe ich jeden Tag. (Since I've had my monster I battle every day.) |
| D | 3 | `dialogs/sonnenfeld-weg-britta.calamus:6` | Als ich jung war, hatte ich noch kein Monster. (When I was young, I didn't have a monster yet.) |
| D | 4 | `dialogs/fernweg-weg-norbert.calamus:6` | Der Ort, an dem wir stehen, ist berühmt für starke Trainer. (The place where we're standing is famous.) |
| D | 4 | `dialogs/herzsee-weg-silke-after.calamus:6` | Der Trainer, der mich besiegt hat, bist du! (The trainer who beat me is you!) |
| D | 4 | `dialogs/herzsee-weg-silke.calamus:6` | Das Monster, das ich gestern gefangen habe, ist sehr stark. (The monster I caught yesterday is very strong.) |
| D | 4 | `dialogs/moewenhafen-weg-bettina-after.calamus:6` | Der Trainer, der mich besiegt hat, bist du! (The trainer who beat me is you!) |
| D | 4 | `dialogs/moewenhafen-weg-bettina.calamus:6` | Das Monster, das ich gestern gefangen habe, ist sehr stark. (The monster I caught yesterday is very strong.) |
| D | 4 | `dialogs/wolkenhang-weg-volker.calamus:6` | Der Ort, an dem wir stehen, ist berühmt für starke Trainer. (The place where we're standing is famous.) |
| D | 5 | `dialogs/ratswiese-extra-bruno.calamus:6` | Mit meinem Monster bin ich nie allein. (With my monster I'm never alone.) |
| D | 6 | `dialogs/frostweg-extra-marie.calamus:6` | Mein Monster ist müde, aber mutig. (My monster is tired but brave.) |
| D | 8 | `dialogs/leuchtenburg-inselmeer-wirtin-hilke.calamus:7` | Deinem Team geht es wieder gut. |

## Not old-mechanic talk

239 matches were left alone on purpose. They teach real German or describe real-world things:

| Kind | Matches |
| --- | --- |
| vocabulary cards (actions/): anfangen, Party, Team, feiern, gewinnen | 72 |
| parties and celebrations in quizzes and jobs | 59 |
| article, plural and word-quiz items (das Monster, das Netz, der Trainer, das Team ...) | 54 |
| real-world catching and nets (fish, ferries, net curtains, a dachshund), starting (fangen wir an), a sailor's yarn | 48 |
| Leerstellen descriptions ("you catch 'if'"), kept by D-458 | 6 |
