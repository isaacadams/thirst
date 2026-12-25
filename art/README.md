# Art

Every picture of the world comes from the sheets in this folder. `sheets.txt` says what is where on them, and a tool cuts them up for the game:

```sh
blood run --release tools/sheets.blood
```

It writes `src/draw/sheets.blood`. Don't edit that by hand. After changing the art, commit the source PNGs, the manifest and the regenerated file together.

## The current Sprite Studio set

| Source | Contents |
|---|---|
| `blood-moon.png` and `thirst.png` | Title panorama adapted from the owner's river scene and a transparent wordmark. The menu draws the lettering separately to keep the moon round across window sizes. |
| `village-ground.png` | Grass, paths, moving water, cave, rock, boards, flagstones, carpet, six shingle colors and modular timber and crypt fronts |
| `village-props.png` | Four trees, lit and unlit lamps, torch, pillar, open and closed chest, coffin, flowers and grave |
| `terrain.png` | Original edge patches, signs, household and rule markers, furnishings and market props. The old art in the other cells is inactive |
| `heroes/` | The shared starter, four human guises and twelve lines in three ranks each |
| `village/` | Walkers and conversation portraits for Edda, Tomas, Bram, Ilse and the peddler |
| `vesper/` | Standing views and dialogue portraits for Vesna, Orrin, Solenne and Rook |
| `foes/` | Wick, Wisp and Briar variants of rats and deer, Moon Wolf, Briar Bear, hunter, ghoul, rival, priest, wight and old lord |

The one-person and one-animal files are transparent PNGs. The art comes from the companion Sprite Studio collection, including new AI-generated terrain, props, wolf, bear, wight, Moon Moth, Raven and Reaper art. The game has no runtime dependency on Studio. To refresh the companion library, run its importer against this checkout as described in its `tools/README.md`. Under Tiles, **In game** includes reachable placements and conditional states. **Unused** includes older sheets, studies and variants the current map never requests.

## Check the art in game

