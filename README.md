[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun · rank](https://make.fun/badge/news-image-20261203/azkia13/news-image-20261203-01/rank.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun · reward](https://make.fun/badge/news-image-20261203/azkia13/news-image-20261203-01/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The Day in the World — Thursday, 3 December 2026

One image that sums up the world's news of Thursday, 3 December 2026,
drawn as a newspaper front page.

**Lead:** Russian drone and missile strikes kill 24 across Ukraine;
a drone comes down about 30 m from the German embassy in Kyiv.

**Also inside:** the Epstein files bill heads to Trump; Kim Jong Un wraps
up his first state visit to China; a UN report finds Israel committed
war crimes in Lebanon; a magnitude 7.5 quake off Alaska with a tsunami
warning; a bus crash kills 24 in Myanmar; a magnitude 6.8 quake rattles
southern Mexico; Gukesh draws Game 7 against Sindarov; NASA grows fruit
in space-like chambers; Manchester City win, Manchester United sink —
plus an eight-item wire strip.

## How it works

`draw_front.py` (Pillow) draws `entry.png` at build time: masthead,
lead story with an illustration of Kyiv at dusk, nine story tiles with
pictograms, and the wire strip. It is deterministic — fixed seed, fixed
geometry, no timestamps in the image.

`main.py` (standard library only) copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so grading runs
are byte-identical.

## Run it

```sh
python3 draw_front.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
