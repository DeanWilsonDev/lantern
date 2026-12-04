# Inked shading and pen hatching

This guide explains how the lit shader lays light down in flat bands, warms the shadows and hatches them with pen lines,
the second and third layers of an illustrated look, and how a game turns them on. The first layer is `ink-outlines.md`;
the fourth, the paper tones and grain, is `paper-tones.md`. For where it sits in a frame, read `renderer.md`.

## What it is for

A field guide's plates are painted in a few flat washes over the ink: one for the lit side, one for half light, one for
shade. The shade isn't grey: it's a warm wash of the same ink. The deepest shade is worked over with pen lines. The
renderer copies all three steps in the lit shader, so a scene built from tinted shapes reads as painted, not rendered.
All of it is off by default; the collector turns it on and the platformer leaves it off.

## Bands

Each light's share of a surface (the cosine of the angle it arrives at, times its shadow and, for a local light, its
falloff and cone) is rounded to one of a few bands before it lights the surface (`BandedLight` in `lit-common.glsl`).

- `bands` is how many steps there are from shade to full light, 2 to 8. With 3, a surface is in shade, in a third or two
  thirds light, or fully lit.
- The share is rounded, not floored, so a scene keeps about the brightness it had.
- `softness` is how wide the step between two bands is, as a fraction of a band: 0 is a hard edge, which shimmers as
  things move; the default, 0.08, is a clean line a pixel or two wide.

The sun and every local light are banded separately, so a lamp's pool of light falls into rings. The highlight follows
its light's band too. Ambient and sky light aren't banded: they are the shade the bands are painted over.

## Warm shadows

The light that reaches the unlit side (ambient and sky light) is moved towards `shadowTint` by how deep the shade is, the
share of every light the surface doesn't get. Only the tint's hue counts: the shader divides it by its own brightness, so
shadows keep the brightness they had and only change colour. `shadowWarmth` is how far they move, 0 (grey, as before) to
1. A warm hue (an orange-brown at 0.4) turns green grass in shade olive and white walls buff, a sepia look; the collector
keeps its shadows neutral (warmth 0) and draws its hatching in black ink.

## Pen hatching

Where a surface gets less than half its light, pen lines are drawn across it in `hatchInk` (`PenHatching`), and in the
deepest shade a second set crosses them, fainter. With three bands, the third-lit band is hatched once and full shade is
cross-hatched; the lit bands stay clean.

- The lines are laid on the plane the surface faces most (a wall's run up it, a floor's lie across it), in world space,
  so they stay on the surface as the camera moves instead of swimming over it.
- Each line wobbles a little and thickens and thins along its length, like a pen stroke, at a scale set by the spacing,
  so wider hatching looks the same, only bigger.
- `hatchSpacing` is the distance between lines in metres. Where lines would be closer than about three pixels on screen,
  far away or seen edge-on, they fade to the even tone they would average to instead of shimmering.
- `hatchStrength` is how dark they are, 0 (no hatching) to 1. Like the outlines, the ink never lightens what is under it,
  so hatching still darkens a scene lit only by night.

## Turning it on

From Nyx:

```nyx
// Three bands with soft steps, shadows warmed towards orange-brown.
lantern:::graphics:::SetInkedShading(true, 3, 0.08f, "FF9E5C", 0.4f);
// Pen hatching at half strength, lines 9 cm apart, in brown ink.
lantern:::graphics:::SetPenHatching(0.5f, 0.09f, "120904");
```

`SetPenHatching` only draws when inked shading is on. Colours are `"RRGGBB"` in linear light, as everywhere in the API.
From Nox, set `RenderWorld.inkedShading` (`InkedShading` in `RenderWorld.nox`).

## Cost

All in the lit shader, for every lit pixel: a few ALU ops for the bands and the warm shadows, and for hatching two noise
lookups and a line per set. No extra pass or texture. `LightUniforms` grows by three vec4s to 288 bytes.

## Tests

- `inked-shading-bands-the-light-warms-and-hatches-the-shade` lights a ball from the side and checks that the lit side
  falls into a few flat bands, that a warm tint reaches the shaded side, and that hatching draws lines across it.
- `the-illustrated-look-matches-its-screenshot` compares a small yard with all four layers on against a reference.
