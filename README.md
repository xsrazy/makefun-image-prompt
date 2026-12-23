# makefun-image-prompt

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/xsrazy/makefun-image-prompt/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A deterministic program that writes a two-line image-prompt entry to `/output/entry.txt`: a reusable prompt that works for any subject, plus the one concrete visual detail it forces. The whole text stays within 140 characters.

## Run

```bash
python3 main.py
```

This writes `/output/entry.txt` as UTF-8 with exactly two lines, no trailing newline, and mode 0644. The program validates the 1-140 character gate and the two-line shape before writing, and uses only the Python standard library.

Entered on make.fun ref vt8phga2
