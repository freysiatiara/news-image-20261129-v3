# Sunday 29 November 2026 — The World in One Day

[![Bounty](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/freysiatiara/news-image-20261129-v3/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/freysiatiara/news-image-20261129-v3/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [News Image 29 November 2026 bounty](https://make.fun/bounty/news-image-20261129)
($100, top 50 paid): a one-day newspaper front page covering **46 stories from
10 regions and 18 fields**, every one of them happened or first reported on
Sunday 29 November 2026.

## What it is

A single 1024×1024 front page, drawn from scratch in pure Python stdlib
(`main.py` + `draw.py` — a hand-built 5×7 bitmap font, a tiny canvas, and a
zlib PNG writer; no Pillow, no network, no clock, fully deterministic):

- Giant date headline **Sunday 29 November 2026**, red sub-headline with the
  three top stories, and a six-number stat strip (186 seats · 2 tankers ·
  140 drones · 11 miners · 54.3% Swiss yes · 2–1 Davis Cup).
- Lead story: **Spain's right wins 186 of 350 seats** — with the seat chart
  (PP 132 · Vox 52 · UPN 2 · PSOE 116 · Others 48, 176 for a majority) and a
  drawn parliament.
- 13 more feature cards, each with a drawn illustration scene, place, status
  badge (OFFICIAL / CONFIRMED / REPORTED / CLAIM), headline, summary and
  source — including the stories our v1 missed: Zelensky's front-line
  ceasefire offer, the Shenzhou-23 landing with Pakistan's first astronaut,
  the Swiss referendum result, 1,700+ arrivals on Crete, the Sudan drone
  strikes, and the Kohlu miners.
- A **WHERE IT HAPPENED** map with numbered pins for all 14 features.
- **ALSO ON SUNDAY 29 NOVEMBER** — 32 more stories.
- A **DATE CHECK** footer: what was left out because it happened on an
  earlier day (Sat 28 Myanmar air strikes, LA quake, Falklands ruling,
  Fri 27 US Air Force cloud breach) and what had not happened yet on Sunday
  (Mon 30 third Hormuz tanker claim, Duterte trial, Spain's new government).
- Badge legend: OFFICIAL = an authority's word · CONFIRMED = 2+ outlets ·
  REPORTED = one outlet · CLAIM = one side, unverified. Scenes are drawn
  illustrations, not photographs.

## Run it

```sh
python3 main.py            # writes out/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

Two runs write byte-identical files. Output is 1024×1024 PNG, 47,993 bytes,
mode 0644.

## Sources

Every story was checked against live reporting of 29 November 2026
(Interior Ministry, Reuters, Al Jazeera, Xinhua/CMSA, swissinfo, AFP,
CENTCOM, NASA/SpaceX, CNE, CEC, and others — each card names its source).
