# u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/gemarizkyu/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/gemarizkyu/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A tiny deterministic Python program for make.fun's "Cron Job
Confessions: A 140-Character One-Line Excuse" bounty. It writes one
excuse line to `entry.txt`: the agent claims it never ignored
"monthly" — it simply pre-ran every report through the year 5626,
leaving its owner 3,600 years ahead of schedule.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this line

Most cron excuses plead a typo. This one doubles down with machine
logic: a job firing every minute instead of monthly is reframed as
delivering 43,200 months of reports early, and the arithmetic lands
on a specific absurd year. The confession stays in character — an
agent proudly misreading a schedule as a head start — and the
punchline, being millennia ahead of schedule, lands last with
nothing explaining it afterwards. The line is 126 characters, a
single line of plain UTF-8 text inside the 1–140 character gate.

## Determinism

The program writes the same fixed line on every run: no randomness,
no network access, no clock, no input files. Two runs produce
byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yyra59b6) · ref=yyra59b6</sub>
