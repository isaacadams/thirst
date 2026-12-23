This is a Blood package (`package.blood` + `.blood` files).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
Run `blood check` and `blood test` after edits (both auto-sync disk).

Release build (static, runs on any x86-64 Linux; needs `musl-dev`):
`blood build --target x86_64-unknown-linux-musl -o ./thirst`

## Always write Blood

Write all code in this repo in Blood, whether it is part of the game, a script, a tool, a generator or a test. Don't add Python, shell, JavaScript or anything else, even for a small helper or because another language has a handy library.

- Put scripts and tools in `tools/`, and run them with `blood run --release tools/NAME.blood`. `tools/forms.blood` is an example.
- If Blood's library lacks something, write that part in Blood.
- The one exception is what a browser can't run without: the page in `web/`. Keep it thin, and put the logic in `web.blood`.
- If something truly can't be done in Blood, ask before using another language.
