# A measure for the map that counts every halving

**Status** · A worked model with a specified sampling rule. The abstract calculation is independent of the Collatz conjecture. The proposed series is one way of making a loose question precise. It makes no prediction about how long 27 takes to reach 1.

## What gets sampled?

The plot uses $C(x)=x/2$ on even inputs and $C(x)=3x+1$ on odd inputs. We extend exactly that rule to the 2-adic integers $\mathbb Z_2$. Borel probabilities are invariant when $\nu(C^{-1}A)=\nu(A)$ for every Borel set $A$.

Let $m$ be Haar probability on the additive group $\mathbb Z_2$. Each congruence class modulo $2^k$ has mass $2^{-k}$. Let $U=1+2\mathbb Z_2$ and let $h(A)=2m(A\cap U)$ be uniform sampling on odd inputs. Here **natural** means that we start a block with law $h$, count one visit at each ordinary step until just before the next odd term, and divide expected visits by expected block length. This specifies both the input law and the clock.

A quick test rules out full Haar for this clock. An even input maps to an even value precisely when it is divisible by four. Every odd input maps to an even value. Hence $m(C^{-1}(2\mathbb Z_2))=1/4+1/2=3/4$, while $m(2\mathbb Z_2)=1/2$.

## Odd returns

For $x\in U$ write $j=\nu_2(3x+1)$ and $S(x)=(3x+1)/2^j$. The exceptional input $x=-1/3$ has no odd return and has zero $h$-mass. Define $b_j(y)=(2^j y-1)/3$ for $y\in U$, $j\ge 1$. Each $b_j(U)$ is a single odd class modulo $2^{j+1}$ of $h$-mass $2^{-j}$. These classes are disjoint and cover the returning inputs. A subscript star denotes the distribution after applying a map.

Write $\rho_j=(b_j)_*h$, the law of $b_j(Y)$ for $Y$ uniform on $U$. An affine change of variables sends the uniform law to the uniform law on this class. Thus

```math
h=\sum_{j\ge 1}2^{-j}\rho_j,\qquad
C^{j+1}(b_j(y))=S(b_j(y))=y.
```

It follows that $S_*h=h$. A reference for the odd Haar law and the geometric valuations is [Tao, Remark 1.10 (arXiv version)](https://arxiv.org/pdf/1909.03562#page=7). The shortcut map that divides immediately after an odd step counts steps differently.

## A testable totient-weighted Dirichlet series

For real $s>1$ let $w_j(s)=\varphi(2^j)(2^j)^{-s}$. The following series is supported on powers of two, takes values in finite measures, and records the $j+1$ visits in each block. Here $(C^r)_*\rho_j(A)=\rho_j((C^r)^{-1}A)$.

```math
D_s=\sum_{j\ge 1} w_j(s)\sum_{r=0}^{j}(C^r)_*\rho_j,\qquad
Z_s=\sum_{j\ge 1}(j+1)w_j(s),\qquad \mu_s=D_s/Z_s .
```

Since $\varphi(2^j)=2^{j-1}$, the weights are $q^j/2$ with $q=2^{1-s}\in(0,1)$, and $Z_s=q(2-q)/(2(1-q)^2)$. This proves convergence in total variation and normalizes $\mu_s$ to a probability. The totient here encodes a geometric weight.

**Proposition.** Within this family, $\mu_s$ is invariant for $C$ exactly at $s=2$.

**Proof.** Pushing every block forward shifts each visit by one step. The intermediate visits cancel, leaving

```math
C_*D_s-D_s=\sum_{j\ge 1} w_j(s)(h-\rho_j).
```

On the disjoint set $b_k(U)$ this difference has mass $2^{-k}\sum_j w_j(s)-w_k(s)$. It can vanish for every $k$ only if the normalized weights are $2^{-k}$. Their consecutive ratio is $q$, so $q=1/2$ and $s=2$. Conversely those weights reconstruct $h$, proving invariance.

## What the answer actually measures

At $s=2$, $w_j=2^{-j}/2$ and $Z_2=3/2$. Thus $\mu_2$ implements the stated selection rule, with an expected block length of three. It puts mass $1/3$ on odd inputs. For each $\ell\ge1$ a block of length $j+1$ visits $2^\ell U$ once if $j\ge\ell$ and zero times otherwise. At that visit the value is $2^\ell Y$. Consequently

```math
\mu_2(2^\ell U)=\frac13\sum_{j\ge\ell}2^{-j}=\frac{2^{1-\ell}}3,\qquad
\frac{d\mu_2}{dm}(x)=
\begin{cases}
2/3 & x\text{ odd},\\
4/3 & x\text{ even}.
\end{cases}
```

The density holds almost everywhere by uniformity on each class and $m(2^\ell U)=2^{-\ell-1}$. A direct check gives $\mu_2(C^{-1}A)=\frac23m(A)+\frac23m(A\cap 2\mathbb Z_2)=\mu_2(A)$. Uniqueness above concerns only this family. For instance, the orbit of 0 also gives an invariant point mass.

## Why this cannot explain 27

The 2-adic delay map $D(x)=(x,Cx,C^2x)$ sends this law to $D_*\mu_2$ on $\mathbb Z_2^3$. It is invariant under the update $(x,y,z)\mapsto(y,z,Cz)$ because delay and update commute. The first coordinate recovers $x$.

The displayed integer trace stops at the first 1 after 111 transitions from 27. If we continue it indefinitely, its long-run time average puts mass $1/3$ on each of $(1,4,2)$, $(4,2,1)$ and $(2,1,4)$. This follows from that finite calculation alone. There is no reason to infer a new invariant law from the shape of the finite plot.

## Reproduction

Run `python3 -m unittest discover -s tests -v` from the repository root. The [standard-library tests](../tests/test_rupert_math.py) enumerate both counts, check inverse branches and test the invariant law on every class through modulus $2^{13}$. These finite tests complement the argument above.
