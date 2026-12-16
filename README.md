# Pegatinas Panda

_Pegatinas_ is Spanish for stickers. This repository keeps the files of my Telegram sticker pack **Pandabear**, so the pack can be built again on any account. The pack is at <https://t.me/addstickers/PegatinasPanda>, on my second account. It started on my first account as <https://t.me/addstickers/Pandabear29>, and that pack still exists.

## Contents

- `stickers/` holds the 38 stickers, in the order of the pack, as 512 px `.webp` files.
- `pack.json` gives the pack's title and short name, and the emoji of each sticker. It is the source of truth.
- `sync.py` writes the gallery below from `pack.json`, and with `--telegram` adds the stickers the pack on Telegram lacks.

## Build the Pack Again

1. Send `/newpack` to [@Stickers](https://t.me/Stickers) from the account that will own the pack.
2. Give the title, then send each file from `stickers/` as a file, followed by its emoji from `pack.json`.
3. Send `/publish` and choose a new short name. Telegram cannot move a pack between accounts, so the new pack has a new link.

## The Stickers

<!-- gallery -->
<table>
<tr><td align="center"><img src="stickers/01.webp" width="128" alt="🤔"><br>01 🤔</td><td align="center"><img src="stickers/02.webp" width="128" alt="☹"><br>02 ☹</td><td align="center"><img src="stickers/03.webp" width="128" alt="😨"><br>03 😨</td><td align="center"><img src="stickers/04.webp" width="128" alt="😴"><br>04 😴</td><td align="center"><img src="stickers/05.webp" width="128" alt="💧"><br>05 💧</td><td align="center"><img src="stickers/06.webp" width="128" alt="😛"><br>06 😛</td></tr>
<tr><td align="center"><img src="stickers/07.webp" width="128" alt="😍"><br>07 😍</td><td align="center"><img src="stickers/08.webp" width="128" alt="🥋"><br>08 🥋</td><td align="center"><img src="stickers/09.webp" width="128" alt="😌"><br>09 😌</td><td align="center"><img src="stickers/10.webp" width="128" alt="💻"><br>10 💻</td><td align="center"><img src="stickers/11.webp" width="128" alt="😎"><br>11 😎</td><td align="center"><img src="stickers/12.webp" width="128" alt="😎"><br>12 😎</td></tr>
<tr><td align="center"><img src="stickers/13.webp" width="128" alt="😎"><br>13 😎</td><td align="center"><img src="stickers/14.webp" width="128" alt="😎"><br>14 😎</td><td align="center"><img src="stickers/15.webp" width="128" alt="😎"><br>15 😎</td><td align="center"><img src="stickers/16.webp" width="128" alt="😎"><br>16 😎</td><td align="center"><img src="stickers/17.webp" width="128" alt="🤔"><br>17 🤔</td><td align="center"><img src="stickers/18.webp" width="128" alt="🦶"><br>18 🦶</td></tr>
<tr><td align="center"><img src="stickers/19.webp" width="128" alt="🚿"><br>19 🚿</td><td align="center"><img src="stickers/20.webp" width="128" alt="⚖"><br>20 ⚖</td><td align="center"><img src="stickers/21.webp" width="128" alt="🤰"><br>21 🤰</td><td align="center"><img src="stickers/22.webp" width="128" alt="🤤"><br>22 🤤</td><td align="center"><img src="stickers/23.webp" width="128" alt="🔥👨‍🚒🚒"><br>23 🔥👨‍🚒🚒</td><td align="center"><img src="stickers/24.webp" width="128" alt="💻"><br>24 💻</td></tr>
<tr><td align="center"><img src="stickers/25.webp" width="128" alt="😁"><br>25 😁</td><td align="center"><img src="stickers/26.webp" width="128" alt="🤵"><br>26 🤵</td><td align="center"><img src="stickers/27.webp" width="128" alt="🇪🇸"><br>27 🇪🇸</td><td align="center"><img src="stickers/28.webp" width="128" alt="🇦🇪"><br>28 🇦🇪</td><td align="center"><img src="stickers/29.webp" width="128" alt="🫡"><br>29 🫡</td><td align="center"><img src="stickers/30.webp" width="128" alt="🫡"><br>30 🫡</td></tr>
<tr><td align="center"><img src="stickers/31.webp" width="128" alt="🇨🇳"><br>31 🇨🇳</td><td align="center"><img src="stickers/32.webp" width="128" alt="🐻"><br>32 🐻</td><td align="center"><img src="stickers/33.webp" width="128" alt="👚"><br>33 👚</td><td align="center"><img src="stickers/34.webp" width="128" alt="😱"><br>34 😱</td><td align="center"><img src="stickers/35.webp" width="128" alt="😭😢"><br>35 😭😢</td><td align="center"><img src="stickers/36.webp" width="128" alt="🚿"><br>36 🚿</td></tr>
<tr><td align="center"><img src="stickers/37.webp" width="128" alt="👸"><br>37 👸</td><td align="center"><img src="stickers/38.webp" width="128" alt="👮🚓🚔👮‍♀👮‍♂🚨"><br>38 👮🚓🚔👮‍♀👮‍♂🚨</td><td align="center"><img src="stickers/39.webp" width="128" alt="🌸"><br>39 🌸</td><td align="center"><img src="stickers/40.webp" width="128" alt="😭"><br>40 😭</td><td align="center"><img src="stickers/41.webp" width="128" alt="😈"><br>41 😈</td><td align="center"><img src="stickers/42.webp" width="128" alt="😤"><br>42 😤</td></tr>
<tr><td align="center"><img src="stickers/43.webp" width="128" alt="🔑"><br>43 🔑</td><td align="center"><img src="stickers/44.webp" width="128" alt="👺🎭"><br>44 👺🎭</td><td align="center"><img src="stickers/45.webp" width="128" alt="😞😮‍💨😣😩"><br>45 😞😮‍💨😣😩</td></tr>
</table>
<!-- /gallery -->

## Credits

Some stickers are photos of real pandas, and the photos belong to the people who took them. The rest are edited or generated pictures. Nothing here has a licence; ask before you use a picture outside Telegram.
