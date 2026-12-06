# Design audit, 2026-12-06: what the game still shows of the old design, and what is built of the new

Dean (2026-12-06, after finding "Emma's Schatten", Fight/Bag/Run and a wild Schatten in his build): "we must need to do
a full sweep of the designs to make sure that everything that we have settled is actually implemented ... provided it's
related to the updated design. an audit might also be necessary so that we are archiving outdated designs."

This page does three things, read against `nox-proto` at `d9d79b63` (2026-12-06 14:00Z):

1. **Old design still in the game**: every place the monster-collector design can still be met, and whether a player
   can reach it in region 1, only later (after the move), or not at all (dead code).
2. **Settled design against what is built**: each decision of the current direction (D-486 onwards, and the earlier
   ones it kept), marked built, partly built or not built.
3. **What is outdated**: the documents, decisions and board epics that describe the old design, and where they were
   archived so threads stop picking them up (D-573).

The cleanup stories it proposes are at the end, in the order they should be built. Their decision numbers, D-574 to
D-579, are reserved here so build threads don't clash; each build thread writes its decision when it lands.

The current direction, in one paragraph: Lexifera is a story game about moving abroad to learn German, a life sim in a
free-roaming 3D world seen from behind the player. People are visible in the world and the player talks to them where
they stand: the camera eases onto their face and the options pop up in place, with no change of scene. There are no
battles, no team and no random encounters; the Schatten is hidden behind the pack's `selfShown` switch, its code kept.
Region 1 is one open home town (Maplebrook and its five neighbouring areas) with a slow, mostly English daily routine:
needs, studying at the bedroom desk, the phone with the first friend's texts, a café shift, then the move by train to
Sternheim, where the Deutschland loop (school, the city week, one memory model on real days) is the main game. Levels,
stats and coins are left alone for now. Design documents: `home-town-routine-design.md`, `deutschland-loop-design.md`,
`conversation-design.md`, `true-3d-assessment.md` and (PR #485) `seamless-interiors-plan.md`.

## 1. Old design still in the game

How to read the "Reachable" column:

- **Region 1**: a new game can walk into it before the move, with no settings or debug values.
- **After the move**: only once the player has taken the train to Sternheim.
- **Dead**: no path from a new game reaches it; only a showcase, a test setting or a debug value opens it.

### Why the battle in Dean's screenshot happens

Two things are true at once. Region 1 has had no *random* encounters since D-507 (`LexiferaGame.RandomEncountersHere()`
is false when `Pack.RegionOf(area) == 0`), but nothing stopped *trainers*. Every person on a map whose `challengeId` names
a `monster-battle` challenge still starts it, and `ExploreMode.CheckTrainers` starts it on sight: a trainer who hasn't
been beaten and sees the player within their `sightRange` turns, plays the spotted sting and opens their battle. C6
(D-513) turned only the Field Lane's seven people into talks. The Meadow Path (`wiesenpfad`) has 11 battle trainers and
Darkwood (`dunkelwald`) 17, with sight ranges of 2 to 4 tiles, so walking north from Lindentown, the player is spotted
within seconds. Emma stands on the Meadow Path (`wiesenpfad-emma`, `wiesenpfad-extra-emma`). The battle screen then
shows the opponent's monster, `schatten-muttersprachler`, whose name is "Schatten", and the player's own self, whose
card `selfShown` doesn't reach, so the hidden Schatten is on screen twice.

### The list

| # | Old design | Where it is | Reachable | Cleanup |
| --- | --- | --- | --- | --- |
| O1 | Trainer battles on sight | Meadow Path, 11 `monster-battle` trainers (Emma, Max, Jakob, Leon, Gesa, Hannes, Inge, and three Lindentown people placed there: Sophie, Paul, Edith); Darkwood, 17. `sightRange` 2 to 4, `ExploreMode.CheckTrainers` | Region 1 | R1 |
| O2 | Mrs Linden's practice battle ("Let's try it with my Hoppelhas! Choose Fight") | `maps/ahornbach-lab` person: after her phrase talk is won, her `afterDialogId` is the old welcome `ahornbach-lab-frau-linde`, which gives 5 pretzels, the `words-are-moves` introduction and starts `ahornbach-uebung` (`monster-battle`). Nothing else sets its `onceFlag` `met-linde`, so every player who finishes her phrase talk and speaks to her again gets the battle | Region 1 (in Maplebrook itself) | R2 |
| O3 | Sparring at the inns | `lindenstadt-inn-sparring-1/2`, `steinburg-inn-sparring-1/2`: inn people whose dialogs start `monster-battle` challenges | Region 1 | R2 |
| O4 | The gym and its Shadow milestone (gym rework, D-485/D-483) | Steinburg's gym: the gate `steinburg-gym` (Frau Steiner; "Use 20 different words right in battle", Herr Becker's der/die/das lesson), gym trainers Jan and Klara (`monster-battle`, sight 5), the milestone fight against "Dein Schatten: …", certificates by post, the badge counter | Region 1 | R3 |
| O5 | The Lindentown school's lessons as a gym requirement | `lindenstadt-school`: `school-articles`, `school-sein-haben`, `school-endings` (gap-fill), whose lesson pages say "Your Schatten's noun moves land only when …"; they open the gym gate | Region 1 | R3 |
| O6 | Word minigames in every area (D-314: a quiz, a sort and a Satzbau per area) | Forscherin Bea's `*-gebiet-wortquiz`, the `*-sortierer` and `*-satzbauer` hosts on all six region 1 maps, Bauer Klaus, Opa Willi, Marta, the museum visitor, the shops' Satzbau | Region 1 | R3 (park, provisional) |
| O7 | Tab opens the team, C opens the monster compendium | `ExploreMode` binds `COLLECTION` (Tab, R3 on a pad) to `guide.Open(GuideTab:::TEAM)` and `COMPENDIUM` (C) to `GuideTab:::MONSTERS`; D-527 took Team out of the book and the pause list only | Region 1 | R4 |
| O8 | The Monsters page | The Journal section's first page (D-525: "Leerstellen or Monsters"): every monster of the pack, seen and caught | Region 1 | R4 |
| O9 | The HUD's team chip | `LexiferaGame.TeamChipText`: "Schatten Lv 5" (or "Team N") beside the coins, whatever `selfShown` says | Region 1 | R4 |
| O10 | Battle UI naming the Schatten | Health cards, "What will Schatten do?", the opponent's monster name, Fight/Bag/Run, Fassung bars, XP, Lv | Region 1, wherever O1 to O4 lead | goes with R1 to R3 |
| O11 | Losing a battle: "You lose your Fassung … back to where you last rested"; Mum and the inns heal | `Pack.loseLine`, `heal` effects in `ahornbach-home-mama`, the two inn keepers | Region 1, only after a lost battle | goes with R1 to R3; the heal lines are rewritten in R5 |
| O12 | The rival (D-450) | Noa, Victoria or Tomasz (by school) meet the player on the Field Lane once a school is chosen (`Schools:::DueScene`, `afterBadges : 0`) and come back after badges 1, 3 and 6 | Region 1, once the moving chain has picked a school; check by playing | R4 |
| O13 | Old collector talk | Notice boards ("Practise them here, or use them in battle"), gate descriptions ("Use 20 different words right in battle"), introductions (`words-are-moves`, `your-team`, `catching`, `choose-four-words`, `word-effects`), later regions' Schatten lines (D-526 reworded region 1, items and introductions only) | Region 1 (boards, gates, introductions) and later | R5, with the board's O-stories |
| O14 | Items for fights | Tea, cocoa, pretzels and currywurst heal Fassung; boosts raise attack and health; word scrolls teach a monster words; the bag asks who an item is for (D-387) | Region 1 (the Lindentown and Steinburg shops sell them) | R5 (food stays food; what it does is a question for Dean, see below) |
| O15 | Nets and catching | Six net items, the `catching` introduction, `Collect` and `Wild` encounter kinds | Dead in region 1 (the only net is a reward in a region 4 job, and region 1 has no random encounters) | none now |
| O16 | Random encounters outside region 1 | `RandomEncountersHere()` is true for every area that isn't region 1, and 84 grass zones in regions 2 to 12 still roll | Dead today (Sternheim's roads out are behind its six region gates, each needing a region's Prüfung), but D-502 says no random encounters at all | R6 |
| O17 | Sternheim's gym | `sternheim-gym`: three `monster-battle` trainers with sight 4 to 5 behind an ordinary door | After the move | R6 |
| O18 | Sternheim's region gates | Süd-, Nord-, West-, Wald-, Heide- and Kastanientor: "Look at … (locked)", each opened by another region's Prüfung battle | After the move (look only) | R6 |
| O19 | The memory vault as a dungeon | `gedaechtnisgewoelbe`, entered from Sternheim's library (`memory-recall` rule set, Fokus, keepsake shop). The Deutschland plan parks it for the endgame; the Review app and the class warm-up do its daily job | After the move | R6 |
| O20 | Regions 2 to 12 | 12 regions' maps, gyms (11 more), routes with 10 to 17 trainers each, notice boards, pen pals' badge letters | Dead from a new game (the border north of Steinburg, D-535; Sternheim's gates) | none (parked, D-496) |
| O21 | The team screen's inn storage, swaps, learnsets | `TeamMode` (from Tab, the `team`/`collection` dialog effects and showcases) | Region 1 through Tab only (O7) | R4 |
| O22 | The pen-pal agency's letters, badge letters | `AgencyMode` was deleted (D-529); letter jobs on later regions' boards | Dead | none |
| O23 | The title card's team, badges and caught count | The title menu's save cards (D-344) | Region 1 (every start) | R4 |

What is not old design, though it looks like it: the conversation screen's Fassung bar (D-489, the talk's patience),
levels, stats and coins (Dean: left alone for now), the word games used as class drills (D-558), and the phrasebook.

