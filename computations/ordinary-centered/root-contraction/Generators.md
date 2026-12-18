# A finite comparison of generators at full length

Research draft. The application to third part four is independent of the arithmetic certificate in [Width-three.md](Width-three.md).

Fix $a\ge4$ and a positive tail $\nu$ of length $a-2$, with $q=\nu_1\ge2$, $m=|\nu|\ge a$. Work with the binary spaces $K_{n,c}$ and projected spaces $P_{n,c}$ of [Many.md](../common-roots/Many.md). Put $S_d=\mathrm{Sym}^d U_a$ for $d\ge0$ and zero otherwise. Consider the **actual** generator spaces
\[
 B_j=K_{a,a+j}/(U_a K_{a,a+j-1}),\qquad j\ge1,
\]
using symmetric multilinear binary forms at the original $a$ sites. All comparisons in this draft are of binary characters.

**Finite sufficient test.** For $1\le j\le q-1$ compare $B_j$ with the projected space $P_{a+j,a}$. If $B_j\preceq P_{a+j,a}$ at every one of these degrees, ordinary Foulkes holds for every $b\ge a$ and every valid $(A,B,\nu)\vdash ab$.

Indeed $P_{a,a}=K_{a,a}$ by [Free.md, Section 2](../deficit-comparison/Free.md). By Section 1 below $B_j=0$ for $j\ge q$. With $d=b-a$, commutative multiplication gives
\[
 K_{a,a+d}\preceq K_{a,a} S_d+\sum_{j=1}^{q-1} B_j S_{d-j}.
\]
Independence of lifts of the projected spaces over the pure binary subalgebra in the target gives
\[
 K_{a+d,a}\succeq K_{a,a} S_d+\sum_{j=1}^{q-1}P_{a+j,a} S_{d-j}.
\]
This proves the test. It is sufficient only. In particular the left side can have relations and the right side may have additional contributions.

## 1. A character bound for each generator

Let $\beta$ be the reversed complement of $\nu$ in width $q$, dropping zeros. Set $Z$ equal to the dual-letter representation with dimension $\ell(\beta)$ and $V=U_1$. Write $[\,\beta\,]$ for taking the $\mathbf S_\beta Z$ multiplicity, leaving the binary representation. For $\delta\ge0$ define
\[
 C_\delta=\mathrm{Sym}^\delta(V\oplus Z),\qquad
 D_\delta=\bigoplus_{f=\delta+2}^{q-1}
                   U_{f-\delta-2}\otimes\mathrm{Sym}^f Z .
\]
Let $\mathcal E^-_r,\mathcal E^+_r$ mean respectively the exterior and symmetric powers of degree $r$ when $q$ is even. Interchange these two operations when $q$ is odd. We have
\[
 \boxed{\quad
 B_j\preceq\sum_{\substack{0\le l\le a-1\\ \delta=q-j-l-1\ge0}}
       \bigwedge^l U_a\ \otimes\
       [\,\beta\,]\left(\mathcal E^-_{a-l} C_\delta\otimes
                               \mathcal E^+_l D_\delta\right).
       \quad}                                                   \tag{1}
\]
In particular the sum is empty for $j\ge q$. The estimate does not use a free resolution of the incidence ideal.

**Proof.** Use the dual model in [Width-three.md, Section 2](Width-three.md) with determinant power $q$, $n=a$ sites, and site permutation character $\mathrm{sgn}^q$. The same complementary-minor proof works verbatim since $\beta_1\le q-1$ and $2+\ell(\beta)\le a$. Work before imposing the incidence equations to bound a cokernel of multiplication. We may bound the dual degree $f$ at each site by $q-1$ since a higher symmetric power at any one site precludes $\beta$ by Pieri. All projections are exact.

