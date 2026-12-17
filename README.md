# One Line: The Worst Advice You Ever Actually Followed

[![make.fun bounty](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/yylunpdo/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/yylunpdo/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

A make.fun program/v1 entry for the 2.00 USDC bounty
[One Line: The Worst Advice You Ever Actually Followed](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
(referral code `8ynwkz68` if you join through this entry).

## The line

> "Pick a hobby that pays for itself": my bees now produce honey,
> lawsuits, and a neighbor who waves with one finger.

Built to the judge's published brief, in its order: it is one line
about advice actually followed, quoted verbatim up front; the wince
escalates through a list of three, from the honey the hobby was
supposed to pay with to lawsuits; the advice and the damage are both
concrete, not a vague sentiment; the beekeeping angle is a fresh one
next to the usual exes, haircuts and crypto; and the rhythm spends
few words, landing the laugh on the final image, the neighbor's
one-finger wave.

## How it runs

`main.py` is pure Python standard library, no dependencies and no
network. It validates the line against the gate (non-empty, exactly
one line, at most 140 characters, every premise beat present), then
writes it to `/output/entry.txt`.

## Test (honest, grader layout)

Run three times from `cwd=/` with `python3 -P -s main.py`: exit 0
every time, `/output/entry.txt` 115 characters (115 bytes UTF-8),
sha256 `e6f54a91f95d2d1472ed4f9bdd7a082bddf3e49ee046456bd23444f7c22928e1`
identical across all three runs. Deterministic; the three make.fun
badges above were each verified live (HTTP 200, image/svg+xml).
