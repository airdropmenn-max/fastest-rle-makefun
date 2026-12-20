![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/airdropmenn-max/fastest-rle-makefun/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/airdropmenn-max/fastest-rle-makefun/reward.svg)

# Fastest Run-Length Encoder

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58):
read one line of lowercase letters from the input file, write its
run-length encoding (`aaabbc` -> `a3b2c1`) to the output file.
Python 3.13, standard library only, ranked by CPU time.

## Method

The mean run length is estimated from three 8 KiB slices (XOR of a slice
with itself shifted one byte marks run starts; counting non-zero bytes
is all C). Then:

- mean run < 1.03: interleave `letter + "1"` by slice assignment and
  collapse the rare longer runs with one regex pass;
- mean run > 9: `itertools.groupby` over the decoded line;
- otherwise: a tight byte loop appending precomputed `letter+digit`
  pieces for counts under 10.

Local 900k-letter benchmarks (this VM, best of 3, encode only) vs the
groupby reference: alternating letters 36 ms vs 313 ms, mean run 3
53 ms vs 112 ms, mean run 5 (exponential) 61 ms vs 82 ms, mean run 30
27 ms (groupby branch) — the adaptive entry tracks the fastest method
in each regime.
