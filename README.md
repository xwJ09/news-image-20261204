# news-image-20261204 — The World Today, Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xwJ09/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xwJ09/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A newspaper front page summing up the world's news of **Friday 4 December
2026** — morning edition, 36 stories, every one verified against a dated
primary source for that day.

## What's on the page

- **3 lead stories, with flat illustrations:** India's central bank shocks
  with a +50bps rate hike to 6.0%; Edmundo González returns to Venezuela
  after two years in exile; Kim Jong Un rides home at dawn after his first
  state visit to China in 44 years.
- **12 more stories:** Duterte's impeachment testimony, Kyiv's Day of
  Mourning, Yoon's sentence cut to 23 years, Trump at TSMC Arizona, the
  IRGC tanker-mine claims, the Monash IVF breach, Ofgem's wind-sale curbs,
  Kioxia's US listing, Asian markets, Bitcoin at $52,358, Bolton's
  sentencing, and US payrolls.
- **21 more in "ALSO ON FRIDAY"**, a UTC hour-by-hour timeline, a
  six-figure numbers strip, a world map with 12 numbered pins, region and
  field counts, epistemic tags on every story (CONFIRMED / OFFICIAL /
  REPORTED / CLAIM / ONGOING / PENDING) with a legend, and a **DATE CHECK**
  footer naming the earlier-day stories deliberately left out (Kyiv Oasis
  mall strike, Nvidia hearing, Bitcoin's −14% crash, the Gaza ISF
  announcement, and more — all 3 Dec or earlier).

## How it is built

`draw_image.py` draws `entry.png` (1024×1024, Pillow) from the verified
fact list in `../news-image-20261204-notes.md`. `main.py` (Python 3.13
standard library only) copies `entry.png` to `/output/entry.png`,
honouring `MAKEFUN_OUTPUT_DIR`. The draw is deterministic: two runs
produce byte-identical output.

## Verify

```sh
python3 draw_image.py            # regenerates entry.png
sha256sum entry.png               # run twice, same hash
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies entry.png to out/entry.png
```
