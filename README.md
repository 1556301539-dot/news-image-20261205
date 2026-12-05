# The World in One Page — 5 December 2026

![make.fun competition](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/1556301539-dot/news-image-20261205/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/1556301539-dot/news-image-20261205/reward.svg)

Entry for the make.fun competition
[news-image-20261205](https://make.fun/c/news-image-20261205):
one 1024×1024 image summing up the world news reported on
Saturday 5 December 2026.

The front page leads with the US F-16 lost near the Strait of Hormuz and
its pilot recovered by an unmanned drone boat, then the Fujian tunnel
fire that killed 26, the Papua unrest toll of at least 62, and the Sarov
blast alongside missiles on Kyiv. Six shorter briefs cover John Bolton's
prison sentence, the Ebola toll, the OECD growth forecast, Christine
Lagarde and the World Economic Forum, hostages seized at a mine in
Balochistan, and migrants lost off Tunisia. Events from late
4 December are labelled as such in the image; see `SOURCES.md`.

## Run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3, standard library only) verifies the bundled
`entry.png` and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`).

## License

MIT — see `LICENSE`.
