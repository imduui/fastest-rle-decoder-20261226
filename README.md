# Fastest Run-Length Decoder in Python 3.13

![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/imduui/fastest-rle-decoder-20261226/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/imduui/fastest-rle-decoder-20261226/reward.svg)

Entry for the make.fun bounty
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

`main.py` reads the sole `/input/<id>.in` file — one line of
letter+count pairs such as `a3b2c1` — and writes the decoded string
(`aaabbc`) plus a single LF to `/output/<id>.out`. When
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` are set, those directories are
used instead.

## Approach

Ranked by CPU time, so the program imports only `os` (already loaded by
the interpreter) and avoids `re` entirely. It makes one pass over the raw
bytes: digits accumulate the current count, and each new letter flushes
the previous run. Runs of up to 16 copies come from a small prebuilt
table, so the common small-count case is a tuple lookup plus a list
append; longer runs multiply a one-byte value. All runs are joined once
at the end and written in a single `write`.

Benchmarked locally (Python 3.12, best of repeated runs, decode only) on
the public examples against a translate/split approach and plain
character/byte loops: this method was fastest on both the 72,000-pair
practice line (~11.5 ms) and the 100,000-pair full-size line (~15.1 ms),
and its output is byte-identical to every public reference output.
