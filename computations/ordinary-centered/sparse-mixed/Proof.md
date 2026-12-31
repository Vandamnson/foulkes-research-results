# A linear area bound beyond column $a+2$

Research draft of 31 December 2026, developed with OpenAI Codex. Over $\mathbb C$. Independent mathematical review and formal verification are pending. The proof uses earlier project drafts.

## 1. Result

Write $a<b$, $\lambda\vdash ab$,
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 B_j=\sum_{i\ge2}(\lambda_i-a-j)_+ .
$$

**Theorem (proposed).** For all sufficiently large $a$, uniformly over gaps, heights and parities,
$$
             \boxed{\qquad B_2\le 2^{-37}a\quad\Longrightarrow\quad S\le T.\qquad}        \tag{1}
$$
More generally, sufficient conditions are
$$
               \lambda_2-a\le2^{-36}a,\qquad B_2\le a/200000.          \tag{2}
$$
Indeed $\lambda_2-a\le B_2+2$, so (2) implies the assertion in (1) for large $a$. The unrestricted ordinary Foulkes conjecture remains open here.

The [moving-column argument](../past-column-two/Proof.md) already gives (2) except for certain even $a$ at gaps one and two. The [single area comparison](../mixed-reserves/Proof.md) obtained a power of $2/3$ for all gaps. The [quarter-area comparison](../mixed-quarter/Proof.md) allows much larger area for shorter second rows. This proof obtains a single linear condition by retaining all the excess rows together.

The main issue is to compare two descriptions of the same highest vectors. One description separates the very first row and permits estimates for profiles with large degrees. The other has one alphabet for the deficits below $a+2$ and a second for **all** excesses above $a+2$, including the first row. It permits transfers without changing the excess factors. We use a restriction to an open set to pass between these descriptions. Clearing the resulting denominators with control of the number of occupied sites is essential.

## 2. Reduction to few occupied sites

Suppose (2) holds and $S>T$. We have $\ell(\lambda)\le a$ by Pieri. Pad through part $a$. By the [moving-column argument](../past-column-two/Proof.md) (MC), §§1 and 8 and the small-excess results cited there, we must have
$$
   s=\lambda_2-a\ge3,\qquad a\ \text{even},\qquad
   g=b-a\in\{1,2\},\qquad B_1>a-a/200000 .
$$
Set
$$
 \begin{gathered}
     c=a+2,\quad d=2-g,\quad B=B_2,\quad N=\lambda_1-c,\\
     \kappa=(c-\lambda_a,\ldots,c-\lambda_2)_+,\qquad
     \tau=(\lambda_2-c,\ldots,\lambda_a-c)_+,\qquad
     \delta=(N,\tau),\quad v=|\delta|=N+B .
 \end{gathered}
$$
The positive parts are taken entrywise and zeros suppressed. Thus $|\kappa|=da+v$, and
$$
  H=\ell(\kappa)=a-1-(B_1-B)<10^{-5}a,\qquad
  \ell(\delta)\le 1+B\le 10^{-5}a.
$$
The [mixed comparison](../mixed-cutoff/Proof.md), §§3–4, applies in these dimensions. In particular $v>a/20$ since the proof for smaller $v$ used only the even center $c$, the two gaps and the rank bounds.

By [MC §§2–3](../past-column-two/Proof.md), with column parameter two, the total contribution of large independent profiles is $o(1)T$ for
$$
                      D=100000s+a^{.94}.
$$
Here (2) ensures $B\le a/2$, the bound on $s$ holds, the actual gap equals the reduced gap, and MC §2 gives the needed size estimate on a failure. The relative estimate also makes sense when $T=0$.

In the mixed ring, a site with $j$ negative letters has $j+d$ positive letters on the source and $j+2$ on the target. Call it occupied when $j>0$. The equations are the entries of the product of the positive matrix by the transpose of the negative matrix. Their vanishing couples the sites, so one cannot freely discard terms of an arbitrary profile expansion.

We use two facts proved in the appendices.

* [Sparse support](Sparse.md) proves simultaneous independence for profiles with at most $\lfloor 2\cdot10^{-5}n\rfloor$ occupied sites on $n$ sites, when the positive rank has the same bound. The factors of negative degree at least two are unrestricted. On all the other sites one uses the joint kernel of the contractions. The proof uses a complex on injective words and also gives a statement on writing relations with control of support.
* [The return from independent profiles](Reduction.md) proves $S\le S_{\rm sp}+o(1)T$ here. Indeed projection to the large profiles has the preceding MC bound. On its kernel, the relation statement gives representatives on the original $a$ sites. The quantity $S_{\rm sp}$ is the source multiplicity in the sparse sum, restricted to occupied count $k$ and maximum negative degree $m$ satisfying
$$
             k\le D+2B+1,\qquad k+m\le 2D+4B+2.                   \tag{3}
$$

All these bounds apply for large $a$. In fact the positive rank on the source is $H$, and on the target it is $H+g$. Both are within the required limit. For the support bound,
$$
 \frac{D+2B+1}{a}\le
      \frac{100000}{2^{36}}+\frac{2}{200000}+a^{-.06}+a^{-1}
                      <1.5\cdot10^{-5}                              \tag{4}
$$
eventually. Each positive degree in (3) is at most $d+2D+4B+2<a/2$.

## 3. Comparison without separating the first row again

Apply [the transfer with the full negative alphabet](Transfer.md) to the source profiles in (3). Its hypotheses hold by (4), the rank bounds, $v>a/20$ and the positive degree bound just proved. It gives
$$
                             S_{\rm sp}\le T/4 .
$$
In outline, the transfer uses the $g$ new positive rows to increase the positive degree of each large site by $g$, holding its negative degree fixed. The low labels spread out under this operation. Their multiplicities are bounded by binary weight spaces. One selected site supplies the extra factors needed to put all these weights into the target, with enough separate copies to handle both possible reflection signs in the orthogonal calculation. The sparse support lemma makes these contributions additive after the high factors are restored.

Consequently $S\le(1/4+o(1))T$, contradicting $S>T$. This proves (2), hence (1). $\square$

The proof gives no numerical onset for (1). In particular $a^{-.06}$ in (4) must be very small, and the argument uses earlier asymptotic estimates as well.
