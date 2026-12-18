# Reduction to a singular count radius

Use [Homogeneous](Homogeneous.md), with $p\le a^{1-2\epsilon}$, $\epsilon=\delta/6$ and $a<b<a^2$. On any failure sequence we prove
\[
      b=a^{1+o(1)},\quad m=a^{2+o(1)},\quad k=a^{1+o(1)},\qquad
                1-z\le a^{-\eta}\quad\text{for some fixed }\eta>0. \tag{1}
\]
The radius $z$ is that of the target $Q_a$ with the suffix included. Write $q=b-a$.

## 1. Small count radii and large rows

First suppose $b=a^{1+o(1)}$. If $z\to0$, use [the level comparison](../quadratic-scale/Comparison.md) on the retained product. Its count $g_P$ satisfies $g_P=b+O(1+p)$, with $g_P/a\to1$ for $q\le a^{\tau/8}$, and $z h_a(x)\le g_P$ always. Thus its estimates (1)–(2) with $u=\#\{i\ge1:y_i\ge\sqrt a\}$ hold. For small $q$ its bound $\log(P_b/P_a)\le C q(1+u)g_P/a$ and (4) of Homogeneous prove $S<T$. For larger $q$ choose $z_S=z(a/b)^{3(1+u)}$, giving $P_b(z_S,x)\le P_a(z,x)$ by the level estimate. Equations (4) and (6) of Homogeneous imply
\[
  \log (S/T)\le -q\log(1/z)+3(1+u)a\log(b/a)
                             +qp a^{-1+o(1)}+a^{o(1)}<0
\]
eventually whenever $S>0$.

If $k\ge a^{1+\xi}$ for fixed $\xi>0$, (2) of Homogeneous forces $y_2\ge a^{\xi-o(1)}$, while $y_1=a^{1+o(1)}$. Sum the two indices independently through $\lfloor a/2\rfloor$. This gives $h_a(x)\ge a^{1+\xi-o(1)}$ and $z\le a^{-\xi+o(1)}$. In particular the preceding comparison applies and
\[
                     \log T\ge(\xi-o(1)) b\log a                    \tag{2}
\]
by (3)–(4) of Homogeneous. The lower bound holds for any labels in this size range, independently of a failure assumption.

## 2. Larger gaps

If $b\ge a^{1+\xi}$ on a subsequence with fixed $0<\xi<1$, then the [finite marker inequality of Peng](https://hexagonmath.org/pdf/2612.01518v1#page=3) requires $k\ge a^{1+\xi-o(1)}$, since $p=o(a)$ and the number of retained rows is subpower. Apply the gap reduction in [the short-suffix proof, Section 3](../short-suffix/Regular.md) with $h=d+1$, $K=\lceil(h+\log a)^2\rceil$. It reduces only the first $h$ gaps by rectangles of width $2a^2$ available at all these heights by [the earlier rectangle proof](../quadratic-scale/Theorem.md). The identity for the total area there now has $h\nu_1+p\le U a^{o(1)}=o(a)$, hence still gives a shortened label of area $na$ with $2Ka\le n\le 2(K+1)h^2a+1$. Its last retained gap is preserved or at least $2Ka^2$, its second row has size $a^{2+o(1)}$ and the third has size at least $a^{1+\xi/2}$. Thus (2) and multiplication by the rectangle highest vectors give $\log T\ge(\xi/2-o(1))n\log a$. As in that proof $S\le(b+1)^{ha} a^p$, which is insufficient. This proves the first three restrictions in (1) by the opening reductions of Homogeneous.

## 3. Remaining regular radii

We may take $z$ bounded below. Suppose on a subsequence $(1-z)^{-1}=a^{o(1)}$. Write $R=b/a$, $w=-a\log x_1$ and $v=(x_2,\ldots,x_d)$. By (1)–(2) of Homogeneous,
\[
 y_1=a^{1+o(1)},\qquad y_i\le a^{o(1)}\ (i\ge2),\qquad
                   v_1\ge a^{-o(1)}.
\]
Then $\prod_i(1-v_i)^{-1}=a^{o(1)}$ as in [Interval](../quadratic-scale/Interval.md), using the mass bound $z h_a(x)\le a^{1+o(1)}$. Use its notation $g(s)=\sum_\gamma -\log(1-s v^\gamma)$ and $U(l,n)$ for the interval minimum, distinct from the cut scale here. In particular its Riemann estimates (2), and its quantitative inequalities (4)–(5) when $w=o(\log a)$, hold for this list.

If $w\ge c\log a$ for fixed $c>0$, the pure log cost for each layer above $a$ is at most $a^{-c/2+o(1)}+a^{-1+o(1)}$ by Section 1 of Interval. Thus (4) of Homogeneous gives strict comparison for $q\le a^{\tau/8}$. For larger $q$ use (4) and (6) there with $z_S=z$. The saving $q\log(1/z)\ge q a^{-o(1)}$ absorbs $qp a^{-1+o(1)}+a^{o(1)}$ and the layer costs. It suffices to treat $w=o(\log a)$.

For $1\le q\le a^{1-\epsilon}$ use the **same** count radius in both orientations. Let $\zeta$ minimize the pressure for $U(1,1)$. The integral count in length one at $z$ differs from one by at most
\[
                 (q+O(p+1)+a^{o(1)})/a\le a^{-\epsilon+o(1)}
\]
in absolute value, by the pure count $g_P=b+O(p+1)$. Its derivative in log radius is at least the count. Thus $|\log z-\log\zeta|\le a^{-\epsilon+o(1)}$. The inverse distances from one are still subpower, so (5) of Interval yields
\[
                  -\log z-g(z e^{-w})\ge a^{-o(1)}.                \tag{3}
\]
Moreover
\[
     \log(P_b(z,x)/P_a(z,x))
             =q g(z e^{-w})+O(q(q+1)a^{-1+o(1)}).
\]
For each new layer $j$ the axis exponent is $a+j-|\gamma|$ for each available $\gamma$. Its log argument changes from the reference by at most $w(j+|\gamma|)/a$. Use the derivative bound $v^\gamma/(1-z)$ on this nonnegative axis range, and the sum of $(1+|\gamma|)v^\gamma$ is subpower. Omitted indices have $|\gamma|>a$ and cost $a^{-1+o(1)}$ per layer by the same first moment. This proves the displayed estimate on the enlarged range. For $q\le a^{\tau/8}$ use (4) of Homogeneous and (3) here. Above that threshold use (4) and (6) there with $z_S=z$ and apply (3) again. In both cases all errors in log are smaller by a fixed power than $q$ times the lower bound supplied by (3).

For $q>a^{1-\epsilon}$ use the interval minima. The optimizer for $U(1,R)$ has log distance at most $a^{-2\epsilon+o(1)}$ from $z$ by the count derivative argument with count $R$, and the optimizer $z_S$ for $U(R,1)$ is no larger by Section 2 of Interval. Hence the Riemann error for each product is $a^{o(1)}$. The target objective at its actual radius is at least its interval minimum after this error. Compare the source at $z_S$ by (6) of Homogeneous. Its added suffix cost $p\log^+(z_S/z)+q p a^{-1+o(1)}$ is at most $O(p)+q a^{-2\epsilon+o(1)}$ because $z$ is bounded below. This is absorbed by
\[
           a(U(1,R)-U(R,1))\ge q a^{-o(1)}
\]
by (4) of Interval. Thus $S<T$ on every regular subsequence. If no fixed $\eta>0$ had the property in (1), some subsequence would be regular. This proves (1).

