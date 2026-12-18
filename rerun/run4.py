# Copyright 2026 Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
"""Sealed re-run of volvol-term stage 4 (PREREG4.md) from a clean copy of one fixed commit. Stdlib only.

It repeats the steps of inspiron/run_stage4.sh: the unit tests test_volvol, test_stage2 and test_stage4 first, and
job4.py only if they pass. The code is not edited. job4.py fixes its own sample end (2026-11-25) and bootstrap seed
(20261202), so this run should reproduce the Inspiron run of 2026-12-07 unless Cboe has revised its history files.

    python run4.py --data-dir /data --out-dir /out
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import sys
import tempfile
import urllib.request
from datetime import datetime, timezone

REPO_URL = "https://github.com/munimtechnologies/volvol-term.git"
RAW = "https://raw.githubusercontent.com/munimtechnologies/volvol-term/{sha}/{path}"
# main on 2026-12-07, when the Inspiron run was launched (stage-4 code from 40f2e86; b961da2 only adds PRIORART-2.md)
COMMIT = "b961da230611d98092e7d16deef38bf8050b5912"
FILES = ("volvol.py", "job.py", "job2.py", "stage2.py", "stage4.py", "job4.py",
         "test_volvol.py", "test_stage2.py", "test_stage4.py", "PREREG4.md")
TESTS = ("test_volvol", "test_stage2", "test_stage4")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def log(out: str, msg: str) -> None:
    line = f"{now()} {msg}"
    print(line, flush=True)
    with open(os.path.join(out, "run.log"), "a", encoding="utf-8") as handle:
        handle.write(line + "\n")


def sha256(path: str) -> str:
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def checkout(dest: str, out: str) -> dict:
    """Clean copy of COMMIT in dest: git if it works, else the raw files at that commit."""
    try:
        subprocess.run(["git", "clone", "--quiet", REPO_URL, dest], check=True, timeout=600)
        subprocess.run(["git", "-C", dest, "checkout", "--quiet", "--detach", COMMIT], check=True, timeout=120)
        head = subprocess.run(["git", "-C", dest, "rev-parse", "HEAD"], check=True, capture_output=True,
                              text=True, timeout=60).stdout.strip()
        changes = subprocess.run(["git", "-C", dest, "status", "--porcelain", "--untracked-files=no"], check=True,
                                 capture_output=True, text=True, timeout=60).stdout.split("\n")
        return {"route": "git", "head": head, "tracked_changes": [c for c in changes if c.strip()]}
    except (OSError, subprocess.SubprocessError) as error:
        log(out, f"git route failed ({error!r}); downloading the files at {COMMIT} instead")
    os.makedirs(dest, exist_ok=True)
    for path in FILES:
        request = urllib.request.Request(RAW.format(sha=COMMIT, path=path),
                                         headers={"User-Agent": "volvol-term-rerun (Munim, Inc.)"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
        with open(os.path.join(dest, path), "wb") as handle:
            handle.write(data)
    return {"route": "raw-download", "head": COMMIT, "tracked_changes": []}


def arg(argv, name: str, default: str) -> str:
    return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out = arg(argv, "--out-dir", "/out")
    data = arg(argv, "--data-dir", "/data")
    os.makedirs(out, exist_ok=True)
    os.makedirs(data, exist_ok=True)
    dest = os.path.join(tempfile.mkdtemp(prefix="volvol4-"), "repo")

    info = checkout(dest, out)
    info.update({
        "started_utc": now(), "commit_requested": COMMIT, "python": sys.version.split()[0],
        "host": platform.platform(),
        "file_sha256": {p: sha256(os.path.join(dest, p)) for p in FILES if os.path.exists(os.path.join(dest, p))},
    })
    with open(os.path.join(out, "STARTED.json"), "w", encoding="utf-8") as handle:
        json.dump(info, handle, indent=1)
    log(out, f"checkout {info['route']} head {info['head']} tracked_changes={info['tracked_changes']}")
    if info["head"] != COMMIT or info["tracked_changes"]:
        log(out, "refusing: the checkout is not a clean copy of the fixed commit")
        return 2

    log(out, "unittest " + " ".join(TESTS))
    test = subprocess.run([sys.executable, "-m", "unittest", "-v", *TESTS], cwd=dest,
                          capture_output=True, text=True)
    with open(os.path.join(out, "unittest.txt"), "w", encoding="utf-8") as handle:
        handle.write(test.stdout + test.stderr)
    with open(os.path.join(out, "unittest-exit.txt"), "w", encoding="utf-8") as handle:
        handle.write(f"{test.returncode}\n")
    print("\n".join((test.stdout + test.stderr).strip().splitlines()[-4:]), flush=True)
    if test.returncode != 0:
        log(out, f"unit tests failed (exit {test.returncode}); job4.py not run")
        return 1

    log(out, "tests passed; running job4.py")
    with open(os.path.join(out, "stdout4.txt"), "w", encoding="utf-8") as so, \
            open(os.path.join(out, "stderr4.txt"), "w", encoding="utf-8") as se:
        job = subprocess.run([sys.executable, "job4.py", "--data-dir", data, "--out-dir", out], cwd=dest,
                             stdout=so, stderr=se)
    with open(os.path.join(out, "exit4.txt"), "w", encoding="utf-8") as handle:
        handle.write(f"{job.returncode}\n")
    log(out, f"job4.py exit {job.returncode}")

    sums = []
    for name in ("results4.md", "results4.json"):
        path = os.path.join(out, name)
        if os.path.exists(path):
            sums.append(f"{sha256(path)}  {name}")
    with open(os.path.join(out, "SHA256SUMS.txt"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(sums) + ("\n" if sums else ""))
    md = os.path.join(out, "results4.md")
    if os.path.exists(md):
        with open(md, encoding="utf-8") as handle:
            print(handle.read(), flush=True)
    else:
        with open(os.path.join(out, "stderr4.txt"), encoding="utf-8") as handle:
            print(handle.read()[-4000:], flush=True)
    log(out, "done")
    return job.returncode


if __name__ == "__main__":
    sys.exit(main())
