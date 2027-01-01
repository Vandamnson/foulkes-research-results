# The marked transfer at every second row

Work over $\mathbb C$ with $m\ge2$ labelled donors of degree $b\ge m$. Put $e=b-m+1$. Mark donor $x$, take a new receiver $w$, and write $I$ for the $m-1$ unmarked donors. Use $D_{w,S}=\prod_{i\in S}E_{w,i}$, with $E_{w,i}=w\cdot\partial_{v_i}$.

**Theorem.** On $((S^b V)^*)^{\otimes m}$ the kernel of
$$
                      E_{w,x}^{e+1}D_{w,I}
$$
is precisely $\mathbf S_{(b^m)}V^*$ with multiplicity one, zero when $\dim V<m$. No permutation symmetry is required.

This removes the restriction on the second part in the [earlier marked theorem](../labelled-factors/Marked.md). We need only the [overlap lemma](Overlap.md#4-an-overlap-lemma-for-one-positive-row), whose proof is independent of the local calculation for three donors. We use slot weights twisted by $\det^{-b}$ in the proof.

## 1. An unmarked donor

Take $f$ in the kernel and put $T=D_{w,I}f$. This operation is injective by the elementary degree test. The $x,w$ weights of $T$ are $0,-e$. Since $E_{w,x}^{e+1}T=0$, the two-slot strings give $E_{x,w}T=0$. Thus $T$ has precisely the type $(0,-e)$ on $x,w$ if nonzero.

Fix $y\in I$. In the order $x,w,y$ put $K=D_{w,I\setminus\{y\}}f$. The weights are $(0,-e-1,0)$ for $K$ and $(0,-e,-1)$ for $T=E_{w,y}K$. Project onto an irreducible three-slot summand supporting $T$. Its label interlaces the two-slot type of $T$, hence is
$$
                (p,-q,-p-e-1+q),\qquad p\ge0,\quad 0\le q\le e .
$$

In this copy let $(l,-e-1-l)$ be a middle row of $K$ with maximal $l$ in the Gelfand–Tsetlin basis. The bottom entry is zero. We have $0\le l\le p-q$ by interlacing. If $q>0$, the move to $(l+1,-e-1-l)$ is admissible under $E_{w,y}$. It has a nonzero coefficient by [Molev, Theorem 2.3](https://arxiv.org/pdf/math/0211289#page=11). No smaller $l$ can contribute to this new row, and a larger one is absent. This contradicts the unique middle row $(0,-e)$ of $T$. Thus $q=0$.

## 2. Propagation

Every block of $n$ slots containing $x,w$ has at most $n-2$ positive parts by interlacing, and has negative sum. The preceding argument proves it has exactly one negative part at $n=2,3$. Induct by extending the common complement of two unmarked donors. Project onto the type of the full block and then of the common complement, preserving both intermediate support conditions by nesting. Under the automorphism $g\mapsto g^{-\mathsf T}$ all types are reversed and negated. The common complement of size $c=n-2$ has one positive and at most $c-2$ negative parts, and the two intermediate types each have one positive part. By interlacing the full type has at most two positive parts. The [overlap lemma](Overlap.md#4-an-overlap-lemma-for-one-positive-row) excludes two. This proves the induction.

At $n=m+1$, the sum is $-b$ and the smallest part is at least $-b$ by polynomiality before the twist. The only possible type is $(0^m,-b)$. Untwisting and applying matrix Cauchy forces letter type $(b^m)$, since the injection taking $f$ to $T$ is letter-equivariant. Conversely this type occurs once in the input by its determinant character, and cannot have an output of receiver degree $b+1$. This proves the theorem.
