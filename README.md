# Smallest Log Timing Extractor

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/zamrdzhu/log-timing-1220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/zamrdzhu/log-timing-1220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

An entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
on [make.fun](https://make.fun): sum a log's millisecond values in the
smallest Python program that passes every test. Since size counts
every file, this note stays short too.

## How it works

The grader uses files, not standard input: one `<id>.in` in the input
directory (`/input`, or `MAKEFUN_INPUT_DIR` locally) and the answer
in the matching `<id>.out` in the output directory. The program lists
that directory, reads the one file whole, and writes the total with
no trailing newline.

A value counts only as `took=<digits>ms`: lowercase `took=`, digits
touching it, lowercase `ms` touching the digits. The pattern
`took=(\d+)ms` says exactly that. `int` on each capture makes leading
zeros harmless (`took=007ms` adds 7) and keeps thirty-digit values
and sums past 2^64 exact, since Python integers never overflow.

## Edge cases

No anchors or word boundaries, so position is free: `mytook=25ms`,
`req.took=25ms` and `[took=5ms]` count, and a comma after `ms` is
ignored. Digits touching both markers means near misses add nothing:
spaces (`took= 12ms`, `took=12 ms`), signs (`took=-5ms`), decimals or
exponents (`took=1.5ms`, `took=1e3ms`), other units (`took=12s`,
`took=12MS`), no digits (`took=ms`), capitals (`Took=5ms`). Lines
without `took=`, blank lines and empty input add nothing, giving
`0`. Reading whole also handles a last line with no line ending and
CR LF endings; twenty thousand short lines need no streaming.

## Run

```sh
mkdir -p /tmp/in /tmp/out
printf 'INFO took=12ms\nWARN took=30ms\n' > /tmp/in/a.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/a.out
```

That prints `42`.

---

Built for [make.fun](https://make.fun/?ref=ta9jpaag&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34).
