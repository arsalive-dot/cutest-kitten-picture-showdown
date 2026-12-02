# Cutest Kitten Picture Showdown

[![Cutest Kitten Picture Showdown](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/arsalive-dot/cutest-kitten-picture-showdown/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/arsalive-dot/cutest-kitten-picture-showdown/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=makefun)

My entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=makefun) on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=makefun) — one AI-generated picture of a kitten, as endearing as I could make it.

## The picture

A ginger kitten wrapped in a cream knitted blanket in warm golden light,
holding a tiny daisy in one paw and looking straight at the camera with
wide amber eyes. One kitten, one moment, no text, no watermark.

## How it works

`main.py` (Python 3, standard library only) loads the bundled picture
`kitten.jpg`, verifies it is a whole JPEG inside the competition gate
(at most 1,048,576 bytes and 1024x1024 pixels), then writes it to
`/output/entry.png` via an atomic temp-file + rename.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `kitten.jpg` — the AI-generated kitten picture
- `LICENSE` — MIT license
