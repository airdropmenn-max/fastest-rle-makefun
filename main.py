import os

PIECE = [[chr(i) + str(d) for d in range(10)] for i in range(128)]


def encode(data):
    n = len(data)
    if n > 60000:
        # Estimate mean run length from three 8 KiB slices: in the XOR of
        # the slice with itself shifted one byte, a byte is non-zero
        # exactly where a run starts, so counting non-zero bytes (all in
        # C) gives the run count of the slice.
        runs = 0
        for s in (data[:8192], data[n // 2 - 4096:n // 2 + 4096], data[-8192:]):
            x = int.from_bytes(s)
            runs += len(s) - (x ^ (x >> 8)).to_bytes(len(s), "big").count(0)
        avg = 24576 / runs
        if avg < 1.03:
            # Almost every run is a single letter: interleave letter+'1'
            # with slice assignment, then let one regex pass collapse the
            # rare longer runs.
            import re

            base = bytearray(2 * n)
            base[0::2] = data
            base[1::2] = b"1" * n
            return re.sub(
                rb"(?P<c>[a-z])1(?:(?P=c)1)+",
                lambda m: m.group(1) + str(len(m.group(0)) >> 1).encode(),
                bytes(base),
            )
        if avg > 9:
            # Long runs: few groups, groupby's C iterator wins.
            from itertools import groupby

            s = data.decode()
            return "".join(
                [f"{k}{len(list(g))}" for k, g in groupby(s)]
            ).encode()
    parts = []
    ap = parts.append
    piece = PIECE
    prev = data[0]
    cnt = 1
    it = iter(data)
    next(it)
    for c in it:
        if c == prev:
            cnt += 1
        else:
            ap(piece[prev][cnt] if cnt < 10 else chr(prev) + str(cnt))
            prev = c
            cnt = 1
    ap(piece[prev][cnt] if cnt < 10 else chr(prev) + str(cnt))
    return "".join(parts).encode()


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(indir)[0]
    with open(indir + "/" + name, "rb") as f:
        data = f.read().rstrip(b"\r\n")
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(outdir + "/" + out, "wb") as f:
        f.write(encode(data) + b"\n" if data else b"\n")


main()
