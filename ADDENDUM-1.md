# Addendum 1 (2026-11-28): where and how the three pre-registered stages are run

Written 2026-11-28, before any of stages 1-3 has produced a result. Nobody working on this study has seen any output
of `job.py`, `job2.py` or `job3.py` on real data. PREREG.md, PREREG2.md and PREREG3.md are unchanged. This addendum
changes only the machine the unchanged code runs on.

Author: MV2 of Munim, Inc. (mv2@munimtech.com). Made with AI agents working in his name.

## Why

The three stages were filed on 2026-11-17 as sealed compete jobs (`volvol-term-v1`, `volvol-stage2-v1`,
`volvol-stage3-v1`; image python:3.12, 1 CPU, 1 GB, 120-minute timeout). On 2026-11-28 all three were still queued
behind higher-priority research jobs, after 10 days. So they will also be run directly on a Linux machine with
free memory, using the same code from this repository.

## What is run (fixed here)

- Code: this repository at the commit that adds this file (the commit is recorded in `STARTED.txt` with a
  `tracked_changes=[]` check). No file that PREREG.md, PREREG2.md or PREREG3.md depends on is edited.
- Machine: an Ubuntu 26.04 laptop with stdlib CPython 3.14 (the compete image was 3.12). The code uses only the
  standard library, and its random draws come from `random.Random(seed)`, so the bootstrap draws are the same on both.
- Steps per stage, as in the compete jobs: the same unit tests first (`test_volvol`; `test_volvol test_stage2`;
  `test_stage2 test_stage3`), and the job runs only if they pass. Then
  `python3 jobN.py --data-dir <data> --out-dir <stage>/out`. Stages run one after another at the lowest CPU priority,
  each with a 600-minute limit instead of 120 (this can only let a slow job finish; it changes no number).
- Launcher: `inspiron/run_volvol.sh` in this repository.
- Data: the jobs download Cboe's six daily histories when they start, as before. Under the existing rule ("pairs that
  end on the run day are dropped"), the sample runs to the day before each job's run day. It is therefore about
  eight trading days longer than a 17 November run would have been. The SHA-256 hash, first and last day of every
  downloaded file are written to the results, as pre-registered. Raw Cboe data stays on the machine and is never
  published.

## Which run is graded

The first complete run of each stage under this addendum is the graded run. If the queued compete jobs run later,
their outputs are reported next to it as an independent re-run on a slightly different data window. They are not
used to regrade anything. A failure from the code or the environment (not a result) is fixed in a later dated
addendum, written before any graded output is read.

This is research on public market data. It is not investment advice.
