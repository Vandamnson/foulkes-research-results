# A trace bound for the ordinary Foulkes comparison

Research draft, awaiting independent review. Work in characteristic zero, extending scalars to $\mathbb C$. For $b\ge a\ge2$ and $\lambda=(ab-d,\mu)$ a partition of $ab$, write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 h=\ell(\lambda),\quad d=|\mu|,\quad m=\mu_1 .
$$
Use zero for missing parts. Here $h_s$ is a complete symmetric function.

## 1. A bound independent of the gap

**Theorem.** At every height and for every $b\ge a$,
$$
             \boxed{\qquad 100\sum_{j\ge1}\mu_j^2\le h^3
                             \quad\Longrightarrow\quad S\le T .\qquad}       \tag{1}
$$
A second sufficient condition is
$$
                  256\sum_{j\ge1}\mu_j(\mu_j-h/8)_+\le h^3 ,        \tag{2}
$$
where $x_+=\max(x,0)$. Thus one can leave all rows of length at most $h/8$ out of the sum. Neither bound involves the gap $b-a$ or the difference $a-h$. The unrestricted conjecture remains open in this work.

Section 2 gives a stronger finite test. For example, take $n\ge1$ and
$$
             a=640n,\qquad b=768n,\qquad
                       \mu=((768n)^{2n},(80n)^{510n-1}).
$$
The height is $512n$, and the tail has $42336n^2-80n$ boxes. Section 7 proves $T>S>0$ by the stronger test. Both differences $b-a$ and $a-h$ grow linearly. A source polynomial attains the degree cap on $2n$ sites simultaneously.

**Idea.** A site is a vector argument of a symmetric polynomial. In the [preceding degree shift](../degree-shift/Comparison.md) an injection splits a donor into two factors and transfers some additional letters to one of them. If the original number of occupied sites is unknown, the same output can arise from many different pairs of factors.

Here we use the fact that the new factors were once a single symmetric power. Their tensor product has little contribution from long second rows on the image. A positive operator on each pair detects this constraint. Although the operators for overlapping pairs need not commute, the sum of their traces can be bounded by a single quadratic Casimir calculation.

There is a second issue when $b-a$ is large. We retain a distinguished factor while reducing the other large degrees in steps. We include all intermediate states in one sum. The trace estimate bounds the part still needing reduction by a fixed fraction of that same sum.

## 2. The finite criterion

The diagonal is equality, and $h>a$ implies $S=0$ by Pieri. For $m\le a$ the comparison follows by the cap argument below. Assume henceforth that $b>a$ and $h\le a<m$. Pad $\mu$ with zeros, and set
$$
 \begin{aligned}
 c&=\lfloor h/4\rfloor,\qquad
 P=\max\{k\ge0\mid k(c+1)\le\mu_1+\cdots+\mu_k\},\\
 w&=c+1-P,\qquad E=\sum_{j\ge1}\mu_j(\mu_j-w)_+ .
 \end{aligned}                                                       \tag{3}
$$
For the fixed tail let $f(r,s)=[s_{(rs-d,\mu)}]h_r[h_s]$, with zero for an invalid first row. For $a<i\le b$ use
$$
       K_i=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1).
$$

**Proposition.** If
$$
                       P\le h/6,\qquad 100E\le h^3,                  \tag{4}
$$
then $K_i\ge(6/5)C_i$ for each $i$. In particular $T\ge S$ by summing $K_i-C_i$. Strict inequality follows if any cap increment $C_i$ is positive.

To deduce (4) from (1), Cauchy gives $P(c+1)^2\le\sum_j\mu_j^2$. Thus $P<4h/25<h/6$ and $w>0$. For (2) use convexity of $x(x-h/8)_+$ for $x\ge0$ on the first $P$ parts. Their average is at least $c+1>h/4$, so $P(h/4)(h/8)\le h^3/256$. This gives $P\le h/8$ and $w\ge h/8$. In each case $E\le h^3/100$.

### 2.1. Consequences for the degrees

We have $P\ge1$, $h/12<w\le h/4$ and $h>75$, since $E\ge m(m-w)>3h^2/4$. Also
$$
                              d+m\le ac .                            \tag{5}
$$
Indeed the average of $\mu_2,\ldots,\mu_{P+1}$ is less than $c+1-(m-c-1)/P$ and bounds the average of all $h-2$ parts after $\mu_1$. Thus
$$
             d+m\le2m+(h-2)(c+1)-(h-2)(m-c-1)/P\le hc .
