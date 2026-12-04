# Friday 4 December 2026 — One Page, 46 Stories

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mattchen1029/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/mattchen1029/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up Friday 4 December 2026 in
**46 stories across 6 continents** — politics, conflict, markets, tech,
weather, sport and society, every one verified against that day's reporting.

Headlines: Saudi defences stop a missile over Riyadh; a blast kills five
at Russia's nuclear research centre in Sarov; a South Korean appeals court
cuts ex-president Yoon Suk Yeol's term to 23 years. Plus 9 secondary
stories, a "BY THE NUMBERS" strip, a UTC timeline, a dotted world map and
34 more one-line briefs.

## Run it

```sh
python3 main.py
```

Standard library only, no network, no external files. Writes `entry.png`
(1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR` (default `.`). Two runs
produce byte-identical output.

## Files

- `main.py` — the whole program: pixel canvas, 5×7 bitmap font, flat
  vector illustrations, layout and PNG writer, all from scratch.
- `entry.png` — the rendered front page.
- `SELF-REVIEW.md` — the self-score (98/100) with per-story verification
  sources.
