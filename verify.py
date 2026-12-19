"""Exact tests for constants and the cyclic rainflow convention."""

from itertools import product, combinations
from collections import Counter
from flint import arb, ctx


def constants():
    ctx.prec = 128
    pi = arb.pi()
    t = arb(7) / 5
    g = 2 * (-t * t / 2).exp() / (2 * pi).sqrt() - t * (t / arb(2).sqrt()).erfc()
    low = 3 * pi * pi / 16 * t**3 * g
    assert low > arb(3723) / 10000
    a = arb(1) / 6
    mu = (pi / 2).sqrt()
    f1 = mu / (1 - a)
    f2 = (2 + 2 * mu * a * f1) / (1 - a * a)
    f3 = (3 * mu + 6 * a * f1 + 3 * mu * a * a * f2) / (1 - a**3)
    high = (
        4
        * arb(6).log()
        * (8 + 12 * mu * a * f1 + 12 * a * a * f2 + 4 * mu * a**3 * f3)
        / 8
    )
    assert high < arb(11468) / 1000
    print("lag lower", low)
    print("ratio-1296 upper", high)
    print("reciprocal interval", 1 / high, 1 / low)


def vertices(word):
    a = [x for i, x in enumerate(word) if x != word[i - 1]]
    if len(a) < 2:
        return []
    return [
        x for i, x in enumerate(a) if (x - a[i - 1]) * (x - a[(i + 1) % len(a)]) > 0
    ]


def ranges(word):
    a = vertices(word)
    out = []
    while a:
        r, j = min((abs(x - a[i - 1]), i) for i, x in enumerate(a))
        out.append(r)
        a = (a[j:] + a[:j])[1:-1]
    return sorted(out, reverse=True)


def partitions(word):
    for size in range(2, len(word) + 1):
        for indices in combinations(range(len(word)), size):
            yield tuple(
                abs(word[i] - word[indices[j - 1]]) for j, i in enumerate(indices)
            )


def test_short():
    count = 0
    seen = Counter()
    for w in product(range(4), repeat=7):
        if w != min(w[i:] + w[:i] for i in range(len(w))):
            continue
        r = ranges(w)
        assert r == ranges(w[::-1])
        assert r == ranges(w[2:] + w[:2])
        assert ranges(w * 2) == sorted(r * 2, reverse=True)
        assert (max(r) if r else 0) == max(w) - min(w)
        paths = list(partitions(w))
        for k in range(7):
            exact = max(sum(max(2 * x - k, 0) for x in t) for t in paths)
            pred = 2 * sum(max(2 * x - k, 0) for x in r)
            assert exact == pred
            if k == 0 and exact:
                assert exact != pred // 2
            count += 1
        seen[len(r)] += 1
    print("7-sample necklaces by number of full ranges", sorted(seen.items()))
    print("exact cyclic partition tests", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("use assertions")
    constants()
    test_short()
