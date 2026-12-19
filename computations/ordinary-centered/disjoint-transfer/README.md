# Overlapping transfers for ordinary Foulkes coefficients

Local proof drafts, 14 December 2026. Characteristic zero. Independent mathematical review pending.

Let $1\le a<b$, $k=b-a$, and $\lambda\vdash ab$. Set
\[
                 S=[s_\lambda]h_a[h_b],\qquad
                 T=[s_\lambda]h_b[h_a].
\]
If the partition has more than $a$ rows the source is zero by Pieri. Otherwise pad to $a$ parts with zeros. Write $r,s$ for the numbers of rows strictly below and above $b$ respectively.

**Finite comparison.** The drafts give $S\le T$ under each of the following conditions.

* $\lambda_a\ge13k$ for any gap.
* $\lambda_a\ge3$ for $k=1$, or $\lambda_a\ge6$ for $k=2$.
* For $k\ge3$, take $M=p-1$ for the least prime $p>k$, and $n=4M$ (or $n=12$ for gap three). It suffices that $a\ge n+4k$ and $\lambda_a\ge n+4k+1$. The smaller thresholds $a\ge n$ and $\lambda_a\ge n+1$ suffice if $b$ is odd or $\max(r,s)>2(k-1)$.

For $a\ge2$ the first three conditions involving only $a,k,\lambda_a$ may use $k_0=\min(k,\max(0,\lambda_2-a))$ in place of $k$, with automatic comparison at $k_0=0$. The gap-one line recovers a previous result included here for continuity. The earlier [adjacent work](../../ordinary-1015/bottom-comparison.txt) reaches two columns using additional arguments.

**Asymptotic consequence.** Combining with the earlier slot interpolation draft, $\lambda_a\ge C\sqrt b(\log b)^2$ suffices for all large $b$ and all $a\le b$ with an absolute $C$. For $a\ge b/2$ one logarithm suffices. Only this consequence uses the asymptotic interpolation argument and the quadratic stabilization theorem.

## Reading order

1. [Transfers.md](Transfers.md) constructs the map, proves the Taylor coefficient identity, and shows that every kernel vector is killed by products of $k$ root operators on disjoint pairs.
2. [Matching.md](Matching.md) characterizes the simultaneous kernel of those products in a range including the cases needed here. This is the key step for the exceptional shapes.
3. [Surplus.md](Surplus.md) compares the two multiplicities by two separate lower bounds on the target. It uses [Two.md](Two.md) for gap two. Sections 5 and 6 contain the interpolation and width consequences.
4. [Review.md](Review.md) explains the main proof checks and the limits of the evidence.

**What remains open here.** These arguments do not resolve the unrestricted ordinary conjecture. In particular the new transfer requires full columns, and it gives no bound on its own for $\ell(\lambda)<a$. No claim about the rank of the canonical Foulkes–Howe map, priority or formal verification is intended.

## Reproduce

In this directory run the following with Python 3.10 or later and assertions enabled. The tests use only the standard library.

~~~sh
python3 -B reproduce.py
~~~

The script verifies the manifest, then compares three independently regenerated records with the saved text. The coefficients test is the longest. No computed rank or finite search is required for the stated comparisons. The archive contains the earlier local mathematical dependencies used in the proofs and the helper files used by the checks. Older drafts also mention exploratory computations outside the archive.

