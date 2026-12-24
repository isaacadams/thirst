# Progression to level 5

Build once with `blood build --release -o ./thirst`. A [run](../src/app/runs.blood) starts a new, unsworn vampire in the sealed grave. It uses the game's pathfinding, commands, combat, Bram lesson and world clock. No rendering, browser, key delays or save files are involved.

```sh
./thirst --runs 10
./thirst --runs 200 1 compare easy --csv > runs.csv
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

The final three columns help diagnose delays. `grain_asked` records the turn the Millers gave the job, `grain_ready` the turn both lamps were checked and `level4_crossings` the number of times the hunter changed floors at level 4. The existing `grain` column records the report to the family.

### Evening visits and hunting

The hunter prefers nearby prey. After unlocking Mist it considers ghouls in the eastern galleries while still avoiding the surface graveyard. Before changing floors to hunt it checks for eligible prey on the other side. When neither floor has a target it heads back to shelter. The village route still waits for an adult outside. Free households now receive visitors at dusk, with one adult taking a turn outside after supper.

When choosing wolves and ghouls, the hunter checks its level, difficulty and remaining health using the same rules as the longer playthrough tests. It avoids enemies it just escaped. If an ambush is above its level, it tries to flee. In true form, it spends blood on Mist when even the strongest normal hit would leave the opponent too healthy to drain.

The same 200 Easy seeds per route (odd seeds 1 through 399) ran with the same eight-night limit and XP rules. Both sets use the full 600 campaigns. Medians refer to finishers.

| Route | Level 5 before → now | Lost before → now | Limit before → now | Median turn before → now |
|---|---:|---:|---:|---:|
| hunt | 178 → 197 | 10 → 3 | 12 → 0 | 3,681 → 1,841 |
| claws | 181 → 200 | 2 → 0 | 17 → 0 | 3,829 → 1,844 |
| village | 190 → 198 | 3 → 2 | 7 → 0 | 3,615 → 1,828 |
| **All** | **549 → 595** | **15 → 5** | **36 → 0** | **3,688 → 1,839** |

The median finish moved from night 7 to night 4. Median level 4 floor changes fell from 1,138 to 4. All 36 previous timeouts reached level 5. All 600 reported to Bram. Miller reports rose from 197 to 200, including seeds 3, 59 and 107. These results measure one automated strategy and include changes to both the hunter and the village.

For comparison, the first version with evening visits and expanded hunting at `3d8a0fc` reached level 5 in 585 campaigns. All 15 losses came during failed escape attempts with single-digit health, 14 against ghouls. After the hunting and combat decisions above, losses fell from 14 to 3 on hunt, stayed at zero on claws and rose from 1 to 2 on village. The five remaining losses occurred before unlocking Mist.

### Original Karsby baseline

The release build ran 100 Easy campaigns per route on odd seeds 1 through 199. All 300 reported back to Bram. Both equipment routes bought claws in all 100 runs. The village route completed the grain investigation in 97. Seeds 3, 59 and 107 missed it.

| Route | Reached level 5 | Lost | Hit limit | Median turn | Median active time | Median combat commands |
|---|---:|---:|---:|---:|---:|---:|
| hunt | 90 | 3 | 7 | 3,711 | 12m 37s | 163 |
| claws | 88 | 2 | 10 | 3,857 | 13m 25s | 147 |
| village | 93 | 2 | 5 | 3,634 | 12m 11s | 142 |

The median finish fell on night 7 for all three routes. Every run that hit the limit had reached level 4. Buying claws reduced the number of combat commands among finishers, but the gear route alone did not reach the class choice sooner. Check the stretch from Mist to class choice before changing XP. These differences describe one decision policy and one seed set.

For context, two scripted browser checks of the merged opening on `910ece0` reached level 5 on nights 4 and 5, about 12m 20s without gear and 14m 08s with discounted claws. Those clocks included input and animation waits and used different movement and hunting decisions. Keep those observations separate from the headless benchmark.

### Why some runs stopped short

Replaying the original 300 campaigns reproduced every result. These follow-up experiments used temporary changes to isolate causes before the hunting and household changes above.

**Level 4.** All 22 unfinished campaigns reached level 5 on night 9 or 10 when given more time. The original bot ignored prey east of column 36. When no target qualified on its floor, it headed for the ladder without checking the other floor. The 22 runs had a median of 1,497 floor changes at level 4 before the cutoff.

Allowing level 4 hunters to target eastern ghouls alone produced the following results. Each batch used 100 odd seeds per route on Easy, with the original eight-night limit, XP, combat and spawns.

| Odd seeds | Hunting rule | Level 5 | Lost | Limit |
|---|---|---:|---:|---:|
| 1–199 | Original | 271 | 7 | 22 |
| 1–199 | Include eastern ghouls | 293 | 7 | 0 |
| 201–399 | Original | 278 | 8 | 14 |
| 201–399 | Include eastern ghouls | 291 | 9 | 0 |

**Missing grain.** A zero in the grain column covers more than a missed hand-in. On seed 3 the bot inspected both lamps by turn 57. The last adult Miller went inside on turn 58. On seeds 59 and 107 both adults were already inside when Bram paid the bot, so it never accepted the job. The bot avoids entering homes without permission. The normal wandering rules let residents go home but prevent them from walking back out through their door.

Two independent experiments each brought the original 97 reports to 100. One let the bot visit indoors. The other kept the cautious bot and sent a Miller outside early in the evening when both adults were indoors after Bram's quest. The second batch already had 100 reports with the original rules.
