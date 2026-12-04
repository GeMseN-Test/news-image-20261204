# Friday 4 December 2026 in one image — 36 stories, 11 regions

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun](https://make.fun/badge/news-image-20261204/GeMseN-Test/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun](https://make.fun/badge/news-image-20261204/GeMseN-Test/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun](https://make.fun/badge/news-image-20261204/GeMseN-Test/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for [make.fun bounty news-image-20261204](https://make.fun/bounty/news-image-20261204):
"Sum up 4 December's world news in one image".

## The image

A 1024×1024 front page — the "Global Situation Desk" for Friday 4 December 2026:

- **Hero panel:** 3 tankers hit sea mines in the Strait of Hormuz (Iran claim,
  Reuters, unverified) with oil at ~$95.
- **Giant number:** Bitcoin **−9.8%** to ~$52K after the NSA quantum-encryption
  warning, with a cracked padlock pierced by a quantum cube.
- **3 leads:** Kyiv Day of Mourning (13+ killed), Kim Jong Un home from China,
  US November jobs report (~90K, 4.1%).
- **World map:** 21 numbered flashpoints + legend, 11 regions.
- **12 small panels** + **24h UTC seismograph** ribbon (8 spikes at the real
  UTC hours) + **date-check seal**: 6 stories from 3 Dec or earlier excluded.

36 dated stories, every one dated 4 Dec 2026 or first reported 4 Dec
(items that happened 3 Dec are tagged "Reported Dec 4"). Full list with
sources in `stories.json`.

## Files

- `entry.png` — the image (JPEG bytes, 1024×1024, ~332 KB).
- `draw.py` — build-time renderer (Pillow) that draws the image from
  `stories.json`. Run it locally: `python3 draw.py`.
- `stories.json` — the 36 verified stories, leads, map items, timeline, and
  the date-check discard list.
- `main.ts` — the entrypoint (Node 22, stdlib only): copies `entry.png` to
  `/output/entry.png`. Deterministic: two runs write identical bytes.
- `fonts/` — DejaVu Sans (regular + bold), bundled so the renderer is
  self-contained.

## Run locally

```sh
python3 draw.py            # re-render entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # run the entrypoint
```