## 2. Settled design against what is built

Built means merged into `nox-proto` with a test. "Partly" says what is missing.

### Conversations replace battles (C stories)

| Decision | What it says | Built? | Notes |
| --- | --- | --- | --- |
| D-486 | Conversations replace word battles with people | Partly | Field Lane (C6), Maplebrook's phrase talks (C5), Mrs Summer and Mia (H9), Sternheim's WG and Rathaus are talks. The Meadow Path, Darkwood, Steinburg's gym, the inns and Mrs Linden still battle (O1 to O4). C6 is in progress on the board |
| D-487, D-488, D-491 | Offered lines, repair phrases as moves, the rule set's numbers | Built | `rules/conversation.nyx` (PR #410) |
| D-489 | Losing a talk ends it where it happened | Built | |
| D-490, D-510, D-511 | Maplebrook grows, phrase talks, bakery, square, halt | Built | PR #422 |
| D-492 | Sentence index | Built | |
| D-494 | Topic talks, offline engine | Built | |
| D-504 | The conversation screen | Built | |
| D-512 | Phrases and the phrasebook | Built | C4 is still in progress on the board (task C4d folded into #433) |
| D-513 | Field Lane people talk instead of battling | Built | |
| D-514, D-517 | Talks move feelings; patience and friends | Built | |
| D-519 | Talks happen in the world, camera on the face | Built | Slices 1 and 2 (#436, #438); the story waits for Dean's play |
| (C8) | Shadow milestones as inner conversations | Not built | Parked with the Schatten |
| (C9) | Wild encounters and the Leerstellen page | Not built | Retired by D-502; the card should close |
| (C10) | Retire what conversations leave behind | Not built | This audit's R1 to R5 are its region 1 part |

### The world in true 3D (V stories, D-495 to D-518)

| Decision | What it says | Built? | Notes |
| --- | --- | --- | --- |
| D-495 to D-499, D-503 | Tiles stay the source, region 1 first, follow camera | Built | |
| D-500 | Region 1's outdoor areas become one open world | Not built | V5; the exits between areas still load. Being built now (Dean, through the coordinator) |
| D-501 | Turnable camera, free movement | Built | Orbit with Q/R, right stick, mouse (#415) |
| D-502, D-507 | No random encounters | Partly | Off in region 1 only (O16) |
| D-505, D-506, D-508, D-515, D-516 | Terrain, scale 2, houses, free walking, round pieces, hills | Built | Hand-placed hills on the Field Lane only; Maplebrook and the Meadow Path were next |
| D-518 | People stroll and look at the player | Built | V4 says todo on the board |
| (V6) | Modelled pieces for the most-seen scenery | Not built | |
| D-568 | Every interior is third person | Built | |
| D-569 to D-572 (PR #485) | Interiors laid into the world, streaming, storeys | Not built | Plan PR #485 and I1 PR #487 open |

### The home town (H stories, D-520 to D-546)

| Decision | What it says | Built? | Notes |
| --- | --- | --- | --- |
| D-520 | A slow daily routine in one open home hub | Partly | Routine built; "one hub" waits for V5 (D-500) |
| D-521, D-534, D-545 | Phone, texts by the clock, replies | Built | H2, H3, H4 (board still says todo) |
| D-522, D-536 | Four parts a day; a café shift | Built | |
| D-523, D-537, D-538, D-539, D-540 | Needs, pips, `spend`, mild effects, a place per area | Built | Needs in a phone app: not built (the design says "later") |
| D-524, D-544 | From the idea to the train | Built | H8/H10, PR #460 |
| D-525 | Tabs in two fixed rows | Built | |
| D-526 | The Schatten hidden behind one switch | Partly | Region 1 text, items and introductions only; the HUD chip, the battle screen and later regions still say Schatten (O9, O10, O13) |
| D-527 | No Team in the book or the pause list | Partly | Tab and the inn still open it (O7, O21) |
| D-528 | Words page leaves out "Known by" | Built | |
| D-529 to D-533, D-542 | Phone mode, Social, Review app, German app names, photos | Built | |
| D-535 | No gates, border north of Steinburg, wake in the bedroom | Built | The Steinburg gym gate and its trainers remain (O4) |
| D-541 | English talks at home; German with Mrs Summer and Mia | Built | |
| D-543 | Eight desk lessons | Built | |
| D-546 | Social shows people met, posting in their language | Built | Feeds that change with Sonder over time: first posts only |
| (H9c) | Mia moves to the city later | Not built | An idea on the board |
| (design) | Coming back home by train later | Not built | The design says "not built now" |
| (Dean 08:28) | Badges are gone; milestones come from the school | Partly | Badges still counted on the title card and the pause list's "You" line (`BadgesWon`) and given by the Steinburg gym (O4) |

### Deutschland (DL stories, D-547 to D-567)

| Decision | What it says | Built? | Notes |
| --- | --- | --- | --- |
| D-547 | One open Sternheim: school, work, homework, errands, people | Partly | Arrival, WG, class built; the city week is PR #482 (open); homework (DL5) not built |
| D-548, D-549, D-565, D-566 | One curriculum, six-step class, a class mode, each school's way | Built | DL4 (#481); DL4e (#486, name at sign-up) open |
| D-550, D-555, D-556, D-557 | One memory model on real days | Built | DL1 |
| D-551 | People prefer due German and the next class's words | Not built | DL8 |
| D-552 | The ramp from zero German in Sternheim | Not built | DL8 |
| D-553 | The first slice: arrival and week one | Partly | Missing DL5 homework, DL8 people, DL9 the Friday test |
| D-554, D-561, D-562 | The WG room, the arrival, the flatmates | Built | |
| D-558, D-559, D-560 | The course as content, unit 1 | Built | Unit 1's Friday test (D-560) waits for DL9 |
| D-563, D-564 | Review app asks; retention line | Built | |
| D-567 | The city week | Partly | DL7d (the Anmeldung) is merged; the rest of DL7 is PR #482, open |
| (DL10 to DL12) | Units 2 to 8, certificates, day trips | Not built | Wait for Dean's verdict on week one |

### Sonder (P and N stories)

| Decision | What it says | Built? | Notes |
| --- | --- | --- | --- |
| D-462 to D-464, D-470, D-471, D-484 | Sonder core, week, people learning, everyone on the maps | Built | |
| D-509 | Sonder in Nox with a background job | Partly | N1 to N4 built; N5 (the job) is blocked on a Nox card; N6 only if measuring says so |
| D-472, D-478 to D-482 | Ida and the rivals, allies in fights, attraction, closeness, partners | Partly | Relationships, attraction and closeness words are built; the ally in fights (D-478) is old design (fights are gone) |

## 3. What is outdated, and where it went

### Documents (moved to `games/lexifera/docs/archive/`)

Each moved document now opens with a "Superseded" line naming what replaces it. `archive/README.md` lists them.

| Document | Superseded by |
| --- | --- |
| `german-adventure-design.md` (words as moves, the first gym) | `home-town-routine-design.md`, `conversation-design.md` |
| `german-pack-extensions.md` (a four-gym monster adventure) | the same, and `content-contract.md` for the pack format |
| `onboarding-design.md` (introductions schedule, minigames per region) | `home-town-routine-design.md` (desk study, English talks) |
| `endgame-design.md` (legendary and mythic monsters, the vault dungeon) | `deutschland-loop-design.md` (the vault parked for an endgame not yet designed) |
| `story-and-world-design.md` (Schatten spine, agency, schools by letter, rival, allies) | `home-town-routine-design.md`, `deutschland-loop-design.md`; its Sonder parts live on in the Sonder decisions |
| `technical-plan-schatten-and-sonder.md` | the Schatten parked (D-526); Sonder in `sonder-in-nox-plan.md` |
| `quests-design.md` (notice-board jobs for twelve regions, badge letters) | parked with regions 2 to 12; jobs that remain are pack content |
| `player-lexicon-design.md` (learnset words of monsters beside lexicon words) | `deutschland-loop-design.md` (one memory model, D-550) |
| `ui-audit.md` (the collector's screens) | history; the overflow check it describes still runs |

Kept as current: `README.md` (rewritten for the current direction), `content-contract.md`, `conversation-design.md`,
`home-town-routine-design.md`, `deutschland-loop-design.md`, `true-3d-assessment.md`, `sonder-in-nox-plan.md`,
`sonder-performance-ideas.md`, `old-mechanic-talk-audit.md`, `wardrobe-design.md`, `gap-list.md`, `friction-list.md`,
`seam-notes.md`, `shape-notes.md` and this audit.

Two test comments name `onboarding-design.md` at its old path (`a-new-player-is-taught-before-they-are-tested`,
`region-two-to-four-tables-play-only-the-grammar-taught-so-far`); this PR changes no test, so they are left for R5.

### Decisions (marked in place in `docs/decisions.md`)

Decisions keep their numbers and stay where they are, because code, tests and other decisions cite them. Each one below
now has a first line saying **Superseded** (the current design says otherwise) or **Parked** (kept in the code, not part
of the current game), and what to read instead.

| Decisions | Marked | Read instead |
| --- | --- | --- |
| D-304, D-310, D-312, D-313, D-318, D-320, D-323, D-324, D-329 to D-337, D-339, D-362 | Parked: the monster adventure, regions, gyms, badges, trainers, field words | D-496, D-520, D-535 |
| D-311 (nets catch), D-469 (wild opponents are Leerstellen) | Superseded | D-502 |
| D-338 (Sternheim the hub, reached early, roads into six regions) | Superseded | D-547 |
| D-350, D-357, D-361, D-386, D-391, D-476 (team screen, learnsets, party) | Parked | D-527 |
| D-403, D-405 (onboarding schedule, minigame shapes in region 1) | Superseded | D-520, D-543 |
| D-412 to D-417, D-460, D-461, D-473 (the memory vault dungeon) | Parked | D-550, D-530 |
| D-432, D-439, D-440, D-441 (pen-pal agency, badge letters) | Superseded | D-529, D-534 |
| D-436, D-397 (battle backdrops, the battle screen) | Parked | D-486, D-519 |
| D-442 (English names fade over regions 1 to 3) | Superseded | D-520, D-535 |
| D-445 to D-447, D-465 to D-468, D-474, D-477 (der Schatten) | Parked | D-526 |
| D-448, D-450 (schools chosen by letter after the agency; the rival after badges) | Superseded | D-524, D-544, D-548 |
| D-478 (an ally in fights) | Superseded | D-486 |
| D-483, D-485 (Shadow milestones replace the gyms) | Parked | D-526; Dean 2026-12-06: badges are gone, milestones come from the school (DL11) |

### Board epics (moved to `docs/kanban-archive/`)

Cairn has three statuses (todo, in-progress, complete) and no "archived", and `cairn next` lists every open card, so a
superseded epic left on the board keeps offering work. The archive is a second board: `docs/kanban-archive/` holds the
superseded epics and features with their cards unchanged, readable with `cairn --root docs/kanban-archive tree`, and
`docs/kanban` no longer lists them. Each archived epic's description starts with "Archived 2026-12-06 (D-573):
superseded by …".

Whole epics moved:

| Epic | Why |
| --- | --- |
| `german-first-gym-adventure-words-as-moves` | The monster adventure |
| `german-pack-beyond-the-first-gym-overnight-expansion` | Regions, gyms, evolutions |
| `german-regions-distinct-biomes-weather-caves-and-a-steep-ramp` | Regions 2 to 12 |
| `german-pack-twelve-regions-one-per-half-cefr-level` | Regions 2 to 12 |
| `german-pack-a-central-hub-city` (two rows on the old board) | Sternheim as the monster game's hub; now D-547 |
| `german-pack-traversal-words-and-water` | Field words opened by badges |
| `collector-endgame-legendary-and-mythic-monsters-and-the-memory-vault` | Monsters; the vault parked |
| `collector-onboarding-teach-before-you-test` | Superseded by the home town |
| `collector-towns-are-safe-havens-and-the-routes-grow` | Encounters and routes |
| `lexifera-battle-backdrops-that-match-where-the-fight-started` | Battles are gone |

Features moved out of epics that stay (their epic keeps its current features):

| Epic stays | Feature archived |
| --- | --- |
| `lexifera-story-and-world-moving-to-the-german-land` | `der-schatten-an-inner-self-that-grows-with-your-german`, `shadow-milestones-replace-gyms-and-badges`, `leerstellen-and-fights-between-selves`, `the-road-from-the-english-land`, `a-pen-pal-agency-and-the-pen-pals-letters`, `three-language-schools-and-the-rival`, `allies-who-assist-by-relationship`, `rework-the-endgame-without-monsters` |
| `lexifera-quests-that-teach-vocabulary` | the region 2 to 12 quest features (`middle-quests…`, `late-quests…`, `late-regions-lead-by-reading-not-markers`) |
| `lexifera-true-3d-world` | `roll-true-3d-out-to-regions-2-to-12` |
| `lexifera-learning-gaps-from-the-2026-12-05-audit` | `fill-out-regions-9-to-12` |

Left on the board though their names say "collector": the epics whose work is still part of the game (collected
lexicon words, layered audio, the UI overhaul, clothing) and the finished ones (speed buffs, the title menu, the
compendium, the learnset list, the name). `collector-a-content-neutral-creature-collector-prototype` stays too: it holds
the engine gaps the game found.

Board statuses brought up to date in the same PR (built and merged, still shown as todo or in progress): H2, H3, H4,
H7 and H9 (`lexifera-home-town-daily-routine`), C4, V0 to V3 and `retire-random-grass-encounters-in-region-1`
(`lexifera-true-3d-world`), and DL6. C6 stays in progress (R1 finishes it), C14 waits for Dean's play, and DL4 and DL7
wait for their open PRs.

## 4. Cleanup stories, in build order

New epic `lexifera-retire-the-old-design-from-what-players-reach`, feature `region-1-and-sternheim-show-only-the-current-design`.
Region 1 first (Dean's standing rule), each a small PR from `nox-proto`, each running only its affected tests.

| Story | What | Size | Reserved decision |
| --- | --- | --- | --- |
| R1 | **The Meadow Path and Darkwood talk instead of battling.** The 28 `monster-battle` people become English topic talks or plain dialogs as on the Field Lane (D-513), `sightRange` 0, so nobody starts anything on sight. Their tests move to a challenge outside region 1, as C6 did with Lisa's | L | D-574 |
| R2 | **No practice battle or sparring at home.** Mrs Linden's after-talk is a plain English line (no pretzels-and-battle welcome, no `words-are-moves`); the four inn sparring dialogs become ordinary talks; inns offer a `spend` (a drink, a rest) instead of `heal` | S | D-575 |
| R3 | **The gym, the school's lessons and the area minigames are parked in region 1.** Steinburg's gym door shows a closed sign while `selfShown` is false (gate, Jan, Klara and the milestone kept in the content); the Lindentown school's three lessons and the per-area quiz, sort and Satzbau hosts are parked the same way (the desk teaches at home; the class drills in Sternheim). Provisional: Dean may want some minigames back as fun activities | M | D-576 |
| R4 | **No team, monsters, badges or Schatten on screen.** While `selfShown` is false: Tab opens the Journal's Words page and C the phrasebook (or nothing); the Monsters page and the team screen are hidden; the HUD chip shows nothing (or the day); the title card and the pause list's "You" line drop team, caught and badges; the rival's scenes wait for Sternheim's school | S | D-577 |
| R5 | **The old talk that is left in region 1.** Notice-board lines, gate texts, the remaining introductions, the lose line and heal lines, item descriptions (what food does, see the question below), and the two test comments naming `onboarding-design.md` | M | (wording) |
| R6 | **No battles or random encounters after the move.** `RandomEncountersHere()` is false for the whole German pack (D-502); Sternheim's gym is closed like Steinburg's; its six region gates read as roads not yet open; the vault's entrance in the library is closed until the endgame is designed | S | D-578 |
| R7 | **A guard against the old design coming back.** A content check (and a test) that fails if region 1 or Sternheim has a person with a `monster-battle` challenge, a sight range, a grass zone that rolls, or a visible gym, while `selfShown` is false. Lands after R1 to R3 and R6, with an allow-list that empties as they land | S | D-579 |

Gaps in the current design, in build order, for build threads:

| Order | Story | Where on the board |
| --- | --- | --- |
| 1 | R1 to R4 above (what Dean saw) | new epic |
| 2 | DL7 city week (PR #482) and DL4e (PR #486): review and merge | `lexifera-deutschland-the-main-loop` |
| 3 | DL5 homework at the desk and in the city | same |
| 4 | DL8 Sternheim people talk German at the player's level (D-551, D-552) | same |
| 5 | DL9 the Friday test | same |
| 6 | V5 one open region 1 world, and I1 to I6 interiors in it (PRs #485, #487) | `lexifera-true-3d-world` |
| 7 | R5 to R7 above | new epic |
| 8 | Smaller: needs in a phone app, Social feeds that change over time, H9c Mia moves later | `lexifera-home-town-daily-routine` |

### Questions for Dean (provisional answers taken)

1. **Word minigames at home** (O6): park them in region 1 with the gym (recommended, provisional), or keep a few as fun
   activities that cost a part of the day?
2. **Food and drink** (O14): with battles gone, should food fill hunger only (recommended), or also Fassung for the next
   talk?
3. **The archive board**: `docs/kanban-archive` as a second board (done here), or would you rather Cairn had an
   "archived" status (a Cairn card)?
