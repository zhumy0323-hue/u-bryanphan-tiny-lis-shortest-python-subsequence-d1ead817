# Tiny LIS: Shortest Python Subsequence Solver Wins

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/zhumy0323-hue/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/zhumy0323-hue/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

## What

`main.py` (228 bytes) solves the Tiny LIS bounty: it reads the single
`/input/<id>.in` file the grader mounts, where line 1 is `T` (1–50) and each
case is `N` (1–50000) followed by `N` signed 32-bit integers, and appends one
answer line per case to `/output/<id>.out` — the length of the longest
strictly increasing subsequence (LIS) of that case. Pure Python 3.13 standard
library, no network.

## Why

The bounty ranks passing solutions by size in bytes, so the entry is code
golf with a correctness floor: duplicates must not extend the subsequence,
negative and extreme int32 values must work, and the largest shape
(50 cases × 50000 values) must still finish comfortably. That rules out the
quadratic DP and any per-case rescanning; the classic patience-sorting
method is O(N log N) per case and, golfed carefully, fits in 228 bytes.

## How

Patience sorting keeps `d`, the smallest possible tail of an increasing
subsequence of each length. Two byte-saving twists make it short:

- `d` stores each tail **plus one**. For a new value `x`, the slot to replace
  is the first tail `>= x`; in shifted terms that is the first stored value
  `> x`, which is exactly `bisect(d, x)` (bisect-right). So the shorter
  `bisect` replaces `bisect_left`, duplicates replace rather than extend, and
  the stored value is `x + 1`.
- Slice assignment `d[j:j+1] = x+1,` both replaces `d[j]` when `j` is inside
  the list and appends when `j == len(d)`, so there is no branch.

Parsing is one `map(int, ...split())` iterator consumed with a bound
`n = next`; loops run over `[0] * n(a)` instead of `range(...)`. The input
file is found with `glob('/input/*')` (the grader mounts only the case's
`<id>.in` there) and the output name is derived from it as
`/output/<id>.out`, opened in append mode per answer line.

Verified locally under the grader's invocation shape
(`python3 -P -s main.py`, cwd `/`, one file in `/input`, empty `/output`):
the public sample gives `3 / 1 / 5`; edge cases (single element, duplicates,
strictly decreasing/increasing, int32 extremes) and 50 random small cases
match a brute-force DP; a synthetic maximum input (50 × 50000) completes in
about 1.8 s locally.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