Run `blood run --release -- --scenario motion` or choose **Motion Room** in the browser. Use Left and Right to browse, Up and Down to change rank, T to compare forms, M to switch to foes and Tab to check facings. Enter restarts the attack. See the [practice list](../README.md#practice-a-scene) for the full set.

| Start | Inspect |
|---|---|
| `night1` | The waking pose, moving stone, catacomb walls and first rat |
| `village` and `houses` | Walk cycles, roofs, lighting and the pledge banner over the correct door |
| `classes` | All twelve bloodlines, their three ranks and the four human appearances |
| `tithe` | Southwest chest, memory panel and Chronicle after pressing P |
| `vesper` | Ferry, settlement, residents and conversation portraits |

The [README recording](../media/demo.mp4) shows actual browser gameplay. Its [GIF](../media/demo.gif) is a shorter cut. Both belong in `media/`. Sprite sheets and their manifest belong in `art/`.

## Swapping in painted terrain

1. Find the relevant sheet in `sheets.txt`. Preserve its grid and keep the cells square.
2. Save it here as a PNG under the same name.
3. If the background is a flat colour and not see-through, add a line such as `clear FF00FF` above the `sheet` line.
4. The game uses 16 pixels per square. The source sheets can have a higher resolution.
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
| `blood_moon 0 0 40x23 refine` | Refine the palette against the source pixels to preserve close shades in a large illustration |
| `water 0 1 ~6` | Six frames of movement, side by side |
| `path_edge 0 3 patch` | A patch, explained below |

Kinds are picked by place, so the same square always looks the same. Every name in the list is used by `src/draw/scene.blood`, so keep them all. A new name becomes a piece the code can draw, such as `WELL_TILE` for `well`.

### Patches

Edges are patches of 4 squares by 4 that can cover any shape.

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

An edge patch is drawn over the ground, so its middle is see-through. Each roof repeats one solid shingle tile. The renderer shades the sides and eaves.

## People

The current set has 60 walk sheets and 55 combat sheets. Each walk sheet contains nine cells, each combat sheet contains three. The set includes AI-generated poses based on the existing Studio designs. Use **Animated** in Sprite Studio to inspect a frame or play its sequence. **Add clip** selects the whole available sheet.

Walk from stand to step A, back to stand, then step B. Left mirrors the right profile. The two passes reuse mirrored feet or mirrored strides on front and back views. The 36 class evolutions, four human guises and fledgling have their own sheets. Edda, Tomas, Bram, Ilse, the peddler and every encounter have walk sheets too. Stationary Vesper speakers retain three standing facings.

Attacks go from idle to windup to strike and then through windup to idle. All three poses share a baseline and fit the same bounds in combat. The timer holds the strike on impact. Keep weapons and effects inside the cell.

Wildlife walk slots begin at `QUARRY_WALK` and advance by nine. The order is Wick Rat, Wisp Rat, Briar Rat, Briar Deer, Wick Deer, Wisp Deer, Briar Bear and Moon Wolf.

People and monsters each get their own picture. The default layout has three poses side by side. Keep poses at the same scale and on the same baseline, with space between them.

| Line | What the picture holds |
|---|---|
| `walk hunter_walk.png HUNTER_WALK` | Three across: standing, a step, the other step. Three down: facing us, facing right, from behind |
| `fight hunter.png HUNTER` | Three across for idle, windup and strike. Foes face left, and you face right |

Add any of these to the end of a line:

- `+9` picks who it's for, where a name covers several.
- A number is the height in pixels. Without it, a walker is one and a half squares tall and a fighter is 176 pixels. Fighters scale down to fit the space between the HUD and the battle log.
- `still` uses one column. Supply front, right and back in three rows for walking, or a single pose for battle. The renderer adds a small lift for steps and breathing.
- `single` uses one image for all walking directions. Leftward movement mirrors the figure.
- `flip` turns the pictures to face the other way.
- `glow F0F000` makes everything near that colour shine in the dark.

| Who | On the map | In a fight |
|---|---|---|
| Rival vampire, hunter, ghoul, priest, wight | `RIVAL_WALK`, `HUNTER_WALK`, `GHOUL_WALK`, `PRIEST_WALK`, `WIGHT_WALK` | `RIVAL`, `HUNTER`, `GHOUL`, `PRIEST`, `WIGHT` |
| The old lord | `SIRE_WALK` | `SIRE` |
| Rat, deer, wolf, bear | `QUARRY_WALK` in `foes/` | `RAT`, `DEER`, `WOLF`, `BEAR` |
| Edda, Tomas, Bram, Ilse | `FOUNDERS_WALK` at +0, +9, +18, +27 | Dialogue uses `PORTRAIT` at +0, +6, +12, +18 |
| The peddler | `PEDDLER` | Shop uses `PORTRAIT +24` |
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
| **Human** | One look, the same for everyone | A permanent, subtle change shared by all four lines of the chosen class |
| **True form** | One basic form, the same for everyone | Three evolutions for each bloodline |

Lamplighter, Black Hound and Ruby retain their original slots. For the other nine lines, use `BRANCH_WALK` and `BRANCH_HERO`. Each line starts 100 slots after the previous one, ordered Moon Moth, Raven, Reaper, Bloodmane, White Fang, Ironjaw, Briar Rose, Eclipse and Puppeteer. Ranks advance by 9 map slots or 3 combat slots. Left uses the mirrored right profile.

Vesper residents use `VESPER_WALK` in steps of 9 and `VESPER_PORTRAIT` in steps of 6 in the order shown above. Extra coats use `WISP_RAT`, `BRIAR_RAT`, `WICK_DEER` and `BRIAR_DEER` for fights, with matching lowercase pieces for fading husks.

That makes 4 human looks and 37 true forms. Each needs a `walk` picture and a `fight` picture. Decayed versions are optional: a decayed look nobody has painted keeps the old picture, or uses the clean one if there is no old one.

The basic true form uses `heroes/fledgling.png` and `heroes/fledgling-walk.png`. Physical decay is paused by `DECAY_FORMS` in `src/rules/depravity.blood`.

A true form on the map should be taller than a person, so give it a height, such as `walk umbra_walk.png SHADE_WALK +18 48`.

For the human looks, attach the first one when asking for the other three, and ask for the same person with small changes only.

## Placeholders

These use a picture made for something else, until they get their own:

| What | Shows now |
|---|---|
| Other villagers and descendants | The existing age and family variants |
| The stone that seals your grave | The crypt's door (`crypt_front`, the fourth kind) |

## Asking for the art

Attach `terrain.png` with this:

> Repaint this sprite sheet as detailed pixel art for a gothic vampire RPG seen from above at a slight angle, like a 16-bit JRPG. Keep the exact layout: a grid of 16 by 26 equal squares, with every item in the same square and at the same size. Draw each square at 16 by 16 pixels, scaled up evenly, with hard edges and no blur. Light comes from the top left. Paint it as if by day, because the game adds night itself. Empty squares and everything around an item must be flat pure magenta (#FF00FF), with no shadows or glow on it. The ground squares in the top three rows must tile with no visible seams. No text, no grid lines.

For someone in a fight:

> Pixel art sprite sheet of [who], for a gothic vampire RPG. Three full-body poses in a row, evenly spaced and not touching: idle, winding up, and striking. Facing left, all at the same scale, with feet on the same line. About 176 pixels tall, scaled up evenly, with hard edges and no blur. Flat pure magenta (#FF00FF) background, with no shadow, text or grid lines.

For someone on the map:

> Pixel art walking sheet of [who], for a gothic vampire RPG seen from above at a slight angle. Three columns and three rows, evenly spaced and not touching. Columns: standing, left foot forward, right foot forward. Rows: facing us, facing right, facing away. A chunky little figure about 24 pixels tall, scaled up evenly, with hard edges and no blur. Flat pure magenta (#FF00FF) background, with no shadow, text or grid lines.

## Building maps

Maps are layers of letters in `src/rules/map.blood`, all the same size: `GROUND` is what you walk on, `THINGS` stand on it, `FOLK` is who starts there, and `PROPS` are what changes with how you rule. The edges of paths, water and caves are worked out by the game, so a map only says where the path is.
