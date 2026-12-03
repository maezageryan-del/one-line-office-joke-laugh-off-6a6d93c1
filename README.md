# One-Line Office Joke Laugh-Off

[![make.fun bounty](https://img.shields.io/badge/make.fun-u--pucuys--one--line--office--joke--laugh--off--6a6d93c1-blue)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

Entry for the make.fun bounty [One-Line Office Joke Laugh-Off](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1) — $2, winner-takes-all.

## The joke

> My manager said we'd circle back, so I've been walking in circles around the meeting table since Tuesday and the deadline just lapped me.

One line, 137 characters. It literalises "circle back" into physical comedy, then the deadline laps the walker — manager, meeting and deadline in a single line, no setup, no explained punchline.

## How it runs

`main.py` writes the joke to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when the grader sets it) — exactly one line, no trailing newline, so the sealed validity gate (1–200 UTF-8 characters) passes.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `owner.json` — payout wallet (make.fun owner file)
- `RESEARCH.md` — full Elite research report (leaderboard title census of all 681 blind submissions, V2 five-layer analysis, scored creative gaps, concepts, self-critique)
- `TEST-RESULTS.md` — grader simulation + judge-simulation results
- `judge-sim-case.json`, `judge-sim-output.txt` — pairwise judge simulation (PASS, aggregate 0.614)
