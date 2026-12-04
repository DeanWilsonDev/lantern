# Ink outlines

This guide explains how the renderer draws ink lines round things, the first layer of an illustrated look, and how a game
turns them on. For where it sits in a frame, read `renderer.md`.

## What it is for

A field guide's plates are drawn in ink first and coloured afterwards: a line round every shape, and a line where a shape
turns a corner. A game built from plain tinted cubes, spheres and cones has no painted textures to carry that look, so the
renderer draws the lines itself. Outlines are off by default; the collector turns them on and the platformer leaves them
off.

## Which lines it draws

An illustrator draws two kinds of line, and the renderer finds both from what the scene pass already left behind.

- **Silhouettes**, where one thing passes in front of another. Found from the depth buffer: a pixel is inked when its
  neighbours are farther away than a flat surface through it would put them, by more than a fraction of its own distance
  (`depthThreshold`, 2% by default).
- **Creases**, where a surface turns a corner, like a cube's edges or the line where a wall meets the ground. Found from
  the surface buffer's normals (`surface-common.glsl`): a pixel is inked when a neighbour at about the same distance faces
  more than `creaseAngle` away (50 degrees by default, a little more than the 45 between the faces of an eight-sided cone,
  so round shapes built from facets don't fill with lines).

Each pixel looks along four lines through it (across, down and the two diagonals), at a neighbour on each side. One over
the distance changes evenly across the screen on any flat surface, so on a flat surface the two neighbours' values average
to this pixel's. A floor seen nearly edge-on changes depth quickly from pixel to pixel, but evenly, so it is never mistaken
for an edge, right up to the horizon. Where the two neighbours are together farther than that, something ends at this pixel
and it is on the near side, so it is inked; on the far side the sum turns the other way. So a figure's outline lies on the
figure, at the figure's weight, and the wall behind it is untouched. Both sides of a crease see each other, so creases are
tested half as far out, which gives them the same width as a silhouette.

## Line weight

Every draw has an ink weight (`DrawItem.inkWeight`, from `MeshRenderer.inkWeight`): 1 is the usual line, 2 twice as wide,
0 no line at all. The ring's radius is the line width times the weight of the pixel being tested, so a figure at weight 2
gets a line twice as heavy as the town round it.

The weight has to reach the composite pass per pixel, and the scene pass has no spare target for it. It travels in the
scene texture's alpha: for an opaque draw the alpha blends nothing, so the lit shader writes the weight there
(`lit-main.glsl`). A translucent material needs its alpha to blend, so it writes its opacity as before, and its pipeline
leaves the alpha already in the target alone (source factor zero, destination factor one), so the weight of what is behind
the glass stays. `MaterialUniforms.flags` carries the weight in `y` and, in `z`, whether a blending pipeline draws the draw.

## Where it is drawn

The composite pass (`composite.frag`, `InkCoverage`) draws the lines last, after tone mapping and the colour grade, so the
ink is the colour it is set to and not graded with the scene. The ink is a linear colour; the default is the cutaway's brown
ink (`docs/cutaway.md`), so the two inks agree. Ink never lightens what is under it: where the scene is darker than the ink,
at night, the line is a darker shade of the scene instead (`min(ink, scene * 0.35)`).

The width is in pixels at 720 pixels high and scales with the picture's height, so the lines look the same at any window
size, and never drop below one pixel. Anti-aliasing (FXAA) runs after the composite and smooths them.

## What it costs

No extra pass. With outlines on, the composite reads the surface buffer and the scene texture beside the depth it already
reads, and makes about 26 texture reads per pixel. The scene pass keeps the surface buffer, which it already writes for
screen-space reflections, instead of throwing it away when reflections are off. With outlines off the composite skips all
of it.

## Using it from a game

```nyx
lantern:::graphics:::SetInkOutlines(true, 1.25f, "120904");
lantern:::world:::SetInkWeight(playerBody, 2.0f);
```

`SetInkOutlines` takes whether to draw them, the width of a weight-1 line in pixels at 720 pixels high, and the ink as
`"RRGGBB"` in linear colour (`"120904"` is the default brown). `SetInkWeight` sets an entity's weight, 0 to 4.

The collector turns them on in `SetTheScene` (`games/collector/main.nyx`) in black ink (`"030303"`), with the cutaway's edge in the same ink (`SetCutawayInk`), and `Figures.Person` and `Figures.Monster` give
every part of a figure weight 2 (`Shapes.InkFrom`), so people and monsters stand out from the town.

The settings a game can't reach from Nyx yet (`depthThreshold`, `creaseAngle`, `strength`) are fields of
`lantern:::renderer:::InkOutlines` on `PostSettings.inkOutlines`.

## Where it lives

| What | Where |
| --- | --- |
| The settings | `InkOutlines` in `engine/src/renderer/RenderWorld.nox` |
| The draw's weight | `DrawItem.inkWeight`, `MeshRenderer.inkWeight` |
| Writing the weight | `lit-main.glsl`, and the translucent blend in `GpuPipelines.nox` |
| Drawing the lines | `InkCoverage` in `engine/shaders/composite.frag`, bound in `RecordComposite` (`GpuPost.nox`) |
| Packing the settings | `PackCompositeUniforms` and `InkOutlinesDrawn` in `engine/src/sdl-facade/renderer/GpuSky.nox` |
| The Nyx functions | `SetInkOutlines` in `GraphicsApi.nox`, `SetInkWeight` in `WorldApi.nox` |
| Tests | `ink-outlines-follow-silhouettes-at-each-draw-s-weight`, `ink-outlines-match-their-screenshot` |
