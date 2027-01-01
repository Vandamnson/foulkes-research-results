# A sublinear first-row threshold at every gap

Research draft, 1 January 2027. The proof concerns ordinary multiplicities over $\mathbb C$ and uses the earlier drafts linked below. Independent mathematical review and formal verification are pending.

## 1. Statement

For $1\le a\le b$ and $\lambda\vdash ab$, write
$$
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Proposed theorem.** For all sufficiently large $a$, uniformly in $b$ and the height,
$$
               \boxed{\quad \lambda_1\ge a+a^{.999}
                         \quad\Longrightarrow\quad S\le T .\quad}       \tag{1}
$$
The new case is $b=a+1$. In particular, along any sequence of failures with $a\to\infty$, one would have $\lambda_1/a\to1$. There is no effective threshold for $a$ here. The argument makes no assertion about the kernel of the canonical Foulkes–Howe map.

Set $g=b-a$. The case $g=0$ is equality. Use [the earlier first-row argument](../two-unit-receivers/Proof.md#1-statement) for $g\ge2$. We give the adjacent argument next.

## 2. Which adjacent diagrams need consideration

Use $b=a+1$. The source vanishes at height greater than $a$ by Pieri. Otherwise pad by zeros through row $a$. Given a length $c$, write $\omega,\nu$ for the partitions of positive deficits $c-\lambda_i$ and positive excesses $\lambda_i-c$, respectively, in decreasing order. Missing parts are zero.

**Local assertion.** Suppose along a sequence $a\to\infty$ that
$$
       \sum_{i\le a}|\lambda_i-a|\le a^{1+o(1)},\qquad
             \#\{i\le a:\lambda_i=c\}\ge a^{1-o(1)}.                  \tag{2}
$$
Assume there are indices satisfying
$$
 \begin{split}
 500\le h\le a^{o(1)},\quad \omega_h\ge .6a,\qquad&
                      \omega_h-\omega_{h+1}\ge a^{1-o(1)},\\
 1\le j\le a^{.003},\quad \nu_j\ge a^{.998},\qquad&
                      \nu_j-\nu_{j+1}\ge a^{.997}.
 \end{split}                                                         \tag{3}
$$
Then eventually
$$
                          T\ge \exp(a^{.52})\, S .                     \tag{4}
$$

To deduce (1), suppose there are failures in the stated range along a sequence with $a\to\infty$ and $g=1$. The [distance bound](../leading-rows/Proof.md#the-proposed-bound) gives the first inequality of (2). At least half the lengths lie at distance at most twice their mean absolute deviation from $a$. These admit $a^{o(1)}$ possible values, so a mode $c$ satisfies (2), with $1+|c-a|\le a^{o(1)}$.

The [fixed-gap result](../fixed-centers/Proof.md) at distance $499$ gives $\lambda_{a-499}=O(1)$ on these failures. In particular $\omega_{500}=a+O(a^{o(1)})$. There are $a^{o(1)}$ parts of $\omega$ above $.6a$, since $|\omega|+|\nu|\le a^{1+o(1)}$. The drops from position $500$ to the first part below $.6a$ have sum at least $.3a$ eventually, giving the first cut. Also $\nu_1\ge a^{.999}-a^{o(1)}$. At most $a^{.001+o(1)}$ parts of $\nu$ are at least $\nu_1/2$, so one of their drops is at least $a^{.998-o(1)}$. This gives the second cut. Thus (4) excludes the proposed failures.

## 3. A split by the number of high occupations

Suppose (2)–(3) and $S>0$. Set $\alpha=(c,\omega),\ \beta=\nu,\ \epsilon=(-1)^c,\ d=c-b$. The [determinant twist](../harmonic-restoration/Proof.md#6-what-remains-for-the-ordinary-comparison) identifies
$$
                 S=H_a^\epsilon(\omega,\nu;d),\qquad
                 T=H_b^\epsilon(\alpha,\beta;d+1).
$$
Use the [ordered-site notation](../ordered-site-interpolation/Proof.md#1-the-comparison) and the [alphabet conventions](../sparse-excess-channel/Proof.md#1-statement). At site $p$, let $t_p$ be the exponent of the $j$-th excess letter $y$ and $K_p$ the sum of both degrees. Use the orthonormal monomial basis for the factorial norm.

Apply the [occupation bound](../site-occupation-bounds/Proof.md#1-a-small-number-of-ordered-sites) with $\xi=.52,\eta=.005,C=110$. The total degree is at most $a^{1+o(1)}$ and the rank slack is the frequency of $c$. This gives a harmonic highest space $F_0$ of dimension at least $S/2$ with the original signed degrees and the required permutation character outside $\lceil a^{.48}\rceil$ ordered sites. Every unit vector has squared norm at most $a^{-110}$ where $\max K_p>a^{.525}$.

Compress to $F_0$ the orthogonal monomial projection for the event
$$
                        \#\{p:t_p>a^{.437}\}>a^{.43}.                  \tag{5}
$$
At least one of the following spectral subspaces has dimension at least $S/4$.

* On the subspace of eigenvalues at most $a^{-101}$, every unit vector gives squared norm at most $a^{-100}$ to the union of (5) and the preceding total-degree exception. [Two modes at high occupations](Squeeze.md) gives (4). It uses a second isometry at the exceptional sites and [prescribed cell removals](Trim.md) to correct the small possible overshoot in earlier rows.
* On the complementary subspace every unit vector gives squared norm at least $a^{-101}$ to (5). In particular the event of at least $\lfloor a^{.38}\rfloor$ sites with $t_p\ge a^{.437}$ has squared norm at least $a^{-110}$. [The transfer to a single class of receivers](UniformReceiver.md) gives (4). A short interval of excess degrees identifies the receiver sites in the test for injectivity, even after averaging their positions.

This proves (4) and hence (1). The split applies to subspaces of the source. Neither event is imposed as an extra hypothesis on $\lambda$. $\square$
