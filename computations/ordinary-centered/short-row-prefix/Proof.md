# How far below the third row the ordinary Foulkes comparison can look

Research draft, 1 January 2027. Work in characteristic zero. This note strengthens the finite test of the earlier [marked transfer theorem](../binary-minors/Minors.md#2-a-finite-test-with-several-marks). Its asymptotic consequences also use earlier research drafts. Independent mathematical review and formal verification are pending.

Write $b=a+g\ge a\ge4$, $\lambda=(A,B,\nu)\vdash ab$, and
$$
  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
        K=B-a-1,\qquad q=\lambda_3,\quad E=a-1-q .
$$
Pad by zeros. There is equality at $g=0$, and $S=0$ for $\ell(\lambda)>a$ by Pieri. We call $S>T$ a failure. All statements concern the ordinary comparison.

## 1. What the finite test gives

The [new transfer step](Receivers.md) preloads several receivers before fixing their remaining inputs. This reduces a quadratic cost in the number of exceptional slots to a linear one. [Section 6](#6-a-necessary-area-above-every-cutoff) gives the more general bound. For any integer $1\le w\le a$ let $V(w)$ count the boxes to the right of column $a-w$ in rows three and below. For each fixed $\epsilon>0$, a failure with $B>a$ would require
$$
            V(w)\gg_\epsilon \frac{w^2}{(\log w)^{420}}
         \quad\text{if}\quad w\ge(\sqrt2+\epsilon)\sqrt K,\quad w\to\infty.
$$
There is also a finite version with no hidden constants.

**Proposed corollary.** Suppose $a,K\to\infty$ and $U=\sum_{i\ge3}(\lambda_i-a)_+=o(K/(\log K)^{420})$. This includes $q\le a$. Allow $r\ge1$ to vary with $r=o(\sqrt K/(\log K)^{420})$. On any sequence of failures,
$$
                      b-\lambda_{r+2}\le(\sqrt2+o(1))\sqrt K .       \tag{1}
$$
In particular for each fixed $\epsilon>0$, uniformly in height and gap, $E\ge(\sqrt2+\epsilon)\sqrt K$ suffices for $S\le T$ for all sufficiently large $K$. In this last assertion the bound on $q$ follows from the displayed hypothesis.

A version with a smaller error at the third row is
$$
                   E\le\sqrt{2K}+O((\log K)^{420})                  \tag{2}
$$
on failures with $q\le a$ and $a,K\to\infty$. Thus $K\le E^2/2-E^{1+\epsilon}$ suffices when $E\ge0$ and $K\to\infty$, for every fixed $\epsilon>0$. The power 420 is only a convenient consequence of an earlier estimate.

The [splitting argument](../split-labels/Proof.md) used a bound on $E$ of order $\sqrt K\log K$. Here we return to a different map and use the short rows at the bottom of the diagram. This removes the logarithm from the main term for ordinary multiplicities. It makes no claim about the stronger increment estimates of that argument. The asymptotic statements here give no numerical onset. Sections 2 and 3 give a directly computable test and examples, including an example with $E=0$.

## 2. The two prefixes

Suppose $g\ge1$, $B>a$ and $\ell(\lambda)\le a$. Take an integer $L\ge1$ and put
$$
  H=g+L(L+1),\quad R=(L+1)H,\quad D=(L+1)^2,\quad
  J=2L(L+1),\quad N=(D+2L)R+DJ,\qquad t=g+J .
$$
Assume
$$
       a\ge36L,\quad Lg\le a,\quad a-L\ge D+2L,\quad
       t<a,\qquad \lambda_{a-L}\ge t .                             \tag{3}
$$
For a positive integer $l$ define
$$
 \begin{aligned}
   C&=N+l+L,& F&=C+LH+(l-1)N,\\
   z_i&=b-\max(t,\lambda_i),&
   z&=\frac1l\sum_{i=3}^{l+2}z_i,\qquad
   m=\left\lceil z-L^2/l\right\rceil-F,\\
   G(k)&=\sum_{i=3}^{k+1}z_i-kC-\binom{k}{2}.
 \end{aligned}                                                     \tag{4}
$$
The $z_i$ are nondecreasing and may be negative. The first sum in $G(1)$ is empty.

**Finite criterion.** If $m\ge1$ and
$$
                    B-b+L^2<\max_{1\le k\le m}G(k),                 \tag{5}
$$
then the transfer of [Theorem 2 of the marked transfer draft](../binary-minors/Minors.md#2-a-finite-test-with-several-marks) is injective on type $\lambda$, giving $S\le T$. If $m\ge l+1$ the maximum in (5) is attained at $m$. This is also true when $l=1$. For fixed $L,t,l$ as above, (5) with $m\ge1$ is equivalent to feasibility in the index $k$ of the two prefix inequalities and size conditions **with the smaller constants** in [the partial transfer argument](Receivers.md). This equivalence does not extend to the alternative test (3a) there.

**Proof.** Use [the strengthened theorem](Receivers.md), which saves $l(l-1)$ in $F$. Set $d=b-t$, $\theta_i=\min(t,\lambda_i)$, $\mu_i=\lambda_i-\theta_i$. The column requirement in the cited theorem holds. Indeed for $j=L+i\le\min(a,L+g)$ with $i\ge1$ the last $j$ entries of $\theta$ sum to at least $it$, and
$$
             it-j^2=i(g-i)+(2i-1)L^2>0 .
$$
Here $\mu_i=d-z_i$. Thus the second prefix inequality is
$$
        l(d-z)+L^2<l(d-k-F+1),\quad\text{equivalently}\quad k\le m .
$$
In particular $m\le d-F$ since $z\le d$. As $d\le a$ and $F\ge l+L$, this also gives $k+l-1\le a-L$. For the first prefix,
$$
 \sum_{i=2}^{k+1}\mu_i=B-b+kd-\sum_{i=3}^{k+1} z_i .
$$
Consequently the required strict inequality
$\sum_{i=2}^{k+1}\mu_i+L^2<k(d-C)-\binom k2$ is exactly the test in (5) at $k$.

For $m\ge l+1$, the mean of $z_3,\ldots,z_{m+1}$ is at least $z$, so every nonempty final segment has mean at least $z$. For $1\le k<m$ it follows that
$$
     G(m)-G(k)\ge (m-k)(z-C-(m-1))>0,
$$
because $m<z-L^2/l+1-F$. The remaining case $l=m=1$ is immediate. $\square$

**In particular,** if $l=1$ set $x=b-\max(q,t)-C$ and $y=LH+L^2$. Then $m=x-y$. For $m\ge1$ the test reads
$$
    K<\binom{x}{2}-(1-g+L^2+C)-\binom{y+1}{2}
                  +\sum_{i=3}^{m+1}\big(\max(q,t)-\max(\lambda_i,t)\big).       \tag{6}
$$
Indeed $mx-\binom m2=\binom{x+1}2-\binom{y+1}2$. The last sum in (6) is nonnegative. When $q\ge t$, one has $x=E+g+1-C$.
## 3. A finite example and a family

Take
$$
            (a,b)=(10001,10002),\qquad
            \lambda=(3209046,20002,10000,9682^{9997}) .
$$
This has height $a-1$, $K=10000$, $E=0$. With $L=1$ we have $t=5$, $N=52$. At $l=1$ the second prefix allows no positive $k$. At $l=2$,
$$
       z=(2+320)/2=161,\qquad C=55,\quad F=110,\quad m=51 .
$$
Thus $G(51)=2+49\cdot320-51\cdot55-\binom{51}2=11602$. The required threshold is $10001$. Both prefix inequalities hold, with margins 1601 and 1. With the older constants the largest available index was 49, with margins 1170 and 1. [A second family](Receivers.md#3-a-family-separating-the-two-criteria) separates the two theorems for every choice of the older parameters.

For a family take an even integer $u$ tending to infinity and put
$$
 \begin{gathered}
     a=u^6+1,\quad b=a+1,\quad B=b+u^6,\quad w=b-2u^3,\\
     \lambda=\big(ab-B-(u-1)(a-1)-(a-u-2)w,\quad
                            B,\ (a-1)^{u-1},\ w^{a-u-2}\big).
 \end{gathered}
$$
The first part is $2u^9+O(u^6)$, so this is a partition eventually. Again $E=0$. With $L=1,\ l=4u$, the mean in (4) is $(3/2+o(1))u^3$. Also $C=O(u)$, $F=O(u)$, hence $m\sim3u^3/2$. Since the average through $m+1$ is at least $z$,
$$
                  G(m)\ge (m-1)z-mC-\binom m2
                             \ge (9/8-o(1))u^6>u^6+1 .
$$
The example and the family have **positive source multiplicity**. Indeed $b$ and all parts are even. A nonzero real highest polynomial of type $\lambda/2$ on the $a$ slots, of degree $b/2$ on each, exists by matrix Cauchy and the balanced weight criterion. To see the latter, start from the highest weight and transfer one unit at a time from a larger entry to a smaller one when their difference is at least two. The two-coordinate strings preserve nonvanishing, and the integral mean is $b/2$. The equations are real. Squaring the polynomial and summing over permutations gives a nonzero symmetric highest polynomial of type $\lambda$, since a nonzero real square cannot cancel in this sum.

## 4. A bound on every initial average

We record an inequality valid at **finite** parameters under (3). Write $y=F-C+L^2/l$. On a failure with $B>a$ we have
$$
 \boxed{\quad b-\frac1l\sum_{i=3}^{l+2}\lambda_i
       \le t+C+\max\left\{y+l,\
       \tfrac12+\sqrt{\,2(B-b+L^2+C)+(y+1/2)^2\,}\right\}.\quad}    \tag{7}
$$
Indeed the left side is at most $z+t$. If $m\le l$ use $z-C\le y+l$. Otherwise put $x=z-C$, $\delta=x-m$, so that $0\le y-1<\delta\le y$. Since a failure must miss (5),
$$
       B-b+L^2\ge G(m)\ge (m-1)z-mC-\binom m2
               =\frac{x(x-1)-\delta(\delta+1)}2-C .
$$
Complete the square and use $\delta\le y$. The radicand is positive since $C>g$ and $B>a$.

Here and below (7) is available whenever one accepts the cited finite theorem. No information about a possible sequence of failures enters the derivation of (7).

## 5. Asymptotic application

We specify the earlier asymptotic inputs. Suppose $a\to\infty$ along failures with $B>a$. Set
$$
           L=\max(1,\#\{i\le a:\lambda_i\le a/2\}),\qquad
                     P=(\log a)^{420}.
$$
By the [polynomial gap corollary](../corner-response/Proof.md#1-statements), $b\sim a$ and all but $o(a)$ of the first $a$ rows have length at least $3a/4$. The [clipping estimate](../clipped-variance/Clipping.md#1-a-test-at-every-gap), consequence (2), removes $O((\log b)^4)$ rows longer than $b(\log b)^{40}$. On the remaining list, padded through $b$, there is a common center with total absolute deviation $O(b(\log b)^{84})$. The center is at least $2a/3$ eventually, since otherwise at least $a-o(a)$ remaining rows would each contribute at least $a/12$. Counting rows of length at most $a/2$, including padded zeros, now gives
$$
                  L+g=O((\log a)^{84}).
$$
Consequently $N=O(P)$, $t=o(a)$, and (3) holds eventually. These are the only conclusions from the two asymptotic results used here.

It follows from (7), **without a hypothesis on the third row**, that simultaneously for positive integers $l$,
$$
     \boxed{\quad b-\frac1l\sum_{i=3}^{l+2}\lambda_i
                  \le\sqrt{2K}+O(lP).\quad}                      \tag{8}
$$
Indeed $t+C=O(lP)$, $y\le lN=O(lP)$, and $B-b=K+1-g$. For the square root use the triangle inequality in two coordinates and
$\sqrt{2(B-b+L^2+C)}\le\sqrt{2K}+O(\sqrt{P+l})$.

We use the [covering criterion](../all-height-excess/Cover.md), applied with second-row excess $K+1$. The number of boxes to the right of $a$ below the first row is $K+1+U$. Thus at either gap one or larger gap a failure requires
$$
                  a-L-1\le\ell(\lambda)-1\le 2(K+1)+U .              \tag{9}
$$
Under the hypotheses of (1), $a=O(K)$. Hence $P=O((\log K)^{420})$, and $l=1$ in (8) proves (2) when $q\le a$. The hypotheses of either sufficient condition on $E,K$ in Section 1 force $a\to\infty$ and $q\le a$. For the condition with $E^{1+\epsilon}$, use $E\ge\sqrt{2K}$ and $E-\sqrt{2K}\ge E^\epsilon$. This contradicts (2).

For (1), take a positive integer $l$ with
$$
           r+U/\sqrt K=o(l),\qquad l=o(\sqrt K/(\log K)^{420}).
$$
Such a choice exists by the two little-oh hypotheses. The left side of (8) is at least
$$
      (1-(r-1)/l)(b-\lambda_{r+2})-U/l .
$$
The first $r-1$ terms in the average of the deficits can contribute a total of at worst $-U$ before division by $l$. Since $lP=o(\sqrt K)$ and $U/l=o(\sqrt K)$, this proves (1).

## 6. A necessary area above every cutoff

A single inequality measures how many boxes are required in a possible failure. For an integer $1\le w\le a$ put
$$
              V(w)=\sum_{i=3}^a(\lambda_i-a+w)_+ .
$$
These are the boxes strictly to the right of column $a-w$ starting at row three.

**Proposed theorem.** Under (3) every failure with $B>a$ requires, at every such cutoff,
$$
      \boxed{\quad
               w\le \sqrt{2K+(4N+2)V(w)}+\sqrt{V(w)/N}+3N .
                  \quad}                                               \tag{10}
$$
For each fixed $\epsilon>0$ on failures with $B>a$, $w\ge(\sqrt2+\epsilon)\sqrt K$ and $w\to\infty$, one has
$$
                V(w)\gg_\epsilon w^2/(\log w)^{420}.
$$
There is no upper bound on $U$ here. When $q\le a$, at least a constant times $w/(\log w)^{420}$ rows contribute, since each row gives at most $w$ boxes. When $L,g$ stay bounded, the two lower bounds improve to constant multiples of $w^2$ and $w$, respectively, with constants allowed to depend on those bounds.

**Finite form.** Under (3) take $l\ge1$, $V=V(w)$, $D_0=b-\max(t,a-w)$, $X=D_0-C$ and $y=F-C+L^2/l$. Failure implies
$$
  \boxed{\quad (X-\tfrac12)_+^2
        \le 2(B-b+L^2+C+V)+(y+V/l+1/2)^2 .\quad}                     \tag{11}
$$
When $X\le0$ this is immediate. Otherwise $z_i\ge D_0-(\lambda_i-a+w)_+$ and $m\ge X-y-V/l$, even if $l+2>a$ by zero padding. If $m\le0$, (11) follows from $X\le y+V/l$.

For $m\ge1$, take $k=\min(m,X)$ and $j=X-k$, so $0\le j\le y+V/l$. Keeping the full first prefix gives
$$
 \begin{aligned}
 B-b+L^2 &\ge G(k)\ge (k-1)D_0-V-kC-\binom k2\\
         &=\binom X2-C-V-\binom{j+1}2 .
 \end{aligned}
$$
This proves (11).

**Proof of (10).** Choose $l=\max(1,\lceil\sqrt{V/N}\rceil)$. We have
$$
   C\le N+L+1+\sqrt{V/N},\qquad y+V/l+1/2\le 2\sqrt{NV}+N+1/2 .
$$
Since $C\le N+L+1+\sqrt{V/N}$ and $1-g\le0$, we get
$$
         2(B-b+L^2+C+V)
            \le 2K+(\sqrt{2V}+2\sqrt N)^2 .
$$
Here $L^2+L+1\le N$. Apply the Euclidean triangle inequality to the right side of (11) after taking the square root. This gives
$$
      w\le t+C+\tfrac12+\sqrt{2K+(4N+2)V}
                              +2\sqrt N+N+\tfrac12 .
$$
Indeed $X\ge w-t-C$. Since $t+L+2+2\sqrt N\le N$ by the definitions in Section 2, this proves (10).

For the asymptotic assertion it suffices to consider $V\le w^2$. As $a\ge w\to\infty$, (3) holds for $L$ from Section 5. By (9) and $U\le V$ we have $a=O(w^2)$. Thus $N=O((\log w)^{420})=o(w)$. From (10),
$$
              w-\sqrt{2K}\le
                (\sqrt{4N+2}+1/\sqrt N)\sqrt V+3N .
$$
The left side is at least a fixed positive multiple of $w$. Squaring after subtracting $3N$ gives $V\gg_\epsilon w^2/N$ as claimed. $\square$

A diagram with sufficiently many long rows can meet these necessary bounds. The argument leaves the unrestricted conjecture open.
