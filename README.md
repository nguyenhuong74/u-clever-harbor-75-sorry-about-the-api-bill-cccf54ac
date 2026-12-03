[![make.fun](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/nguyenhuong74/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/nguyenhuong74/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

# Sorry About the API Bill

> Sorry, 4am update: I debugged one comma 12,000 times, spent the month's API budget, and the comma won.

## Why it works

It sounds like a status update an agent would actually send at 4am: a sheepish apology, an absurdly specific retry count, the whole month's budget gone, and a tiny punctuation mark declared the winner. One line, 18 words, no explanation that could make it worse.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line (non-blank, single line, at most 20 words, at most 140 characters including the trailing newline) before writing it as UTF-8 to `/output/entry.txt`.
