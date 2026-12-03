# UI audit: text that leaves its box

Dean (2026-12-03): "some of the text overflows the ui element it is in. we should either change how the text is presented
in the ui element, or change the type of UI element we are displaying." This page records which screens overflowed,
how they were checked and what changed. Decisions D-365 and D-366 in `docs/decisions.md`. The work after this (new
components, pixel-art icons, a restyle) is on the Lantern board's `collector-ui-overhaul-text-that-fits-richer-components-and-icons` epic.

## How it was checked

Every screen was opened with the German pack's longest strings, found by scanning `assets/content.json`:

| What | Longest | Length |
| --- | --- | --- |
| Lexicon word | Schmetterlinge im Bauch haben | 29 |
| English gloss | the day off between a holiday and a weekend (Brückentag) | 43 |
| Monster name | Schlagzeilenschwan | 18 |
| Monster description | A drop of water that has been falling in the cave for a thousand years. (Tropfling) | 71 |
| Speaker | Eisenbahnhistorikerin Ottilie | 29 |
| Dialog page | Professorin Weise's last words in the Weisenburg gym | 213 |
| Word game title | Herr Indem: wie, mit welcher Folge, unter welcher Bedingung | 59 |
| Place | Sternheim: Museum der Stadtgeschichte | 37 |
| Item description | A word scroll. Read it to a monster to learn three words of its topic. | 70 |

Two ways of looking:

- **The overflow check** (D-365). The engine's layout knows where each text and box is drawn, so `ChaosUi.TextOverflows`
  lists every text, and every box with a background or border, drawn past the box around it. The tests
  `collector-text-stays-inside-its-panels` (title, HUD, dialog, battles, word games) and
  `collector-menus-keep-their-text-inside-their-panels` (team, items, learnset, compendium, shop) open 20 screens with
  a team of long-named monsters holding the longest words, draw them in Fira Sans as the game does, and fail on any
  overflow. They run at 1280x720 and 1024x768. 1280x800 (Steam Deck) and 1920x1080 were also checked once and found
  nothing new: the panels are sized in points, so a bigger window only adds margin.
- **Screenshots** of each screen at 1280x720, and of the worst at 1024x768, taken with
  `LANTERN_WINDOW_SIZE=WxH COLLECTOR_SHOWCASE=... LANTERN_CAPTURE_PATH=...`. They are in the project files under
  `collector-ui/audit/before/` and `collector-ui/audit/after/`.

## What overflowed

The first run of the check found 91 overflows (texts only; boxes weren't checked yet). By screen:

| Screen | 1280x720 | 1024x768 | What |
| --- | --- | --- | --- |
| Team | 2 | 12 | The detail's "Master ... to reach Lv 61" listed 20 words on one line and ran 1,600 px past the panel. The Lv badge of a long name stuck out of the selected card. Word rows' Pow and topic chips ran past the pane. At 1024 the detail pane was squeezed to 330 px by the fixed 560 px list. |
| Team: words in use | 0 | 7 | As above. |
| Team: items | 1 | 14 | Item names and their character-counted notes ("Apple ju…") ran past the pane at 1024. |
| Team: learnset | 2 | 16 | "trainers and scrolls teach more" and the lexicon row's count ran off the pane; at 1024 every row did. |
| Team: long description | 0 | 11 | The description was wrapped at 48 characters, too wide for the pane at 1024. |
| Compendium: words | 2 | 8 | "Schmetterlinge im Bauch haben" ran from the list across the detail pane; the detail name ran off the panel. |
| Compendium: monsters | 0 | 1 | The "not seen yet" hint, wrapped at 46 characters. |
| HUD | 0 | 1 | A long place name pushed the Badges chip off the screen. |
| Word game | 0 | 1 | A long title pushed the round counter off the screen. |
| Battle at 1024x768 | | | The move buttons ran off the screen's right edge (the screenshots show it; the first run didn't check boxes). |
| Title, dialog, shop, sort, sentence building | 0 | 0 | Fine: the dialog box wraps its words by character count with room to spare, and the battle buttons already switch to a smaller font for long labels. |

The causes were the same everywhere:

1. The engine drew each `<text>` on one line, so the modes wrapped and cut text into rows by counting characters
   (`TextWrap:::Rows`, `Shortened`). In a proportional font a row of capitals and *m*s is far wider than a row of *i*s,
   and the counts were tuned for 1280 px.
2. A row of name, chips and badges had no way to give up space: nothing in it could shrink, so it pushed its last
   children past the panel.
3. Fixed widths (the team list's 560 px, the compendium list's 600 px) left the detail pane too little at 1024.

## What changed

- The engine wraps and cuts text by its measured width when a rule asks: `white-space: normal` and
  `text-overflow: ellipsis` (D-365). A row too wide for its frame shrinks the children holding such text.
- Names in cards, rows and buttons end with `…`; the detail pane beside them shows the whole name. Descriptions, detail
  lines, the next-word line, a word game's title and the area plate wrap. The team and compendium modes hand the UI whole
  texts instead of rows counted by character.
- "Master ... to evolve" names up to 8 words, else says how many and that L lists them.
- The team and compendium lists take 49% and 53% of the panel, not a fixed width.
- After Dean's look at the first screenshots: smaller text (font sizes no longer snap to 8 px steps in Fira Sans, topic
  chips 14 px, battle buttons 20 px and wrapping to two lines), short topic names in chips ("Gesell."), and a minimum
  width for names and Pow labels so glosses give way first.

After these, both checks pass at both sizes.

## Still to do

These aren't overflows, but the audit showed where the screens are cramped. They belong to the next slices:

- The dialog box, the battle prompt and the HUD still wrap by character count, with a safety margin. They should hand
  whole text to the UI too, once the dialog's per-word colours can flow inside one wrapping line. Chaos already has
  `<inline>` for that; Lantern's engine draws only `<frame>` and `<text>` so far.
- Long lists (learnset, items, compendium) show a fixed window of rows with a counter; a scroll bar would show where
  you are. Chaos's `<scroll>` covers it, once the engine clips a frame's children and draws it.
- The battle buttons switch to 16 px for labels over 16 characters; now that they wrap they could keep one size.
- At 1024x768 the learnset and item lists fit, but cut most words and glosses: a row there holds a level, a word, a
  gloss, Pow and a topic. A narrower row component (word and gloss on two lines, an icon for the topic) would fix it.
- Icons (pixel art, Dean's choice) for topics, word status, item kinds, coins, badges and the lead, in place of some
  of the text chips, so rows need less width. Chaos has `<image>` and `<icon>`; the engine needs to draw them from an
  atlas the build bakes from the PNGs in the game project. A first sheet is in the project files under
  `collector-ui/icons/`.
