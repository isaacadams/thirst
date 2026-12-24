# Thirst

A pixel-art vampire RPG that runs in your browser or your terminal, written in [Blood](https://github.com/anomalyco/blood).

**[Play the demo in your browser](https://isaacadams.github.io/thirst/)**, with nothing to install.

[![Thirst gameplay](media/demo.gif)](media/demo.mp4)

*Recorded with the game's own recorder. [Watch the full-quality video](media/demo.mp4).*

You wake under stone with no name and a terrible thirst. Hunt rats until you can hunt wolves. Find out what you are, and who sleeps in the crypt above the village. Hide among people, grow into something that can't be hidden, and take the town from the old lord who forgot he owned it.

## Features

- **A real climb.** Start as a weak human who has to fight for a rat, and work up through wolves, ghouls, a bear, rival vampires and an ancient lord's dead guards. Hunt the woods empty and they stay that way for a while.
- **Time makes you stronger.** Each year awake raises the level you can reach. Stay away too long without feeding and you come back stiff.
- **A past to find.** Memories return as you grow. Clues around town lead to the name that opens the crypt, and to a map of the world beyond.
- **Two forms.** As a human you blend in, but you're weak. Your true form has full power from the first night, and burns blood the whole time. Anyone who sees it runs to tell.
- **Three bloodlines.** Everyone starts as the same fledgling, and chooses at level 3. Shade (stealth and mist), Beast (claws and healing) and Noble (charm and blood magic). Each has its own skill tree, and a true form with three evolutions, the last of them a giant. Your human face changes a little, for good.
- **A town to rule.** Take each family by loyalty, fear, mind control or by turning them. Give them jobs, collect coins and blood every night, and stop the raids. The streets change with how you do it, from a lantern market to boarded windows. Push a family too far and it plots against you: find out in time and you can hear them out, punish them or fight.
- **A town that notices.** Do a family's favour and their home is yours to sleep in. Get caught trespassing and you have seconds to silence the witness.
- **You outlive everyone.** The town ages by the real calendar, even while the game is closed: eight hours is a year. People marry, have children, grow old and die, and they remember what you said to them.
- **Bloodline powers.** Something sleeps in a few families' blood and wakes in their descendants. Feed too early and it's gone. The longer you wait, the stronger it is.
- **Depravity and devotion.** Feeding on the unwilling is quick power, and it rots you into something hideous. Or be worth loving, and someone may offer you their life.
- **Suspicion.** They can't catch a vampire who's awake, so they hang garlic, hire hunters, bless the streets, and come for you while you sleep.
- **A journal.** Big news waits on screen until you've had time to read it, and everything that happens is written down.
- **Day and night.** Hunt after dark. By day, sleep in a coffin or fight ghouls in the catacombs.
- **A shop,** run by a peddler under your hut.
- **Easy, Hard and Nightmare.** In Nightmare, death erases your save.
- **Built-in video recording,** automatic saves, and up to 120 frames per second.

## Play

You need a truecolor terminal of at least 70 by 22 characters.

The browser version is the main one: it shows the picture in full detail and walks the smoothest. In a terminal, pick one that reports when a key is let go, such as Kitty, Ghostty, WezTerm or foot. Others pause after your first step.

[Install Blood](https://github.com/anomalyco/blood#readme), then:

```sh
git clone https://github.com/isaacadams/thirst.git
cd thirst
blood pkg fetch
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
| Arrows or WASD | Walk; walk into an enemy to fight it, or keep walking into a villager to get past |
| Enter | Feed, talk, open, sleep or shop: whatever you face |
| `t` | Change between your human and true form |
| `m` | Turn to mist and pass through walls, from level 4 |
| `c` / `k` / `o` / `j` | Character sheet / skill tree / the town you rule / your journal |
| `l` | The families: who lives, who you remember, and the powers you've gained |
| `p` | Your past: memories, clues and the old map |
| `z` | Zoom in or out |
| `r` | Start or stop recording (needs `ffmpeg`) |
| Esc | Menu and help |

Videos go to `~/Videos`, or your home folder if you don't have one. Your save is in `~/.local/share/thirst`.

## Development

```sh
blood check
blood test
```

The rules live in `game.blood`, `town.blood`, `reign.blood`, `skills.blood`, `age.blood` (what years do to a vampire), `lore.blood` (memories, clues and the old map), `lineage.blood` (families and years), `tales.blood` (their stories), `depravity.blood`, `revolt.blood` (plots and rivals) and `mood.blood` (how the town changes with your rule), and do no drawing, so the tests can play whole games. `scene.blood` draws the world, `effects.blood` what flies through it, `stage.blood` the fights and other big scenes, `looks.blood` picks which picture shows you, and `main.blood` has the screens, keys and main loop.

The world is drawn from the pictures in `art`, cut up by `tools/sheets.blood`. [art/README.md](art/README.md) says how to replace them, and what to ask for. The map is layers of letters in `map.blood`.

The large figures in `forms.blood` are generated. Change `tools/forms.blood`, then run:

```sh
blood run --release tools/forms.blood
```

Where the game is going is in [VISION.md](VISION.md).

### Browser demo

The demo is the same game built for WebAssembly: `web.blood` is its entry point and `web/` is the page. It saves in the browser and can't record videos. To build it, install `clang` and `lld`, version 19 or newer, and run:

```sh
blood run --release tools/web.blood
blood run --release tools/serve.blood
```

Then open http://localhost:8000.

Every change to `main` is tested and published to the [live demo](https://isaacadams.github.io/thirst/) by [a workflow](.github/workflows/demo.yml).

## Credits

Text in recorded videos uses the [Spleen](https://github.com/fcambus/spleen) font by Frederic Cambus, under the BSD 2-Clause license included in `font.blood`.
