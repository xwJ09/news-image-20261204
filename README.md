# news-image-20261204 — The World Today, Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xwJ09/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xwJ09/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A newspaper front page summing up the world's news of **Friday 4 December
2026** — full-day edition, 45 stories, every one verified against a dated
primary source for that day.

## What's on the page

- **3 lead stories, with flat illustrations:** US payrolls fall 6,000 in
  November against +90,000 expected; John Bolton sentenced to six months
  in prison and a $2.25m fine; TSMC pledges another $100bn for the US as
  Trump breaks ground on the fifth Phoenix fab.
- **12 more stories:** Duterte testifies for 11 hours and the defence rests
  with a tentative verdict vote set for 17 Dec, Kyiv's Day of Mourning,
  Yoon's sentence cut to 23 years, the RBI's surprise +50bps hike to 6.0%,
  González's return to Venezuela, Kim's ride home from China, the IRGC
  tanker-mine claims, the Monash IVF breach, Ofgem's wind-sale curbs,
  Kioxia's US listing, Asian markets, and Bitcoin at $52,358.
- **30 more in "ALSO ON FRIDAY"**, including the Wall Street sell-off
  (S&P −1.47%, Nasdaq −2.37%, chips −6.40%), Israel's strike in southern
  Syria, Odermatt's Beaver Creek downhill win, Italy's maiden men's ODI
  victory, the Supreme Court clearing the way for the Army's first
  execution in 65 years, the SEC suing FIDE president Turlov, Canada's
  23,900 new jobs, and OpenAI missing its Q4 revenue target by ~20%.
  Plus a UTC hour-by-hour timeline, a numbers strip, a world map with 12
  numbered pins, region and field counts, epistemic tags on every story
  (CONFIRMED / OFFICIAL / REPORTED / CLAIM / ONGOING / PENDING) with a
  legend, and a **DATE CHECK** footer naming the earlier-day stories
  deliberately left out (Kyiv Oasis mall strike, Nvidia hearing, Bitcoin's
  −14% crash, the Gaza ISF announcement, Buffett's death on 1 Dec, and
  more — all 3 Dec or earlier).

## How it is built

`draw_image.py` draws `entry.png` (1024×1024, Pillow) from the verified
fact lists in `../news-image-20261204-notes.md` (morning edition) and
`../news-image-20261204-v2-notes.md` (full-day additions). `main.py` (Python 3.13
standard library only) copies `entry.png` to `/output/entry.png`,
honouring `MAKEFUN_OUTPUT_DIR`. The draw is deterministic: two runs
produce byte-identical output.

## Verify

```sh
python3 draw_image.py            # regenerates entry.png
sha256sum entry.png               # run twice, same hash
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies entry.png to out/entry.png
```