Apply the bundle Koszul obstruction argument of [Width-three.md, Section 3](Width-three.md) at $c=a+j$ and cohomological degree $v=a-l\ge1$. The constant exterior factor $\bigwedge^{v+1} U_a$ is isomorphic to $\bigwedge^l U_a$ by duality. The line degree at a site is
\[
                       a+j-q+f-v-1=f-\delta-2 .
\]
First cohomology is $U_{\delta-f}$ for $0\le f\le\delta$. Zeroth cohomology is $U_{f-\delta-2}$ for $f\ge\delta+2$. The middle degree has neither. If $\delta<0$ there is no first cohomology at all. After restoring the factors $\mathrm{Sym}^f Z$, summing the negative sites gives the alphabet $C_\delta$ by the symmetric power formula, and the others give $D_\delta$. Including terms of $C_\delta$ through degree $\delta$ is valid since $\delta\le q-2$.

Exactly $a-l$ sites have first cohomology and the remaining $l$ have zeroth cohomology. Taking the specified site character amounts to taking it on each block after fixing the assignment of those sites, by induction from the block stabilizer. The cohomological sign reverses the required character on the first block. This gives the two operations in (1). The cokernel is bounded by these groups by the connecting maps for the exact bundle Koszul complex. This proves (1).

For instance at $q=3$ and $j=1$ the two dual shapes in [Width-three.md](Width-three.md) give precisely the upper bounds there. The $l=1$ term accounts for $U_a$ at $\beta=(2)$.

## 2. Third part four

**Corollary.** Suppose $\nu=(4^p,3^s,2^t,1^r)$ with $p\ge1$ and $p+s+t+r=a-2$. For all $b\ge a$ the ordinary comparison holds whenever
\[
                   r\ge3\qquad\text{or}\qquad
                        p-t-r\notin\{-3,-2,-1,0,1\}.            \tag{2}
\]
The indicated strip with $r\le2$ is treated further in [Split-row.md](Split-row.md) when $t\ge40$. The exceptional counts do not establish any failure of ordinary Foulkes.

Indeed $m\ge a$ and $\beta=(3^r,2^t,1^s)$. For $\delta=0$ the exterior power of $C_0$ vanishes since $l\le2$ and $a\ge4$. For $\delta=1$ we have $C_1=V\oplus Z$ and $D_1=\mathrm{Sym}^3 Z$. At $l=0$ the exterior power vanishes since $\dim Z=a-2-p$. At $l=1$ one must take a vertical column from the exterior power and add a horizontal strip of length three from $D_1$. The initial column must have length at least $a-3$ since $\dim V=2$. Thus $p=1$, the column has length $a-3=\dim Z$, and there is no room for a new bottom box in $Z$. The strip would give width four, impossible. This proves vanishing for $\delta=1$.

For $\delta=2$ we must have $j=1,l=0$. The only remaining possible obstruction is
\[
                  [\,\beta\,]\bigwedge^a\mathrm{Sym}^2(V\oplus Z).
                                                                  \tag{3}
\]
The constituents of the exterior power before restriction are indexed by partitions $\rho$ of $2a$ whose Frobenius arms are one longer than the corresponding legs. A proof is given below. Since $\dim V=2$, branching to $Z$ removes two horizontal strips. Consequently
\[
                  \rho_{i+2}\le\beta_i\le\rho_i,\qquad
                       0\le\rho'_k-\beta'_k\le2 .
\]
If the Durfee size of $\rho$ were at least three we would have $\rho_3\ge4$, contradicting $\rho_3\le\beta_1\le3$ with zero padding understood. Thus the Durfee size is one or two, so $\beta_3\le\rho_3\le2$. This rules out $r\ge3$.

Write $d_i$ for the positive arms. For either possible Durfee size their sum is $a$ by the hook sizes $2d_i$. In size one the first two columns have heights $a,1$. In size two they have heights $d_1,d_2+1$. Therefore
\[
             0\le a+1-(\beta'_1+\beta'_2)
                     =3+p-t-r\le4 .
\]
This proves (2) by vanishing of (3). More generally for every width-four tail only the **first** extra degree needs to be compared, with the explicit upper bound (3).

