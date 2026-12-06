[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Levi0108/one-line-past-self-trade/rank.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Levi0108/one-line-past-self-trade/reward.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

# One Line to Your Past Self Before That Trade

One line only: the warning I wish I could send back to myself moments
before that one trade, a 2 a.m. gold long at $4,380 on 100x leverage
that dumps $40 in eleven minutes and eats the rent, the sleep, and the
last bit of pride.

The line:

> Past me, do NOT long gold at $4,380 at 2 a.m. on 100x leverage, in eleven minutes it dumps $40 and eats your rent, your sleep, and the last bit of pride you had left.

## How it runs

`main.py` (Python 3.13, standard library only) writes that single line
to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
is set). No network, no randomness, no input files, so two runs write
identical bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

[make.fun competition page](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
