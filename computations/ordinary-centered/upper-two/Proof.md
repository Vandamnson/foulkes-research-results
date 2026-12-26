# A fixed interval ending two above the rectangle

Research draft of 25 December 2026, developed with OpenAI Codex. This argument and the earlier project inputs await independent mathematical review and formal verification. Work in characteristic zero.

## 1. Result

Let $1\le a\le b$, $\lambda\vdash ab$, and write
$$
                 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad $\lambda$ to $a$ rows if $\ell(\lambda)\le a$. For longer partitions the source vanishes by Pieri.

**Theorem 1.** Fix nonnegative integers $r,L$. There exist $\eta>0$ and $a_0$ depending only on $r,L$ such that
$$
       \boxed{\quad a\ge a_0,\qquad
         \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+2])
                   \le\eta a\qquad\Longrightarrow\qquad S\le T .\quad}
$$
The allowance and onset are nonexplicit. In particular there is no restriction on how many of the last $r$ rows are short. The unrestricted conjecture remains open here.

The [previous interval theorem](../two-sided-window/Proof.md) allows any fixed upper offset for $b\ge a+2$. The work here concerns $b=a+1$. In [the preceding invariant argument](../consecutive-window/Invariants.md), only two lengths occurred above the bottom rows, namely $b-2$ and $b+2$. We allow every length between $b-L$ and $b+2$, and outlying rows charged by distance.

