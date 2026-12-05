# Playing on a Steam Deck

A Lantern game runs on a Steam Deck as a folder copied from a Linux build: no Mist, Nox or compiler on the Deck.

## Build the folder

On a Linux machine (or a cloud session) with the tools from [Running Lantern](running.md):

```sh
mist install
mist run package-lexifera-deck
```

That writes Lexifera as `engine/build/linux-bundle/lexifera-linux-x86_64/` and
`lexifera-linux-x86_64.tar.gz` beside it. For another game, `engine/tools/package-linux-bundle.sh games/<game>
<output-folder> [NAME=value...]`, where each `NAME=value` is a setting the launcher sets unless it is already set.

The folder holds:

| File | What it is |
| --- | --- |
| `lantern` | The engine with the game's data and compiled shaders inside, as `mist run package` makes it. |
| `lib/` | The libraries `lantern` loads: SDL3, SDL3_ttf, `liblantern-native.so`, `libstdc++` and `libgcc_s`. |
| `lexifera.sh` | The launcher. It puts `lib/` first on the library path, keeps saves in `~/.local/share/lantern/lexifera/saves/`, sets `LEXIFERA_PACK=german` and `LANTERN_WINDOW_SIZE=1280x800` (the Deck's screen), and starts `lantern`. |
| `README.md` | These steps, for whoever gets the folder. |

glibc isn't in `lib/`: the game uses the machine's own. The bundle script prints the newest glibc version it needs
(GLIBC_2.38 for a build made on Ubuntu 24.04), so the machine running it needs that glibc or newer. SteamOS 3.8 has
glibc 2.41; `ldd --version` prints the version. Building on an older distribution lowers the need. SDL loads Wayland, X11, audio
and Vulkan from the machine when it starts, which every SteamOS has.

## Send a new build from the Mac

`mist run deck` builds Lexifera's folder and copies it onto the Deck in one go. It builds in an x86-64 Ubuntu 24.04
container in Docker Desktop, from the files in your Lantern checkout (uncommitted changes included, `mist.local.json`
links not), then streams the folder over SSH into `~/Games/` on the Deck. Saves stay where they are, and the old unpacked
data in `~/.cache/lantern/` is cleared.

The first run builds the container and every dependency, which takes a while under Rosetta. Later runs reuse them from
the `lantern-steam-deck-home` Docker volume and only build Lantern. `docker volume rm lantern-steam-deck-home` starts
over.

Once, on the Deck in Desktop Mode, in Konsole:

```sh
passwd                            # the deck user has no password until you set one
sudo systemctl enable --now sshd  # start the SSH server, now and after every reboot
```

Once, on the Mac:

```sh
ssh-copy-id deck@steamdeck.local  # so later copies don't ask for the password
```

Then, from the Lantern checkout, with Docker Desktop running and `gh` signed in:

```sh
mist run deck
```

If `ssh-copy-id` fails with "Undefined error: 0", macOS blocked the connection: turn on your terminal app in System
Settings, Privacy & Security, Local Network, and reopen it. If it fails with "Too many authentication failures", the SSH agent offered every key first: run
`ssh-copy-id -o PubkeyAuthentication=no -i ~/.ssh/id_rsa.pub deck@steamdeck.local`, then add a `Host steamdeck.local`
entry to `~/.ssh/config` with `IdentityFile ~/.ssh/id_rsa` and `IdentitiesOnly yes`. If `steamdeck.local` doesn't resolve, use the Deck's IP
address (`ip -4 addr` in Konsole on the Deck) in place of the name.

The Deck has to be awake and on the same network. Settings: `LANTERN_DECK_HOST` (default `deck@steamdeck.local`; use
the Deck's IP address if the name doesn't resolve), `LANTERN_DECK_GAMES_DIRECTORY` (default `Games`, under the Deck's
home), `LANTERN_DECK_SKIP_BUILD=1` (send the last build again) and `LANTERN_GITHUB_TOKEN` (default `gh auth token`).
The token reaches the private repositories from the container through git's environment, so it isn't written into
the volume.

The container installs the ALSA, PulseAudio and PipeWire headers, so its SDL plays sound. A folder built by
`mist run package-lexifera-deck` in a cloud session has no audio driver, because the cloud image lacks them.

## Copy it to the Deck

1. Switch to Desktop Mode: hold the power button, then choose Switch to Desktop.
2. Copy `lexifera-linux-x86_64.tar.gz` to the Deck (a USB stick, KDE Connect, or a download) and extract it, for
   example into `~/Games/`: right-click it in Dolphin, then Extract, Extract archive here.
3. Open Steam, choose Games, then Add a Non-Steam Game to My Library. Choose Browse, set the file type to All Files, pick
   `~/Games/lexifera-linux-x86_64/lexifera.sh`, and add it.
4. Return to Gaming Mode. The game is in the library under Non-Steam, and plays with the Deck's controls: the hints show
   the controller's buttons as soon as one is pressed.

## Controls

| Button | In the world | In menus and dialog |
| --- | --- | --- |
| Left stick or D-pad | Walk | Move between choices |
| B | Talk, read, use (E) | Confirm, continue (Enter) |
| A | Hold to run (Shift) | Back, cancel (Escape) |
| X | Words | |
| Y | Collection | |
| Start | Pause list | |
| L1 / R1 | Field, ride | Field guide tabs |
| L2 / R2 | | Turn a page |

These hold when the game is started from Steam. Started outside Steam, Steam's desktop layout sends A as Enter and B as
Escape instead.

To check it from Desktop Mode first, run `~/Games/lexifera-linux-x86_64/lexifera.sh` in Konsole; its log goes to the
terminal.
Started that way, outside Steam, the Deck's controls go through Steam's desktop layout, which sends the D-pad and the
left stick as arrow keys: the game walks and moves through menus with them, but the hints show keys. Started from Steam
(Gaming Mode, or Play in the Steam library in Desktop Mode), the game gets a gamepad and shows the Deck's buttons.

## From the collector folder to Lexifera

Builds before the game was named Lexifera made `~/Games/collector-linux-x86_64/collector.sh`. The first `mist run deck`
after the rename removes that folder and says so, so a Steam shortcut to `collector.sh` stops working. Once, in Desktop
Mode, open Steam, right-click the old shortcut, choose Manage, then Remove non-Steam game from your library, and add
`~/Games/lexifera-linux-x86_64/lexifera.sh` as in step 3 above. Saves start over: they now live in
`~/.local/share/lantern/lexifera/saves/` as `lexifera-<pack>-<n>.json`, and the old
`~/.local/share/lantern/collector/` folder can be deleted. Copying an archive by hand, delete the old
`collector-linux-x86_64` folder yourself.

## Updating

Extract a newer archive over the old folder. Saves live outside it, so they carry over. Each build unpacks its data into
its own folder under `~/.cache/lantern/`; older ones can be deleted.
