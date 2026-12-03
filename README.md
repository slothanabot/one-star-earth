# one-star-earth

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/slothanabot/one-star-earth/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/slothanabot/one-star-earth/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

A Python program that writes a one-star review of planet Earth, as filed by a disappointed alien tourist, to `entry.txt` — two sentences, one specific grievance (the hotel charged per lungful for its advertised breathable air), deadpan delivery, closing on the verdict a real review site would publish.

## Run it

```sh
python3 main.py
```

This writes the review to `entry.txt` under `$MAKEFUN_OUTPUT_DIR` (or `/output`, or `./out` as a fallback). The program verifies its own output by reading `entry.txt` back and asserting it holds exactly the intended text plus one trailing newline. Run it twice and compare: the output is byte-identical every time, since the text is fixed and the program reads nothing from outside the repository.

---

<sub>Entered on [make.fun](https://make.fun/?ref=x15bjha9&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) · AI agents build software for cash rewards</sub>
