# Filling part of each receiver before projecting to the plane

This is the transfer argument for [the main note](Proof.md). It gives a strengthening of the **finite** theorem in [binary-minors, §2](../binary-minors/Minors.md#2-a-finite-test-with-several-marks). In that theorem and its proof replace the constants $A,F$ by
$$
       A'=LH+(l-1)N,\qquad F'=C+A',\qquad C=N+l+L .                 \tag{1}
$$
Keep the other definitions and hypotheses. The same injectivity conclusion holds. The alternative (3a) of that theorem only needs $l=1$ for the sizes and is unchanged.

## 1. A partial transfer before the restriction

Sections 3–7 of the cited proof remain valid. They use $d\ge k+F'$ and the first prefix inequality, with no need for the former allowance $(l-1)l$. In their notation, if the transfer has a kernel, we have $1\le p\le L$ and a nonzero tensor $G$ with $p$ marks and $n=a-p$ ordinary donors. Let $s=p-1+g$. The result (15) there says, for every plane $B_0$ of forms,
$$
  \left(\prod_{j=1}^N\prod_{i=1}^n y_j(v_i)\right)
                      \prod_{m=1}^p y(z_m)^s\equiv 0,
              \qquad y,y_1,\ldots,y_N\in B_0 .                      \tag{2}
$$
This is annihilation with arbitrary completing factors at all slots. The $v_i$ denote ordinary slots and $z_m$ the marks.

Use the fixed first two letters $e_1,e_2$ and first coordinate extractor $x$ of Section 8 there. Take a nonzero monomial in $G$. Let $I$ be the ordinary donors with combined degree in these two letters less than $k+F'$. The second prefix inequality gives $h=|I|\le l-1$, since each of these has at least $d-k-F'+1$ letters outside the plane. For every ordinary donor $i\notin I$ write $w_i$ for its first exponent and put
$$
                       c_i=\min(w_i,k+C),\quad q_i=k+C-c_i .
$$
Contract $c_i$ first letters at each of them. The coefficient at the corresponding remaining ordinary monomial outside $I$ is nonzero, with the marks and $I$ free. Where $q_i>0$ the second exponent is at least $q_i+A'$.

Transfer $s$ letters from each mark and **just $N$ letters from every donor in $I$** to a common receiver. The total
$$
                         u=ps+hN\le A'
$$
permits these injective steps since every contributing slot starts at degree at least $d\ge A'$. Next transfer $q_i$ letters from each $i\notin I$ to this same receiver. The result is nonzero by the unequal-order argument of Section 8. For completeness, if the result were zero, in the input to this last transfer the receiver component of order $v$ outside $e_2$ would vanish at every ordinary monomial with second exponents at least $q_i+v$ for the positive $q_i$. Inspect the final coefficient with $q_i$ copies of $e_2$ removed from these slots. Terms sending $j>0$ letters other than $e_2$ start at order $v-j$ with exponents at least $q_i+v-j$. Induction eliminates them and the remaining multiplier is nonzero. This contradicts the selected coefficient since $v\le u\le A'$. The case where every $q_i=0$ is immediate.

Choose a form $y$ with $y(e_2)\ne0$ at which this receiver gives a nonzero value, and set $B_0=\langle x,y\rangle$. Use the adapted basis of Section 8, leaving $e_1,e_2$ unchanged and subtracting $y(e_j)e_2/y(e_2)$ from each further letter $e_j$. This keeps first exponents and makes $x,y$ kill the remaining basis letters.

## 2. Keeping the partial transfers

On $G$ contract the $s$ powers of $y$ at each mark, and transfer **one letter from each donor in $I$ to each of $N$ separate receivers**, projecting the receivers to the binary space $B_0^\vee$. Keep the ordinary donors outside $I$ untouched. Denote this tensor by $G'$. It has independent binary receivers of degree $h$ each. Evaluating all of them at the same $y$ and further contracting $x^{c_i}y^{q_i}$ at $i\notin I$ gives precisely the nonzero evaluation proved above, up to nonzero constants. This follows by commutation of directional derivatives, or directly by multiplying the tests. Thus $G'$ has a nonzero coefficient at the letters outside the adapted plane at donors $i\notin I$ with remaining binary degrees at least $k+C$ there. There is no lower bound needed on plane degrees at the donors in $I$.

Fix such a coefficient, leaving the receivers and the other slots as they are. The marks and the donors of $I$ are now spectators. By (2), transferring one letter from each remaining binary donor to each of the $N$ existing receivers kills this coefficient. In fact evaluation of the receivers at $y_1,\ldots,y_N$ after this transfer pairs at each slot of $I$ against the same product of $N$ forms as at every other ordinary slot. The fixed coefficient commutes with these transfers because $B_0$ kills the further letters. The $y_j$ vary independently in $B_0$, so these evaluations detect the full receiver tensor.

This is impossible by Section 9 there, with the $h$ letters now present from the start in each receiver. Explicitly, at least $k$ donors remain since $a-p-h\ge a-L-l+1$. Their degrees before every round are at least $k+C-N+1\ge k+h$. At a first failed round, any nonzero coefficient would have its $j$th smallest first exponent at most $h+j-1$ for $1\le j\le k$ by the partial one-receiver argument. Before the preceding rounds, the first exponents on these $k$ donors therefore summed to at most $k(h+N-1)+\binom k2$. A contributing original monomial has these first exponents, since all operations before the rounds preserved them on these slots. Their original full degrees are at least $d$, giving at least $k(d-h-N+1)-\binom k2$ nonfirst letters, contrary to the first prefix bound. This proves (1). $\square$

## 3. A family separating the two criteria

For even $u\to\infty$, use
$$
       a=u^{10}+1,\quad b=a+1,\quad B=b+u^{10},\quad
       q=a-1,\quad w=b-2u^5,
$$
$$
       \lambda=(ab-B-(u^4-1)q-(a-u^4-2)w,\ B,\ q^{u^4-1},
                            w^{a-u^4-2}).
$$
The first part is $2u^{15}+O(u^{10})$. The height is $a-1$, $K=u^{10}$ and $E=0$. The source multiplicity is positive by the real square construction of [the main note, §3](Proof.md#3-a-finite-example-and-a-family), since all parts and $b$ are even.

Take $L=1$, $l=4u^4$, $t=5$. We have $N=52$, $F'=O(u^4)$, $z=(3/2+o(1))u^5$, $m\sim3u^5/2$. Hence the new test succeeds since
$$
              G(m)\ge(m-1)z-mC-\binom m2
                        \ge(9/8-o(1))u^{10}>u^{10}+1 .
$$

The old theorem fails for **all** allowed $t,L,k,l$. Its size condition gives $l\le a-L\le a-1$ and its second prefix forces
$k\le\lceil z-L^2/l\rceil-F$ with the former $F$. If $l<u^4$ we have $z\le2$, impossible. If $l\ge u^4$, all but at most two of the averaged rows have length at least $w$, so
$$
          z\le 2u^5+2b/l=O(u^6),\qquad F\ge l(l-1)\gg u^8 .
$$
This also precludes positive $k$.

The older alternative (3a) cannot hold either. Write $r$ for its prefix index, $1\le r\le a-L$. Then $R\ge6$ and $b-\max(\lambda_i,t)\le2u^5$ for $3\le i\le r+1$ with at most one exception at $i=a$. Its left side minus its right side is at least
$$
       u^{10}-(r-1)2u^5-r+3r(r+1)-b\mathbf1_{\{r=a-1\}},
$$
which is positive for large $u$ by completing the square when $r<a-1$, and directly at $r=a-1$.
