# CLAUDE.md

This repository keeps the files of Parham's Telegram sticker pack **Pandabear**, published as `PegatinasPanda`. Which account owns the pack, and the pack's history, are in Parham's vault note `Pegatinas Panda`; read it first. The repository is public: never name the accounts here by country, number or handle, only "first account" (the old pack, `Pandabear29`) and "second account" (the owner of `PegatinasPanda`).

## Adding stickers

1. Put each new sticker in `stickers/` as the next number (`39.webp`, `40.webp`, …), a static `.webp` with one side of 512 px and the other 512 px or less. Convert other formats first.
2. Append an entry for each to `pack.json`, in the same order, with its emoji. Never reorder or remove an entry: the pack on Telegram only grows.
3. Run `./sync.py` to rewrite the README gallery.
4. Run `ELBOT_LIB=<ELBoT's lib folder> ./sync.py --telegram <owner account>`. It is a dry run: it compares each sticker on Telegram with `pack.json` by picture and emojis, and lists the stickers the pack lacks. If it reports a difference, a sticker was added or changed on Telegram directly: ask Parham which version is right, make `pack.json` and the pack agree, and run it again. Show the list to Parham, then run it again with `--yes`.
5. Commit and push, then add a dated entry to the vault note.

## Rules

- Telegram cannot move a pack between accounts, and the short name `Pandabear29` stays with the first account. Do not try to rename or move the pack.
- Removing a sticker from the pack, or deleting the pack, needs Parham's explicit request.
- The README's Credits section stays: some stickers are photos taken by other people.
