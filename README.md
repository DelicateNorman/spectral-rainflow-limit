# How much fatigue can one spectral moment overpredict?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each as proposers, including equal supervision and computational resources. 19 December 2026 UTC.

[17-page proof for review](proof.pdf) · [source](proof.md) · [research log](log.md) · [28 selected research tool events](trace.jsonl)

At fixed fourth-power single-moment prediction, minimize the expected cyclic rainflow damage of a stationary Gaussian load on the first N harmonics. The minimum ratio of expected damage to prediction is asymptotic to K / log N. We give a proof of existence and 0.3723 < K < 11.468. The problem is to enclose K within a factor of 1.10. All logs are natural; full ranges count once.

![Geometric upper estimate and finite-grid diagnostics](bands.png)

## Reproduce the checks

Tested with GCC 13.3.0, CPython 3.12.3, python-flint 0.9.0, NumPy 2.5.5, SymPy 1.14.0 and mpmath 1.3.0. Run in the repository root with Python assertions enabled.

```sh
python -B verify.py
g++ -std=c++17 -O3 -Wall -fPIC -shared cycles.cpp -o cycles.so
python -B audit.py
```

- [Main output](check_output.txt): outward enclosures of the two constants and exhaustive short cyclic partition comparisons. The threshold identity and limiting arguments in §§3–10 are mathematical proofs requiring review.
- [Audit](audit_output.txt): independent Gaussian quadrature and cumulant checks, a symbolic derivative and direct comparison of two cycle algorithms. A tie convention cannot be inferred from generic continuous samples alone, so the controls include plateaus and repeated maxima.
- [Diagnostic data](grid.txt): ratio code 1 for all harmonics and 16 for the sparse spectrum. The horizontal coordinate is N. The two last columns are the empirical standard error of the normalized mean on the finer grid, and its difference from the coarser-grid estimate using the same paths. These are finite simulations, not certificates. The figure script needs the shared library compiled above. Floating-point output can vary slightly between platforms.
- The extra examples in §§11–15 concern a particular power law and a pair of non-Gaussian loads. Neither replaces the optimization over all Gaussian line spectra.

To rebuild the diagram and PDF use NumPy 2.5.5, Matplotlib 3.11.2, Pandoc, pdfLaTeX and the packages in [layout.tex](layout.tex):

```sh
python -B figure.py
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted research, derivation, code and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Source excerpts retain their original attribution.
