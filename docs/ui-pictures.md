# UI pictures

Large drawings in the UI, such as the collector's field sketches, are pictures: baked like icons, but each one its own
texture, loaded the first time it is drawn.

## Where they come from

- A game's drawings live under `<game>/pictures/`, as PNG files named by their path without `.png`:
  `pictures/monsters/fox.png` is the picture `monsters/fox`.
- `pictures/generated/` holds pictures a tool made rather than someone drew. Each is a stand-in: it is used only while
  there is no drawing of the same name. Drop `pictures/monsters/fox.png` in and it replaces
  `pictures/generated/monsters/fox.png` the next time the game runs.
- A drawing can have a transparent background or sit on plain paper. When the four corners are one opaque colour, the
  bake keys that colour out. A strongly tinted background (the sketch studio's green) also has its edge cleaned, so an
  outline keeps no fringe of it.

## The bake

Running the game bakes every picture into `<assets>/pictures/<name>.png` and writes `<assets>/pictures.json`, which is
all the game reads (the asset rule: sources stay in the game project). Each picture is keyed, cropped to the drawing
with a 4 px margin and shrunk by a whole number of times to 256 px or less. A picture whose source file hasn't changed
is not read again; a baked picture with no source is removed. `BAKE_RECIPE` in `engine/src/pictures/PictureBake.nox`
goes up whenever the bake treats pictures differently, which rebakes all of them.

The collector's test `the-committed-baked-pictures-match-the-picture-files` fails on a stale bake; run it with
`LANTERN_UPDATE_BAKED_CONTENT=1` to rebake the committed files.

## Drawing one

An `<icon>` the icon atlas doesn't have draws the picture of that name, filling its box (less padding) with its shape
kept and centred. Give it a `width` and `height` in Cosmos. Two suffixes draw it another way:

| Name | Draws |
| --- | --- |
| `monsters/fox` | the picture |
| `monsters/fox@ink` | its dark lines in graphite grey, its colour gone, and a faint shading of its shape |
| `monsters/fox@outline` | a dotted grey outline of its shape, with nothing inside |

The overlay draws a picture as a run of its own between the atlas's runs, so draw order is kept and the rest of the UI
is still one draw call per run. The engine keeps at most 24 pictures uploaded (by the name drawn, suffix included) and
frees the one drawn longest ago.

## The collector's field sketches

Every monster has a stand-in sketch in `games/collector/pictures/generated/monsters/`, drawn by the sketch studio:

```sh
SDL_VIDEO_DRIVER=offscreen mist run collector-sketches
```

It builds each monster's figure in an empty place, in the game's inked look against a flat green, saves a 288x288
capture per monster and quits (about 30 seconds for 177). The compendium shows the sketch as a dotted outline before a
monster is seen, its ink lines once seen, and the whole drawing once caught.

A hand drawing goes in `games/collector/pictures/monsters/<definition-id>.png`: 512 px square, facing left, the whole
body, ink and wash, with no background or a plain paper one.
