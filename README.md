# Collatz · Rupert · Delay Embedding

> Exploring Collatz trajectories through delay embeddings, phase portraits,
> and questions about the Euler totient function φ.

[Visualization availability](#interactive-visualization)
[![Python](https://img.shields.io/badge/python-3.10%2B-4bb6ff?style=flat-square)](https://www.python.org/)
[![Plotly](https://img.shields.io/badge/plotly-interactive-00e5cc?style=flat-square)](https://plotly.com/python/)

## Preview

![Collatz Rupert Delay Embedding Preview](docs/assets/preview.png)
---

## Why This Matters Now

This project is positioned as a **post-2025 geometric reformulation** effort, not just
another Collatz visualizer. In particular, it is motivated by the Noperthedron-era
discussion (Steininger & Yurkevich, 2025) that renewed interest in Rupert-style
geometric encodings of arithmetic dynamics.

The working teaser conjecture for this repo is:

> For the delay-hull family built from Collatz trajectories, convergence behavior should
> be equivalent to eventual geometric stabilization (Rupert-admissible finite horizons),
> while non-convergent behavior should force non-compact or non-Rupert limit geometry.

This is a research program statement, not a proved theorem here; see
`docs/CLAIMS_AND_NONCLAIMS.md` for exact claim boundaries.

---

## Overview

This repository studies the Collatz trajectory of **n = 27** through delay
embeddings. It is the smallest positive starting value whose **total stopping
time** exceeds 100 transitions under the map below. We count transitions to
the first 1, including every individual halving.

```
n = 27  →  111 transitions (112 terms)  →  peak value 9,232  →  1
```

The interactive Plotly visualization (4 tabs: funnel, 2-D embed, 3-D phase portrait,
sequence log) is described below; see [availability status](#interactive-visualization) before attempting to run it.

---

## The Collatz Map

For any positive integer n:

```
x(t+1) = x(t) / 2          if x(t) is even
x(t+1) = 3·x(t) + 1        if x(t) is odd
```

The **conjecture** (still unproven) is that every positive integer eventually reaches 1.

### What we observe for n = 27

**Finite observation.** The trajectory first falls below 27 at step 96 and reaches 1 at step 111.
Among starts from 1 through 100, the longest total stopping time is 118,
attained by 97. The multiplicative order calculations below do not explain
these stopping times.

---

## Delay Embedding

A delay embedding reconstructs a phase portrait from a scalar time series x(t) by
forming vectors of lagged values. With lag τ = 1:

| Dimension | Coordinates |
|-----------|-------------|
| 2-D | (x(t), x(t+1)) |
| 3-D | (x(t), x(t+1), x(t+2)) |

### What the 2-D plot shows

Every point lies on exactly one of two affine lines, determined by the parity of x(t):

| Parity of x(t) | Next value | Slope in embedding |
|----------------|------------|--------------------|
| Even | x(t)/2 | 1/2 |
| Odd | 3·x(t)+1 | 3 |

The number φ(2^k) counts all odd classes modulo 2^k. A finite trajectory
may revisit a class or miss it entirely. An empirical count must specify
the trajectory, which terms are included, and the scale k.

### What the 3-D portrait shows

For positive inputs, an odd step is always followed by an even step.
Consecutive even steps are also possible. A spiral in the plot does not
by itself establish any period modulo 2^k.

---

## Connection to the Euler Totient Function φ

The algebraic identities below apply to specified sets of integers.
Drawing conclusions about a single trajectory requires additional evidence.

### 1 · Multiplicative order and orbit lengths

For multiplication by 3 on odd classes modulo 2^k,

```
ord_{2^k}(3) = λ(2^k) = φ(2^k) / 2 = 2^{k-2}     (k ≥ 3)
```

where λ is the Carmichael function. This describes repeated multiplication
by 3. Collatz also adds 1 and divides by powers of 2.

### 2 · A primitive root modulo 27

The key algebraic fact is:

```
ord_{27}(2) = 18 = φ(27)
```

**2 is a primitive root mod 27.** The powers {2¹, 2², ..., 2¹⁸} cycle through *all*
φ(27) = 18 invertible classes before repeating. This calculation alone
implies no stopping-time record. A comparison using the order of 2
modulo 24 is undefined because gcd(2, 24) = 2.

### 3 · Exact counts for one Syracuse step

The odd-to-odd Syracuse step is S(n) = (3n+1) / 2^{ν₂(3n+1)}, where ν₂
counts factors of 2. For integers k ≥ 2 and 1 ≤ j < k, distinguish two questions.

```
Exactly j halvings     # { odd n in [1, 2^k] : ν₂(3n+1) = j } = 2^{k-j-1}
At least j halvings    # { odd n in [1, 2^k] : ν₂(3n+1) ≥ j } = 2^{k-j}
```

For **at least** j, the congruence 3n + 1 ≡ 0 (mod 2^j) selects one
odd class because 3 is invertible. This count also holds at j = k.
For **exactly** j, the congruence 3n + 1 ≡ 2^j (mod 2^{j+1}) selects
one odd class at the finer scale. Each full interval contains half
as many starts in that class.

For k = 5 and j = 2, eight inputs qualify for at least two halvings.
They are 1, 5, 9, 13, 17, 21, 25 and 29. Only 1, 9, 17 and 25 qualify
for exactly two. Both rows count starting values across a full interval.
Neither specifies frequencies along the trajectory of 27.

### 4 · Density of odd integers

Exactly half the classes modulo 2^k are odd for k ≥ 1.

```
φ(2^k) / 2^k  =  1/2     for all k ≥ 1
```

This identity alone does not give a scaling law for points in a delay plot.

### 5 · Stopping time and totient: statistical connection

Do odd starting values n > 1 for which 2 is a primitive root modulo n
tend to have longer total stopping times than other odd starts of
similar size? This is an untested hypothesis here.

### Summary table

| Connection | Type |
|---|---|
| ord_{2^k}(3) = φ(2^k)/2 for k ≥ 3 | Exact algebraic identity |
| 2 is a primitive root modulo 27 | Exact algebraic identity |
| Syracuse count on [1, 2^k] for 1 ≤ j < k | Exact count of starting values |
| φ(2^k)/2^k = 1/2 for k ≥ 1 | Exact density of odd classes |
| 27 reaches 1 after 111 transitions and peaks at 9,232 | Finite observation |
| Total stopping time and primitive roots across similar-sized odd starts | Untested hypothesis |

---

## Interactive Visualization

**Availability:** The previously linked demo used the former owner's Pages address. A live demo under EncapsulatorP has not been verified. The advertised root files `generate_n27_plotly.py`, `collatz_n27_funnel.html`, and `docs/index.html` are absent from the current branch. The generation and hosting instructions below are historical reference until those files are restored and validated.

The file `collatz_n27_funnel.html` is a standalone Plotly visualization (~75 KB,
no server required). It contains four interactive tabs:

| Tab | Content |
|-----|---------|
| **Funnel (All n)** | All Collatz trajectories n ∈ [1, 80]; n=27 highlighted orange; Linear/Log-Y toggle |
| **Delay Embed 2D** | Scatter of (x(t), x(t+1)) for starts 2 through 80, with 27 highlighted in orange. Linear and log-log views. |
| **Phase Portrait 3D** | (x(t), x(t+1), x(t+2)) for n=27, colour-coded by time step; fully rotatable |
| **Sequence Log** | Bar chart (even=blue, odd=orange) + log₂ overlay, with peak annotation |

### Generate locally

```bash
pip install plotly
python generate_n27_plotly.py
# → writes collatz_n27_funnel.html
```

### Host on GitHub Pages

```bash
mkdir -p docs
cp collatz_n27_funnel.html docs/index.html
git add docs/
git commit -m "feat: add interactive Plotly n=27 funnel viz"
git push
# Then: Settings → Pages → Source: Deploy from /docs
# Expected URL after deployment (not verified live):
# https://encapsulatorp.github.io/collatz_rupert_delay_embedding/
```

---

## Repository Structure

```
collatz_rupert_delay_embedding/
├── generate_n27_plotly.py     # Regenerate the Plotly HTML from scratch
├── collatz_n27_funnel.html    # Standalone interactive visualization
├── docs/
│   └── index.html             # GitHub Pages entry point (copy of above)
└── README.md                  # This file
```

---

## Mathematical Background

### Euler totient φ(n)

φ(n) counts the positive integers up to n that are coprime to n. For prime powers:

```
φ(p^k) = p^{k-1} · (p − 1)
φ(2^k) = 2^{k-1}
φ(27)  = φ(3³) = 3² · (3−1) = 18
```

### Multiplicative order

When gcd(a, n) = 1, ord_n(a) is the smallest positive integer m such that a^m ≡ 1 (mod n).
If ord_n(a) = φ(n), then a is a **primitive root** mod n.

### Which invariant measure?

The odd-to-odd Syracuse map preserves uniform probability on the odd
2-adic integers. The map plotted here counts every halving. Sampling
uniform odd 2-adic starts and counting all visits up to but excluding
the next odd term gives the plotted rule an invariant probability with
mass 2/3 on even inputs and 1/3 on odd inputs.

[Definition, totient-weighted series and proof](docs/INVARIANT_MEASURE.md)

The totient weights reduce to a geometric law. This calculation is
independent of the Collatz conjecture. The specific orbit of 27 reaches
the cycle 1 → 4 → 2 → 1. Its long-run average, if continued, is supported
on three points. The finite delay plot supplies no evidence for a new
invariant distribution.

Run the [finite checks](tests/test_rupert_math.py) from the repository root
with `python3 -m unittest discover -s tests -v`.

---

## References

- Lagarias, J. C. (1985). *The 3x+1 problem and its generalizations.* Amer. Math. Monthly.
- Tao, T. (2019). *Almost all Collatz orbits attain almost bounded values.* arXiv:1909.03562.
- Ireland & Rosen. *A Classical Introduction to Modern Number Theory* — Ch. 4 (primitive roots).
- Takens, F. (1981). *Detecting strange attractors in turbulence.* Lecture Notes in Mathematics.
- Steininger & Yurkevich (2025). *Noperthedron* line of work (contextual motivation for
  Rupert-style geometric reformulations; treated as program context here, not as a proved implication).

---

## License

Code is released under the [MIT License](LICENSE). Research notes, proofs and
figures are released under [CC BY 4.0](LICENSE-CONTENT.md).

<img src="https://raw.githubusercontent.com/EncapsulatorP/EncapsulatorP.github.io/main/assets/onionline.svg" width="420" alt="Onionline: a wireframe torus turns into an onion and then into a Klein bottle. Free the onions from the torus.">

<sub>The “onionline” mark is decorative project artwork and does not modify or restrict either licence.</sub>

---

*"The 3x+1 problem is extraordinarily difficult. It is, perhaps, the simplest unsolved
problem in mathematics."* — Paul Erdős
