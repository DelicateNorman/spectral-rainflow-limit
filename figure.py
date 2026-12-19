"""Illustration only: grid-based counting is not a bound for the continuum optimum."""

from audit import calc
import numpy as np
import matplotlib.pyplot as plt


def upper(b):
    a = b ** (-0.25)
    mu = np.sqrt(np.pi / 2)
    e1 = mu / (1 - a)
    e2 = (2 + 2 * a * mu * e1) / (1 - a * a)
    e3 = (3 * mu + 6 * a * e1 + 3 * mu * a * a * e2) / (1 - a**3)
    return np.log(b) * (8 + 12 * mu * a * e1 + 12 * a * a * e2 + 4 * mu * a**3 * e3) / 8


def estimate(n, ratio, rng, reps=240):
    k = np.arange(1, n + 1)
    if ratio == 1:
        v = k ** (-1.5)
    else:
        v = np.zeros(n)
        for j in range(int(n).bit_length()):
            i = ratio**j
            if i > n:
                break
            v[i - 1] = 1 / np.sqrt(i)
    v /= (np.sqrt(k) * v).sum()
    m = 16 * n
    spec = np.zeros(m // 2 + 1, dtype=complex)
    damage = np.empty((reps, 2))
    for i in range(reps):
        spec[1 : n + 1] = (
            (m / 2)
            * np.sqrt(v)
            * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        )
        x = np.fft.irfft(spec)
        damage[i] = [calc(x) / 128, calc(x[::2]) / 128]
    d = damage.mean(0)
    se = damage[:, 0].std(ddof=1) / np.sqrt(reps)
    assert np.all(damage[:, 0] >= damage[:, 1] - 1e-9)
    print(ratio, n, d[0], se, d[0] - d[1])
    return d[0], se


rng = np.random.default_rng(91207)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 4), layout="constrained")
teal, orange, navy = "#027b76", "#bb5428", "#233c52"
b = np.unique(np.rint(np.geomspace(10, 1e6, 300)))
ax.semilogx(b, upper(b), color=teal)
ax.plot([1296], [upper(1296)], "o", c=orange)
ax.annotate(
    "1296   /   11.47",
    (1296, upper(1296)),
    xytext=(-40, 25),
    textcoords="offset points",
    color=orange,
)
ax.set(
    xlabel="Integer frequency ratio",
    ylabel="Upper bound on the limit",
    title="Geometric construction",
    ylim=(10.5, 20),
)
print("ratio (1 = power law), N, mean, standard error, fine minus coarse")
for b, c, label in [(1, teal, "All harmonics"), (16, orange, "Powers of 16")]:
    ns = np.array([16, 256, 4096])
    y, e = np.array([estimate(n, b, rng) for n in ns]).T
    bx.errorbar(ns, y, yerr=2 * e, marker="o", capsize=3, c=c, label=label)
bx.set(
    xscale="log",
    xlabel="Maximum harmonic N",
    ylabel="Damage / single-moment prediction",
    title="Finite grid   /   simulation",
)
bx.legend(frameon=False)
for a in [ax, bx]:
    a.grid(axis="y", alpha=0.2)
    a.spines[["top", "right"]].set_visible(False)
    a.title.set_color(navy)
fig.savefig("bands.png", dpi=210)
