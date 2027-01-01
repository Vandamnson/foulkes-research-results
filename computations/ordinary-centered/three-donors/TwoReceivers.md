# Two receivers and three omitted donors

Research draft of 1 January 2027, developed with OpenAI Codex. Work over $\mathbb C$. The proof is algebraic. Independent review and formal verification are pending.

Consider a finite-dimensional rational representation of the group on five slots $x,y,z,u,v$. Let $K$ have weight $(0,0,0,-2,-2)$, symmetric in $x,y,z$ and separately in $u,v$. Suppose
$$
             E_{w,x}E_{w,y}E_{w,z}K=0\qquad (w=u,v).
$$
Here $E_{i,j}$ denotes a matrix unit. In polynomials the convention is $v_i\cdot\partial_{v_j}$. This is the situation when two common letters have been taken from all but three of the $d+1$ donors of a [one-factor equation](../critical-factor/Proof.md), after twisting the five slots by $\det^{-d}$ for even $d$.

**Theorem.** Suppose $K\ne0$ and take $P$ maximal such that $L=E_{x,y}^P K\ne0$. If $P>0$, then $P$ is even. The only possible five-slot labels of $L$ are
$$
 \begin{aligned}
    &(p,q,0,0,-p-q-4),\qquad p\ge P\ge q\ge0,\\
    &(P,P,0,-P-2,-P-2).
 \end{aligned}                                                             \tag{1}
$$
The conclusions apply separately to each irreducible summand, using its own maximal exponent.

## 1. A single chain

Apply $E_{u,z}E_{v,z}$ to $K$. These two transfers are injective in succession by their degree differences, and commute with $E_{x,y}$. The result has weight $(0,0,-1,-1)$ on $x,y,u,v$, the two independent symmetries, and is killed by $E_{w,x}E_{w,y}$ for $w=u,v$. The [two-donor lemma, Section 3](../critical-factor/Pair.md#3-all-receivers) therefore shows $P$ even and describes
$$
                          J=E_{u,z}E_{v,z}L .
$$
In the indicated four slots the highest type is $(P,0,0,-P-2)$, with $x$ at highest weight and $u,v,y$ in the dual symmetric power. The lemma there is stated for polynomials after an even twist. Every rational summand here admits this realization by adding a sufficiently large even determinant power and using matrix Cauchy.

Thus in the order $u,v,y,x,z$, the first four rows of the Gelfand–Tsetlin pattern of $J$ must be
$$
   (-1),\qquad (0,-2),\qquad (0,0,-P-2),\qquad(P,0,0,-P-2).
$$
Within each irreducible copy this leaves a single line. Branching through the fourth row gives the necessary fifth row
$$
        \gamma=(p,q,0,-h,-s),\quad p\ge P\ge q\ge0,\quad
        0\le h\le P+2\le s,\quad h+s=p+q+4 .
$$

## 2. An impossible three-slot type

On $u,v,z$ the vector $J$ cannot contain
$$
                     (d,-1,-d-3)\qquad (d\ge0\text{ even}).                 \tag{2}
$$
Here $d$ is a local index, independent of the form degree in the application.

Indeed project $L$ to that type. Its $u,v$ weights are both $-2$ with symmetric exchange, hence the two-slot types have the form $(l,-4-l)$ for even $l$. By interlacing $-1\le l\le d-1$, so $0\le l\le d-2$. If the projection is nonzero take the largest such $l$. On applying $E_{u,z}E_{v,z}$ the component with two-slot type $(l+2,-4-l)$ is nonzero. To see this, $E_{u,z}E_{v,z}$ is the middle weight in a symmetric square of transfer operators. The projection onto the highest constituent of its tensor product with the two-slot type is nonzero because $E_{v,z}^2$ can raise the first entry of that row twice, with both steps admissible. This follows directly from the generator formulas on the chain with bottom entry $-2$. The highest constituent map is multiplication of binary forms up to a determinant twist and a nonzero scalar, so it is nonzero on the middle weight as well. No smaller $l$ reaches this type. This contradicts the sole two-slot row $(0,-2)$ of $J$.

## 3. Moving the third donor inward

Assume $h>0$. Change the order $u,v,y,x,z$ first to $u,v,y,z,x$ and then to $u,v,z,y,x$. In the original pattern model this means acting by the two adjacent transpositions, in that order. By [Lemma 1 of the exchange calculation](Swaps.md#2-the-first-exchange), every admissible fourth row
$$
        (a,0,-b,-c),\qquad q\le a\le p,\quad 0<b\le h,\quad
                 P+2\le c\le s,\qquad b+c=P+a+4
$$
occurs in the first change. In the second change these rows do not mix, and each starts with a single third row. Thus [Lemma 2](Swaps.md#3-the-second-exchange) and (2) force
$$
      (P+1)(d+2)(d+3)=(a+3)(b-1)c                                       \tag{3}
$$
for **every** even $d$ in the interval
$$
                         \max(0,b-3)\le d\le\min(a,c-3).
$$
In particular two distinct even values in this interval are impossible.

First suppose $1\le h\le q+1$. Take $a=q,b=h,c=P+4+q-h$. The interval ends at $q$ since $c\ge P+3$. At $q=0$ one has $h=1$ and (3) fails at zero. For even $q\ge2$ the interval contains $q-2,q$. For odd $q\ge3$ and $h\le q$ it contains $q-3,q-1$. At $q=h=1$ again (3) fails at zero. Finally if $q$ is odd and $h=q+1$, take $d=q-1$. Then (3) simplifies to $P=q(q+3)-1$, which is odd.

Thus $h\ge q+2$. Take $a=q,b=q+2,c=P+2$. If $q<P$ the interval contains $q$ for even $q$ and $q-1$ for odd $q$. At the first value (3) gives $P=q$, and at the second it would require
$(P+1)(q+2)=(q+3)(P+2)$. Hence $q=P$ and $h=P+2$. If $p>P$ take $a=P+1,b=P+2,c=P+3$, possible because $s=p+2$. The interval contains $P$, violating (3) again. Thus $p=P$. This leaves precisely the second alternative of (1) when $h>0$, proving the theorem.

## 4. Scope

The theorem restricts the shape of the largest pair transfer, without a bound on the original form degree or the number of letter variables. Its hypotheses are local in the five indicated slots. The conclusion alone does not give injectivity for one-factor equations or the ordinary Foulkes inequality.
