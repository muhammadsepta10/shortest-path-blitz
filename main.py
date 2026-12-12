import gc
import os
import sys
from _heapq import heappop, heappush
from _json import make_scanner


def solve(data):
    n, m, q = data[0], data[1], data[2]
    e_end = 3 + 3 * m
    us = data[3:e_end:3]
    vs = data[4:e_end:3]
    ws = data[5:e_end:3]
    qs = data[e_end:e_end + 2 * q:2]
    qt = data[e_end + 1:e_end + 2 * q:2]

    size = n + 1
    SH = size.bit_length()
    MASK = (1 << SH) - 1
    INF = 1 << 120

    adj = [[] for _ in range(size)]
    for u, v, w in zip(us, vs, ws):
        adj[u].append((w << SH) | v)
    rev = []  # built only when needed

    fb = [INF] * size
    infs = [INF] * size
    bb = [INF] * size
    flag = bytearray(size)

    def reverse_graph():
        if not rev:
            r = [[] for _ in range(size)]
            for u, v, w in zip(us, vs, ws):
                r[v].append((w << SH) | u)
            rev.append(r)
        return rev[0]

    def one_to_many(g, best, src, targets):
        touched = [src]
        best[src] = src
        h = [src]
        left = len(targets)
        for t in targets:
            flag[t] = 1
        found = {}
        while h:
            x = heappop(h)
            u = x & MASK
            if x != best[u]:
                continue
            if flag[u]:
                found[u] = x >> SH
                left -= 1
                if not left:
                    break
            base = x - u
            for e in g[u]:
                nk = base + e
                v = e & MASK
                bv = best[v]
                if nk < bv:
                    if bv == INF:
                        touched.append(v)
                    best[v] = nk
                    heappush(h, nk)
        for v in touched:
            best[v] = INF
        for t in targets:
            flag[t] = 0
        return found, len(touched)

    def full(g, best, src, ts, base):
        best[src] = src
        h = []
        x = src
        while True:
            u = x & MASK
            if x == best[u]:
                b = x - u
                for e in g[u]:
                    nk = b + e
                    v = e & MASK
                    if nk < best[v]:
                        best[v] = nk
                        heappush(h, nk)
            if not h:
                break
            x = heappop(h)
        for t in ts:
            d = best[t]
            res[base + t] = -1 if d == INF else d >> SH
        best[:] = infs

    def bidir(s, t):
        r = reverse_graph()
        fb[s] = s
        bb[t] = t
        tf = [s]
        tb = [t]
        hf = [s]
        hb = [t]
        mu = INF
        while hf and hb:
            if (hf[0] >> SH) + (hb[0] >> SH) >= mu:
                break
            if len(hf) <= len(hb):
                x = heappop(hf)
                u = x & MASK
                if x != fb[u]:
                    continue
                base = x - u
                for e in adj[u]:
                    nk = base + e
                    v = e & MASK
                    bv = fb[v]
                    if nk < bv:
                        if bv == INF:
                            tf.append(v)
                        fb[v] = nk
                        heappush(hf, nk)
                        o = bb[v]
                        if o != INF:
                            c = (nk >> SH) + (o >> SH)
                            if c < mu:
                                mu = c
            else:
                x = heappop(hb)
                u = x & MASK
                if x != bb[u]:
                    continue
                base = x - u
                for e in r[u]:
                    nk = base + e
                    v = e & MASK
                    bv = bb[v]
                    if nk < bv:
                        if bv == INF:
                            tb.append(v)
                        bb[v] = nk
                        heappush(hb, nk)
                        o = fb[v]
                        if o != INF:
                            c = (nk >> SH) + (o >> SH)
                            if c < mu:
                                mu = c
        for v in tf:
            fb[v] = INF
        for v in tb:
            bb[v] = INF
        return (-1 if mu == INF else mu), len(tf) + len(tb)

    res = {}
    stat = [0, 0]  # nodes touched by bidirectional searches, searches

    def many_better(k):
        return k >= 2 and stat[1] and stat[0] * k > n * stat[1]

    def run_forward(s, ts):
        found, _ = one_to_many(adj, fb, s, ts)
        base = s * size
        for t in ts:
            res[base + t] = found.get(t, -1)

    def run_backward(t, ss):
        found, _ = one_to_many(reverse_graph(), bb, t, ss)
        for s in ss:
            res[s * size + t] = found.get(s, -1)

    bysrc = {}
    for s, t in zip(qs, qt):
        if s != t:
            g = bysrc.get(s)
            if g is None:
                bysrc[s] = {t}
            else:
                g.add(t)

    rest = {}
    for s, ts in bysrc.items():
        if len(ts) >= 64:
            full(adj, fb, s, ts, s * size)
        else:
            rest[s] = ts

    if rest:
        s0 = next(iter(rest))
        t0 = rest[s0].pop()
        d, cnt = bidir(s0, t0)
        res[s0 * size + t0] = d
        stat[0] += cnt
        stat[1] += 1
        if not rest[s0]:
            del rest[s0]

    left = {}
    for s, ts in rest.items():
        if many_better(len(ts)):
            run_forward(s, ts)
        else:
            left[s] = ts

    bytgt = {}
    for s, ts in left.items():
        for t in ts:
            g = bytgt.get(t)
            if g is None:
                bytgt[t] = [s]
            else:
                g.append(s)
    for t, ss in bytgt.items():
        if len(ss) >= 64 or many_better(len(ss)):
            run_backward(t, ss)

    for s, ts in left.items():
        base = s * size
        todo = [t for t in ts if base + t not in res]
        for i, t in enumerate(todo):
            k = len(todo) - i
            if many_better(k):
                run_forward(s, todo[i:])
                break
            d, cnt = bidir(s, t)
            res[base + t] = d
            stat[0] += cnt
            stat[1] += 1

    return [0 if s == t else res[s * size + t] for s, t in zip(qs, qt)]


class _Ctx:
    strict = True
    object_hook = None
    object_pairs_hook = None
    parse_float = float
    parse_int = int
    parse_constant = None
    memo = {}


TB = bytes(44 if i in (9, 10, 13, 32) else i for i in range(256))


def main():
    gc.disable()
    global scan
    scan = make_scanner(_Ctx)
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as fh:
            raw = fh.read().rstrip()
        data = scan("[" + raw.translate(TB).decode() + "]", 0)[0]
        answers = solve(data)
        path = os.path.join(out_dir, name[:-3] + ".out")
        with open(path, "w") as out:
            out.write("\n".join(map(str, answers)) + "\n")
        try:
            os.chmod(path, 0o644)
        except OSError:
            pass
    sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
