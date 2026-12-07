# Phone icon atlas: what to draw

The phone now has a look of its own (a dark screen), so its drawings are different from the field guide's ink-on-paper
icons: **flat, white, simple shapes on a transparent background**, like the icons on a real phone. The phone puts its own
colour behind them (a green tile for Messages, an orange tile for Review, and so on), so draw them white only.

Each one is a 128 by 128 square, the shape centred with a little room around it. One atlas sheet is fine, the same as
the last one; I'll slice it. Stand-ins I drew with code are in the game now (`games/lexifera/icons/phone/`), so the
names below are already wired up: a new drawing just replaces the stand-in.

## App tiles (the home screen)

These sit on a coloured square, so they can be a bit bolder than the rest.

| Name | What it shows | Notes |
| --- | --- | --- |
| `app-messages` | a speech bubble | the texting app |
| `app-social` | two people, or a heart, or a camera: something that reads as "social media" | the Social app (feed, friends, photos) |
| `app-review` | a small stack of flash cards | the Review (memory cards) app |

## Small drawings in the apps

| Name | What it shows | Where |
| --- | --- | --- |
| `back` | a left-pointing chevron `<` | top left of every app page |
| `send` | a paper plane | the reply bar in a conversation, on a blue dot |
| `like` | a heart outline | under every post |
| `comment` | a speech bubble outline | under every post |
| `repost` | two arrows chasing each other in a loop | under text posts |
| `share` | an arrow leaving a tray | under every post |
| `feed` | a 2 by 2 grid of squares | the "Your feed" circle in the Social app |
| `photo` | a camera | a photo preview in the chat list ("sent a photo") |
| `right` | a tick | the Review app, after a right answer |
| `wrong` | a cross | the Review app, after a wrong answer |

## Status bar

| Name | What it shows |
| --- | --- |
| `signal` | four rising bars |
| `battery` | a battery, about three quarters full |

## Later (not wired up yet, only if you feel like it)

Apps the phone will probably grow as the home town routine fills out. Draw them only if you want them ready.

| Name | What it shows |
| --- | --- |
| `app-camera` | a camera (photo mode's album) |
| `app-calendar` | a page with a date, for the day planner |
| `app-map` | a folded map with a pin |
| `app-bank` | a coin or a card, for money and rent |
| `app-train` | a train front, for tickets once the move is on |
| `app-notes` | a notepad |
