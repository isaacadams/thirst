# Thirst

A pixel-art vampire RPG that runs in your terminal, written in [Blood](https://github.com/anomalyco/blood).

**[Play the demo in your browser](https://isaacadams.github.io/thirst/)**, with nothing to install.

[![Thirst gameplay](media/demo.gif)](media/demo.mp4)

*Recorded with the game's own recorder. [Watch the full-quality video](media/demo.mp4).*

You wake in a woodcutter's hut, newly turned and very thirsty. Hide among people, grow into something that can't be hidden, and make the village next door yours. Then kill the Sire who made you.

## Features

- **Two forms.** As a human you blend in, but you're weak. Your true form is a monster with full power, and it burns blood the whole time. Anyone who sees it runs to tell.
- **Three bloodlines.** Shade (stealth and mist), Beast (claws and healing) and Noble (charm and blood magic). Each has its own skill tree, and a true form that grows into a giant.
- **A town to rule.** Take each family by loyalty, fear, mind control or by turning them. Give them jobs, collect coins and blood every night, and stop the revolts and raids.
- **A town that notices.** Do a family's favour and their home is yours to sleep in. Get caught trespassing and you have seconds to silence the witness.
- **Suspicion.** They can't catch a vampire who's awake, so they hang garlic, hire hunters, bless the streets, and come for you while you sleep.
- **Day and night.** Hunt after dark. By day, sleep in a coffin or fight ghouls in the catacombs.
- **A shop,** run by a peddler under your hut.
- **Easy, Hard and Nightmare.** In Nightmare, death erases your save.
- **Built-in video recording,** automatic saves, and up to 120 frames per second.

## Play

You need a truecolor terminal of at least 70 by 22 characters.

[Install Blood](https://github.com/anomalyco/blood#readme), then:

```sh
git clone https://github.com/isaacadams/thirst.git
cd thirst
blood build -o ./thirst
./thirst
```

For a static binary that runs on any x86-64 Linux, install `musl-dev` and build with:

```sh
blood build --target x86_64-unknown-linux-musl -o ./thirst
```

| Option | What it does |
|---|---|
| `--record` | Start recording a video right away |
| `--fps N` | Frames drawn per second, 10 to 120 |

## Controls

| Key | What it does |
|---|---|
| Arrows or WASD | Walk; walk into an enemy to fight it |
| Enter | Feed, talk, open, sleep or shop: whatever you face |
| `t` | Change between your human and true form |
| `m` | Turn to mist and pass through walls |
| `c` / `k` / `o` | Character sheet / skill tree / the town you rule |
| `z` | Zoom in or out |
| `r` | Start or stop recording (needs `ffmpeg`) |
| Esc | Menu and help |

Videos go to `~/Videos`, or your home folder if you don't have one. Your save is in `~/.local/share/thirst`.

## Development

```sh
blood check
blood test
```

The rules live in `game.blood`, `town.blood`, `reign.blood` and `skills.blood`, and do no drawing, so the tests can play whole games. `scene.blood` draws the world, `stage.blood` the fights and other big scenes, and `main.blood` has the screens, keys and main loop.

The large figures in `forms.blood` are generated. Change `tools/forms.py`, then run:

```sh
uv run --with pillow --with numpy --with scipy python tools/forms.py
```

Where the game is going is in [VISION.md](VISION.md).

### Browser demo

The demo is the same game built for WebAssembly: `web.blood` is its entry point and `web/` is the page. It saves in the browser and can't record videos. To build it, install `lld` and run:

```sh
web/build.sh
python3 -m http.server -d web/dist
```

The [live demo](https://isaacadams.github.io/thirst/) is the `gh-pages` branch, which holds the contents of `web/dist`.

## Credits

Text in recorded videos uses the [Spleen](https://github.com/fcambus/spleen) font by Frederic Cambus, under the BSD 2-Clause license included in `font.blood`.