### The exterior identity used in (3)

For $N$ variables,
\[
 \frac{\det(x_i^{N-j}-x_i^{N+j})_{i,j=1}^N}
      {\det(x_i^{N-j})_{i,j=1}^N}
                         =\prod_{i\le j}(1-x_i x_j).
\]
Indeed the numerator vanishes at equal variables, at each $x_i=\pm1$ and at $x_i x_j=1$ for $i\ne j$ by proportional rows. The total degree bound exhausts these factors, and the lowest part fixes the constant. Expand by choosing the higher exponent in columns $d_1>\cdots>d_k$. Sorting exponents into decreasing order gives an alternant with added exponents $N+d_i$ and missing exponents $N-d_i$. In the decreasing beta numbers $\rho_i+N-i$ this corresponds to arms $d_i$ and legs $d_i-1$, since the missing entries below $N$ are $N-1$ minus the leg lengths. The sign after sorting is $(-1)^{\sum d_i}$, one minus for each chosen column and $d_i-1$ inversions from earlier columns. After division by the Vandermonde these are Schur functions. Comparing degree $2a$ on both sides gives the asserted exterior identity.

## 3. Additional finite comparisons

For $5\le a\le20$ the program [width_four.py](width_four.py) checks the restriction in (3) over 5,980 tails of width four. It computes one- and two-diagonal shapes directly from the arms, then removes two horizontal strips in every possible order. More explicitly, given $\rho$ and $\beta$, an intermediate shape $\gamma$ must satisfy
\[
 \max(\rho_{i+1},\beta_i)\le\gamma_i\le
             \min(\rho_i,\beta_{i-1})
\]
where the upper bound at $i=1$ is $\rho_1$. These inequalities imply the partition condition. Each such $\gamma$ gives one weight at index $|\gamma|-|\beta|$ in the binary list of total degree $2a-|\beta|$. The result vanishes in the 4,964 cases covered by (2).

For $5\le a\le10$ all 156 other tails pass the sufficient comparison
\[
 K_{a+1,a}-U_a K_{a,a}\succeq
                 [\,\beta\,]\bigwedge^a\mathrm{Sym}^2(V\oplus Z).
\]
The left side equals $P_{a+1,a}$ by the shuffle proof in [Incidences.md, Section 2](Incidences.md). Indeed $m\ge a+1$, $z=p\ge1$ and at least two entries are at least two except possibly if $p=1$ and $s=t=0$. In the latter case $r=a-3$ and the only instance in the test with $r\le2$ is $a=5,r=2$. In that instance $R=1$ in the notation of the shuffle proof, so the cited sufficient hypotheses do not immediately apply. We check this case separately below.

For $a=5$ and $\nu=(4,1,1)$ use the shuffle on $L=5$ letters with upper site count six. If the last index is stationary then a positive inversion costs at least one and $j\le1$. If both binary indices are last the inversion count is six. If $w(2)=5$ and $w(1)=p>1$, the inversion count is $3+p-1$. Here $\gamma_1=2$ and $\gamma$ must have enough size to equal $5(s-j)$ with $j>v$. If $p\ge3$ we would have $s-j=0$, impossible. If $p=2$ we would need $s-j\le1$, also impossible since $\gamma_1=2$. For $p=1$ we have $v=3$ and $\gamma_2=3$. Hence $s-j=2$ and $\gamma=(7,3)$ would be necessary. This has zero multiplicity in $\mathrm{Sym}^2(\mathrm{Sym}^5)$ by binary reciprocity, or directly by subtracting the consecutive weight counts at deficits three and two. This proves the equality also in the exceptional case.

The computation uses [weights.py](../common-roots/weights.py) at reference width four, with complements $\beta$ at $a$ and $(4,\beta)$ at $a+1$ sites. These are ordinary characters from the dual incidence ring. See [width_four.txt](width_four.txt). The finite tests of the remaining strip establish no general bound on $a$.
