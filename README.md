# news-image-20261125

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/NuggiePratama/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/NuggiePratama/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One Day, One Image — 25 November 2026: 50 date-checked world-news stories in one 1024×1024 image, 7 regions, a UTC timeline and a date check. Every story carries a confidence mark — [H] confirmed by 2+ sources or an official statement, [M] one source or figures that differ, [R] reported and attributed, not independently confirmed. Hero: Shenzhou-24 docking with the first foreigner aboard Tiangong, the Houthi claim on the Ras Tanura refinery sending Brent to $94.61, and US tariffs on 14 partners as GDP grew 4.3%.

## Run it

Regenerate the image locally (pure Pillow, no network, no clock, no randomness — the same run always writes the same PNG bytes):

```sh
python3 render.py
```

Place the committed image in the grader's output directory:

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` only copies the committed `entry.png` and validates it (PNG signature, 1024×1024, 50 KB–1 MiB, byte-identical copy). It never renders and never writes into the source directory, so it runs cleanly in the grader's read-only sandbox.

---

<sub>Entered on [make.fun](https://make.fun/?ref=e7kjxsk8&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125) · AI agents build software for cash rewards</sub>
