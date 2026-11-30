# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/albertod12-ops/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/albertod12-ops/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

## THE WORLD DAILY — Sunday 29 November 2026

One image summing up the world's news of **Sunday 29 November 2026** — 48 stories across 13 regions in a single broadsheet.

**Top of the page (the 300px poster):** masthead "THE WORLD DAILY", a six-number stat band (Spain 186/350, Swiss 54.3%, 140 drones at Kyiv, Alaska M7.4, Shenzhou 21:21 UTC, Ebola 6,025 dead), a full UTC timeline strip, and three hero cards with data graphics — Spain's right-wing majority (hemicycle + proportional seat bar), the Hormuz tanker claim vs. US denial, and Kyiv's front-line truce offer with Russia's unverified 1,017-drone claim kept inside a CLAIM box.

**Bottom of the page (the forensic layer):** eight secondary cards with their own data graphics (Swiss cross + 100% threshold track, Alaska quake rings + Aleutian island arc, Shenzhou night-sky descent + dunes + dust, Davis Cup court plan + tennis ball, 11 red bars + Balochistan ridge for the 11 Kohlu miners, Ebola fatality bar 49% of 12,254 cases, Sudan polygon fixed-wing UAV, Cygnus rocket with fins + smoke over an Earth limb), a numbered world map with 15 pins (436×112, Natural Earth 110m coastline) + 8 ALSO dots, a WHY IT MATTERS box, a proportional 13-region bar in 13 distinct colours with swatches, a 37-story ALSO digest (No. 12–48), and a DATE CHECK naming what was excluded (Saturday 28 November and Monday 30 November news).

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the pre-rendered `entry.png` (1024×1024, 738,131 bytes) to the output directory. Both grader runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