$$
Use $(h-2)/P\ge5$ and $c+1\le m/3$ for the last inequality.

Write $V_v=\operatorname{Sym}^v V$ for a letter space of dimension at least $h-1$. If type $\mu$ occurs in a product of one-row factors and any remaining polynomial representation, the sum of any $k$ of the one-row degrees is at most $\mu_1+\cdots+\mu_k$. Multiply the selected factors first and use Pieri. This applies to symmetric products by inclusion into ordered products. Consequently, in any contributing term,

* at most $P$ one-row factors have degree above $c$,
* fewer than $h/48$ one-row factors have degree above $6h/7$.

For the latter assertion, if there are $u>0$ such factors, the average of the first $u$ parts exceeds $6h/7$. Convexity gives $E\ge u(6h/7)(6h/7-h/4)$, so $u<h/48$.

## 3. The two sums of multiplicities

For clarity we state the input from [Moving equal degrees, Section 3](../degree-shift/Comparison.md#3-what-the-increments-count). Write $[W]_\mu$ for multiplicity of type $\mu$ in $W$. In the symmetric algebra on one-site monomials write $[u]$ for a generator, called a bracket. Count brackets separately from letter degree. Put
$$
 Q_{q,c}=\operatorname{Sym}^q\Big(\bigoplus_{v=1}^c V_v\Big),
 \qquad L_{q,c}=\bigcap_k\ker D_k\ \text{ in }Q_{q,c}.
$$
The operators $D_k$ differentiate letter $k$ inside each bracket and extend by the product rule, dropping constant brackets. They kill all linear brackets. For a multiset $\alpha$ let $\ell(\alpha)$ count its entries with repetitions and set
$$
                  W_\alpha=\bigotimes_v\operatorname{Sym}^{n_v(\alpha)}V_v ,
$$
where $n_v(\alpha)$ counts entries equal to $v$.

The two increments are nonnegative and $C_i=0$ for $i>m$. Indeed allowing constant brackets as well, $f(r,s)$ counts translation invariants of type $\mu$ in bracket count $r$ and degree cap $s$. This follows by homogenizing with an initial letter, whose raising equations become simultaneous differentiation. Multiplication by a constant bracket increases the count, and inclusion increases the cap. Pieri excludes a site of degree above $m$.

Fix $a<i\le\min(b,m)$. Define the weight of a state $(q,\alpha)$ by
$$
              z(q,\alpha)=[V_i\otimes W_\alpha\otimes L_{q,c}]_\mu,
               \qquad j=1+q+\ell(\alpha).
$$
We keep the distinguished $V_i$ separate from $\alpha$, even if $\alpha$ also contains $i$. Under (5), equation (6) of the preceding proof gives
$$
 \begin{aligned}
 C_i&\le\sum_{j\le a} z(q,\alpha),
                &&\alpha\text{ with entries in }(c,i],\\
 K_i&=\sum_\beta k(\beta),\qquad
 k(\beta)=[W_\beta\otimes L_{i-\ell(\beta),c}]_\mu,
                &&\beta\text{ with entries in }(c,a].
 \end{aligned}                                                       \tag{6}
$$
All counts are nonnegative integers and $\ell(\beta)\le i$. The inequality extracts the top coefficient in one labeled site and filters the others by support and high degrees. For the equality, initial-letter alternation splits over the multisets $\beta$. If $\eta$ is a contributing residual type after alternation, then $|\eta|+\eta_1\le ac-(c+1)\ell(\beta)\le(i-\ell(\beta)-1)c$. This is the range in which the preceding lifting argument gives the actual kernel multiplicity. We also use its consequence that $L_{q,c}$ has length at most $q-1$ for $q\ge2$.

**Enlarging the sum.** Let $Z$ sum $z(q,\alpha)$ over the states
$$
     0\le q\le a-1,\qquad c<v\le i\ (v\in\alpha),\qquad
                 j+\max(a+1,\max\alpha)\le a+i ,                  \tag{7}
$$
taking the empty maximum to be zero. All the terms bounding $C_i$ occur here. Split $Z=Z_1+Z_0$ according as $\max\alpha>a+1$ or $\max\alpha\le a+1$.

A state of positive weight satisfies
$$
                 1+\ell(\alpha)\le P,\qquad h\le j\le a+P-1 .
$$
The upper bounds follow from Section 2 and (7). First $j\ge h-1$ by Pieri applied to ordered slots. This forces $q\ge h-1-P\ge2$. The sharper length bound on $L_{q,c}$ gives $j\ge h$.

## 4. Two kinds of transfer

Use $H=\lceil h/7\rceil$. From each state of positive weight we construct many labeled edges. Each edge gives an injection on the indicated representations. The first kind leads to another state of (7). The second leads to a summand of $K_i$.

**Internal step from $Z_1$.** Mark one largest entry $R=\max\alpha$ and let $\gamma$ be the multiset left after deleting that entry. The degree $R$ factor can be separated by including the corresponding symmetric power in $V_R$ times the symmetric power with one fewer factor. Leave $V_i$ and the low kernel unchanged. Set $T_0=R-H$.

**Final step from $Z_0$.** Take $\gamma=\alpha$, $R=j+1$ and $T_0=a-H+1$. By (7), $e=i-R\ge0$. Make $e$ new linear brackets by the injection
$$
         V_i\otimes L_{q,c}\longrightarrow V_R\otimes L_{q+e,c},
             \qquad \left(\sum_k [x_k]\partial_{u_k}\right)^e ,
$$
with donor letters $u_k$. The transfer commutes with the derivatives, since they kill the linear brackets $[x_k]$. Fixing the monomial in brackets of degree at least two leaves the usual two-position $\mathfrak{sl}_2$ lowering operator. If there were $l$ linear brackets, the starting weight is $i-l$. The power is injective by the weight strings since $R\ge q\ge l$. The fixed monomial is unchanged, so all these injections hold together.

### 4.1. Splitting the donor

In either case choose an integer $T_0\le t<T_0+H$ for which $t+1$ is absent from $\gamma$. Subtract one from every entry of $\gamma$ above $t$, obtaining $\gamma'$. Let $L$ count the decreased entries with repetitions. The entries above $t$ remain above $t$. Choose an ordered pair $(x,y)$ of distinct integers absent from $\gamma'$ such that
$$
                     c<x,y\le T_0,\qquad x+y=R+L .                 \tag{8}
$$
Use the label $(t,x,y)$ and set $\beta=\gamma'\cup\{x,y\}$ as multisets. We have $T_0>6h/7$, $L<h/48$ and $y\le R$ because $x>c\ge L$.

Polarize $V_R$ into factors of degrees $y$ and $R-y$, an injection by multiplication back. Transfer one power from each of the $L$ selected factors to the second factor, which ends at degree $x$. Each donor ends above $t$, higher than the receiver, so each transfer is injective by the same two-position calculation. The operators on different donors commute since they differentiate only their own letters and multiply in the same receiver. Thus the product respects permutations of equal donors. Distinct groups retain distinct degrees, and $x,y$ are new. This gives an injection into the output representation with high multiset $\beta$.

For an internal step, the output state is $(q,\beta)$. We have increased $j$ by one while making the maximum at most $R-1$. As $R\ge a+2$, condition (7) is preserved. For a final step, every degree is at most $a$ and $q+e=i-\ell(\beta)$, exactly as in $k(\beta)$.

**Restriction on the image.** In the pair $V_x\otimes V_y$ the image lies in the sum of types
$$
                 (x+y-s,s),\qquad 0\le s\le L .                    \tag{9}
$$
Indeed, first separate one letter from each of the $L$ donors. The map into the pair now factors through $V_R\otimes V^{\otimes L}$ on these letters and the original donor. Pieri permits at most $L$ boxes below the first row. The other tensor factors are spectators for this restriction.

### 4.2. Number of edges

There are at least $H-h/48\ge41H/48$ choices of $t$, by the second degree bound in Section 2. At fixed $t$, before exclusions the number of ordered solutions of (8) is
$$
                 \min\{R+L-2c-1,\ 2T_0-R-L+1\}\ge h/2 .
$$
For the first term use $R\ge h+1$. For the second term in an internal step use $R\ge a+2$, $H<h/7+1$ and $L<h/48$. In a final step use $R\le a+P$, giving a lower bound of $a-2h/7-P-h/48+1>h/2$. Excluding equality and at most $P-1$ forbidden values for either entry leaves at least $h/6$ choices. Thus each state has at least
$$
                             \frac{41Hh}{288}                       \tag{10}
$$
outgoing edges.

## 5. Measuring all possible pairs at once

Fix one output representation $W$ of positive weight, either internal or final. In its multiset $\beta$ list in decreasing order just those degrees that occur exactly once, writing them as $d_1>\cdots>d_l$. Both entries in any possible new pair are on this list. In the internal case the separate $V_i$ is kept out of the list, even if its degree also occurs in $\beta$. Thus
$$
          W=V_{d_1}\otimes\cdots\otimes V_{d_l}\otimes U,\qquad l\le P ,
$$
where $U$ is a polynomial representation. All traces below are taken on the multiplicity space of type $\mu$ in $W$. For each **ordered** pair of different listed degrees $x,y$ put
$$
             J_{xy}=\sum_{r,s} E_{rs}^{(x)}E_{sr}^{(y)}
                                      +\min(x,y)\operatorname{Id}.
$$
Here $E_{rs}$ replaces letter $s$ by letter $r$ as a derivation, on the indicated factor. These operators are equivariant and self-adjoint in the unitary metric.

**Pair estimate.** On the two-row type $(x+y-s,s)$ the eigenvalue is
$$
         xy-s(x+y+1-s)+\min(x,y)
                      =(\min(x,y)-s)(\max(x,y)+1-s).               \tag{11}
$$
In particular $J_{xy}$ is positive semidefinite. For an edge using this pair the eigenvalues on (9) exceed $h^2/6$. In fact $\min(x,y)>h/4$, $x+y\ge h$ and $s\le L<h/48$. The product $(x-s)(y-s)$ is at least
$$
                 h^2(1/4-1/48)(3/4-1/48)>h^2/6 .
$$
For a fixed sum, the product on the allowed interval is smallest at an endpoint. Consequently for each such edge
$$
                         \frac{h^2}{6}\,z(q,\alpha)
                                      \le\operatorname{Tr}_\mu J_{xy} .       \tag{12}
$$
The injection of Section 4 lands in a subspace of the specified sum of eigenspaces. It need not be an isometry.

**Total trace estimate.** We claim
$$
                  \sum_{x\ne y}\operatorname{Tr}_\mu J_{xy}
                                      \le E[W]_\mu .               \tag{13}
$$
To prove both calculations, put $\kappa(\nu)=\sum_j\nu_j(\nu_j-2j+1)$. In dimension $N$ the quadratic Casimir $\sum_{r,s}E_{rs}E_{sr}$ has eigenvalue $N|\nu|+\kappa(\nu)$, by commuting raising operators to the right on a highest vector. Expanding on two factors and subtracting their separate Casimirs gives twice the cross term in $J_{xy}$. Substitution gives (11).

On a type $\rho$ in the product of all $l$ listed factors, the sum over ordered pairs has scalar
$$
 \begin{aligned}
       \kappa(\rho)-\sum_j d_j(d_j-1)+2\sum_j(j-1)d_j
                       &=\kappa(\rho)-\kappa((d_1,\ldots,d_l)).
 \end{aligned}
$$
Indeed, the two possible orders count each cross term twice and the smaller degree in each pair is the later entry. This computation requires no simultaneous diagonalization of pair operators.

As the degrees decrease, $\sum_j(2j-1)d_j\le l\sum_j d_j$, by pairing terms at opposite ends of the list. Every $d_j\ge c+1$. Therefore
$$
      \kappa((d_1,\ldots,d_l))\ge(c+1-l)|\rho|\ge w|\rho|.
$$
For a type contributing after tensoring with $U$ we have $\rho\subseteq\mu$. This follows by embedding $U$ into a sum of tensor powers and applying Pieri. Hence the scalar is bounded above by
$$
              \sum_j\rho_j(\rho_j-w)
                  \le\sum_j\mu_j(\mu_j-w)_+=E .
$$
Taking the trace proves (13).

## 6. Closing the comparison

For a given output and pair $x,y$ it remains to count the possible labels. At fixed $t$, the number $L$ is exactly the number of entries of $\beta$ above $t$. Delete $x,y$, and add one back to every entry above $t$ to recover $\gamma$. The original donor degree was $R=x+y-L$.

* For a final edge there are at most $H$ choices of $t$. The input is determined since $\alpha=\gamma$, $j=R-1$ and $q=j-1-\ell(\alpha)$.
* For an internal edge $q$ is retained and $\alpha=\gamma\cup\{R\}$. The interval $R-H\le t\le R-1$ now depends on $R$. Nevertheless $t$ lies between $x+y-h/48-H$ and $x+y-1$, giving at most $H+h/48\le55H/48$ choices.

This is where it matters that the trace estimate sums over all pairs, even when many different $j$ lead to one output.

For every state sum (12) over its edges, using (10). Group the right sides by output and ordered pair, use the label counts and then (13). The internal and final sums respectively give
$$
 \begin{aligned}
       \frac{41Hh^3}{48\cdot36}\,Z_1&\le\frac{55H}{48}\,E Z,\\
       \frac{41Hh^3}{48\cdot36}\,Z_0&\le H E K_i .
 \end{aligned}
$$
Each internal output is a state of (7), and (6) accounts for all final outputs. Using $Z_1+Z_0=Z$ and $100E\le h^3$ yields
$$
                 K_i\ge\left(\frac{4100}{48\cdot36}
                          -\frac{55}{48}\right)Z
                      =\frac{265}{216} Z\ge\frac65 C_i .
$$
This proves the proposition. A single inequality absorbs the intermediate states, regardless of how many successive transfers a path would require.

## 7. A strict family and a limitation

Take the family from Section 1. Put $r=2n$, $s=80n$, $h=512n$. Then $c=128n$. In the prefix test a degree of at least $c+1$ costs $48n+1$ above $s$, and the total above $s$ is $1376n^2$. Hence $P<29n$ and $w>s$. We get $100E\le100r b^2<h^3$. In particular (4) holds even though (1) fails.

For a set $I$ of vector arguments let $\Delta_I$ be the determinant with rows indexed in increasing order by $I$, with columns the constant one and the first $|I|-1$ coordinate letters. Consider the polynomial on $a$ arguments
$$
              \sum_{|I|=h}\Delta_I^{\,s}
                    \sum_{\substack{J\subset I\\ |J|=r+1}}
                                     \Delta_J^{\,b-s}.              \tag{14}
$$
Column operations give translation invariance and highest weight $\mu$. Both powers are even, so the polynomial is symmetric in the arguments. Each site has degree at most $b$.

Evaluate on the $h-1$ coordinate basis vectors and $a-h+1$ zero sites, scaling the first $r$ basis vectors by independent parameters $z_1,\ldots,z_r$. A nonzero full determinant must select all basis vectors and one zero site. In that set a nonzero smaller determinant must select the first $r$ basis vectors and one of the remaining $h-r$ sites. Each determinant is then $\pm z_1\cdots z_r$. The value of (14) is exactly
$$
                      (a-h+1)(h-r)(z_1\cdots z_r)^b .
$$
Thus the degree cap is attained simultaneously in $r$ arguments, giving $C_b>0$ and $T>S>0$.

For $n=1$ the following path starts at a state of positive weight. Take $i=768$, $q=510$, $\alpha=(768)$ and $j=512$. The low kernel contains type $(80^{509})$. Indeed $\Delta_{[510]}^{80}$ gives the type before passing to positive brackets. At 509 sites the type vanishes by the length bound after homogenization, so the projection is injective on this type. Adding two rows of length 768 by horizontal Pieri gives $\mu$. An internal step with $t=694$ gives $(129,639)$. The final step makes 254 linear sites and uses $t=567$. Moving one power from 639 gives $(129,130,385,638)$. Here the original support, the intermediate support and the final bracket count are all different.

**Limit of the stronger inequality.** For every $a\ge3$, take $i=b=a+1$ and $\mu=(a+1)$. Then $K_i=C_i=1$. With two letters the weight at transverse degree $v$ counts partitions of $v$ inside the rectangle, and the highest multiplicity subtracts the weight at $v-1$. Raising the cap from $a$ to $a+1$ adds exactly one partition at $a+1$ and none at $a$. Increasing the site count gives the same result by transposition. A fixed gain factor greater than one cannot hold in general.

The trace argument leaves two main questions. When the prefix bound fails, many occupied degrees can obstruct the choice of the new pair. Even with enough choices, the sum in (13) can be large if much of the weight lies in long rows. Controlling the part of that trace actually used by the transfers could extend the method. No general estimate of this kind is asserted here.
