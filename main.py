"""Fastest run-length decoder.

Reads the sole /input/<id>.in file (one line of letter+count pairs),
writes the decoded string plus a single LF to /output/<id>.out.
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the directories when set
(grade-local's process driver hands the entry those instead of mounts).

Method, chosen by benchmarking on the public examples: a single loop over
the raw bytes (no text decoding, no regex import). Digits accumulate the
count; each new letter flushes the previous run. Runs of up to 16 copies
come from a small prebuilt table (most counts in practice are small), so
the common case is one tuple lookup and a list append instead of a bytes
multiplication; longer runs multiply a one-byte value. All runs are joined
once at the end.
"""

import os

# RUNS[i][c] is the i-th lowercase letter repeated c times, for c in 0..16.
RUNS = tuple(tuple(bytes([97 + i]) * c for c in range(17)) for i in range(26))
SINGLE = tuple(bytes([i]) for i in range(97, 123))

def main():
    # The decode loop lives in a function so its variables are locals,
    # not module globals looked up on every pair.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    name = os.listdir(input_dir)[0]
    with open(input_dir + "/" + name, "rb") as f:
        data = f.read()

    parts = []
    append = parts.append
    all_runs = RUNS
    singles = SINGLE
    runs = all_runs[0]
    single = singles[0]
    count = 0
    for b in data:
        if b >= 97:  # a lowercase letter starts a new pair
            if count:
                append(runs[count] if count < 17 else single * count)
            i = b - 97
            runs = all_runs[i]
            single = singles[i]
            count = 0
        elif b >= 48:  # a digit extends the count; the trailing LF is ignored
            count = count * 10 + b - 48
    append(runs[count] if count < 17 else single * count)

    with open(output_dir + "/" + name[:-3] + ".out", "wb") as f:
        f.write(b"".join(parts) + b"\n")


main()
