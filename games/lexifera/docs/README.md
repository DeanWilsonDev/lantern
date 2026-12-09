# Lexifera

Lexifera (Greek *lexis*, word, and Latin *fera*, wild beast) is a story game about moving abroad to learn German: a life
sim in a free-roaming 3D world, seen from behind the player. It started as a content-neutral monster collector, built to
find the engine's shape and the gaps in Nox, Nyx, Calamus, Chaos and Cosmos, and much of that code is still here; the
current design is not a collector (see "The design now" below and `design-audit-2026-12-06.md`).

## The design now

The player grows up in Maplebrook, an English-speaking home town (region 1, one open hub), and lives a slow daily
routine: needs (sleep, hunger, fun, social), studying German at the bedroom desk, a phone with the first friend's texts,
a café shift, people with lives of their own (Sonder). People are visible in the world, and the player talks to them
where they stand: the camera eases onto their face and the options pop up in place. There are no battles, no team and
no random encounters; the Schatten is hidden behind the pack's `selfShown` switch, its code kept. The player decides to
move, applies to a school, waits for the letter and takes the train to Sternheim, where Deutschland's loop (school
classes, the city week, one memory model on real days) is the main game. Levels, stats and coins are left alone for
now. Region 1 comes first in every big change; later regions may break.

Read, in this order: `home-town-routine-design.md`, `conversation-design.md`, `deutschland-loop-design.md`,
`true-3d-assessment.md`, then `design-audit-2026-12-06.md` for what is built and what of the old design is still in
the game. Older designs are in `archive/`: don't build from them.

The name is the same for every language; a pack's display name is the subtitle under it on the title screen (the German pack's is
"Deutsch", D-443), so a later language pack is a sequel under the same name.

Two packs play on the same code: `example` (seven creatures, a meadow and a gate, the collector it began as) and
`german` ("Deutsch", the game described above).

## Running it

From `engine/`, with the shaders built:

```sh
LANTERN_SHADER_DIRECTORY=$PWD/shaders/compiled nox run --release -- ../games/lexifera
LEXIFERA_PACK=german LANTERN_SHADER_DIRECTORY=$PWD/shaders/compiled nox run --release -- ../games/lexifera
```

The game opens on a title menu with three save slots per pack. Each card shows where that game stands, who leads the
team, the badges, how many were caught, the play time and when it was saved. An empty slot starts a new game; a full
one offers Continue, Start over and Delete, and Start over and Delete each ask again with Keep it focused. The replaced
save is still kept as `saves/<slot>-replaced.json`. A save from before the slots (`lexifera-<pack>.json`) moves into
slot 1 the first time the menu opens. Saves are `saves/lexifera-<pack>-<n>.json` (`LANTERN_SAVE_DIRECTORY` moves them).

