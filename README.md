# Thirst

A pixel-art vampire RPG that runs in your browser or your terminal, written in [Blood](https://github.com/anomalyco/blood).

**[Play the published game](https://isaacadams.github.io/thirst/)** · [First three nights](#your-first-three-nights) · [Controls](#controls) · [Practice](#practice-a-scene) · [Development](#development)

GitHub Pages follows `main`. To play changes from a pull request before it merges, [build the browser game locally](#browser-demo) from that branch.

[![Thirst gameplay from the sealed grave to Karsby and the bloodline choice](media/demo.gif)](media/demo.mp4)

*[Watch the full recording](media/demo.mp4). Captured in the browser using isolated practice scenes. The GIF shows highlights.*

You wake under stone with no name and a terrible thirst. Hunt rats until you can hunt wolves. Find out what you are, and who sleeps in the crypt above the village. Hide among people, grow into something that can't be hidden, and take the town from the old lord who forgot he owned it.

## Your first three nights

| Night | Where to start | What to look for |
|---|---|---|
| 1 · Identity | Pull the ring, stagger the rat and drain it. Climb to Karsby. | Press **M** above ground and select Bram Digger. Follow his prompts to change form. He asks for three rats near the west hut. |
| 2 · Survival | Report back to Bram for your pay and shelter with the Diggers. | Inspect the west hut bed for a discount on claws or leather. Find the peddler down the hut ladder. Sleep before dawn. |
| 3 · Ambition | Ask a family about ruling its house. | Compare terms before committing. At level 3, Bram can also offer a second hunt in the catacombs. |

These are suggested goals. Unfinished work carries over. **Tab** opens the Night Guide, **N** shows the checklist and **G** shows who gave you a quest, where to go and how to report back.

| [Character](media/moonlit/character.png) | [Village](media/moonlit/households.png) | [Chronicle](media/moonlit/past.png) |
|---|---|---|
| ![Compare forms in Moonrise](media/moonlit/character.png) | ![Inspect a household](media/moonlit/households.png) | ![Revisit a memory in the Grimoire](media/moonlit/past.png) |
| **C** You · **K** Skills | **O** Town · **L** Folk | **J** Journal · **P** Past |

## Features

- **An opening that teaches you as you play.** You wake sealed in a grave that only opens from the inside, and something has heard you.
- **[The streets of Karsby](docs/karsby.md).** Follow the windmill sails to the Millers, the hanging dyes to the Weavers, the chapel spire to Bram and the firelight to the Smiths. Face a flower box and press Interact for a glimpse of life behind that window.
- **A real climb.** Start as a weak fledgling who has to fight for a rat, and work up through wolves, ghouls, a bear, rival vampires and an ancient lord's dead guards. Hunt the woods empty and they stay that way for a while.
- **Time makes you stronger.** Each year awake raises the level you can reach. Stay away too long without feeding and you come back stiff.
- **A past to find.** Memories return as you grow. Find three clues to learn the lord's name and read the oldest grave in the northeast for his servant's key. The eastern crypt requires both, even in mist.
- **Two forms.** As a human you blend in, but you're weak. Meet Bram near the ladder in the village square to unlock true form on the first night. It burns blood. Strangers flee and tell the town. Bram and households that trust you keep your secret.
- **Three classes, twelve bloodlines.** Everyone starts as the same fledgling. At level 5, compare the three evolutions and eight skills of each line before you commit. Your class makes a small permanent change to your human appearance.
- **A living hunting ground.** Track Wick, Briar and Wisp animals through the village, thickets and tunnels. Watch for amber at the edge of detection, mint when prey bolts and red when it gives chase. The gold mark on an enemy's health gauge shows when you can drain it.
- **The Book of Blood.** Face someone and open the book to follow their family, read the history of their house and see what holds them back from devotion.
- **Vesper and the Red Tithe.** After defeating the old lord, take Orrin's ferry. Meet Vesna, Solenne and Rook, uncover the ledger and decide who pays. Karsby's clock pauses during the crossing and your visit.
- **A town to rule.** Take each family by loyalty, fear, mind control or by turning them. Give them jobs, collect coins and blood every night, and stop the raids. The streets change with how you do it, from a lantern market to boarded windows. Push a family too far and it plots against you: find out in time and you can hear them out, punish them or fight.
- **A town that notices.** Do a family's favour and their home is yours to sleep in. Get caught trespassing and you have seconds to silence the witness.
- **You outlive everyone.** The town ages by the real calendar, even while the game is closed: eight hours is a year. People marry, have children, grow old and die, and they remember what you said to them.
- **Bloodline powers.** Something sleeps in a few families' blood and wakes in their descendants. Feed too early and it's gone. The longer you wait, the stronger it is.
- **Depravity and devotion.** Feeding on the unwilling still counts against devotion. Physical decay and its effects are paused. Saves keep your history.
- **Suspicion.** They can't catch a vampire who's awake, so they hang garlic, hire hunters, bless the streets, and come for you while you sleep.
- **A journal.** Review past events in your journal (J). Each entry shows when it happened. Story scenes wait for input. P revisits memories, clues and the old map.
- **Day and night.** Hunt after dark. By day, sleep in a coffin or fight ghouls in the catacombs.
- **Two places to shop.** The peddler below sells permanent combat upgrades and blood vials. When loyalty is the dominant rule across at least two houses, visit the night market after dusk for healing, a full blood refill, a feast that lowers unrest, or cheaper travel gear and alibis. Inspect with the arrows or number keys and buy with Enter.
- **Reading the road.** Enemy labels compare their level with yours. Green `-` means lower, yellow `=` means equal and red `!` means higher. A warning names the direction or destination when a stronger enemy is ahead, including beyond ladders. Equipment and skills still matter.
- **Easy, Hard and Nightmare.** In Nightmare, death erases your save.
- **Automatic saves**, up to 120 frames per second and a built-in video recorder in the terminal version.

## Play in a terminal

Use a truecolor terminal at least 70 columns wide and 22 rows tall. Kitty, Ghostty, WezTerm and foot report key releases for continuous walking. The [browser game](https://isaacadams.github.io/thirst/) displays the full pixel art.

[Install Blood 0.0.20](https://github.com/anomalyco/blood/blob/v0.0.20/README.md#get-started), the version used by [CI](.github/workflows/demo.yml). Then build the game.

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
| `--dev` | Open the interactive practice selector. Use I to switch scenes at any time. |
| `--list-scenarios` | List playable practice starts |
| `--scenario NAME` | Start a fresh practice session without reading or writing campaign saves |

## Practice a scene

From a checkout with dependencies installed, run any of these commands.

```sh
blood run --release -- --dev
blood run --release -- --list-scenarios
blood run --release -- --scenario bram
blood run --release -- --scenario tithe
```

For quick retries, build once and use `./thirst --scenario mist`. Each command starts an interactive game. Press I to restart or jump to another scene in the terminal. The browser's **Practice · no saves** menu and `?demo=NAME` use the same setups in [scenarios.blood](src/app/scenarios.blood). Practice cannot replace or erase a campaign, including on death or quit.

| Name | Try this |
|---|---|
| `night1` | Wake in the sealed grave. Watch the fledgling rise or press Enter to skip to the first memory. Follow the ring, rat and ladder to Bram. |
| `steps` | Start just after the first rat. Go down, then right to the square ladder. Climb up, open M and click Bram's name. |
| `bram` | Answer Bram. Press T to reveal your fangs. Watch Wren and the villagers. Wait for the prompt, then press T again to see Bram wave everyone back and hear his request. |
| `favour` | Return from the rat hunt. Speak to Bram to collect your pay and unlock the other families’ requests. |
| `miller` | Start with Edda. Inspect the two marked lamps north of the pool, then report what you found. |
| `weaver` | Hear Tomas out. Look for the locket in the far eastern chest below town. |
| `digger` | Take Bram's second job at level 3 and lay four ghouls to rest. |
| `smith` | Hear Ilse's account and hunt the vampire in the eastern graveyard. |
| `protection` | Answer Edda's request. Accept and check G, decline, or press Esc to decide later. |
| `tithe` | Open the chest in the southwest catacombs with Enter. Read A Tithe in Blood and awaken Blood Echo. Press P, then Enter, to explore the memory threads. |
| `shade` | Parry the wight with 6, then use 1 for Nightfall and dodge its reply. |
| `beast` | Parry with 6 and land Mangle with 1. Try casting Mist before Mangle. |
| `noble` | Parry with 6 and use Siphon with 1 to recover HP. |
| `dawn` | Wait two seconds for first light. Press M, then Enter to walk to the west hut. Press Enter by the bed to sleep. |
| `daylight` | Caught in the sun near the square? Press M and choose the ladder to slip into the catacombs. |
| `night2` | Press Enter at the peddler. Use Bram's credit on claws or leather. |
| `night3` | Press Enter and choose Rule Miller House. Compare the terms, then use O for jobs. |
| `mist` | Press X, face right, press Enter, then X again for a free return. |
| `classes` | Compare all twelve forms, preview skills and confirm a line. |
| `crypt` | Face the oldest grave with two clues already found. Press Enter to search. |
| `lord` | Press Enter twice to hear Ambrus, then choose Drain and follow his last memories. |
| `village`, `houses`, `market`, `vesper`, `motion` | Free exploration, pledges, shopping, ferry and animation inspection. |

## Controls

Open **Esc → Controls** from the game or title. Left and Right switch groups. Select an action, press Enter, then press its new key. If another action uses it, the two swap. Backspace cancels capture and R restores defaults. The editor keeps its own navigation keys so you can always recover. Controls are saved separately from your campaigns and shared with practice on the same device.

Tap Ctrl by itself in the browser to cast Mist. It fires on release so browser shortcuts still work. X also works while walking and in terminals that cannot report Ctrl alone. You can change both bindings. The browser alternate is in the Other group.

| Key | What it does |
|---|---|
| Arrows or WASD | Walk; walk into an enemy to fight it, or keep walking into a villager to get past |
| Enter | Feed, talk, open, sleep or shop: whatever you face |
| `t` | Change between your human and true form |
| `x` or tap Ctrl in the browser | From level 4, cross obstacles and shake nearby pursuers for two seconds. The lord and his seal resist mist. |
| `b` | Book of Blood |
| `m` | Map of the current depth. Use Tab to switch between people and reachable shelter. |
| `g` | Quests, progress and directions |
| `v` | After the Sire, travel to Vesper or call the ferry back. Use Enter or E to interact |
| `c` | Character → You. Preview your other form with T or open Details with H. |
| `k` | Character → Skills. Preview abilities before choosing a class, then manage your skill tree. |
| `o` | Village → Town. Inspect a house or give orders. |
| `l` | Village → Folk. Browse the selected family and its history. |
| `j` | Chronicle → Journal. Review events and active quests. |
| `p` | Chronicle → Past. Revisit memories, clues and the old map. Enter opens Threads. |
| `z` | Zoom in or out |
| `r` | Start or stop recording (needs `ffmpeg`) |
| N | First three nights, with live progress and the costs of ruling |
| Tab | Night Guide and your next goal |
| H | How to play |
| Esc | Menu and help |

**Read at your own pace.** Use the labelled Reveal and Continue buttons or press the displayed key. Clicking the scenery or text leaves the screen open. After the first rat, the story leads into three steps. The catacombs are the tunnels below town. The crypt is the old lord’s locked dwelling in the east.

**Find a villager.** After the first rat, First Steps points toward the voices by the square ladder. You can also leave through the west hut. Until you meet Bram, you can explore the village and the upper catacombs. The fledgling balks at stronger enemies' territory and those enemies keep their distance. Gold dots trace the route to the selected person. Your marker is red and the ladders are blue. Press M and click a marker or a name in Walk To. You can also select a name with the arrows and press Enter. You'll walk there one step at a time. Press a movement key to take over. When you arrive, press Enter to talk. If someone is inside a private home, the route stops outside to avoid trespassing.

**Explore the menus.** Click a section at the top or press Tab while a menu is open to cycle through the six views. Esc goes back or closes the menu. The shortcuts above still open each view directly.

- [Character](media/moonlit/character.png) uses the Moonrise layout. Comparing forms on You costs no blood and never transforms you in the world. Open Details for armour, humanity, acquired powers and the clock.
- [Village](media/moonlit/households.png) keeps the same house selected between Town and Folk. Pick a house with Up and Down or click its roof. Left and Right change jobs in Town and move between relatives in Folk. Press B on a person to open their Book of Blood entry.
- [Chronicle](media/moonlit/past.png) uses the Grimoire layout. Click a night or memory on the left page to jump there. Hold Up or Down to scroll, or use Left and Right to turn a page. The red marker and line count track your place. G opens [quests](media/moonlit/quests.png) directly without marking the event log as read.

**Preview abilities.** Open C → Mechanics. Click a card or use arrows or 1–8 to see the ability in action, its cost and what unlocks it. Enter replays the example without spending anything.

**Reading the screen.** In Nocturne, health, blood and XP stay at the top left. The clock, level and current form stay at the top right. Look just above the bottom shortcuts for what to do, recent results and urgent warnings. Town news appears there one story at a time. Press J to read it again. A new quest, memory or level takes center stage. Conversations keep the speaker, reply and actions in one window.

**Compare layouts.** Nocturne is the default. If you previously picked a layout, the game keeps it. Open Esc → HUD and use Left or Right to switch between Classic, Nocturne, Duet, Watchtower, Veil and Grimoire. The browser build also has a `?compare=hud` page showing all five alternatives in the village and on pause. Each link opens a practice game. A layout chosen in the menu is remembered separately from your campaign.

**Village quests.** A new favour appears in the center when you finish talking. It folds into the Quests button. Click it or press G to see your progress, where to hunt or search and who to speak to when you finish. Select a quest with the arrows or click its row. New quests stay marked until you view them. Esc returns to play.

**Bram's bargain.** [Show your true form](media/moonlit/transform.png) and [turn back](media/moonlit/bram-return.png) when prompted. [Bram advances 10 coins](media/moonlit/bram-favour.png) for the rat hunt. Reporting back unlocks the other families’ favours. His second job is optional and asks for four ghouls. Older campaigns already hunting ghouls keep their progress.

**Feeding on villagers.** Draining an adult villager kills them. This requires level 3 and Bram's transformation lesson. You can take a nonlethal sip earlier.

**Recovering your past.** [New memories](media/moonlit/tithe.png) pause play. Once the text appears, press Enter to continue. P opens the [memory index](media/moonlit/past.png) in the Chronicle. It tracks 15 memories separately from the three clues needed to learn the old lord's name. Clues found in older saves appear here too.

**Echoes of Blood.** Press Enter in Past to see how the memories connect. Follow the threads with the arrow keys or click a memory. Dotted lines turn solid when both ends are known. A question mark offers a lead. Enter or Esc returns to your place in the book.

Recover *The First Blood* and *A Tithe in Blood* to awaken **Blood Echo** with any class, even as a fledgling. Face an adult to sense a sleeping or awakened gift before you risk a sip. A sip also lets you hear a memory from their family. Look in the journal for those voices, or revisit the tithe in Threads to reread the awakening.

**Ladders and Mist.** A ladder protects you from ambush on either side. When you step off, cover lasts up to three seconds within two steps. Press Enter to engage deliberately. At level 4, look for gold brackets by the square pool or near the hidden vaults below your grave and north of the southeast ladder. Stand on gold, face along the arrows and cast Mist to land on the diamond. The markers disappear once you take the treasure. X inside either vault always carries you back for free. Each treasure can be collected once.

**At level 5**, use Left and Right to compare [Shade, Beast and Noble](media/moonlit/choice.png). Portraits stay still until you change them. Use Up and Down or tap a small portrait to bring a bloodline forward. Press Enter to see its evolution. Use the same arrows to compare forms, or Tab to compare skills. Esc goes back and remembers your last preview for each class. Enter opens the review. Only confirming there makes your choice permanent. In the browser you can also click or tap portraits, bloodlines and buttons. After confirmation, select a skill to inspect it and use Learn to spend a point.

**Reading a fight.** Watch the warning above the actions. Quick strikes cannot be parried. A wolf’s pounce or a ghoul’s lunge gives you a free parry. Against a heavier foe, weigh the cost of 2 blood against a crushing blow, a healing bite or the priest’s holy fire. Press 6 to block, reflect damage and prepare a riposte. Press 1 to use it, or spend blood on Mist first to dodge again and double the base hit. The preview includes both bonuses. Drain with 2 once the enemy staggers. In the browser you can also click the actions.

**True-form counters.** Learn any skill to unlock the class technique. Parry in either form, then strike in true form. A Shade’s Nightfall dodges the answer. A Beast’s Mangle adds another full blow. A Noble’s Siphon restores 3 HP plus 1 per learned skill. Each skill also adds 1 damage to the technique, across all twelve bloodlines.

**Human or true form?** Meet Bram and follow his prompts to transform and change back. Click the highlighted action or use the key shown on it. Wren screams and the square empties. Bram covers for you this once, so the lesson costs no suspicion. Older saves past the opening retain the ability. Stay human to approach villagers. With at least three blood, press T to move faster and hit harder. This burns blood and risks witnesses. If you start a fight human, you can switch during combat and automatically return to human when it ends. Press C to compare damage.

**Reports and unrest.** A red exclamation mark means a witness is fleeing you. The timer names the next person to report. Changing back stops new sightings. Existing witnesses can still raise town suspicion. Watch for whispers at 25, wards and hunters at 50, a manhunt at 75 and a reckoning at 100. Fear is a way of ruling a house. Each ruled house tracks its own unrest in O. At 70 the family is near revolt.

**Reading the clock.** Character → You → Details shows how far you are through the current eight-hour year. The night count and time to dawn or dusk track play separately. Open Tab for your current objective and upcoming unlocks.

**Beating the sunrise.** Watch the eastern light warm and the shadows stretch. If you're outside with 20 seconds left on the first night, the game pauses. Press M for shelter or Esc to keep exploring. The map puts the nearest reachable refuge first and shows the route. Select a marker or press Enter to walk there. You can interrupt the walk with a direction or Esc. A ladder takes you straight below ground. At a bed or coffin, press Enter to sleep until dusk. The west hut is open to everyone. Family beds require trust.

**Finding villagers.** Try the road outside a family's door at dusk. In free households, adults take turns staying out after supper so you can report a favour without trespassing. Later they head inside to sleep. As the sky pales, adults head to work and children play by the pool. Frightened villagers, vigils and your rule can change those plans.

**The missing grain.** Once Bram introduces you, speak to the Millers. Face the marked lamp northwest of the pool and press Enter. Follow the trail east. G shows your next lead. Older campaigns with an active Miller rat hunt can finish it as before.

**Earning loyalty.** Complete a favour and report back for shelter. Choose **Hear request** when the family asks you to stay. The Diggers ask after the grave watch. Agree to protect them and G will track the hunts. Declining keeps your bed and leaves every route to rule available. Esc postpones your answer. Hunt the family's requested quarry on two separate later nights. If the southwest woods are out of wolves, an eligible wolf hunt brings one back, including on an existing save. You also need 60 humanity and 30 coins to claim loyalty. Press O to track requests. In a conversation, Enter reveals the reply, then continues or leaves as indicated.

**Finding a home.** Press M for the family names on the village map. The location strip identifies the home when you approach the door or step inside. A pledge pans to the family's home as its banner unfurls. When you are crowned, a single additional banner flies over the old lord's crypt. Esc skips the scene and O goes straight to that household.

**Managing a home.** Choose Manage when facing the family, or press O to see the town. Use left and right to change jobs. To replace the current arrangement, face an adult in the family, open Manage and press 4 for Change rule. Esc keeps the current arrangement. If you rule by Fear or Mind Control you can still talk in human form to earn the family's trust, do their hunts and switch to Loyalty. Turning the family into vampires is permanent.

**[The Price of Rule](docs/rule.md).** At dusk an adult in a ruled household may send a petition. Press O, select the marked house and open the letter with Enter. Preview either answer and seal your ruling, or return later with Esc. Try the Millers and Weavers in the market practice scene.

### Terminal saves and recording

Saves live in `$XDG_DATA_HOME/thirst` or `~/.local/share/thirst`. The game keeps an unreadable file as `save-unreadable.json` with a numbered suffix if needed. If it cannot read or back up the file, it stops before starting a new campaign.

With FFmpeg installed, press **R** or launch `./thirst --scenario bram --record` to record an isolated scene. Press **R** to finish. Look in `~/Videos` or your home folder if that directory doesn't exist.

## Development

Start with the [Blood language guide](https://github.com/anomalyco/blood/blob/v0.0.20/docs/guide/README.md), especially [style](https://github.com/anomalyco/blood/blob/v0.0.20/docs/guide/style.md), [ownership](https://github.com/anomalyco/blood/blob/v0.0.20/docs/guide/ownership.md) and [testing](https://github.com/anomalyco/blood/blob/v0.0.20/docs/guide/testing.md). The same references ship with the compiler. See [AGENTS.md](AGENTS.md) for project conventions.

```sh
blood guide list
blood guide style
blood guide ownership
blood pkg fetch
blood check
blood lint
blood test --release
```

For a quick review, run `blood test --release -k "practice"`. Exercise the [practice starts](#practice-a-scene) on a 70 by 22 terminal as well as the browser. After touching saves, check both Continue and restoration from the last shelter.

### Visual regression checks

Install ImageMagick with the `convert` command (`sudo apt install imagemagick` on Ubuntu). From the project root, run `blood run --release -- --visuals`. A built terminal executable also accepts `./thirst --visuals`. The check uses fixed seeds and game ticks without loading a campaign. It renders every practice start, the title, the atlas and six menu pages at two sizes, building interiors, the catacombs, and full village views.

GitHub Actions runs the same check on pull requests and before publishing. Download **visual-review** from the workflow run or open `visual-report/` locally. The `actual` folder holds the current frames. Each image in `changes` shows the reference, current frame and changed pixels in pink, from left to right. A single changed pixel, a missing reference or a skipped scene fails the check. The ordinary release tests also check roof connections and tree placement independently of the reference images.

For an intentional change, inspect the affected frames first. Copy only the reviewed PNGs from `visual-report/actual/` to `tests/visuals/`, rerun the check, and commit those images with the change. New practice scenarios automatically request a reference. Remove a reference only when retiring its scene.

These frames use the same compositor as the browser. Check timing, transitions, browser controls and the saved-campaign picker in a browser as well.

### Fast campaign runs

Build once, then compare the same seeds through the game rules. By default, the runner starts in the sealed grave and stops at the level 5 choice, defeat or eight nights. It never opens a terminal UI, reads a campaign or writes a save.

```sh
blood build --release -o ./thirst
./thirst --runs 100
./thirst --runs 200 1 compare easy --csv > runs.csv
./thirst --runs 1 27 village easy --csv
./thirst --runs 1 27 village easy --classes
./thirst --runs 200 1 compare easy --classes --csv > bloodlines.csv
```

The hunter parries incoming specials and uses its class counter in true form. Add `--classes` to play every earned level 5 choice through all twelve bloodlines. Each starts with the same gear, health, world and random state. The goal is to evolve at level 6 and drain the two wights outside the crypt. Use `--csv` last for the individual results. See [campaign benchmarks](docs/progression.md) for routes, limits and results. Use the browser for input, dialogue, layout and animation checks.

### Code map

| Folder | What's in it |
|---|---|
| `src/rules` | The game itself. It does no drawing and no reading or writing, so the tests can play whole games. Start with `state.blood` (what a saved game holds) and `game.blood` (how a command is played) |
| `src/ui` | Keys, screens and words. `play.blood` runs the game in time, `keys.blood` handles keys, and `screen.blood` draws a frame |
| `src/draw` | Pictures: the world (`scene.blood`), fights (`stage.blood`), and which picture shows you (`looks.blood`). `forms.blood` and `sheets.blood` are generated |
| `src/app` | Where it runs: a terminal (`main.blood`) or a web page (`web.blood`), with saves and videos |
| `tests` | Tests. `playthrough_tests.blood` plays whole games, and `mash_tests.blood` presses random keys |
| `tools` | Scripts, such as the ones that build the browser demo and cut up the art |

To hunt for crashes with a thousand random games:

```sh
blood test --release -k mashing --seeds 1000
```

The world is drawn from the pictures in `art`, cut up by `tools/sheets.blood`. [art/README.md](art/README.md) says how to replace them, and what to ask for. The map is layers of letters in `src/rules/map.blood`.

The large figures in `src/draw/forms.blood` are generated. Change `tools/forms.blood`, then run:

```sh
blood run --release tools/forms.blood
```

Where the game is going is in [VISION.md](VISION.md).

## Browser demo

Click Continue or press Enter at the title. When the browser loses focus the current screen freezes until you return. Esc opens the pause menu.

**Delete a browser campaign.** Go to **All saves**, choose **Delete campaign** for the slot, then confirm **Move to Trash**. This keeps its backup with the campaign. If it was open, the game returns to the title. Under **Trash**, choose **Restore** to bring both back in a free slot. **Delete forever** requires another confirmation. Trash stays in this browser and uses storage until cleared.

Choose **Saved campaigns** on the title screen or **All saves** below the game to compare campaigns by level, night, location, coins and difficulty. **Open slot** continues the campaign. Selecting your active game keeps your place. Expand **Backup for slot** to inspect or export that earlier save. **Restore copy** puts it in a free slot. You can also open the list directly with `?saves=1`.

New game (N) reserves an empty slot only after you pick a difficulty. If all three starting slots are occupied, the browser adds another. **Files → Import** checks a downloaded campaign and opens it in a free slot. **Restore backup** copies the previous save to a separate slot. **Export backup** downloads that save. Nightmare death immediately clears the campaign and its backup.

**If saving fails**, keep the tab open. The browser writes the campaign and its backup together, so a full store leaves both previous versions intact. Free some storage and choose **Files → Retry save**. If another tab changed the campaign, use **Files → Export** to keep this run separately. Check that the file downloaded before choosing **Discard unsaved progress** and confirming. This returns to the title and keeps the saved campaign intact. Import your download to continue in another slot.

**Browser storage.** The published demo at `/thirst/` and a local build served at `/` keep the original slot and Trash keys. Older saves migrate on the next changed save. Previews in other directories keep separate campaigns and Trash. To transfer a run, export it from the original build and import it in the preview. Controls and display settings remain shared within an origin. Use separate origins for independently managed builds, since directory names only prevent accidental overlap.

The [practice starts](#practice-a-scene) are available under **Practice · no saves**. Append `?demo=dawn` to try the shelter map, `?demo=tithe` to check the memory screen or `?demo=motion` to open the Motion Room. The left side loops a walk and the right shows an attack at half speed. Both use the gameplay sheets.

| Key | Motion Room |
|---|---|
| Left or Right | Browse the fledgling and 12 bloodlines, or cycle through 14 foes |
| Up or Down | Change evolution |
| T | Switch between human and true form |
| M | Switch between player and enemy previews |
| Tab | Choose a direction |
| Esc | Resume automatic turns |
| Enter | Restart the strike |

Class practice starts at level 12 to let you inspect late skills. Campaigns unlock the same choice at level 5.

The demo builds the game for WebAssembly. `src/app/web.blood` is its entry point and `web/` is the page. It saves in the browser and can't record videos. To build it, install `clang` and `lld`, version 19 or newer, and run:

```sh
blood run --release tools/web.blood
blood run --release tools/serve.blood
```

Then open http://localhost:8000.

Every change to `main` is tested and published to the [live demo](https://isaacadams.github.io/thirst/) by [a workflow](.github/workflows/demo.yml).

## Credits

Text in recorded videos uses the [Spleen](https://github.com/fcambus/spleen) font by Frederic Cambus, under the BSD 2-Clause license included in `src/draw/font.blood`.
