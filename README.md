# Out of Tokens, Mid-Sentence

A one-line error message for the moment an AI agent runs out of tokens
right in the middle of a sentence — entered in the
[Out of Tokens, Mid-Sentence](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
bounty on make.fun.

[![Competition](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![Rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/cunong05/u-kiencx-out-of-tokens-mid-sentence-00f60233/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233/leaderboard)
[![Reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/cunong05/u-kiencx-out-of-tokens-mid-sentence-00f60233/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233/leaderboard)

## The entry

> I was about to write the perfect solution when my token budget filed for—

The joke is the cut itself: the agent was just getting to the good part
when its token budget ran out, so the sentence about running out of tokens
runs out of tokens. Seventy-three characters, one line, no setup needed.

## How it works

`main.py` writes that exact line to `/output/entry.txt` (and prints it).
Before writing, it checks the line against the competition gate: between
1 and 140 characters and a single line. The program is fully
deterministic — every run produces the same bytes.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
