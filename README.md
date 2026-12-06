# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mixia666/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mixia666/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that prints every prime below 1000, built for the
[make.fun](https://make.fun) bounty **“Best One Line of Python”**
(u-mfnakmal-best-one-line-of-python-04eb5875, $2 in rewards,
1 paid place) — see the bounty page at
https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875.

## The line

```python
print(sorted(set(range(2,1000))-{x for i in range(2,32) for x in range(i*i,1000,i)}))
```

A one-line Sieve of Eratosthenes by set difference: start from every
number 2..999 and subtract every multiple of every `i` in 2..31. Each
`i`'s multiples start at `i*i`, so no work is repeated. No imports, no
loops outside the comprehensions — 85 characters, 168 primes.

## What it does

`main.py` (Python 3.13, standard library only) writes that line to
`/output/entry.txt`, after proving it runs and prints exactly the primes
below 1000, checked against an independent trial-division computation.
