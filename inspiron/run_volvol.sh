#!/usr/bin/env bash
# Copyright 2026 Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
# Run volvol-term stages 1-3 on one machine, exactly as their queued compete jobs would (see ADDENDUM-1.md).
#   B=$HOME/mv2-jobs/volvol-2026-11-28 bash run_volvol.sh      (expects a clone of this repo in $B/repo)
# Stdlib Python 3 only, CPU only, lowest priority. Derived statistics go to $B/results; the downloaded Cboe CSVs stay
# in $B/data on this machine and are never published.
set -u
B="${B:-$HOME/mv2-jobs/volvol-2026-11-28}"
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

stage() {  # stage name, unit-test modules, job script
  local name="$1" tests="$2" script="$3"
  local d="$RES/$1"
  local t e
  mkdir -p "$d/out"
  log "start $name: unittest $tests"
  (cd "$REPO" && nice -n 19 "$PY" -m unittest -v $tests) > "$d/unittest.txt" 2>&1
  t=$?
  echo "$t" > "$d/unittest-exit.txt"
  if [ "$t" -ne 0 ]; then
    log "$name: unit tests failed (exit $t); job not run"
    echo "tests-failed" > "$d/exit.txt"
    return
  fi
  log "$name: tests passed; running $script"
  (cd "$REPO" && timeout 600m nice -n 19 "$PY" "$script" --data-dir "$DATA" --out-dir "$d/out") \
    > "$d/stdout.txt" 2> "$d/stderr.txt"
  e=$?
  echo "$e" > "$d/exit.txt"
  log "$name: $script exit $e"
}

stage volvol-term-v1 "test_volvol" job.py
stage volvol-stage2-v1 "test_volvol test_stage2" job2.py
stage volvol-stage3-v1 "test_stage2 test_stage3" job3.py

(cd "$RES" && find . -type f \( -name '*.json' -o -name '*.md' \) | sort | xargs -r sha256sum) > "$RES/SHA256SUMS.txt"
log "done"
date -u +%Y-%m-%dT%H:%M:%SZ > "$RES/DONE.txt"
