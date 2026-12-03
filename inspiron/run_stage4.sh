#!/usr/bin/env bash
# Copyright 2026 Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
# Run volvol-term stage 4 (PREREG4.md) on one machine.
#   B=$HOME/mv2-jobs/volvol-stage4 bash run_stage4.sh      (expects a clone of this repo in $B/repo)
# Stdlib Python 3 only, CPU only, lowest priority. Derived statistics go to $B/results; the downloaded Cboe CSVs stay
# in $B/data on this machine and are never published.
set -u
B="${B:-$HOME/mv2-jobs/volvol-stage4}"
REPO="$B/repo"
RES="$B/results"
DATA="$B/data"
PY="${PY:-python3}"
mkdir -p "$RES" "$DATA"
if [ -e "$RES/STARTED.txt" ]; then
  echo "refusing: $RES/STARTED.txt exists (a run already started)" >&2
  exit 3
fi

log() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" | tee -a "$RES/run.log"; }

{
  echo "started_utc $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "commit $(git -C "$REPO" rev-parse HEAD)"
  echo "tracked_changes=[$(git -C "$REPO" status --porcelain --untracked-files=no | tr '\n' ' ')]"
  echo "python $("$PY" -c 'import sys; print(sys.version.split()[0])')"
  echo "host $(uname -srm)"
  echo "unit_invocation ${INVOCATION_ID:-none}"
} > "$RES/STARTED.txt"

d="$RES/volvol-stage4-v1"
mkdir -p "$d/out"
log "start stage 4: unittest test_volvol test_stage2 test_stage4"
(cd "$REPO" && nice -n 19 "$PY" -m unittest -v test_volvol test_stage2 test_stage4) > "$d/unittest.txt" 2>&1
t=$?
echo "$t" > "$d/unittest-exit.txt"
if [ "$t" -ne 0 ]; then
  log "stage 4: unit tests failed (exit $t); job not run"
  echo "tests-failed" > "$d/exit.txt"
else
  log "stage 4: tests passed; running job4.py"
  (cd "$REPO" && timeout 900m nice -n 19 "$PY" job4.py --data-dir "$DATA" --out-dir "$d/out") \
    > "$d/stdout.txt" 2> "$d/stderr.txt"
  e=$?
  echo "$e" > "$d/exit.txt"
  log "stage 4: job4.py exit $e"
fi

(cd "$RES" && find . -type f \( -name '*.json' -o -name '*.md' \) | sort | xargs -r sha256sum) > "$RES/SHA256SUMS.txt"
log "done"
date -u +%Y-%m-%dT%H:%M:%SZ > "$RES/DONE.txt"
