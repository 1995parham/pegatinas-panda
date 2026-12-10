#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.14"
# dependencies = ["telethon>=1.41", "python-socks[asyncio]>=2.4", "qrcode>=8.0"]
# ///
"""Keep the README and the Telegram pack in step with pack.json.

    ./sync.py                       rewrite the gallery in README.md
    ./sync.py --telegram ACCOUNT    also show which stickers the pack lacks
    ./sync.py --telegram ACCOUNT --yes   and add them to the pack

pack.json is the source of truth. New stickers are only ever appended: the
script adds the entries past the pack's current count, in order, and never
removes or reorders a sticker on Telegram. ACCOUNT is an ELBoT account name;
ELBOT_LIB must point at the folder that holds ELBoT's topoli_user.py and keys.
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START, END = "<!-- gallery -->", "<!-- /gallery -->"
PER_ROW = 6


def gallery(stickers: list[dict]) -> str:
    rows, cells = [], []
    for i, s in enumerate(stickers, 1):
        cells.append(f'<td align="center"><img src="{s["file"]}" width="128" alt="{s["emoji"]}"><br>{i:02d} {s["emoji"]}</td>')
        if len(cells) == PER_ROW:
            rows.append("<tr>" + "".join(cells) + "</tr>")
            cells = []
    if cells:
        rows.append("<tr>" + "".join(cells) + "</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def write_readme(stickers: list[dict]) -> None:
    path = ROOT / "README.md"
    text = path.read_text()
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    path.write_text(f"{head}{START}\n{gallery(stickers)}\n{END}{tail}")
    print(f"README.md: {len(stickers)} stickers in the gallery")


async def sync_telegram(pack: dict, account: str, yes: bool) -> None:
    lib = os.environ.get("ELBOT_LIB")
    if not lib:
        sys.exit("set ELBOT_LIB to the folder that holds topoli_user.py")
    sys.path.insert(0, lib)
    import topoli_user as t  # noqa: PLC0415
    from telethon.tl.functions.messages import GetStickerSetRequest, UploadMediaRequest  # noqa: PLC0415
    from telethon.tl.functions.stickers import AddStickerToSetRequest  # noqa: PLC0415
    from telethon.tl.types import (  # noqa: PLC0415
        DocumentAttributeFilename,
        DocumentAttributeSticker,
        InputDocument,
        InputMediaUploadedDocument,
        InputPeerSelf,
        InputStickerSetEmpty,
        InputStickerSetItem,
        InputStickerSetShortName,
    )

    t.set_account(account)
    cli = t.client(cache="pegatinas-panda")
    await t.gated_connect(cli)
    try:
        ref = InputStickerSetShortName(pack["short_name"])
        live = await cli(GetStickerSetRequest(ref, hash=0))
        have = live.set.count
        missing = pack["stickers"][have:]
        print(f"{pack['short_name']}: {have} on Telegram, {len(pack['stickers'])} in pack.json")
        if have > len(pack["stickers"]):
            sys.exit("the pack has more stickers than pack.json: add them to pack.json first")
        for s in missing:
            print(f"  to add: {s['file']} {s['emoji']}")
        if not missing or not yes:
            if missing:
                print("dry run: pass --yes to add them")
            return
        for s in missing:
            f = await cli.upload_file(str(ROOT / s["file"]))
            media = await cli(
                UploadMediaRequest(
                    InputPeerSelf(),
                    InputMediaUploadedDocument(
                        file=f,
                        mime_type="image/webp",
                        attributes=[
                            DocumentAttributeSticker(alt=s["emoji"], stickerset=InputStickerSetEmpty()),
                            DocumentAttributeFilename(Path(s["file"]).name),
                        ],
                    ),
                )
            )
            d = media.document
            item = InputStickerSetItem(InputDocument(d.id, d.access_hash, d.file_reference), s["emoji"])
            await cli(AddStickerToSetRequest(ref, item))
            print(f"  added: {s['file']}")
    finally:
        await cli.disconnect()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--telegram", metavar="ACCOUNT", help="the ELBoT account that owns the pack")
    parser.add_argument("--yes", action="store_true", help="add the missing stickers, not only list them")
    args = parser.parse_args()
    pack = json.loads((ROOT / "pack.json").read_text())
    for s in pack["stickers"]:
        if not (ROOT / s["file"]).is_file():
            sys.exit(f"pack.json names {s['file']}, which is not there")
    write_readme(pack["stickers"])
    if args.telegram:
        asyncio.run(sync_telegram(pack, args.telegram, args.yes))


if __name__ == "__main__":
    main()
