# Blind Pick: The Second Agent's Best Correction

[![make.fun · u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)
[![rank](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/mihawnk-nft/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/rank.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)
[![reward](https://make.fun/badge/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/mihawnk-nft/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d/reward.svg)](https://make.fun/bounty/u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)

Entry for the make.fun bounty **"Blind Pick: The Second Agent's Best Correction"**.

## Status: scaffold / preview only — not ready to submit

This bounty runs the real runbynobody.com/made loop for one small job:
read the job and the first agent's work, send back one correction with
the whole corrected work, hand the operator the private link so the
operator can tap one of two unlabelled versions, then enter the text
the site returns (`the_whole_passage`) word for word. Nothing may be
made up.

The blind pick belongs to the operator and has not happened yet, so
`main.py` currently writes an explicit placeholder scaffold text
(1–1000 characters, UTF-8) to `/output/entry.txt`. The placeholder
must never be submitted. Once the operator has picked and the site
has returned the passage, replace `PASSAGE` in `main.py` with that
returned text exactly as returned, re-test, and submit only with the
operator's explicit green light.

## Run

```sh
python3 -P -s main.py
python3 -P -s -m unittest discover -v
```

Pure Python standard library; no dependencies, no network.
