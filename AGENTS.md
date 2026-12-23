This is a Blood package (`package.blood` + `.blood` files).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
Run `blood check` and `blood test` after edits (both auto-sync disk).

Release build (static, runs on any x86-64 Linux; needs `musl-dev`):
`blood build --target x86_64-unknown-linux-musl -o ./thirst`
