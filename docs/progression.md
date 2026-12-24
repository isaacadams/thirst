# Campaign and class benchmarks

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

The opening ends at the class choice (`level5`), death or capture (`lost`), or the eight-night or action limit (`limit`). A limit is an unfinished run. Inspect that seed before drawing conclusions about difficulty. The action cap also stops a broken scene or fight that never advances time.

## Reading the results

The summary reports all outcomes. Medians use only campaigns that reached level 5, rounded down. The CSV includes the final level, coordinates, elapsed world turns including sleep, active beats excluding sleep, combat commands and the turns when Bram paid out, claws were bought, grain was reported and Mist unlocked. Zero means the milestone was missed. A night cycle is 600 turns. Three active beats correspond to one simulated second. The bot walks up to two tiles per beat, like the existing playthrough tests. Combat pauses the world clock.

Three columns help diagnose delays. `grain_asked` records the turn the Millers gave the job, `grain_ready` the turn both lamps were checked and `level4_crossings` the number of times the hunter changed floors at level 4. The existing `grain` column records the report to the family.

## Comparing the bloodlines

```sh
./thirst --runs 1 1 hunt easy --classes
./thirst --runs 200 1 compare easy --classes --csv > bloodlines.csv
```

The hunter reads enemy intent, parries affordable specials, changes to true form when possible and spends the counter on a claw. It drains staggered prey immediately. It saves Mist when the strongest prepared claw could already stagger the enemy. The opening CSV now counts successful `parries`.

With `--classes`, each opening that reaches level 5 gives [all twelve bloodlines](../src/app/class_runs.blood) a copy of the same world, random state, health and gear. The bot confirms the class and bloodline, buys all three root skills, hunts for XP and spends its next point on the level 6 evolution. It has another eight night cycles to drain both wights guarding the crypt (`cleared`). The third wight is behind the locked door. No extra items, levels or keys are granted.

The summary counts all outcomes and technique uses. Wight averages include only clears. Use the opening CSV to see losses before selection. Join the two files on route, grade and seed. The class CSV has one row per continuation.

- `start_turn`, `evolved_turn` and `end_turn` are absolute world turns. Zero means the evolution was never learned.
- Commands, parries, techniques, combat Mist uses and damage start counting at class selection. Combat pauses time, so compare command counts for speed in battle. A command includes shifting or fleeing.
- `wight_` columns cover all exchanges with guards, including escape attempts. Damage is measured before recovery. `wight_low_pct` is the lowest percentage of max HP seen during those exchanges, rounded down. Ignore it if `wight_commands` is zero. `siphon_healing` counts actual HP restored by Siphon across the continuation, excluding overhealing, Blood Ward and feeding.

### Parry benchmark on Easy at `b9f7ba8`

With the same 200 odd seeds per route, 594 of 600 reached level 5, with six losses and no timeouts. The previous combat bot reached 592. Seven former losses finished and five former finishers died. The median finish moved from turn 1,839 to 1,840, both on night 4. All 600 reported to Bram and all 200 village campaigns returned the grain. The hunter parried 13,189 times before class selection, then used 69,884 class techniques in 7,128 continuations.

All 31 subsequent losses came at level 5. Of those, 26 ended outside in daylight at (6, 13) and five were on the approach to the crypt at (47, 14). All 7,097 evolutions cleared the guards. To compare combat on equal footing, the averages below use only the 588 openings where **all twelve** bloodlines cleared. Each figure covers both guards together.

| Class | Clears across all starts | Mean commands | Mean damage taken | Mean lowest HP | Damage-free clears |
|---|---:|---:|---:|---:|---:|
| Shade | 2,372 of 2,376 | 9.94 | 2.06 | 97.4% | 84.5% |
| Beast | 2,365 of 2,376 | 9.11 | 20.38 | 81.8% | 0% |
| Noble | 2,360 of 2,376 | 12.07 | 22.06 | 82.7% | 0% |

Reaper averaged 8.07 commands and took no damage in 98.3% of matched clears. Black Hound and White Fang averaged 8.31 commands. Nightfall avoids the answering attack even when a claw only staggers its target. Siphon can heal only missing health, so it has little effect if the Noble starts at full health and counters before the first hit. These are early combat results for one policy. They leave out town influence, later skills, long fights and the old lord.

### Returning to the west hut

On the claws route with seed 311, a deer fled north and stopped on the only approach to the hut. The map avoids occupied cells. The hunter waited five tiles away until the sun rose. The current runner uses Pass to move past a yielding animal or villager on the approach. This can change the route and subsequent random draws from the benchmark above. Reproduce the original results with `b9f7ba8` or see [the combat PR](https://github.com/isaacadams/thirst/pull/15) for the follow-up comparison.

## Earlier benchmarks before Parry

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
