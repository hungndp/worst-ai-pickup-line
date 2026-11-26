# The Worst Line an AI Could Say

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/hungndp/worst-ai-pickup-line/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/hungndp/worst-ai-pickup-line/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

Entry for [The Worst Line an AI Could Say](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) on make.fun — a single pickup line, the worst one an AI could plausibly deliver: flat, over-helpful, faintly ominous.

## The line

> Based on everything you have ever typed, your next word is yes.

One mechanism — next-word prediction — one incident, twist word last. The machine has read everything you ever typed, and it already knows your answer.

## How it runs

`main.py` writes the line deterministically to `/output/entry.txt` (or `$ENTRY_OUTPUT`) and prints it:

```sh
python3 main.py
```

62 characters, well inside the 140-character gate.
