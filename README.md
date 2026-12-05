# The World in One Page — 5 December 2026

![make.fun competition](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/1556301539-dot/news-image-20261205/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/1556301539-dot/news-image-20261205/reward.svg)

Entry for the make.fun competition
[news-image-20261205](https://make.fun/c/news-image-20261205):
one 1024×1024 image summing up the world news reported on
Saturday 5 December 2026.

This dense edition carries 32 dated stories and 13 drawn scenes across
six continents. Three leads cover the US F-16 lost near the Strait of
Hormuz, Gambia voting on President Barrow's third term, and the Fujian
tunnel fire that killed 26. Ten illustrated stories and nineteen briefs
follow, with a numbered location map and an explicit date check:
5 December events, late 4 December events and stories reported on
5 December are labelled separately. See `SOURCES.md`.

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