Three features of the proof are useful for this extension. The source at even $b$ has a single alternating form. Its Pfaffians split the long part of the row representation into a determinant power and a remaining irreducible representation. For the smallest core dimensions, we [keep that representation in the equations](Lift.md) and [polarize it independently of the invariant coefficients](Alternating.md). At larger dimensions a [symplectic stabilizer calculation](Geometry.md) gives regularity directly. A singular intermediate case uses [an interpolation with the remaining representation of sublinear degree](Comparison.md#3-the-scalar-six-position-case).

## 2. Reduction and the odd case

Equality holds at $b=a$. Suppose there were failures with $a\to\infty$ and displayed cost $o(a)$, as obtained by negating the uniform conclusion. By the previous interval theorem we may take $b=a+1$. By [disjoint transfer](../disjoint-transfer/Surplus.md) we have $\lambda_a\le2$. Pass to a subsequence fixing parity and limits of the last $r$ lengths divided by $a$. None exceeds one in the limit, since the counted excess above $b+2$ is $o(a)$ and the rows decrease. Move all bottom rows of limiting ratio one into the counted rows, at cost $o(a)$. At least one short row remains, as the last part is bounded. For $r=0$ the last part itself already contradicts the cost bound. Write $t$ for the remaining number, $\delta$ for their lengths and $\Delta=|\delta|$. Thus
$$
            t\ge1,\qquad \delta/a\to\bar\delta,\qquad
                 \bar\delta_1<1,\qquad \bar\delta_t=0 .
$$
At even $b$ take $t\le3$ by [the short-row theorem](../consecutive-window/Proof.md). Indeed if $t\ge4$ choose any fixed $0<\rho<1-\bar\delta_1$ in that theorem.

Enlarge $L$ to an even integer at least two. Consider a reference
$$
             p=b-l,\qquad k=l+2,\qquad l=L,L-2,\ldots,2,
$$
initially at $l=L$. We will raise $p$ by two whenever the first two columns above $p$ are missing only $o(a)$ counted positions. At each such step the deficit from $p$ in the counted rows is still $o(a)$. Reaching $p=b$ gives the [interval starting at the rectangle](../adjacent-window/Proof.md).

At a given step let $\alpha,\beta$ be the counted excess and deficit partitions, $J=|\alpha|$, $E=|\beta|$. Write $\alpha'=(\gamma,\sigma)$ with $\gamma$ the first $k$ entries padded by zeros as needed, so $H=|\sigma|=o(a)$ by the upper endpoint. Use subsequences with $\gamma/a\to\tau$ for every step. We have
$$
         -la+J-E+\Delta=tp,\qquad -(l-1)b+J-E+\Delta=(t+1)p,\qquad
                    |\tau|=l+t-|\bar\delta|\ge l+1 .                       \tag{1}
$$
Equality in the last inequality requires $t=1$.

Use [the signed site model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities). Put $T_0=\mathbb C^t$, $F=\mathbb C^f$, $f=t+1$, $U=\mathbb C^k$. Denote the later excess and deficit spaces by $V,W$ with dimensions $\ell(\sigma),\ell(\beta)$. The generating spaces are
$$
             \operatorname{Sym}^{s+i-u}G\otimes\bigwedge^i(U\oplus V)
                        \otimes\operatorname{Sym}^u W,\qquad
          (G,s)=(T_0,-l),\ (F,1-l)
$$
on $a,b$ sites respectively. Negative powers give no generators. The parity is $p+i$ modulo two, with even generators commuting and odd generators exterior. Impose the core label $\mu_v=(p-\delta_v,\ldots,p-\delta_1)$ in dimension $v=t,f$, using zero padding. The other labels are $\gamma,\sigma,\beta$ respectively. Use the additions, replacements and contractions of that model. The length test holds because $\delta_1<p$ eventually and the counted excess and deficit together use at most $a-t$ rows.

Call a generator pure if it has no $V,W$ letters. On the source all generators except pure commuting ones use $o(a)$ sites and letters in total. Indeed pure exterior factors are bounded in number, and each other exceptional factor uses at least one of the $H+E=o(a)$ later letters, with at most $k$ initial positions and core degree bounded by the total row degree. These statements hold in the ambient space before imposing the equations.

When $b$ is odd the only possible pure commuting size is $k-1=l+1$. Then $|\tau|=l+1$, so $t=1$. On $N=a+o(a)$ such factors the row representation is
$$
           \operatorname{Sym}^N(\bigwedge^{k-1}U)
                    =(\det U)^N\otimes\operatorname{Sym}^N U^* .
$$
It has first $k-1$ parts equal to $N$. By Littlewood–Richardson containment and $S>0$, at least the first $l$ entries of $\gamma$ are $a+o(a)$. The counted deficit at $b$ is therefore $o(a)$. This excludes odd $b$.

## 3. A single alternating form at even width

Now $p$ is even. Put $k=2n$ and $D=\det U$. The pure commuting source sectors of sizes $k-2,k$ are
$$
          B=\bigwedge^{k-2}U=D\otimes\bigwedge^2U^*,\qquad
                            \operatorname{Sym}^2T_0\otimes D.
$$
Their target counterparts are $F\otimes B$ and $\operatorname{Sym}^3F\otimes D$. The pure exterior source sector is $T_0\otimes\bigwedge^{k-1}U$.

Write $N,c$ for the counts of the two pure commuting sectors. In $\operatorname{Sym}^N B$ the [alternating decomposition](Alternating.md#1-the-source) has one constituent per partition $m_1\ge\cdots\ge m_n\ge0$ of $N$. Its row label is
$$
           (N-m_n,N-m_n,\ldots,N-m_1,N-m_1).
$$
Set $j=m_n$, $\omega_i=m_i-j$, $z=|\omega|=N-nj$. This constituent is $D^{(n-1)j}\otimes H_\omega$ with $H_\omega$ the corresponding summand of $\operatorname{Sym}^z B$ having last index $\omega_n=0$.

In any choice contributing to the free row multiplicity, $N+c=a+o(a)$ and $\gamma$ contains the displayed label plus $(c^k)$ with just $o(a)$ additional boxes. In particular the entries of $\tau$ are paired. If $\tau_1=1$, also $\tau_2=1$ and we raise $p$ by two as above. Thus we can assume $\tau_1<1$. Now all contributing choices have the same limits
$$
     \frac ja\to P=1-\tau_1>0,\qquad
     \frac ca\to C=\frac{t-|\bar\delta|}{2}\ge\frac12,\qquad
                 \frac za\to Z=1-C-nP\ge0 .                                \tag{2}
$$
For $c$ use the old core degree in (1), since the other sites contribute just $o(a)$ to it. Equivalently $|\tau|=k-2+2C$. In particular $C<1$, $Z<1/2$ and $\tau_k\ge C$. Also $Z=0$ exactly when $\tau$ is constant, by the expression using the $m_i$. All estimates are uniform over the contributing choices at each $a$, since the exceptional letter and site bounds are uniform.

## 4. The comparisons

At the current reference we have $2\le f\le4$ and $n\ge2$. The following list is exhaustive.

* If $f=2$ or $n=2$, use [the equivariant invariant comparison](Comparison.md#2-a-linear-factor-of-arbitrary-size). It keeps even a linearly growing $H_\omega$ and sums the contributions of all relevant residuals.
* If $f=n=3$ and $\tau$ is constant, use [the small-degree comparison](Comparison.md#3-the-scalar-six-position-case).
* In all remaining cases $f=4,n\ge3$, or $f=3,n\ge4$, or $f=n=3$ and $\tau$ is nonconstant. Use [regularity and the full row group](Geometry.md).

Each case excludes failure. This proves Theorem 1. $\square$

## 5. Every even length in the interval

Fix $n\ge2$. For integers $v\ge1$ let
$$
        b=n(n+1)v+4,\qquad a=b-1,\qquad p=b-2n+2.
$$
Take $n^2v+2$ rows of length $b+2$, then $v$ rows of each length $b,b-2,\ldots,p$, then one zero. This has $b-2$ positive rows and total size
$$
                  (b-2)(b+2)-2v\sum_{s=1}^n s=ab .
$$
At $r=1,L=2n-2$ the interval cost is zero. The total deficit below $b$ in the counted rows is $n(n-1)v$. In this family
$$
                 S=1,\qquad T\ge c_n a^n
                    \quad\text{for all sufficiently large }v,
$$
with $c_n>0$. The assertion for $S$ holds for every $v\ge1$.

Indeed $S\ge1$ by [squaring flag minors](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint) since the row lengths and $b$ are even. To bound it above use the signed model at $p$ with $t=1$ and no later letters. The source has pure commuting generators on one skew matrix and one top coordinate, and a single exterior copy of $\bigwedge^{k-1}U$ with $k=2n$. Any simultaneous solution of the $k$ core contractions is determined by its component of exterior order zero. To see this, a nonzero solution with least exterior order $e>0$ must be killed in that order by all the order-lowering parts, reading the equations in order $e-1$. They are contractions on the exterior algebra with matrix given, up to signs, by the generic skew matrix on the size-$(k-2)$ sector. This matrix is invertible over the field of the commuting generators by evenness of $k$. The ordinary exterior partial derivatives have zero common kernel in positive order. This rules out $e>0$. The projection to order zero is equivariant, and there the counts of the two sectors are forced by the row degree and the site count. The multiplicity-free decomposition of Section 3 gives $S\le1$.

For the target, the first column proportion at $p$ tends to $1-1/(n(n+1))$. The limits in (2) are $P=1/(n(n+1)), C=1/2, Z=1/2-1/(n+1)$. The comparison in [Section 2 of the invariant argument](Comparison.md#2-a-linear-factor-of-arbitrary-size) therefore applies directly, with $f=2$ and exponent gain $n$. No assumption of failure is needed.

## 6. One outlying row of linear size

The unmodified family already satisfies the [first-row bound](../paired-columns/Comparison.md#1-a-bound-on-the-first-row-alone). We record a version allowing an unbounded excess over that bound. With the parameters of Section 5, move two boxes from each of $h$ other rows of length $b+2$ into the first row. In decreasing order the new lengths are
$$
         b+2+2h,\quad(b+2)^{n^2v+1-h},\quad b^{v+h},\quad
                         (b-2)^v,\ldots,(b-2n+2)^v,\quad 0.
$$
There exist $\epsilon_n,c'_n>0$ such that for all sufficiently large $v$ and $0\le h\le\epsilon_n a$,
$$
                              S\ge1,\qquad T/S\ge c'_n a^n .
$$
Indeed all lengths are still even and the area is unchanged. The interval cost is $2h$. On every sequence with $h=o(a)$, the same limiting columns occur at $p$ and the later excess size is $2h$. The direct comparison in Section 5 still applies, including the residual spaces, giving the claimed exponent on that sequence. If uniform positive constants did not exist, taking both candidate constants to zero with $v\to\infty$ would give such a sequence with $T/(Sa^n)\to0$, a contradiction. We do not assert $S=1$ for the modified family.
