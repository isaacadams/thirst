This is a Blood package (`package.blood` + `.blood` files).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
Run `blood check` and `blood test` after edits (both auto-sync disk).

Release build (static, runs on any x86-64 Linux; needs `musl-dev`):
`blood build --target x86_64-unknown-linux-musl -o ./thirst`

## Testing campaigns

Use headless Blood tests and [seeded runs](docs/progression.md) for progression, quests and combat. Build once with `blood build --release -o ./thirst` and use `./thirst --runs 10` for a quick comparison. Add `--classes` to compare all twelve bloodlines after level 5. Reserve browser playthroughs for browser behaviour, menus, controls, layout and animation timing.

## Reviewing visual changes

Run `blood run --release -- --visuals` for rendering changes. Inspect affected scenes and the comparisons in `visual-report/changes/` before updating individual references. Add a focused test for the underlying mistake when practical. Check new art and animation in context, including what happens as the player walks behind it. See the README for setup and coverage.

## Always write Blood

Write all code in this repo in Blood, whether it is part of the game, a script, a tool, a generator or a test. Don't add Python, shell, JavaScript or anything else, even for a small helper or because another language has a handy library.

- Put scripts and tools in `tools/`, and run them with `blood run --release tools/NAME.blood`. `tools/forms.blood` is an example.
- If Blood's library lacks something, write that part in Blood.
- The one exception is what a browser can't run without: the page in `web/`. Keep it thin, and put the logic in `src/app/web.blood`.
- If something truly can't be done in Blood, ask before using another language.

## Where things go

- `src/rules` never draws, reads or writes. `src/ui` turns keys into commands and state into words. `src/draw` makes pictures. `src/app` starts it all. Tests are in `tests`.
- Everything in `src` and `tests` shares the namespace `thirst`, so moving something to another file changes no code. When a file does two jobs, split it.
- `src/draw/forms.blood` and `src/draw/sheets.blood` are generated. Never edit them.

## Never draw new art

Pictures come from the project's owner. Use what's there, or a placeholder. Give anything new a slot in `src/draw/looks.blood` or `art/sheets.txt`, and list it in `art/README.md`.
