# The cutaway

This guide explains how the renderer keeps a character in view when a wall, a roof or a tree stands between them and the
camera, and how a game turns it on. For where it sits in a frame, read `renderer.md`.

## The problem

A camera that looks down at the player from behind and above sees the tops of buildings before it sees the street behind
them. Walk north of a house and the house hides you. Moving the camera would fix one spot and break another, and fading
the whole house out loses the picture. The usual answer in top-down role-playing games is to cut a hole through whatever is
in the way, just round the player, and leave the rest of the scene alone.

## When the hole opens

The hole is only there while something marked actually hides the player. Each frame, once the draws are in the world, the
game host checks three sight lines from the camera: to the focus (the chest), to a point just above the feet and to the
head (`CutawaySightTargets` in `engine/src/renderer/CutawaySight.nox`). Each marked draw's mesh bounds are tested against
them in the mesh's own space, so a turned wall is as tight as an upright one. A draw counts only where a line crosses it
above the floor height and short of the last `stopBeforeFocus` metres, which are the places the cut can't reach either.
A building beside the player, the ground under them, and anything not marked never open the hole.

While a line is blocked, `Cutaway.opening` climbs towards 1; once none is, it falls back to 0. It moves at a steady rate
that takes `fadeSeconds` (0.3 s) end to end, and the shader's strength is the game's strength times `opening` eased with a
smoothstep (`Cutaway.OpenStrength`), so the hole grows open like an iris when the player walks behind a building and
closes the same way when they come out.

## The shape of the hole

The hole is a cone. Its tip is the camera, its axis runs through the *focus* (the player's chest), and its radius at the
focus is a few metres. Because the radius grows with distance from the camera, the hole is a circle of the same size on the
screen whether the wall is right beside the player or halfway to the camera.

For each pixel of a draw that may be cut, the lit shader (`lit-common.glsl`, `CutawayReach`) works out one number, the
*reach*: how far the pixel is from the cone's axis, in units of the cone's radius at that depth.

```text
along    = distance from the camera along the axis
sideways = distance from the axis / (radius * strength * along / distance to the focus)
closing  = 1 + (along - (distance to the focus - stopBeforeFocus)) / (radius / 2)
flooring = 1 + (floorHeight - pixel height) / 0.15
reach    = max(sideways, closing, flooring) + wobble
```

Below 1 the pixel is inside the hole and is thrown away (`discard`), so whatever is behind it shows. `closing` ends the
cone a little before the focus, so a wall the player stands against stays whole, and `flooring` keeps everything below the
floor height, so the ground under the player's feet is never cut even when it is marked. Only draws the game marks are cut
at all: the player and the other characters never are.

`strength` scales the radius, so easing it from 0 to 1 opens the hole like an iris instead of making it pop. The strength
the shader reads is the game's strength times the fade above.

## An edge that looks drawn

A clean circle reads as a computer effect. Lexifera's look is an illustrated field guide, so the hole's edge is drawn
like a cutaway in an illustration (`CutawayEdge`):

- **A ragged outline.** `wobble` is value noise in world space at two scales: a slow one that makes the outline uneven, and
  a fine one that roughens it like a torn edge. Because it is in world space, the outline stays put on the wall as the
  camera moves instead of crawling over it.
- **A pen stroke.** Just outside the hole is an ink line whose thickness follows another noise, thinner and thicker along
  its length. It is anti-aliased over one pixel with `fwidth`.
- **A second stroke.** A fainter line drifts just outside the first and stops in places, the way a hand goes round an
  outline twice.
- **A paper wash and hatching.** Beyond the lines the surface is washed towards the paper colour, keeping its brightness
  so it reads at night as well as by day, with thin diagonal pen lines in screen space. Both fade out over a short band.

The ink and paper colours are settings (`Cutaway.ink`, `Cutaway.paper`, from Nyx `lantern:::camera:::SetCutawayInk(ink, paper)`); the defaults are a brown ink and a cream paper. Lexifera draws it in black ink on near-white paper, to match its ink outlines.

## What it costs

Nothing for draws that aren't marked, and a few dozen ALU operations and some hash lookups for those that are. There is no
extra pass and no extra texture. The lit shader already discards pixels for masked materials, so the hole doesn't lose an
early depth test either. A cut draw still casts its shadow, so the ground in the hole keeps the building's shade.

## Using it from a game

Mark what may be cut, then each frame, after placing the camera, say where the focus is:

```nyx
lantern:::world:::SetCutaway(wall, true);

lantern:::camera:::LookAt(eye, target);
lantern:::camera:::SetCutawayFocus(chest, 2.0f, strength, feet.y + 0.1f);
```

`SetCutawayFocus` takes the focus, the radius at the focus in metres, the strength from 0 (no hole) to 1, and the floor
height. The strength is the most the hole may open: the engine opens it only while a marked draw hides the focus, and
fades it in and out itself. `LookAt` clears the cutaway, because the hole belongs to the camera it was set for: a battle or a cutscene that
places its own camera has none unless it asks. Setting the strength to 0 turns it off, for a photo mode that wants the
scene as it is.

Lexifera marks every piece of an area (`Shapes.Cutaway`, called at the end of `AreaScene.Build`), and its follow
camera sets the focus at the player's chest each frame, with the floor just above their feet, easing the strength open
when the camera arrives in an area (`games/lexifera/world/follow-camera.nyx`).

In Nox, the same settings are `RenderWorld.cutaway` (a `Cutaway`) and `DrawItem.cutaway`. `UpdateCutawayOpening(world,
backend, seconds)` moves the fade; it needs the backend for each mesh's bounds (`RenderBackend.MeshBounds`). A program that
renders a `RenderWorld` without the game host sets `opening` itself (1 for a hole at the game's strength).

## Fading in

A mesh told to fade in (`lantern:::world:::FadeIn(entity, seconds)`, D-640) uses the same edge: it grows in as ragged
patches with the ink line and paper wash round them, as if a cutaway were closing over it, until it is whole. Its shadow
starts halfway. Lexifera fades every chunk of scenery it builds while the player walks.

## Tests

- `engine/tests/renderer/the-cutaway-opens-only-while-something-hides-the-focus`: a marked wall or balcony in front of a
  figure opens the hole; a building beside them, an unmarked wall, the marked floor and a turned wall whose box only
  reaches the line at a corner don't; the hole fades in and out over the fade time.

- `engine/tests/gpu/the-cutaway-opens-an-inked-hole-to-the-focus`: a wall hides a block until the cutaway opens; the wall
  away from the hole stays, an unmarked wall is never cut, the edge is inked and the marked floor isn't cut.
- `engine/tests/screenshots/the-cutaway-matches-its-screenshot` (`references/cutaway.png`): a building cut round a figure
  behind it, beside a building that isn't in the way.
- `engine/tests/engine/a-mesh-faded-in-is-drawn-thinner-until-it-is-whole`: a faded mesh's `appear` grows over the time
  asked, its shadow starts halfway, and a mesh never faded stays whole.
