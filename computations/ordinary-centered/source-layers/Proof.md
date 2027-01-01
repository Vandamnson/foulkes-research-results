# Bounding the first row by using the source layers

Research draft, 1 January 2027. Work in characteristic zero. This proposed proof uses earlier project drafts. Independent mathematical review and formal verification are pending.

For $b=a+g\ge a\ge4$, write $\lambda=(A,B,\nu)\vdash ab$. Define
$$
 S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a],\qquad
 q=\lambda_3,\quad x=B-a,\quad K=x-1,\quad k=K/a .
$$
Call $S_b>T_b$ a failure. Such a shape has height at most $a$ by Pieri. Pad $\nu$ to length $m=a-2$, let $z$ be its lower median, and put
$$
 H=a-z,\qquad M=\frac1a\sum_i|\nu_i-z|,\qquad
 r=(q-a)_+,\quad D=1+k+g+M .
$$

## 1. Statements

**Proposed theorem.** On failures with $q\le a$, as $a\to\infty$,
$$
  \boxed{\quad H=O(D),\qquad A=O(aD)=O(a\log a).\quad}             \tag{1}
$$
In particular there exist absolute constants $C,a_0$ such that $q\le a,\ A\ge Ca\log a,\ a\ge a_0$ imply $S_b\le T_b$. There is no added condition on the gap or height. With bounded $g,M,k$, the first row on this part of the failure set is $O(a)$.

**Extension above $a$.** The conclusions (1) also hold on sequences of failures satisfying
$$
 M+g=O(\log a),\qquad x\ge a/5,\qquad (1+M)r=o(a).                \tag{2}
$$
If $r$ stays bounded and $M+g=O(\log a)$, the requirement on $x$ can be dropped. All these bounds are asymptotic. No numerical constants or onset are given.

