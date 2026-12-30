# Counting boxes beyond column $a+1$ at every height

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This argument depends on earlier research drafts. Independent mathematical review and formal verification are pending.

## 1. The comparison

For $1\le a<b$ and $\lambda\vdash ab$ write
$$
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
     s=\lambda_2-a,\qquad E=\sum_{i\ge2}(\lambda_i-a-1)_+ .
$$
Missing parts are zero. Thus $E$ counts boxes strictly to the right of column $a+1$ below the first row. Rows of length $a+1$ contribute nothing.

**Theorem (proposed).** Suppose $2\le s\le 2^{-36}a$. The ordinary inequality $S\le T$ holds at every height under either of the following bounds.

* $E\le a/48500$.
* $E\le a/1201$ and either $a$ is even or $b\ge a+2$.

There is also a sufficient condition with **no bound on $E$**. If $\ell(\lambda)\le a$, put
$$
 m=a-\ell(\lambda),\qquad g=b-a,\qquad U=m+g,\qquad L=\log(2a)
$$
with natural logarithm. Then $S\le T$ whenever
$$
                U\ge\max\{32000L,\ s+34L+6.01\sqrt{sL}\}.             \tag{1}
$$

**Corollary.** The single inequality $E\le a/2^{37}$ suffices, without any restriction on the second row, height, parity or gap. Indeed, if $s\ge2$ then $s\le 2(s-1)\le2E$. For $s\le1$ use [Mingchang Liu, *Maps and rank defects in the Foulkes problem*, Theorem A](https://hexagonmath.org/pdf/2612.05491v1#page=1). At $a=b$ equality is immediate.

For example, if $\lambda_2=a+2$, then $E$ is just the number of rows of length $a+2$ after the first. From $a=2^{37}$ onward the theorem allows up to $\lfloor a/48500\rfloor$ such rows at every gap, even if all remaining positive parts are $a+1$. The stronger allowance above applies outside odd adjacent powers. Section 5 gives further restrictions on a possible failure. The unrestricted conjecture remains open here.

## 2. Three estimates and the height

Assume $S>T$. Pieri gives $\ell(\lambda)\le a$. Write
$$
 \mu=(\lambda_2,\lambda_3,\ldots),\qquad
 M=\mu_1=a+s,\qquad d=|\mu|,\qquad h=\ell(\mu)=a-1-m.
$$
In Sections 2–5 we have $s\ge2$ and $s\le 2^{-36}a$, so $a\ge 2^{37}$. The following estimates use no unspecified threshold.

First, we may assume $g\le\lfloor a/1000\rfloor$. If the original gap is larger, temporarily reduce it to this endpoint, keeping the tail and choosing the first row to give the new total size. The new $b$ is at least $M$, so the new first part is at least $M$ by $d\le(a-1)M$. The source is unchanged and the target cannot increase by the [fixed-tail argument](../singleton-angles/Proof.md), Section 1. Thus the smaller gap still gives a failure. We will exclude this endpoint, so all bounds on a failure below will apply to the original gap.

Set
$$
 R=b-1=h+U,\qquad G=\frac{\lambda_1-a}{R}=a-\frac dR,\qquad
 c_j=\mu'_j.
$$
In particular $G\ge0$ and $a\le R<b\le 1.001a$. Let $\mathcal W$ be the sum of the largest $R$ values $\min(c_j,R-c_j)$, padding by zeros.

**Area.** The [all-height transfer](../prefix-transfers/Area.md), (A), implies $d>a^2/10000$. For $h\ge a/2$ we also have
$$
      d>h^2/28.                                                       \tag{2}
$$
Indeed if $d\le h^2/28$, set $p=\lceil\sqrt{(d-a-1)/3}\rceil$. This is positive since $d\ge M+h-1$. We have $9p\le\sqrt{27/28}\,h+9< h-2s$. Thus $A=h-\min(g,s)+1$ satisfies $A\ge9p$ and $A-s+1\ge6p$, contradicting the [pure area criterion](../prefix-transfers/Proof.md), Section 5.

**Random flags.** The [complementary degree estimate](../dual-count/Reduction.md), Section 1, (15), gives $T>b^{100g}S$ if both
$$
 \mathcal W\ge1000R\log b,\qquad
 (G+1)^2\ge16(1+M/R)(s+G)\log b.                                    \tag{3}
$$
Only the explicit lemma is used. Its proof uses the [character and dimension estimates](../centered-flags/main.tex), including the logarithmic Sobolev inequality for $\mathrm{SU}(R)$ in [E. Meckes, Theorem 5.16](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159).

**Relating flags and area.** Every $c_j\le h$ and $R-c_j\ge U$. The average of the largest $R$ terms is no smaller than the overall average when $M\ge R$. Hence
$$
  \mathcal W\ge\min(1,R/M)\,d\min(1,U/h)
                \ge .999d\min(1,U/h).                              \tag{4}
$$
If $h<.9a$, then $U/h>1/9$, so
$$
  \mathcal W>.999a^2/90000>1001aL\ge1000R\log b.
$$
For all numerical estimates we use $L/a<1.92\cdot10^{-10}$, by monotonicity of $\log(2a)/a$ and $\log 2<.694$. If $h\ge.9a$, then $U<h$ and (2) yields $\mathcal W>.999Uh/28$. Thus
$$
  \mathcal W<1000R\log b\quad\Longrightarrow\quad U<32000L,          \tag{5}
$$
because $.999\cdot.9\cdot32000/28>1001$.

## 3. The gap and the missing rows

If the first test of (3) holds, the second must fail. Since $M/R\le 1+2^{-36}$ we obtain
$$
      G^2<33(s+G)L,\qquad G<33L+6\sqrt{sL}.
$$
For the second bound solve the quadratic and use $\sqrt{33}<6$. From $d\le hM$,
$$
   G\ge\frac{a(U-s)+s(m+1)}R,\qquad
   U\le s+(R/a)G<s+34L+6.01\sqrt{sL}.
$$
Together with (5) this proves that a failure violates (1). In particular
$$
                 U<.0000062a.                                       \tag{6}
$$
Indeed $s/a\le2^{-36}$ and $\sqrt{sL}/a<5.3\cdot10^{-11}$. At the shortened endpoint $U\ge\lfloor a/1000\rfloor$, a contradiction. This justifies the reduction in Section 2, proves (1) for every original gap, and gives $h>.999a$ for every remaining failure.

## 4. Charging the missing rows to the column deficits

By [Choosing the columns that cover the sites](Cover.md), (1), failure implies
$$
       h\le c_{a+1}+E+s.                                             \tag{7}
$$
Indeed the sum of column heights past column $a$ is $c_{a+1}+E$, and an allowance of $s$ works at every gap. Define
$$
 Q=\frac1R\sum_{j=1}^{a+1}(R-c_j)
    =G+1+E/R,\qquad Q\ge\frac{a+1}{R}U.                             \tag{8}
$$
This measures the deficit of the first $a+1$ columns in a rectangle of height $R$. The identity follows from $\sum_{j\le a+1}c_j=d-E$.

Suppose for now that $E\le a/3$. Then $c_{a+1}\ge h-s-E>R/2$. On the first $a+1$ columns the summands used to form $\mathcal W$ are exactly $R-c_j$. At least the largest $a$ among them can be used. Therefore
$$
        \mathcal W\ge\frac{a}{a+1} QR .
$$
If the first test of (3) fails this gives $Q<1001L$. If that test holds, Section 3 and $E/R\le1/3$ give $Q<34L+6\sqrt{sL}$. In either case
$$
 U<1003L+6.01\sqrt{sL}<1.94\cdot10^{-7}a.                           \tag{9}
$$
Here we used (8), $R/(a+1)<1.001$, $L/a<1.92\cdot10^{-10}$ and $\sqrt{sL}/a<5.3\cdot10^{-11}$.

Finally, the [mixed exterior construction](../mixed-exterior/Proof.md), Section 1, uses
$$
       C=E+s+m+1\le E+s+U.
$$
It proves the comparison for $M\ge48000C$ in general, or for $M\ge1200C$ when $a$ is even or $g\ge2$. Both proposed bounds on $E$ imply $E\le a/3$. By (9) and
$$
 \begin{aligned}
 48000(1/48500+2^{-36}+1.94\cdot10^{-7})&<1,\\
 1200(1/1201+2^{-36}+1.94\cdot10^{-7})&<1
 \end{aligned}
$$
the corresponding criterion holds already with $a$ in place of $M$. This contradicts failure and finishes the proof. $\square$

## 5. What remains in this second-row range

Even without a bound on $E$, a failure must satisfy
$$
    Q<1003sL,\qquad
    \lambda_1<a+1003sRL,\qquad
    \sum_{j\le a+1}(R-c_j)<1003sRL.                                 \tag{10}
$$
Indeed $E\le(s-1)c_{a+1}$, so (7) and (6) give $c_{a+1}\ge(h-s)/s>.999a/s$. Thus on the first $a+1$ columns
$$
 R-c_j\le(1.001/.999)s\min(c_j,R-c_j).
$$
The sum of the minima over those columns is at most $(1+1/a)\mathcal W$. When the first test of (3) fails, (8) gives (10). Otherwise $Q<33L+6\sqrt{sL}+s$ by Section 3 and $E/R\le s-1$, which suffices as well.

At $s=2$ we have the sharper bounds
$$
  Q<1001L,\qquad U<1003L,\qquad d>R(a-1001L).
$$
In fact $c_{a+1}\ge(h-2)/2=(R-U-2)/2$. We can replace the factor $(1.001/.999)s$ by $(R+U+2)/(R-U-2)<1.00002$ using (6). If the first test of (3) holds, $33L+6\sqrt{2L}+2<1001L$ directly. The bounds on $U$ and $d$ follow from (8).

Thus a failure at $s=2$ in this range would have many ties in the second row, few missing rows, a small gap and a small total deficit in the first $a+1$ columns. These restrictions do not compare the two multiplicities on all such diagrams.
