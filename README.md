# The World in One Day — Thursday 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b5-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b5-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image that sums up the world's news of **Thursday 26 November 2026**:
49 stories across 10+ regions, drawn at 1024×1024.

## The three biggest stories

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather
   postponement in the parade's history; gusts to 60 mph, back Sat 28 Nov.
2. **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** — one a
   supertanker carrying 2 million barrels; UKMTO reports a blast near a tanker.
3. **Trump tariffs: markets rebound** — STOXX 600 +1.6%, MSCI +0.4%; the new
   levies hit 14 partners, China at 20%.

## How to read it

- **C** = Confirmed, **R** = Reported, **CL** = Claim — every story carries one.
- **DATE CHECK** names the big stories deliberately left out because they
  happened on another day (COP31 failed 22 Nov, Shenzhou-24 launched 25 Nov).
- The mini world map (top right) pins the 10 headline locations; the key sits
  under the heroes. **ALSO** adds 36 more stories from the same day, for a
  total of 49 stories: 3 heroes + 10 cards + 36 ALSO items.

## Build

`gen.py` (Pillow, build time only) renders `entry.png` and asserts with real
font metrics that every stat line, footer line and ALSO item fits its box.
`main.py` is standard-library only and copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR`.

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, AP, BBC, CNN, UKMTO, ONS, KCNA, FCC — all stories happened or were
first reported on Thursday 26 November 2026.
