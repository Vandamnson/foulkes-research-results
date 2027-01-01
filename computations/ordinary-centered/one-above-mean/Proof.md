# Ordinary Foulkes one box above mean two

Research draft of 1 January 2027, developed with OpenAI Codex. The proof uses earlier drafts linked below and exact finite comparisons. Independent review and formal verification are pending.

## 1. Statement

Write $\lambda=(A,B,\nu)\vdash ab$, padding the first two rows with zeros if needed. Put $m=\ell(\nu)$ and $p=|\nu|$. For every $1\le a\le b$ we propose the characteristic-zero inequality
$$
      \boxed{\displaystyle p\le2m+1\quad\Longrightarrow\quad
           [s_\lambda] h_a[h_b]\le [s_\lambda]h_b[h_a].}
$$

Of the boxes to the right of column two and below row two, all but at most one must be matched to distinct rows of length one below row two. This criterion follows by summing $\nu_i-2$. For example the new boundary includes
$$
       (q,2^w,1^{q-3})\quad\text{and}\quad(q,q,2^w,1^{2q-5})
$$
as tails $\nu$ for every $q\ge5$ and $w\ge0$. It allows $A=B$, imposes no upper bound on $B$ or $q$, and leaves out tails such as $(q,q,2^w,1^{2q-6})$. The unrestricted conjecture remains open here.

## 2. Proof and guide to the calculations

By the [earlier theorem](../mean-two/Proof.md) we need only $p=2m+1$. Equality holds on the diagonal. Pieri gives zero source when $m+2>a$. Thus assume $b>a\ge m+2$. The [width-four result](../four-threes/Proof.md) allows us to take $q=\nu_1\ge5$.

Keep $\nu$ fixed and encode each multiplicity at $A\ge B\ge q$ by a copy of the binary irreducible $U_{A-B}=\operatorname{Sym}^{A-B}\mathbb C^2$. The index determines both parts since $A+B=ab-p$. We compare these characters by counting how many of the sites use letters of $\nu$, following the [occupied shear calculation](../mean-two/GeneralRow.md). Two issues arise at the new boundary.

1. **The degree cap can remove a generator.** In the calculation for a hook it can lower a centered increment by one. [PlusOne §§3–4](PlusOne.md#3-the-higher-site-counts) finds a class one row higher in the cohomology calculation. Its survival restores the character. Projecting to the lowest possible weight on the non-exterior factors proves that multiplication also restores the graded module. Together with the [extended binary comparison](PlusPair.md), [PlusOne](PlusOne.md) proves the theorem except when $\nu=(6,2^w,1^3)$. The exception comes from the unique determinant in the exterior cube of binary quadratics.
2. **That determinant introduces a further correction.** Write $s=w+6=m+2$. At $s=6,7$, [SixInitial](SixInitial.md) combines the full correction with the contributions from the first two occupied counts. A term depending only on $ab$ cancels, and the remaining signed comparisons follow by the [binary calculation](BinaryCut.md) and [exterior inequality](ExteriorStep.md). At $s\ge8$, [SixLayers](SixLayers.md) uses a different argument. The later counts have free expansions. At each of the first two counts one keeps all but two possible source layers in a filtration by common roots. A single layer of the free terms covers both losses. The estimates use [ExteriorStep](ExteriorStep.md) and integer polynomial bounds for unbounded parameters.

These alternatives exhaust the tails. The [reproduction guide](README.md) gives the finite parts of the proof. The project uses the ordinary multiplicity comparison throughout this argument. It makes no injectivity claim for the canonical map.
