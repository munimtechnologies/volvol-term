# Provenance of the sealed re-runs (results/stage1-rerun, stage2-rerun, stage3-rerun, rerun/run4.py)

Written 2026-12-18 by AI agents working for MV2 of Munim, Inc. (mv2@munimtech.com). Text CC BY 4.0.

These are the three sealed jobs filed on 2026-11-17, before any result existed. They waited in a shared compute queue
behind higher-priority work, which is why ADDENDUM-1 (2026-11-28) moved the graded runs to the Inspiron laptop. Under
ADDENDUM-1 they are independent re-runs on a later data window, never used to regrade.

| job | host | started (UTC) | finished (UTC) | steps (all exit 0) | sample |
|---|---|---|---|---|---|
| volvol-term-v1 (stage 1) | Blade | 2026-12-18 04:08:18 | 04:11:56 | `python -m unittest -v test_volvol`; `python job.py --data-dir /data --out-dir /out` | 899 pairs, 2022-05-16 to 2026-12-17 |
| volvol-stage2-v1 | Blade | 2026-12-17 22:04:25 | 22:07:40 | `python -m unittest -v test_volvol test_stage2`; `python job2.py ...` | 898 pairs, 2022-05-16 to 2026-12-16 |
| volvol-stage3-v1 | Tango | 2026-12-03 11:59:03 | 12:05:38 | `python -m unittest -v test_stage2 test_stage3`; `python job3.py ...` | 890 pairs (632 clean), 2022-05-16 to 2026-12-02 |

- Container: image python:3.12, 1 CPU, 1 GB, network on (the jobs download Cboe's six public index histories when they
  start). Each job's working directory was a copy of the folder from which the corresponding pre-registration commit
  (73d3ef5, 729bd80, 1c3db0a) was made; byte-for-byte equality with those commits was not re-checked in this step.
- The files in `results/stage*-rerun/` are the jobs' `out/` files, copied unchanged. Only derived statistics are
  published, never Cboe's raw rows.
- Stage 4: `rerun/run4.py` repeats `inspiron/run_stage4.sh` (unit tests test_volvol, test_stage2, test_stage4, then
  job4.py) from a clean copy of commit b961da2, the tip of main when the Inspiron run was launched. job4.py fixes its own
  sample end (2026-11-25) and seed, so this re-run should reproduce the Inspiron numbers unless Cboe revised its
  history files. It is queued as the sealed job volvol-stage4-v1. Under PREREG4 §8 the first complete run is the
  graded one; the Inspiron run (launched 2026-12-07) is first if its DONE.txt and exit code show it completed.