The earlier [median estimate](../median-deficit/Proof.md) gave $A=O(a(\log a)^2)$ for $q\le a$. The new argument retains the per-site degree constraints of the actual source. It also uses all the additional sites of the target. For $q>a$ we insert the scalar row into exterior columns to control the shear condition of [marked restriction](../marked-restriction/Proof.md#1-the-restriction-theorem).

For an example let $a$ be odd, $b=a+1,\ B=2a$, let $d_0$ be the least even integer at least $(\log a)^{3/2}$, and set $s=\lfloor a\log a/d_0\rfloor$. Take
$$
       \nu=((a-1)^s,(a-1-d_0)^{m-s}),\qquad A=ab-B-|\nu|.
$$
Eventually $H=1+d_0,\ M\sim\log a,\ A\sim ad_0$. This family satisfies the new comparison while its ratio $H/((1+M)\log a)$ tends to zero. The source is positive by [squaring a real highest polynomial and averaging](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family), since all parts and $b$ are even. Replacing the very first part of $\nu$ by $a+1$ and reducing $A$ by two gives an example for the extension.

## 2. Reduction to a sequence

Equality holds for $g=0$. By the [logarithmic window](../logarithmic-window/Proof.md#3-proof) and the [polynomial-gap corollary](../corner-response/Proof.md#1-statements), on the failures under consideration
$$
 g\ge1,\qquad B>a,\qquad D=O(\log a),\qquad H=o(a),
 \qquad \ell(\lambda)=a-o(a).
$$
Here we use the low-variation part of the window for $q>a$. When $q\le a$ we have $K\ge a/4$ eventually. The area identity gives
$$
       A=mH+ag+2a-B+O(aM).                                         \tag{3}
$$
In particular $H\ge-O(D)$. To prove (1), suppose $H/D\to\infty$ on a subsequence. Then $H>0,\ \Delta=A-B\sim aH$ and $q\ge a-H$. For the bounded-$r$ extension, the sum $U=\sum_i(\nu_i-a)_+$ is at most $raM/H=o(a)$. The [covering criterion](../all-height-excess/Cover.md) requires $\ell(\lambda)-1\le 2x+U$ on a failure, giving $x\ge a/5$ here as well.

We will use $H(1+M)=o(a)$. To see this put $w=\lfloor H/2\rfloor$. If $w<2\sqrt K$ this follows from $K=O(a\log a)$. Otherwise use the [necessary area above a cutoff](../short-row-prefix/Proof.md#6-a-necessary-area-above-every-cutoff) to obtain
$$
       w^2/(\log w)^{420}\ll\sum_i(\nu_i-a+w)_+\le aM ,
$$
since $a-w\ge z$. This gives $H=O(\sqrt a(\log a)^{211})$ in either case.

Use the integer parameters
$$
 T=\left\lfloor\min\big(\sqrt{HD},(\log a)^2\big)\right\rfloor,
 \qquad u=\lceil(\log a)^{10}\rceil,\qquad e=a-q .
$$
Then $D=o(T),\ T=o(H),\ T\to\infty$, and $|e|=o(a)$. All estimates that follow are uniform in the layer index below.

## 3. The upper bound from the source

Use the highest polynomial model with first two rows $X,Y$, remaining rows transverse, and $a$ sites of degree $b$. Filter the highest space by divisibility by $(\prod_i X_i)^d$. Division preserves the highest condition by cancellation and gives inner degree $b-d$ and first part $A-ad$. Thus $0\le d\le\Delta/a=O(H)$ for a nonzero layer. The quotient at this $d$ injects by [marked restriction, Theorem 1](../marked-restriction/Proof.md#1-the-restriction-theorem) into symmetric polynomials on $a-1$ affine sites with simultaneous translation invariance, scalar degree $x-g+d=B-(b-d)$, transverse highest type $\nu$ and combined individual degrees at most $b-d$. The necessary direction needs no first-row margin.

Set one of those sites equal to zero in both variables. Translation invariance makes this evaluation injective. On the $m$ ordinary labels left, let $U_m$ denote the permutation space. By determinant complementation the transverse coefficient space as a permutation module is
$$
     S_\nu U_m\simeq W^-=\operatorname{sgn}^q S_\omega U_m^*,
             \qquad \omega=(q-\nu_m,\ldots,q-\nu_1).
$$
At a weight $w$ counting occurrences of the coordinate covectors, the transverse degrees are $q-w_i$. Write $D_i=e+w_i$ for the degree available at site $i$ under cap $a$. These integers may be negative. Majorization by the highest weight gives
$$
                    \sum_{i=1}^m|D_i-H|\le aM .
$$
Indeed the vector of $D_i$'s is in the convex hull of permutations of $(a-\nu_m,\ldots,a-\nu_1)$.

Let $Z_d$ count ordinary permutation invariants in the following space of scalar monomials with coefficients in the weight spaces of $W^-$. The scalar exponents $p_i$ satisfy
$$
            \sum p_i=x-g+d,\qquad 0\le p_i\le D_i+g-d .             \tag{4}
$$
This gives $S_b\le\sum_d Z_d$. In particular the scalar degree on the right side of the marked evaluation depends on $d$.

## 4. How the target pays for these layers

Use the same marked theorem with the roles of the site count and the inner degree interchanged. Since $\Delta\ge b-1$ eventually, $T_b$ bounds from above the dimension of the following space on $b-1$ affine sites. Require simultaneous translation invariance and site symmetry, scalar degree $x$, transverse highest type $\nu$, combined degree at most $a-1$ at every site, and degree at most $a$ in $v$ after the shear $Z_i\mapsto Z_i+s_i v$, where $s_i$ is the scalar and $Z_i$ the transverse vector at site $i$. The strict cap makes the boundary test vacuous.

Use the $m$ ordinary labels, $g$ additional labels $y_1,\ldots,y_g$, and an origin $o$. The labels other than $o$ are called active. In the auxiliary space
$$
       W^+=\operatorname{sgn}^q S_{\beta}
          (U_m^*\oplus\bigoplus_{j=1}^g\mathbb C y_j^*),
             \qquad \beta=(q^g,\omega),
$$
the twist refers to ordinary permutations. Use $D_i=e+w_i$ at all active labels. We count simultaneous invariants of scalar powers on the ordinary labels and coefficients in $W^+$. The following steps prove the comparison.

1. [Assigning positions](Positions.md) bounds $Z_d$ by $\exp(O(T\log a))$ times the dimension in (P) there. The scalar exponents have been reduced to less than a common $X_0=O((\log a)^2)$, while the individual bounds still depend on the weight.
2. [Saving scalar degree](Slack.md) lowers the total to at most $x-r-u/2$, supplies extra available degree at the smallest sites, and gives a gain from many distinct choices of weights. Write $\mathcal J$ for the resulting dimension in (J) there. The combined estimate is
$$
                   \mathcal J\ge \exp((1-o(1))u\log a)\, Z_d .
$$
3. [Centering and controlling the shear](Shear.md) gives
$$
                            \mathcal J\le (x+1)^2 T_b .
$$
The scalar degree set aside for the shear is $r$. The construction recovers the input after averaging over all $b-1$ labels.

The gain dominates the polynomial cost and the number $O(1+H)$ of layers. Summing gives $S_b\le T_b$ eventually, a contradiction. This proves (1) and the extension, using (3). $\square$

The argument permits bounded median deficit when the gap, variation and normalized second row stay bounded. It leaves the unrestricted ordinary comparison open.
