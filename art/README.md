# Art

Every picture of the world comes from the sheets in this folder. `sheets.txt` says what is where on them, and a tool cuts them up for the game:

```sh
blood run --release tools/sheets.blood
```

It writes `src/draw/sheets.blood`. Don't edit that by hand. The sheet here now, `terrain.png`, is a stand-in with the game's old look, drawn by `tools/starter.blood`. Delete that tool once painted art replaces it.

## Swapping in painted terrain

1. Paint over `terrain.png`, keeping everything in its place. Any size works, as long as it has the same shape: 16 squares across and 26 down.
2. Save it here as a PNG under the same name.
3. If the background is a flat colour and not see-through, add a line such as `clear FF00FF` above the `sheet` line.
4. For more detail, change `cell 12` to `cell 16`. That's how many pixels a square gets in the game.
5. Run the tool, then `blood check` and `blood test`.

You don't have to do it all at once. A sheet can hold a single group, such as the roofs: give it its own `sheet` line, move that group's lines under it, and correct their columns and rows.

## The list

One thing to a line. Anything after `#` is a note. Columns and rows count from 0, in squares.

| Line | What it does |
|---|---|
| `cell 16` | Pixels to the side of a square in the game, 8 to 32. Comes first |
| `clear FF00FF` | The background colour to remove, or `clear none`. Goes above the first line that names the file |
| `sheet terrain.png 16 26` | The pieces below are on this picture, which is 16 squares across and 26 down |
| `grass 0 0 x8` | A piece called `grass` at column 0, row 0, and seven more kinds to its right |
| `tree 0 20 2x2` | A piece two squares wide and two tall |
| `water 0 1 ~6` | Six frames of movement, side by side |
| `path_edge 0 3 patch` | A patch, explained below |

Kinds are picked by place, so the same square always looks the same. Every name in the list is used by `src/draw/scene.blood`, so keep them all. A new name becomes a piece the code can draw, such as `WELL_TILE` for `well`.

### Patches

Edges and roofs are patches: 4 squares by 4 that can cover any shape.

```
┌───┬───┬───┐ ┌───┐
│ corner, top │ │top│
├   ┼   ┼   ┤ ├   ┤     The left 3 by 3 is an island: corners, sides and a middle.
│ side, middle│ │mid│     The right column is a strip one square wide.
├   ┼   ┼   ┤ ├   ┤     The bottom row is a strip one square tall.
│ bottom      │ │end│     The bottom right square stands alone.
└───┴───┴───┘ └───┘
┌───────────┐ ┌───┐
│ strip     │ │one│
└───────────┘ └───┘
```

An edge patch is drawn over the ground, so its middle is see-through. A roof is solid.

## People

People and monsters each get their own picture, with three poses side by side. All poses must be the same scale and stand on the same line, and must not touch each other.

| Line | What the picture holds |
|---|---|
| `walk hunter_walk.png HUNTER_WALK` | Three across: standing, a step, the other step. Three down: facing us, facing right, from behind |
| `fight hunter.png HUNTER` | Three across: breathing in, breathing out, striking. Foes face left, and you face right |

Add any of these to the end of a line:

- `+9` picks who it's for, where a name covers several.
- A number is the height in pixels. Without it, a walker is one and a half squares tall and a fighter is 176 pixels. Beyond about 200 a fighter runs off the top of the screen.
- `flip` turns the pictures to face the other way.
- `glow F0F000` makes everything near that colour shine in the dark.