Arrows or the left stick walk (a light walk; running is a jog), moving the mouse looks around in the follow view (the cursor is held in the
window while walking and freed on any screen), Q and R or the right stick turn the camera too, E talks or reads, Tab opens the team (the
Journal's words, and C the phrasebook, while the pack hides its self), Esc saves and goes back to the title menu; with running shoes, Shift
(X) runs, and with the bike, B (R1) gets on and off. In battle, 1 to 6 pick and
Esc goes back out of a submenu. On the team screen, Up and Down choose, A and D turn the inn's pages, W chooses the selected monster's four
words (Enter puts one in or takes it out), and I (Menu) opens the items to heal or boost it.
C (R3, a click of the right stick, on a gamepad), while walking or on the team screen, opens the compendium: every monster in the pack (??? until
met, with how many are seen and caught) and a dictionary of the words met so far, each unknown, seen, learning or
learnt. C switches between the two, X (X) opens the filters (status, type or topic, level, region, kind: Left and
Right choose one, Up and Down change it), and S (Y) searches: type letters, or pick them with the D-pad and add them
with A; Backspace (X) takes one off.
In every menu, the arrows, the D-pad and the left stick move focus to the nearest button that way, so Down in the
battle menu's two by two grid goes to the button below.

`LEXIFERA_SLOT=2` skips the title menu and plays slot 2, and with `LEXIFERA_NEW_GAME=1` starts it over. For
screenshots, `LEXIFERA_SHOWCASE` opens a screen at the start: `title:1` (the title menu on slot 1's choices),
`title:1:start-over` or `title:1:delete` (the question before that),
`area:lindenstadt:19:20`, `ride:feldweg:14:19` (there on the bike), `battle:feldweg-lisa`, `wild:brotling`,
`collection`, `collection:items`, `compendium:monsters` or `compendium:words` (with a search and a status filter:
`compendium:words:fo:5`), `dialog:<id>` or `shop:<id>` (a dialog with a shop), `vault:1:shop` (the memory vault's shop; `vault:1:shop:5` picks its sixth offer), `jobs:<id>` (a dialog's notice board;
`jobs:<id>:0` opens its first job, and `jobs:<id>:0:hook`, `:middle` or `:ending` tells that beat of its story),
`practice:<jobId>` (a job's word practice, taken first; `practice:<jobId>:<host>:1,2` with the host's name and picks), `wardrobe` (the field guide's wardrobe page), `notes` (the field guide's notes, every introduction met) and `outfits` (a lookbook of the player's figure in several
outfits on plain paper: `LEXIFERA_LOOKBOOK=muetze-gruen+fischerjacke-gelb;rock-rot` lists them, else every piece once).
`LEXIFERA_GARMENTS=muetze-gruen,rock-rot` adds clothes to the wardrobe and `LEXIFERA_OUTFIT=muetze-gruen,rock-rot` wears them.
`LEXIFERA_WORD_LANDINGS=butter:8,salz:3` collects lexicon words and lands them that many times. `LEXIFERA_ITEMS=fahrrad:1,netz:3`
fills the bag.

The screens are Chaos components in `ui/`, styled in `ui/*.cosmos` (the palette is at the top of `global.cosmos`). The
modes fill `ui/lexifera-ui-model.nyx` with the `data` views in `ui/ui-views.nyx`: a health card per side, a button per
choice, key hints, and the team screen's cards. The tests are `engine/tests/lexifera/` and run with `mist run test`.

## Sound

Music comes in layers that fade with where you are and what is on screen (a town, a route, a house, a cave, a trainer
close by, a battle, the title menu), area ambience comes from each map's weather and light, and the notepad and field
guide rustle, turn and flick like paper. Every sound is a placeholder the engine generates; a WAV at
`assets/sounds/<name>.wav` replaces one. The names and how the layers are chosen are in the engine's `docs/audio.md`
("In Lexifera").

## The write-ups

| Document | What it is |
| --- | --- |
| [content-contract.md](content-contract.md) | The agreement between a content pack and the code. Theme-free; start here. |
| [shape-notes.md](shape-notes.md) | What Lexifera says about the shape of a game on Lantern. |
| [gap-list.md](gap-list.md) | What was missing or wrong in the stack, each with its card. |
| [friction-list.md](friction-list.md) | What worked but cost more than it should. |
| [seam-notes.md](seam-notes.md) | How the Nox engine hosts Nyx and Chaos: the seed of a guide. |
| [conversation-design.md](conversation-design.md) | Conversations instead of word battles: exchanges, Leerstellen worked out from context, Fassung, repair phrases, the phrasebook, a bigger Maplebrook. |
| [home-town-routine-design.md](home-town-routine-design.md) | The home town as a slow daily routine (approved): the first friend's texts on the phone, the bedroom desk, the café shift, needs, English talks with German from Mrs Summer and Mia, and the chain from the idea of moving to the train. |
| [deutschland-loop-design.md](deutschland-loop-design.md) | Deutschland's main loop (approved): Sternheim's week, school classes in six steps, homework, how classes feed conversations and the phrasebook, one memory model on real days, the ramp from zero German, and the first slice (arrival and school week one). |
| [true-3d-assessment.md](true-3d-assessment.md) | Moving to true 3D and one open region 1: what breaks, what survives, the V stories. |
| [sonder-in-nox-plan.md](sonder-in-nox-plan.md) | Sonder as a Nox engine system with a background job. |
| [procedural-conversations-plan.md](procedural-conversations-plan.md) | Procedural texts and talks built on a finished Sonder (proposed): speech acts, topic gravity, gossip, plans, mood, clock time, lines that turn German, teaching each other, and the build order PC0 to PC15. |
| [conversation-blocks-plan.md](conversation-blocks-plan.md) | Conversation building blocks (PC18, proposed): the player picks subject, verb and object, a statement is a Sonder fact, and frames per language turn it into an English, German or mixed sentence afterwards. |
| [sonder-performance-ideas.md](sonder-performance-ideas.md) | Ideas for Sonder's speed, nothing built. |
| [wardrobe-design.md](wardrobe-design.md) | Clothing as words with articles and colours. |
| [design-audit-2026-12-06.md](design-audit-2026-12-06.md) | What of the old design is still in the game, what of the current design is built, and what was archived (D-573). |
| [archive/](archive/README.md) | Superseded designs, each with what replaced it. |
| [old-mechanic-talk-audit.md](old-mechanic-talk-audit.md) | Every line in the German pack that still talks about catching, collecting or training monsters, trainers, teams and nets, by region and fix category, with what was rewritten and what is still open. |

The engine pieces it added are recorded in `docs/decisions.md` as D-297 to D-300, and D-301 to D-305 for monsters, words as moves and the larger world.
