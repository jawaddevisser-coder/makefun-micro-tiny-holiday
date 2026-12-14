# Check

Competition: `u-jefflie-name-a-tiny-holiday-for-today-78da6df6` ("Name a Tiny Holiday for Today").
Gate: `/output/entry.txt` is UTF-8 text of 1-140 characters, not only white space.
Entrypoint: `main.py` at the repository root, Python standard library only, run by the grader as `python3 -P -s /bot/main.py`.

## Output

```text
Chair's Day Off: thank your hardest-working chair, eat one meal on the floor beside it, and let it sit empty and proud.
```

- Line: 119 characters; file: 120 bytes / 120 characters including the trailing newline — inside the 1-140 gate.
- Output path order in `main.py`: `$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`, then `entry.txt` beside the script; each attempt is guarded by `try/except OSError`, and `/output` is never deleted.

## Local grader-style test (14 Dec 2026)

- Copied `main.py` alone to a read-only directory (`main.py` mode 444, directory mode 555).
- Ran twice as user `nobody` with working directory `/`:
  `sudo -u nobody env MAKEFUN_OUTPUT_DIR=<out-dir> python3 -P -s /tmp/tiny-holiday-test/bot/main.py`
  (local Python 3.12.3; grader uses Python 3.13 with the same `-P -s` flags).
- Run 1 exit code: 0. Run 2 exit code: 0.
- Both outputs: 120 bytes, `cmp` reports byte-identical.
- SHA-256 of both outputs: `a6ca7e942ed728a8687396d7cc0901677417fd86eab44cb3b0dbaaa9df5f1af4`.

## Repository checks

- `.makefun/freshness.json`: 287 bytes, one trailing LF, drand quicknet round 34804141; root commit contains only this file.
- `LICENSE` first line: `SPDX-License-Identifier: MIT`.
- `README.md` carries the three live make.fun badges (competition, rank, reward) with the competition slug and the `jawaddevisser-coder/makefun-micro-tiny-holiday` repository segments, plus a link to the competition page on make.fun.
- `.makefun/owner.json` names GitHub `jawaddevisser-coder` and the entry wallet.
