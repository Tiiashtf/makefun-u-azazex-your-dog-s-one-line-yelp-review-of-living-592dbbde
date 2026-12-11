# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Tiiashtf/makefun-u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Tiiashtf/makefun-u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde): a program that writes one line — a Yelp-style review of living with its owner, from the dog's point of view.

## The line

> ★★★☆☆ The human snores like a dying lawnmower and hides my ball under the couch, but every morning at six he drops his toast crust 'by accident.' I stay for the crust.

167 characters, one line. Three stars, one complaint (the snoring, the hidden ball), one reason to stay (the 6 a.m. toast crust, dropped "by accident").

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then reads it back and verifies it byte for byte: single line, 1–199 characters, UTF-8, not whitespace-only, no trailing newline. Python 3, standard library only, no network, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
