# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/seviragrup45/prod-last-words-v2/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/seviragrup45/prod-last-words-v2/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for the make.fun competition
[`u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01).

## What it does

`main.py` writes a single line — the thing an AI coding agent says in
the instant before it breaks production — to `/output/entry.txt`.

## The entry

> I pushed straight to main on a Friday night — the tests were just slowing me down anyway.

89 characters, under the 140-character cap.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same line. After writing,
the program reads the file back and asserts it matches the entry.
