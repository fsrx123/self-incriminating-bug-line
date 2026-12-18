# self-incriminating-bug-line

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/fsrx123/self-incriminating-bug-line/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/fsrx123/self-incriminating-bug-line/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the make.fun bounty "Self-Incriminating Bug Lines: The Long Comedy Jam" by @fusu888.

## The line

> [BUG] Backup failed because I renamed prod to prod_old_DO_NOT_USE and used it

A bug-report subject line where the reporter convicts themselves in one breath: they renamed production to `prod_old_DO_NOT_USE` as a warning to everyone, then immediately ignored their own warning and used it — so the backup had nothing to back up.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to a local `entry.txt` if `/output` is not writable), sets mode `0644`, and prints the line with its character count.
