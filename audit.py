"""Independent checks of the periodic convention, constants and equal-spectrum example."""

from itertools import product
import ctypes as ct
from pathlib import Path
import numpy as np
import mpmath as mp
import sympy as s
from verify import ranges

func = ct.CDLL(str(Path(__file__).with_name("cycles.so").resolve())).cyclic4
func.argtypes = [
    np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS"),
    ct.c_int,
]
func.restype = ct.c_double


def calc(word):
    x = np.ascontiguousarray(word, dtype=np.float64)
    d = func(x, len(x))
    if d < 0:
        raise ValueError("unclosed stack")
    return d


def compare():
    n = 0
    for w in product(range(4), repeat=8):
        assert calc(w) == sum(r**4 for r in ranges(w))
        n += 1
    print(n, "integer records: streaming versus shortest pair")
    rng = np.random.default_rng(3913)
    for _ in range(1200):
        x, y = rng.integers(-8, 9, size=(2, 30))
        r = np.zeros((3, 15), dtype=int)
        for row, w in zip(r, [x, y, x + y]):
            a = ranges(list(w))
            row[: len(a)] = a
            assert sum(row**4) == calc(w)
        assert min(np.cumsum(r[0] + r[1] - r[2])) >= 0
    print("1200 full prefix comparisons and 3600 longer stack checks")
    assert calc([0, 2, 0, 2]) == 32 and calc([1, 1, 1]) == 0
    assert calc([0, 1, 0, -1]) == 16
    assert calc([0, 2, 0, 2]) != 16


def analytic():
    mp.mp.dps = 52
    t = mp.mpf(7) / 5
    g = mp.sqrt(2 / mp.pi) * mp.quad(
        lambda x: (x - t) * mp.exp(-x * x / 2), [t, mp.inf]
    )
    print("lag integral", mp.nstr(3 * mp.pi**2 / 16 * t**3 * g, 25))
    # Cumulants of the infinite Rayleigh sum.
    m = mp.sqrt(mp.pi / 2)
    c1, c2, c3, c4 = [
        v / (1 - mp.mpf(6) ** (-i))
        for i, v in enumerate(
            [
                m,
                2 - m * m,
                2 * m**3 - 3 * m,
                8 - 12 * m * m - 3 * 4 + 24 * m * m - 6 * m**4,
            ],
            1,
        )
    ]
    moment = c4 + 4 * c3 * c1 + 3 * c2 * c2 + 6 * c2 * c1 * c1 + c1**4
    print(
        "comb via cumulants",
        mp.nstr(mp.log(1296) * (1 - mp.mpf(1) / 1296) * moment / 8, 25),
    )
    h, R, U, V = s.symbols("h R U V", real=True)
    angle = 3 * h * V / R
    trial = R * s.cos(angle) + h * (U * s.cos(3 * angle) + V * s.sin(3 * angle))
    second = s.expand(s.diff(16 * trial**4, h, 2).subs(h, 0) / 2)
    assert s.expand(second - 96 * R**2 * U**2 - 288 * R**2 * V**2) == 0
    print("trial coefficient", second, "expectation", 2 * (96 + 288))
    print("mixed coefficient", 128 * (2 + 3))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("use assertions")
    analytic()
    compare()
