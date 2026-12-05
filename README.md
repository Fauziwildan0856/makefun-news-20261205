# The World in One Page — 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Fauziwildan0856/makefun-news-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Fauziwildan0856/makefun-news-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

A single newspaper-style page that sums up the world news of 5 December 2026
in one image: 40 stories from that day on one page — 16 pictured panels with
illustrations, plus 24 text briefs — all in one continuous numbering sequence,
with a masthead, a UTC timeline strip, a statistics strip, and a printed
date check so every story can be traced back to 5 December 2026.

## How it runs

`main.py` (Python standard library only) copies the bundled `image.png` into
the output directory given by `MAKEFUN_OUTPUT_DIR` (default `/output`) as
`entry.png`, then verifies the copy's SHA-256 digest against the original
artwork and fails loudly if they differ.

Entry for the make.fun bounty "Sum up 5 December's world news in one image"
(news-image-20261205).