| Who | On the map | In a fight |
|---|---|---|
| Rival vampire, hunter, ghoul, priest, wight | `RIVAL_WALK`, `HUNTER_WALK`, `GHOUL_WALK`, `PRIEST_WALK`, `WIGHT_WALK` | `RIVAL`, `HUNTER`, `GHOUL`, `PRIEST`, `WIGHT` |
| The old lord | No slot yet | `SIRE` |
| Rat, deer, wolf, bear | On `terrain.png` | `RAT`, `DEER`, `WOLF`, `BEAR` |
| The peddler | `PEDDLER` | |
| You, as a human | `CLASS`: `+0` before your bloodline, `+9` Shade, `+18` Beast, `+27` Noble | `HUMAN`: `+0`, `+3`, `+6`, `+9` in the same order |
| You, decayed | `MARKED`, then `RUINED`, numbered the same way | `HUMAN`: add 12, then 24 |
| Your true form before a bloodline | `FLEDGLING_WALK` | `FLEDGLING_HERO` |
| Your true form in a bloodline | `SHADE_WALK`, `BEAST_WALK`, `NOBLE_WALK`: `+0`, `+9`, `+18` for each evolution | `SHADE_HERO`, `BEAST_HERO`, `NOBLE_HERO`: `+0`, `+3`, `+6` for each evolution |
| Your true form, decayed | `LOST_FLEDGLING_WALK`, `LOST_SHADE_WALK` and so on, numbered the same way | `LOST_FLEDGLING_HERO`, `LOST_SHADE_HERO` and so on, numbered the same way |
| Villagers | `VILLAGER`: 24 looks, 9 apart. Four families, each with men then women, each young, grown, then old | |

Give a small animal's fight a height too, such as `fight rat.png RAT 80`, or the rat will be as big as a bear.

Anyone without a picture keeps their old one, so they can arrive in any order.

### The main character

You have two sides, and `src/draw/looks.blood` decides which picture shows each.

| | Before a bloodline | After choosing one |
|---|---|---|
| **Human** | One look, the same for everyone | That look with a subtle touch of the bloodline. It never changes again |
| **True form** | One basic form, the same for everyone | Three evolutions for each bloodline |

That makes 4 human looks and 10 true forms. Each needs a `walk` picture and a `fight` picture. Decayed versions are optional: a decayed look nobody has painted keeps the old picture, or uses the clean one if there is no old one.

The basic true form has no picture at all yet. Its placeholder is the human figure with burning eyes.

A true form on the map should be taller than a person, so give it a height, such as `walk umbra_walk.png SHADE_WALK +18 48`.

For the human looks, attach the first one when asking for the other three, and ask for the same person with small changes only.

## Placeholders

These use a picture made for something else, until they get their own:

| What | Shows now |
|---|---|
| The fledgling's true form | The human figure with burning eyes |
| The stone that seals your grave | The crypt's door (`crypt_front`, the fourth kind) |

## Asking for the art

Attach `terrain.png` with this:

> Repaint this sprite sheet as detailed pixel art for a gothic vampire RPG seen from above at a slight angle, like a 16-bit JRPG. Keep the exact layout: a grid of 16 by 26 equal squares, with every item in the same square and at the same size. Draw each square at 16 by 16 pixels, scaled up evenly, with hard edges and no blur. Light comes from the top left. Paint it as if by day, because the game adds night itself. Empty squares and everything around an item must be flat pure magenta (#FF00FF), with no shadows or glow on it. The ground squares in the top three rows must tile with no visible seams. No text, no grid lines.

For someone in a fight:

> Pixel art sprite sheet of [who], for a gothic vampire RPG. Three full-body poses in a row, evenly spaced and not touching: breathing in, breathing out, and striking. Facing left, all at the same scale, with feet on the same line. About 176 pixels tall, scaled up evenly, with hard edges and no blur. Flat pure magenta (#FF00FF) background, with no shadow, text or grid lines.

For someone on the map:

> Pixel art walking sheet of [who], for a gothic vampire RPG seen from above at a slight angle. Three columns and three rows, evenly spaced and not touching. Columns: standing, left foot forward, right foot forward. Rows: facing us, facing right, facing away. A chunky little figure about 24 pixels tall, scaled up evenly, with hard edges and no blur. Flat pure magenta (#FF00FF) background, with no shadow, text or grid lines.

## Building maps

Maps are layers of letters in `src/rules/map.blood`, all the same size: `GROUND` is what you walk on, `THINGS` stand on it, `FOLK` is who starts there, and `PROPS` are what changes with how you rule. The edges of paths, water and caves are worked out by the game, so a map only says where the path is.
