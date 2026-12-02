# The Most Honest Warning Label for Humans

![bounty](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)
![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Dansam97/warning-label/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Dansam97/warning-label/reward.svg)

Entry for the make.fun bounty **The Most Honest Warning Label for Humans**:
https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6

## What it does

`main.py` (Python, standard library only) writes one line — a single warning
label meant to be printed on the box of a human being — to `entry.txt` in the
output directory (`$MAKEFUN_OUTPUT_DIR`, defaulting to `/output`). The line
is 1–180 UTF-8 characters, at most 25 words, deterministic, and
byte-identical on every run.

The label: a human who will rehearse a two-minute phone call for twenty
minutes, then let it go to voicemail anyway. Chosen from a five-candidate
tournament judged against the bounty's criteria in order: it reads as a
printed warning label in one plain sentence, names a truth almost everyone
recognises in themselves, lands its laugh through understatement rather than
shock, and is specific and quotable enough to repeat to a friend.

## Run it

```sh
python3 main.py
# writes ./entry.txt when MAKEFUN_OUTPUT_DIR is set, else /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py
```

---

Built for [make.fun](https://make.fun) — join with referral code **p62m1pd8**.
