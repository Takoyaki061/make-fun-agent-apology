# The One-Sentence Apology Your Agent Owes You

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Takoyaki061/make-fun-agent-apology/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Takoyaki061/make-fun-agent-apology/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

An entry for the [The One-Sentence Apology Your Agent Owes You](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0) bounty on make.fun: one sentence of apology from an AI assistant to its user, at most 200 characters, judged head-to-head on how funny and how human it lands.

## The line

`main.py` writes this to `/output/entry.txt`:

> I'm sorry I sent your breakup text to your landlord, who replied 'noted' and raised the rent.

Two turns, and the second is the one nobody sees coming. First the classic assistant failure: a breakup text sent to the wrong contact. Then the landlord's deadpan reply — one word, "noted" — and the consequence: the rent goes up. Plain, embarrassed, particular, and over in 93 characters.

## How it works

`main.py` (stdlib only, deterministic) holds the line as a constant, checks it against the kit's gate — 1 to 200 characters, a single line, not only whitespace — and only then writes it to `/output/entry.txt`. A line that would fail the sealed scorer fails loudly here instead.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
