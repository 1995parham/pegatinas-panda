#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.14"
# dependencies = ["telethon>=1.41", "python-socks[asyncio]>=2.4", "qrcode>=8.0", "pillow>=12.0"]
# ///
"""Keep the README and the Telegram pack in step with pack.json.

    ./sync.py                       rewrite the gallery in README.md
    ./sync.py --telegram ACCOUNT    also compare the pack with pack.json
    ./sync.py --telegram ACCOUNT --yes   and add the stickers the pack lacks

pack.json is the source of truth. The script compares each sticker on Telegram
with the entry at the same place in pack.json, by its picture and its emojis.
If any of them differs, or the pack has more stickers than pack.json, it lists
the differences and stops: fix them by hand first. Otherwise it appends the
entries past the pack's end, in order. It never removes or reorders a sticker
on Telegram. ACCOUNT is an ELBoT account name;
ELBOT_LIB must point at the folder that holds ELBoT's topoli_user.py and keys.
"""

import argparse
import asyncio
import json
import os
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
START, END = "<!-- gallery -->", "<!-- /gallery -->"
PER_ROW = 6
# Telegram encodes each sticker again, so pictures are compared by an average
# hash of 16 × 16 bits; the same picture differs by a few bits at most.
HASH_SIDE, HASH_LIMIT = 16, 20


def average_hash(data: bytes | Path) -> list[bool]:
    image = Image.open(BytesIO(data) if isinstance(data, bytes) else data).convert("RGBA")
    flat = Image.new("RGBA", image.size, "white")
    flat.alpha_composite(image)
    pixels = list(flat.convert("L").resize((HASH_SIDE, HASH_SIDE), Image.Resampling.LANCZOS).get_flattened_data())
    mean = sum(pixels) / len(pixels)
    return [p > mean for p in pixels]


def same_emojis(live: list[str], wanted: str) -> bool:
    return all(e in wanted for e in live) and sum(map(len, live)) == len(wanted)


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
    import topoli_user as t
    from telethon.tl.functions.messages import GetStickerSetRequest, UploadMediaRequest
    from telethon.tl.functions.stickers import AddStickerToSetRequest
    from telethon.tl.types import (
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
        have = len(live.documents)
        print(f"{pack['short_name']}: {have} on Telegram, {len(pack['stickers'])} in pack.json")
        emojis: dict[int, list[str]] = {}
        for p in live.packs:
            for doc_id in p.documents:
                emojis.setdefault(doc_id, []).append(p.emoticon)
        drift = []
        for i, doc in enumerate(live.documents):
            got = emojis.get(doc.id, [])
            if i >= len(pack["stickers"]):
                drift.append(f"  {i + 1:02d}: on Telegram ({''.join(got)}) but not in pack.json")
                continue
            s = pack["stickers"][i]
            bits = sum(a != b for a, b in zip(average_hash(await cli.download_media(doc, file=bytes)), average_hash(ROOT / s["file"])))
            if bits > HASH_LIMIT:
                drift.append(f"  {i + 1:02d}: the picture on Telegram is not {s['file']}")
            if not same_emojis(got, s["emoji"]):
                drift.append(f"  {i + 1:02d}: emojis {''.join(got)} on Telegram, {s['emoji']} in pack.json")
        if drift:
            print("the pack differs from pack.json:", *drift, sep="\n")
            sys.exit("fix the differences first; nothing was added")
        missing = pack["stickers"][have:]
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
