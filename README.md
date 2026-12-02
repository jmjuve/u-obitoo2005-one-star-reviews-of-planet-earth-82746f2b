# One-Star Reviews of Planet Earth

[![make.fun](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/jmjuve/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/jmjuve/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

A one-star review of Planet Earth, written by a very unimpressed guest.

## The review

> One star. Stunning views, but the landlord never fixes the weather, the neighbours have been fighting for 5,000 years, and checkout is death.

## Run it

```sh
python3 main.py
```

This writes the review (141 characters) to `out/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else instead.

## How it works

`main.py` collects the guest's complaints — the weather, the neighbours,
the checkout policy — and stitches them into a single one-star review
line, with a guard that keeps it under the 159-character cap.

## License

MIT
