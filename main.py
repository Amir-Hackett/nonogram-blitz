import os


def placements(clue, n):
    """Every placement of clue's runs in a line of n cells, as bitmasks (bit k = cell k)."""
    if not clue:
        return [0]
    # tail[s]: placements of the runs from run i on, run i starting at s or later
    run = clue[-1]
    b = (1 << run) - 1
    tail = [[]] * (n + 2)
    acc = []
    for s in range(n - run, -1, -1):
        acc = [b << s] + acc
        tail[s] = acc
    for i in range(len(clue) - 2, -1, -1):
        run = clue[i]
        b = (1 << run) - 1
        nt = [[]] * (n + 2)
        acc = []
        for s in range(n - run - 1, -1, -1):
            q = tail[s + run + 1]
            if q:
                m = b << s
                acc = [m | p for p in q] + acc
            nt[s] = acc
        tail = nt
    return tail[0]


def solve(R, C, row_clues, col_clues):
    nl = R + C
    full = [(1 << C) - 1] * R + [(1 << R) - 1] * C
    cands = [placements(row_clues[i], C) for i in range(R)] + \
            [placements(col_clues[j], R) for j in range(C)]
    LF = [0] * nl  # known filled
    LE = [0] * nl  # known empty

    def propagate(cands, LF, LE, queue):
        inq = [False] * nl
        for L in queue:
            inq[L] = True
        h = 0
        while h < len(queue):  # first in, first out
            L = queue[h]
            h += 1
            inq[L] = False
            f = LF[L]
            e = LE[L]
            k = f | e
            cs = [p for p in cands[L] if p & k == f]
            if not cs:
                return False
            cands[L] = cs
            a = full[L]
            o = 0
            for p in cs:
                a &= p
                o |= p
            nf = a & ~f
            ne = full[L] & ~o & ~e
            if nf or ne:
                LF[L] = f | nf
                LE[L] = e | ne
                if L < R:
                    base, pos = R, L
                else:
                    base, pos = 0, L - R
                bit = 1 << pos
                m = nf
                while m:
                    low = m & -m
                    j = base + low.bit_length() - 1
                    LF[j] |= bit
                    if not inq[j]:
                        inq[j] = True
                        queue.append(j)
                    m ^= low
                m = ne
                while m:
                    low = m & -m
                    j = base + low.bit_length() - 1
                    LE[j] |= bit
                    if not inq[j]:
                        inq[j] = True
                        queue.append(j)
                    m ^= low
        return True

    def search(cands, LF, LE):
        # branch on a cell of the line with the fewest placements left,
        # trying first the value most of those placements give it
        best = -1
        bn = 1 << 30
        for L in range(nl):
            n = len(cands[L])
            if 1 < n < bn:
                bn = n
                best = L
                if n == 2:
                    break
        if best < 0:
            g = LF[:R]
            for r in range(R):
                if runs_of(g[r], C) != row_clues[r]:
                    return None
            for c in range(C):
                col = 0
                for r in range(R):
                    col |= (g[r] >> c & 1) << r
                if runs_of(col, R) != col_clues[c]:
                    return None
            return g
        cs = cands[best]
        und = full[best] & ~(LF[best] | LE[best])
        # the undecided cell those placements split most evenly
        n = len(cs)
        low = 0
        bestd = n + 1
        cnt = 0
        m = und
        while m:
            b = m & -m
            m ^= b
            c = 0
            for p in cs:
                if p & b:
                    c += 1
            d = 2 * c - n
            if d < 0:
                d = -d
            if d < bestd:
                bestd, low, cnt = d, b, c
        first = 1 if 2 * cnt >= n else 0
        if best < R:
            i, j = best, low.bit_length() - 1
        else:
            i, j = low.bit_length() - 1, best - R
        for val in (first, 1 - first):
            c2 = cands[:]
            F2 = LF[:]
            E2 = LE[:]
            if val:
                F2[i] |= 1 << j
                F2[R + j] |= 1 << i
            else:
                E2[i] |= 1 << j
                E2[R + j] |= 1 << i
            if propagate(c2, F2, E2, [i, R + j]):
                res = search(c2, F2, E2)
                if res is not None:
                    return res
        return None

    if not propagate(cands, LF, LE, list(range(nl))):
        return None
    return search(cands, LF, LE)


def runs_of(mask, n):
    out = []
    k = 0
    for b in range(n):
        if mask >> b & 1:
            k += 1
        elif k:
            out.append(k)
            k = 0
    if k:
        out.append(k)
    return out


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(ind))
    ins = [n for n in names if n.endswith(".in")]
    name = (ins or names)[0]
    with open(os.path.join(ind, name), "rb") as fh:
        data = fh.read()
    if data[:3] == b"\xef\xbb\xbf":
        data = data[3:]
    text = data.decode()
    lines = [ln.strip() for ln in text.replace("\r", "\n").split("\n")]
    lines = [ln for ln in lines if ln]
    R, C = (int(x) for x in lines[0].split())
    clues = []
    for ln in lines[1:1 + R + C]:
        nums = [int(x) for x in ln.split()]
        clues.append([x for x in nums if x])
    rows = clues[:R]
    cols = clues[R:]
    grid = solve(R, C, rows, cols)
    if grid is None:
        grid = [0] * R
    out = []
    for i in range(R):
        m = grid[i]
        out.append("".join("#" if m >> j & 1 else "." for j in range(C)))
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(outd, stem + ".out"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")


main()
