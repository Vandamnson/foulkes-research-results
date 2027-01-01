# Ordinary Foulkes with a growing excess above mean two

Research draft of 1 January 2027, developed with OpenAI Codex. This is a proposed proof in characteristic zero. Independent review and formal verification are pending.

Let $1\le a\le b$, $\lambda=(A,B,\nu)\vdash ab$. For the tail $\nu$ below the first two rows put
$$
  m=\ell(\nu),\quad q=\nu_1,\quad k=\#\{i:\nu_i\ge2\},
  \quad d=|\nu|-2m,\quad N=\sum_{i=1}^m(\nu_i-2)_+,
  \quad C=\sum_{i=2}^m(\nu_i-2)_+ .
$$
Thus $N=d+m-k$, and $C=N-q+2$ when $d>0$.

**Theorem.** Take $m\ge48$, $d\ge3$, and put $D=d$ for odd $d$ and $D=d+2$ for even $d$. If
$$
 \boxed{q\ge\max(3D-1,2D+8),\qquad k\ge2D,\qquad N+C\ge5D,}
$$
then
$$
                         [s_\lambda] h_a[h_b]\le [s_\lambda] h_b[h_a].
$$
The comparison is for every gap and all $A,B$ satisfying the size and partition conditions.

## A family with linear excess

Take any odd $d\ge11$ and set
$$
                  \nu=(3d-1,d+4,2^{2d-2},1^{3d-1}).
$$
Then $m=5d-1,\ |\nu|=11d-2,\ k=2d,\ N=4d-1,\ C=d+2$. The three tests hold since $3d-1\ge2d+8$ and $N+C=5d+1$. The average number of boxes per tail row is $2+d/(5d-1)$, tending to $11/5$. For instance $d=11$ gives $m=54$ and $\nu=(32,15,2^{20},1^{32})$. At orders 56 and 57 we can take $(A,B)=(1537,1536)$. Adding any number of twos preserves the tests, since it increases $m,k$ while leaving $d,q,N,C$ unchanged.

The theorem does not cover all tails with mean below $11/5$. The [bound through $2m+1$](../one-above-mean/Proof.md) and the [two-box](../two-above-mean/Proof.md) and [three-box](../three-above-mean/Proof.md) arguments have different ranges.

## Proof guide

Group the multiplicities for fixed $\nu$ into one binary character and compare the contributions with exactly $s$ sites carrying transverse letters. At the early counts a single site can have first cohomology over many successive twists. The length of this range is no longer bounded in advance.

1. The [initial proof](Arbitrary.md) treats $q\ge\max(4D,2D+8)$, $k\ge4D$, $N\ge5D$. Sections 1–2 restrict the possible terms of the occupied complex, also after removing strips for the sites with first cohomology.
2. [The filtration by exceptional degree](Exceptional.md) leaves a presentation on one binary line. The connecting map from the second Tor vanishes by the degree separation in Section 4. Thus the difference of the first two Tor characters adds across the filtration. The [contraction inequality](../three-above-mean/MarkedString.md) handles the resulting pairs of terms.
3. [The comparison of consecutive twists](ArbitraryPair.md) treats the repeated-root contribution. At the adjacent gap, [Section 4 of the initial proof](Arbitrary.md#4-the-first-twist) uses the two neighboring values of $m$ at fixed $\rho=\nu-(1^m)$ for even $d$. This accounts for the extra two in $D$.
4. The [extension](Expanded.md) proves the hypotheses in the box suffice. Its first section deals with a distinguished exceptional site when proving freeness in a bounded range of degrees. Sections 2–3 treat the wider range of lengths in step 3, including overlap of two translated strings. Applying those changes to the initial proof gives the stated result. $\square$

The [reproduction guide](README.md) describes the supplementary checks. This argument concerns ordinary multiplicities. The unrestricted conjecture remains open here.

## Exactly which excesses can these tests reach?

**Corollary.** Fix $m\ge48$ and $d\ge3$. There exists a tail of length $m$ and size $2m+d$ meeting the boxed tests if and only if
$$
              m\ge
             \begin{cases}
                   5d-1 & d\text{ odd},\\
                   5d+11 & d\text{ even}.
              \end{cases}
$$
This describes existence within the criterion. It makes no assertion about a tail failing the tests.

Indeed $2N\ge5D+q-2\ge8D-3$ implies $N\ge4D-1$, and hence $m=N+k-d\ge6D-1-d$. Conversely set
$$
 q_0=\max(3D-1,2D+8),\quad
 N_0=\left\lceil(5D+q_0-2)/2\right\rceil,\quad C_0=N_0-q_0+2 .
$$
For $D\ge9$, $N_0=4D-1$, so $m\ge N_0+2D-d$. For $3\le D\le8$ this last inequality already follows from $m\ge48$, since $N_0\le31$ and $2D\le16$. Also $0\le C_0\le q_0-2$, since $q_0-2\le5D\le3(q_0-2)$. Thus with $k_0=m+d-N_0$ take
$$
                    \nu=(q_0,C_0+2,2^{k_0-2},1^{N_0-d}).
$$
This has the required length, size and parameters. Any such tail fits into a partition of $ab$ at nontrivial source height by choosing $a=m+2$, $b\ge a$ sufficiently large and taking $B=q_0$, $A=ab-B-|\nu|$. $\square$
