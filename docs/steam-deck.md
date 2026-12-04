# Playing on a Steam Deck

A Lantern game runs on a Steam Deck as a folder copied from a Linux build: no Mist, Nox or compiler on the Deck.

## Build the folder

On a Linux machine (or a cloud session) with the tools from [Running Lantern](running.md):

```sh
mist install
mist run package-collector-deck
```

That writes `engine/build/linux-bundle/collector-linux-x86_64/` and `collector-linux-x86_64.tar.gz` beside it. For
another game, `engine/tools/package-linux-bundle.sh games/<game> <output-folder> [NAME=value...]`, where each
`NAME=value` is a setting the launcher sets unless it is already set.

The folder holds:

| File | What it is |
| --- | --- |
| `lantern` | The engine with the game's data and compiled shaders inside, as `mist run package` makes it. |
| `lib/` | The libraries `lantern` loads: SDL3, SDL3_ttf, `liblantern-native.so`, `libstdc++` and `libgcc_s`. |
| `collector.sh` | The launcher. It puts `lib/` first on the library path, keeps saves in `~/.local/share/lantern/collector/saves/`, sets `COLLECTOR_PACK=german` and `LANTERN_WINDOW_SIZE=1280x800` (the Deck's screen), and starts `lantern`. |
| `README.md` | These steps, for whoever gets the folder. |

glibc isn't in `lib/`: the game uses the machine's own. The bundle script prints the newest glibc version it needs
(GLIBC_2.38 for a build made on Ubuntu 24.04), so the machine running it needs that glibc or newer. SteamOS 3.8 has
glibc 2.41; `ldd --version` prints the version. Building on an older distribution lowers the need. SDL loads Wayland, X11, audio
and Vulkan from the machine when it starts, which every SteamOS has.

## Copy it to the Deck

1. Switch to Desktop Mode: hold the power button, then choose Switch to Desktop.
2. Copy `collector-linux-x86_64.tar.gz` to the Deck (a USB stick, KDE Connect, or a download) and extract it, for
   example into `~/Games/`: right-click it in Dolphin, then Extract, Extract archive here.
3. Open Steam, choose Games, then Add a Non-Steam Game to My Library. Choose Browse, set the file type to All Files, pick
   `~/Games/collector-linux-x86_64/collector.sh`, and add it.
4. Return to Gaming Mode. The game is in the library under Non-Steam, and plays with the Deck's controls: the hints show
   the controller's buttons as soon as one is pressed.

To check it from Desktop Mode first, run `~/Games/collector-linux-x86_64/collector.sh` in Konsole; its log goes to the
terminal.
Started that way, outside Steam, the Deck's controls go through Steam's desktop layout, which sends the D-pad and the
left stick as arrow keys: the game walks and moves through menus with them, but the hints show keys. Started from Steam
(Gaming Mode, or Play in the Steam library in Desktop Mode), the game gets a gamepad and shows the Deck's buttons.

## Updating

Extract a newer archive over the old folder. Saves live outside it, so they carry over. Each build unpacks its data into
its own folder under `~/.cache/lantern/`; older ones can be deleted.
