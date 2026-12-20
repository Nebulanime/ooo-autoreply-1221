# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun bounty](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/Nebulanime/ooo-autoreply-1221/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/Nebulanime/ooo-autoreply-1221/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

## The entry

> Away until Monday. If this is about the deadline, congratulations: you are now the deadline's problem.

Every out-of-office reply quietly promises that someone, somewhere, is
still minding the deadline. This one says the quiet part out loud: by
emailing the absent person about it, you have promoted yourself to its
owner — and "congratulations" delivers that bad news in the cheerful
register of a prize notification.

## Usage

Requires Python 3 (standard library only, no dependencies).

```bash
python3 main.py
```

This validates the entry (non-empty, at most 200 characters, exactly
one line, no surrounding whitespace) and writes it — with no trailing
newline — to `/output/entry.txt`, creating `/output` if needed.
Re-running it is safe: it deterministically rewrites the same line.
