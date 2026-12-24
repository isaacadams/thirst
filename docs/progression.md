# Progression to level 5

Build once with `blood build --release -o ./thirst`. A [run](../src/app/runs.blood) starts a new, unsworn vampire in the sealed grave. It uses the game's pathfinding, commands, combat, Bram lesson and world clock. No rendering, browser, key delays or save files are involved.

```sh
./thirst --runs 10
./thirst --runs 100 1 compare easy --csv > runs.csv
./thirst --runs 1 59 village easy --csv
```

Arguments after `--runs` are count per route (1 to 10,000), first odd seed (default 1), route (default `compare`) and difficulty (`easy`, `hard` or `nightmare`, default `easy`). Add `--csv` last for one row per campaign. Seeds advance by two because the game forces the low bit on. Compare the same seeds and build to reproduce a result.

## What the player does

All routes pull the ring, drain the first rat, climb into the square, reveal true form to Bram, turn human and complete his rat hunt. They hunt nearby prey, avoid some dangerous fights and rest at the west hut. The bot knows map coordinates and enemy positions. It does not simulate a new player's search time, reading speed, combat animations or menu choices.

- **hunt** skips gear and other family errands.
- **claws** checks the west hut bed and spends 10 coins on discounted claws below it.
- **village** seeks out the Millers, investigates the lamps and accepts protection when offered. It keeps hunting if everyone is inside and buys the same claws when possible.
- **compare** repeats all three routes for each seed.

The run ends at the class choice (`level5`), death or capture (`lost`), or the eight-night or action limit (`limit`). A limit is an unfinished run. Inspect that seed before drawing conclusions about difficulty. The action cap also stops a broken scene or fight that never advances time.

## Reading the results

The summary reports all outcomes. Medians use only campaigns that reached level 5, rounded down. The CSV includes the final level, coordinates, elapsed world turns including sleep, active beats excluding sleep, combat commands and the turns when Bram paid out, claws were bought, grain was reported and Mist unlocked. Zero means the milestone was missed. A night cycle is 600 turns. Three active beats correspond to one simulated second. The bot walks up to two tiles per beat, like the existing playthrough tests. Combat pauses the world clock.

### Karsby baseline

The release build ran 100 Easy campaigns per route on odd seeds 1 through 199. All 300 reported back to Bram. Both equipment routes bought claws in all 100 runs. The village route completed the grain investigation in 97. Seeds 3, 59 and 107 missed it.

| Route | Reached level 5 | Lost | Hit limit | Median turn | Median active time | Median combat commands |
|---|---:|---:|---:|---:|---:|---:|
| hunt | 90 | 3 | 7 | 3,711 | 12m 37s | 163 |
| claws | 88 | 2 | 10 | 3,857 | 13m 25s | 147 |
| village | 93 | 2 | 5 | 3,634 | 12m 11s | 142 |

The median finish fell on night 7 for all three routes. Every run that hit the limit had reached level 4. Buying claws reduced the number of combat commands among finishers, but the gear route alone did not reach the class choice sooner. Check the stretch from Mist to class choice before changing XP. These differences describe one decision policy and one seed set.

For context, two scripted browser checks of the merged opening on `910ece0` reached level 5 on nights 4 and 5, about 12m 20s without gear and 14m 08s with discounted claws. Those clocks included input and animation waits and used different movement and hunting decisions. Keep those observations separate from the headless benchmark.
