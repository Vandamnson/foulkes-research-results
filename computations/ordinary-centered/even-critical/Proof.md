# The critical alternating transfer in even degree

Research draft of 1 January 2027, developed with OpenAI Codex. Proposed proof over $\mathbb C$. Independent mathematical review and formal verification are pending.

For even $d\ge2$ consider the equivariant map
$$
 D:\bigwedge^{d+1} S^d V\longrightarrow
                S^{d+1}V\otimes\bigwedge^{d+1}S^{d-1}V
$$
that extracts one letter from each argument into a common symmetric power.

**Theorem.** Put $B=d(d+1)/2$. For every even $d\ge4$,
$$
              \boxed{\ker D=
                 \mathbf S_{(B,B)} V\ \oplus\
                 \mathbf S_{((d+1)^d)} V .}
$$
Each summand occurs once when the dimension permits. At $d=2$ the two labels coincide and there is one copy of $\mathbf S_{(3,3)}V$.

In polynomial coordinates the two highest vectors are the binary Vandermonde product $\prod_{i<j}[x_i,x_j]$ and the product of the $d+1$ signed maximal minors of a $d$-by-$(d+1)$ matrix. Together with the [odd-degree theorem](../alternating-critical/Proof.md), this describes the critical alternating transfer in both parities. It is an auxiliary result for the ordinary Foulkes problem. The unrestricted multiplicity conjecture remains open here.

## 1. The two ends and the induction

We write $E_{ij}=x_i\cdot\partial_{x_j}$ and $D_{w,I}=\prod_{i\in I}E_{wi}$, with $w$ a fresh slot. Realize the source by polynomials of degree $d$ in each of $d+1$ slots, alternating under their permutations. By polarization $D$ is $D_{w,[d+1]}$ up to normalization. By matrix Cauchy the total slot type is the letter type.

In two letters the source is a line and the target vanishes. This yields the binary summand exactly once. At height $d+1$ the [full-height result](../critical-factor/Descent.md) allows only the determinant to power $d$, which is symmetric. At height $d$, [the next-height theorem](../critical-height/Height.md) gives precisely the second displayed type. In fact the signed minors have common exchange sign before being permuted, so their product alternates. The common extraction is the permanent of an odd skew-symmetric matrix, hence zero. These arguments settle $d=2$.

Suppose a nonzero highest vector $A$ of the kernel has label $\lambda$ of length $h$ with $3\le h\le d-1$. In [the one-omission argument](EvenDepth.md#2-the-second-transfer-survives), two successive common extractions on all but one donor have nonzero result. The argument uses the odd theorem in degree $d-1$. In particular
$$
                    \lambda_3\ge d,\qquad \sum_{i\ge4}\lambda_i\ge d .
$$
This settles $d=4$. Henceforth $d\ge6$ and we assume the theorem at $d-2$.

Choose any two slots $x,y$, put $I=[d+1]-\{x,y\}$, and let $P$ be greatest with $g=E_{xy}^P A\ne0$. This maximum is independent of the ordered pair. At equal degrees the pair types are $(d+j,d-j)$ with $j$ odd by alternation. Thus $P$ is odd. [Section 3 of the one-omission argument](EvenDepth.md#3-excluding-the-largest-pair) uses the induction hypothesis to exclude $P=d-1$.

We can also exclude $P=1$. Twist the $n=d+1$ slots by $\det^{-d}$. The weight is zero and every pair then has type $(1,-1)$. The quadratic Casimir on all the slots acts by $4\binom n2=2nd$, by summing over pairs. On the other hand, writing the shifted highest weight as $\lambda-(d^n)$ gives the eigenvalue
$$
 \sum_i\lambda_i^2-nd^2+\sum_i(n+1-2i)\lambda_i
     \ \ge\ nd(n-h)(1+d/h)>2nd.
$$
Use the square-sum bound on $h$ entries and the nonnegative covariance of the two decreasing sequences on the first $h$ indices. Thus
$$
                          3\le P\le d-3 .
$$

## 2. Removing the second type

Put $m=d-1$ and
$$
          G_2=D_{v,I}D_{u,I}g,\qquad C=\{x,y,u,v\}.
$$
This is nonzero. The first extraction uses $m$ donors of degree $m+1$ and the second uses $m$ donors of degree $m$. Each individual transfer has donor degree strictly larger than the current receiving degree and is injective by the two-slot strings. Both extractions preserve the total letter type when the new receivers are included.

In the twisted convention the [three-receiver lemma](Third.md) leaves on $C$ only
$$
         \mathsf A=(P,0,0,-P-2),\qquad
         \mathsf B=(P,P,-P-1,-P-1).
$$
The $\mathsf B$ component is killed by the next common extraction from $I$.
These $m$ donors alternate in degree $m-1=d-2$. By induction the only possible ordinary types on $I$ for this component are
$$
                     (m^{m-1}),\qquad (N,N),\quad N=m(m-1)/2 .
$$
Its ordinary type on $C$ is $(b,b,c,c)$ with $b=m+1+P$ and $c=m-P$. For any fixed $z\in I$, the [two changes of order](Forbidden.md) rule out the projections to
$$
                (b+m-1-i,b,c+i,c,0),\qquad 0\le i\le P,
$$
on $C+z$. The [detection proposition](Detection.md) proves these projections cannot all vanish on a nonzero component of the indicated types. This eliminates $\mathsf B$.

## 3. Propagation from the first type

For the remaining type $\mathsf A$, [the extension argument](Overlap.md) gives at most two negative parts on each $C+z$ and each $C+z+z'$. Its last step uses the [three-slot obstruction](ZPath.md), proved there by a column determinant and at most three changes of pattern.

We use [the overlap lemma](ManyOverlap.md) with signs reversed by the automorphism $g\mapsto g^{-\mathsf T}$. If a common block has exactly $k$ negative parts and at least one zero, and each of two single extensions has at most $k$ negatives, the double extension also has at most $k$. One may project to fixed types on the common block and the whole block, since both projections commute with either intermediate type projection.

On any block of $l$ slots containing $C$, there are at most $l-3$ positive parts by interlacing from $\mathsf A$. If every $C+z$ has only one negative part, the lemma with $k=1$ propagates this property to all blocks containing $C$, by induction on the number of added slots. The common block always has a negative part by interlacing and a zero by the bound on positive parts.

Otherwise fix a nonzero projection on $C+z$ having two negative parts. It retains the two-negative bound on each $C+z+z'$, since the projections are nested. Apply the lemma with $k=2$ to all blocks containing this fixed $C+z$. Again the common block always has the requisite negative parts by interlacing and, by induction and the same positive-part bound, at least one zero. Hence this nonzero projection has at most two negative parts on the entire group.

Both alternatives contradict the letter type. There are $d+3$ slots in $G_2$, while $\lambda$ has at most $d-1$ rows. Its twisted label therefore has at least four entries equal to $-d$. This contradiction completes the induction. $\square$

See the [check guide](README.md) for a separate symbolic verification and the supplementary tests. No computer check is needed for the proof.
