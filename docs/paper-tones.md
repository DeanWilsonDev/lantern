# Paper tones and grain

This guide explains the last layer of an illustrated look: a split-tone grade that moves the finished picture towards
cream, ochre and ink brown, a black point that turns black into ink, and the grain of the paper over everything. The
other layers are `ink-outlines.md` and `inked-shading.md`. For where it sits in a frame, read `renderer.md`.

## What it does

The composite applies the paper tones after the colour grade (`colour-grade.md`) and before the ink outlines, then lays
the grain over the whole picture, ink included (`PaperTones` and `PaperGrain` in `composite.frag`).

- **Split tones.** Each pixel is multiplied by a blend of three colours: `shadows` for dark pixels, `midtones` for middling
  ones and `highlights` for light ones, weighted by how light the pixel looks (the square root of its luma, close to how
  bright it seems). White leaves a range as it is.
- **Black point.** Black is lifted to `blackPoint`, and everything else towards it in proportion, so the darkest parts of the
  picture are brown ink rather than black. Black leaves the picture as it is.
- **Grain.** A fine mottling fixed to the screen, as a sheet of paper is fixed under a drawing: a fine noise and a coarser
  one stretched sideways like paper fibres. Light pixels show it a little more than dark ones, as paper shows through a
  thin wash more than through thick ink. Its size scales with the picture's height, so it looks the same at any
  resolution. `grain` is its strength, 0 (none) to 1.

The defaults (white tones, a black black point, no grain) change nothing. `SetColorGrade` leaves the paper tones alone, so
a game can change an area's grade without losing them.

For a sepia plate, use buff shadows, ochre middles, cream highlights and a dark brown black point, as in the example
below. The collector, drawn in black ink, keeps the tones neutral with the faintest cream in the highlights
(`"FFFFFF", "FFFFFF", "FFFCF5", "000000", 0.5`), so only the grain says paper.

## Turning it on

From Nyx:

```nyx
// Buff shadows, ochre middles, cream highlights, a dark brown black point and half-strength grain.
lantern:::graphics:::SetPaperTones("F0D1B3", "FFEACB", "FFF8E8", "070402", 0.5f);
```

The colours are `"RRGGBB"` in linear light, the same as the colour grade's tint. From Nox, set
`RenderWorld.post.paperTones` (`PaperTones` in `RenderWorld.nox`).

## Cost

A few ALU ops per pixel in the composite, and eight hash lookups for the grain when it is on. `CompositeUniforms` grows by
four vec4s to 576 bytes.

## Tests

- `paper-tones-tint-lift-and-grain-the-picture` checks that the defaults leave black black, that the black point lifts it,
  that the highlights' colour tints white, and that grain mottles a flat picture.
- `the-illustrated-look-matches-its-screenshot` compares a small yard with all four layers on against a reference.
