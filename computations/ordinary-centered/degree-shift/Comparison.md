# Moving equal degrees together in the ordinary Foulkes comparison

Research draft in characteristic zero, awaiting independent review. We may extend scalars to $\mathbb C$. Let $b>a\ge2$ and let $\lambda=(ab-d,\mu)$ be a partition of $ab$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 h=\ell(\lambda),\quad d=|\mu|,\quad m=\mu_1 .
$$
Here $h_j$ denotes a complete symmetric function. Use zero for missing parts.

## 1. A quadratic range at full height

**Theorem.** For $h\le a$, put $Z=\max\{a-h+1,\min(b,m)-a\}$. Then
$$
        \boxed{\qquad 16Zd\le h^2\quad\Longrightarrow\quad S\le T .\qquad}      \tag{1}
$$
In particular, at $b=a+1$ and $h=a$ this covers every diagram with at most $a^2/16$ boxes below the first row. The bound is finite and there is no restriction on the differences of successive parts. For $h>a$ the source vanishes by Pieri. The diagonal is equality. The unrestricted conjecture remains open in this work.

For a family with $T>S>0$ take $a=64n+1$, $b=a+1$, $n\ge1$, and
$$
                     \mu=((a+1)^{2n},(2n)^{62n}).
$$
The area $d=252n^2+4n$ is close to the bound in (1). Section 7 exhibits a source vector with $2n$ sites simultaneously at the cap.

A site is one vector argument of a polynomial. Earlier [work on two large sites](../second-site/Comparison.md) assigned separate horizontal strips to two factors of large degree. Here we allow an arbitrary number of such factors. We pick an empty interval in the list of degrees and lower every degree above it by the same amount. A single new factor receives all the transferred powers. This preserves the required permutation symmetry even when many degrees coincide.

The main counting issue is that two different lists can yield the same output. We count all choices of the interval and both new factors. Given the interval, the output identifies exactly which factors moved. At full height the sum of the two new degrees is then forced. This reduces the cost of reversing the construction from a count of pairs to a count of single degrees.

## 2. A finite criterion

Fix the tail throughout. Use zero when the padded first row is invalid. For $a<i\le b$ set
$$
 \begin{aligned}
 f(r,s)&=[s_{(rs-d,\mu)}]h_r[h_s],\\
 K_i&=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1).
 \end{aligned}
$$
We have $T-S=\sum_{i=a+1}^b(K_i-C_i)$. Both increments are nonnegative, and $C_i=0$ for $i>m$, as recalled in Section 3. Thus suppose $h\le a$ and $m>a$.

Take integers $1\le c<t_0\le a$. Write $M_s=\sum_{k\le s}\mu_k$, with $M_0=0$. Use the following three bounds on the number of large degrees.
$$
 \begin{aligned}
 P&=\max\{s\ge0\mid s(c+1)\le M_s\},\\
 F&=\max\{s\ge0\mid a+1+s(c+1)+\binom{s}{2}\le M_{s+1}\},\\
 U&=\max\{s\ge0\mid a+1+s(t_0+1)\le M_{s+1}\}.
 \end{aligned}                                                     \tag{2}
$$
In $P$ take $s\le h-1$, and in $F,U$ take $s\le h-2$. We will use $P\le h-3$, so the prefix test already fails at $h-2$. Set
$$
 \begin{aligned}
 G&=\min(b,m)-a,\qquad H=a-t_0+1,\\
 D&=\min(h-2c,2t_0-a),\qquad J=D-2F-1,\\
 A&=\min\{HJ,(H-GU)(J+(2-G)U)\},\\
 B&=H\min\{P(P-1),(a-h+1)\lfloor 2d/(h+1)\rfloor\}.
 \end{aligned}                                                     \tag{3}
$$

**Proposition.** Suppose
$$
        d+m\le ac,\quad P\le\min(h-3,t_0-c),\quad H>GU,\quad A\ge B>0 .        \tag{4}
$$
Then $BK_i\ge AC_i$ for all $a<i\le b$. In particular $S\le T$, with strict comparison if $A>B$ and some $C_i>0$.

For example, take $a=160$, $b=161$ and $\mu=(161^6,10^{153})$. The area $2496$ exceeds $a^2/16$. The choice $(c,t_0)=(40,120)$ gives $(P,F,U)=(29,18,6)$ and $(A,B)=(1715,1271)$.

## 3. What the increments count

Use a letter space $V$ of dimension at least $\ell(\mu)$. Write $V_s=\operatorname{Sym}^s V$ and $[W]_\mu$ for the multiplicity of type $\mu$. Use the symmetric algebra on one-site monomials of degrees zero through $c$, with a bracket $[u]$ denoting one generator. In bracket degree $r$ write
$$
 P_{r,c}=\operatorname{Sym}^r\left(\bigoplus_{v=0}^c V_v\right),
 \qquad Q_{r,c}=\operatorname{Sym}^r\left(\bigoplus_{v=1}^c V_v\right).
$$
Let the derivatives $D_k$ act inside each bracket by differentiation in letter $k$ and extend by the product rule. In $Q$ drop the constant bracket, so linear brackets have zero derivative. Write $H^0$ for the joint kernel and $L_{r,c}=H^0(Q_{r,c})$.

Homogenizing each site to the cap with an extra first letter identifies $f(r,c)$ with $[H^0(P_{r,c})]_\mu$. Raising into that letter gives simultaneous differentiation after setting its coordinate to one at each site. This enforces the required dominance of the first row as well. Multiplying by $[1]$ gives the injection for increasing the site count, and inclusion gives the one for increasing the cap. Any type occurring in a tensor product of one-row factors has the sum of any $s$ of the degrees at most the sum of its first $s$ parts. Indeed multiply those factors first and apply Pieri. This remains true for symmetric products by inclusion in ordered products. Thus no degree $i>m$ contributes in type $\mu$.

We use one lifting fact from [Adding sites, Sections 2 and 3](../polarized-quotient/Comparison.md). At type $\eta$, if $|\eta|+\eta_1\le(r-1)c$, then
$$
 [L_{r,c}]_\eta=[H^0(P_{r,c})]_\eta-[H^0(P_{r-1,c})]_\eta.       \tag{5}
$$
Indeed the sequence given by multiplication by $[1]$ and passage to $Q$ has first cohomology obstruction in $P_{r-1,c}$. It vanishes in this range. For completeness, in the complex with differential $\sum D_k\epsilon_k$ using exterior multiplication $\epsilon_k$ by letter $k$, take the unitary metric after homogenizing. On one-cochains the Laplacian is
$$
             \sum_k E_{k0}E_{0k}+E_{00}
                        -\sum_{k,l} E_{lk}\epsilon_k\iota_l ,
$$
where $E_{kl}$ replaces $l$ by $k$ on the polynomial factor, and $\iota_l$ removes an exterior letter with its alternating sign. This follows by the matrix unit commutator and exterior anticommutator. The first sum is positive semidefinite and $E_{00}=(r-1)c-|\eta|+1$. If the polynomial type is $\rho$ and $\eta/\rho$ adds a box in row $s$, the last sum before the minus sign has eigenvalue $\eta_s-s$. Indeed it is half the difference between the quadratic Casimir of the tensor product and those of its two factors. In dimension $N$ the eigenvalue of $\sum E_{kl}E_{lk}$ on $\rho$ is $\sum_j\rho_j(\rho_j+N+1-2j)$ by commuting raising operators to the right. Thus the last sum is at most $\eta_1-1$ and the Laplacian is strictly positive. Finite-dimensional orthogonal decomposition gives (5).

It also follows that for $r\ge2$ every type of $L_{r,c}$ has length at most $r-1$. Include it into the kernel with arbitrarily large cap, where (5) applies in the given degree. Homogenizing the first term there and using Pieri gives the length bound.

### 3.1. Keeping the large degrees separate

For a multiset $\alpha$ of degrees let $n_v(\alpha)$ be their multiplicities and put
$$
 W_\alpha=\bigotimes_v\operatorname{Sym}^{n_v(\alpha)}V_v .
$$
Write $\ell(\alpha)$ for the number of entries and $|\alpha|$ for their sum. Empty multisets are allowed.

For $a<i\le\min(b,m)$ we use the following two expressions.
$$
 \begin{aligned}
 C_i&\le\sum_{q,\alpha} [V_i\otimes W_\alpha\otimes L_{q,c}]_\mu ,
       &0\le q+\ell(\alpha)\le a-1,\quad &c<v\le i,\\
 K_i&=\sum_{\beta} [W_\beta\otimes L_{i-\ell(\beta),c}]_\mu ,
       &\ell(\beta)\le i,\quad &c<v\le a .
 \end{aligned}                                                     \tag{6}
$$
The bounds on $v$ refer to every multiset entry.

For the first line take the degree $i$ coefficient in the last of $a$ sites. Its kernel on symmetric translation invariants is the preceding cap space. The coefficients are translation invariant on the remaining sites, by comparing the top degree under simultaneous translation. This gives an upper bound using $V_i\otimes H^0(P_{a-1,i})$. Filter the remaining monomials first by the number of occupied sites and then by the sum of all degrees above $c$, in increasing lexicographic order. Derivatives cannot increase either statistic. In the associated graded, differentiating a large bracket or a linear bracket gives zero. For fixed large degrees $\alpha$ the surviving derivatives act just on $Q_{q,c}$. Leading terms of invariants lie in their kernel, giving the first line.

For the equality put $\Delta(V)=\sum_{k\ge0}(-1)^k\operatorname{ch}\bigwedge^k V$. For $|\eta|+\eta_1\le rc$ the coefficient of $s_\eta$ in $\Delta(V)\operatorname{ch}P_{r,c}$ is the multiplicity of $(rc-|\eta|,\eta)$ in $h_r[h_c]$. This is Weyl alternation in the initial letter. The factors involving that letter $x_0$ are $\prod_l(1-x_l/x_0)$, and homogeneity fixes its exponent so that one can set $x_0=1$. Subtract for $i$ and $i-1$ at cap $a$ to get $K_i=[s_\mu]\Delta(V)\operatorname{ch}Q_{i,a}$.

Split $Q_{i,a}$ by its multiset $\beta$ above $c$. If $k=i-\ell(\beta)$, its residual character is that of $Q_{k,c}$. Terms with $|\beta|>d$ vanish, and $k\ge1$ on all other terms since $d\le ac$. Any contributing residual type $\eta$ after multiplication by $\Delta(V)$ is contained in $\mu$ by Pieri, using ordered factors for the containment test. Hence
$$
 |\eta|+\eta_1\le d-|\beta|+m\le ac-\ell(\beta)(c+1)\le(k-1)c .
$$
Apply initial-letter alternation to the difference $P_{k,c}-P_{k-1,c}$ and use (5). This gives precisely the kernel multiplicity in (6), separately for every $\beta$. In particular the terms on the right can be added without a further independence assumption.

## 4. Shifting a group of degrees

Fix a nonzero summand in the first line of (6). Write
$$
      j=1+\ell(\alpha)+q,\qquad g=i-a,\qquad e=i-j-1,\qquad R=j+1 .
$$
By Pieri, $1+\ell(\alpha)\le P$ and $j\ge h-1$. Consequently $q\ge h-1-P\ge2$. Now $L_{q,c}$ has length at most $q-1$, so Pieri improves the bound to $h\le j\le a$. In particular $e\ge0$ and $R=i-e$.

**Making linear sites.** Transfer $e$ letters from the distinguished factor $V_i$ to linear brackets. In separate donor letters $z_k$ use
$$
              \left(\sum_k [x_k]\partial_{z_k}\right)^e .
$$
This commutes with the derivatives on $Q$ and maps $V_i\otimes L_{q,c}$ into $V_R\otimes L_{q+e,c}$. It is injective. Indeed fix the monomial of brackets of degree at least two. The two sets of variables now have degrees $i$ and $s$ with $s\le q$. The transfer is the lowering operator of the two-position $\mathfrak{sl}_2$. From weight $i-s$ its $e$th power is injective for $e\le i-s$ by the irreducible weight strings. Here $i-e=R\ge q$. The fixed monomial is unchanged, so all these injections hold together.

**Choosing the interval.** Choose any integer $t_0\le t\le a$ such that $\alpha$ has no entry in $(t,t+g]$. In $\alpha$ subtract $g$ from each entry above $t$, obtaining $\alpha'$. Let $L$ be the number changed, counted with multiplicity. These entries remain above $t$ and land at most at $a$. All equal-degree groups are preserved.

Choose an ordered pair of different integers $x,y$ such that
$$
       c<x,y\le t_0,\qquad x+y=R+gL,\qquad y\le R,\qquad
                        x,y\notin\alpha'.                          \tag{7}
$$
Set $\beta=\alpha'\cup\{x,y\}$ with multiplicities. We claim
$$
 [V_i\otimes W_\alpha\otimes L_{q,c}]_\mu
          \le [W_\beta\otimes L_{i-\ell(\beta),c}]_\mu .           \tag{8}
$$

**One common receiver.** After making the linear sites, polarize $V_R$ into factors of degrees $y$ and $R-y$. This is injective by multiplication back. Keep the first factor unchanged. Into the second transfer $g$ powers from each of the $L$ large factors just selected. Work first in the ordered tensor product. At each transfer the final donor degree is above $t$ and the receiver degree is at most its eventual value $x\le t_0$. In particular the initial donor degree minus the current receiver degree is at least $g$. The same two-position injection applies.

Transfers from different donors commute since they differentiate only their own donor variables and multiply by letters in the same receiver. Their product commutes with permutations within each equal-degree group. Thus the injection restricts to the required symmetric powers. No two formerly distinct groups become equal, and neither new factor coincides with another degree by (7). The low part has $q+e=i-\ell(\beta)$ brackets. This proves (8).

For example let $a=j=120$, $i=124$, $t_0=90$ and $t=100$. With $\alpha=(123,124,124)$ we make three linear sites. The remaining degree $121$ splits into $60$ and $61$. Three transfers of four powers each give the final degrees $(60,73,119,120,120)$. In particular the two equal factors of degree $124$ become a symmetric pair at degree $120$. This illustrates the degree operation independently of the weight of that summand.

## 5. Counting the choices in both directions

Regard each choice $(t,x,y)$ as a separate edge from $(q,\alpha)$ to $\beta$ in (6). Keep only inputs of positive multiplicity. All their outputs have positive multiplicity by (8).

### 5.1. At least A edges from an input

Write $u$ for the number of entries of $\alpha$ above $t_0$, **counting repetitions**. We have $L\le u\le U$ by Pieri using the marked degree $i$. Each such entry prevents at most $g$ choices of $t$, leaving at least $H-Gu$ admissible intervals.

Let $v$ count the **distinct** entries of $\alpha$ at most $t_0$. Then
$$
                              v+u\le F .                            \tag{9}
$$
Indeed take one copy at each of those $v$ degrees and all $u$ higher entries. Put $s=v+u$. Since $s\le P-1\le t_0-c$, the selected entries in increasing order are at least $c+1,\ldots,c+s$. This holds also for the repeated entries above $t_0$. Apply Pieri to these $s$ factors and the marked factor. This proves (9).

For a fixed interval put $N=R+gL$. Before excluding coincidences, $y$ can take every integer in
$$
          [\,\max(c+1,N-t_0),\ \min(t_0,R,N-c-1)\,].
$$
The number is at least $D-gL$. Compare each upper endpoint to each lower one, adding one to each difference. Use $h+1\le R\le a+1$, $N\ge R$ and $2t_0-a\le t_0$. In particular $t_0-c\ge D$ since $h\le a$.

Excluding $x=y$ and the $v$ forbidden values for either position costs at most $1+2v$ choices. The entries above $t_0$ remain above $t_0$. By (9) the number left is at least
$$
                D-gL-1-2v\ \ge\ J+(2-G)u .
$$
Thus there are at least $(H-Gu)(J+(2-G)u)$ edges. For $G=1$ this quadratic is concave, so the minimum over $0\le u\le U$ is at an endpoint. For $G\ge2$ both factors are positive and nonincreasing by (4). This proves the lower bound $A$.

### 5.2. At most B edges into an output

Fix $\beta$ of positive weight and fix $t$. The entries above $t$ are exactly the shifted ones, so $L$ is known. For any proposed pair $x,y$, delete the two entries and add $g$ back to all entries above $t$. This recovers $\alpha$. The rest of the input is forced by
$$
                j=x+y-gL-1,\qquad q=j-1-\ell(\alpha).
$$
There are at most $P(P-1)$ ordered pairs by (2). There is another bound that uses the height. For each of the at most $a-h+1$ possible $j$ the sum $N=j+1+gL$ is fixed. The unordered pairs of different values with that sum are disjoint as sets of values. Their total degree is at most $|\beta|\le d$. Counting both orders gives at most $\lfloor 2d/(h+1)\rfloor$ choices for that $j$. Multiplying the better bound by $H$ gives $B$.

Sum (8) over all edges. Each positive input weight is counted at least $A$ times and each output weight at most $B$ times. Now (6) gives $AC_i\le BK_i$. This finishes the proposition. It uses separate injections for individual edges. The counting argument avoids any presumption that their images inside one output are independent.

## 6. Proof of the quadratic bound

It suffices to treat $m>a$ under (1). We have $d>a\ge h$, hence $h>16Z$. Choose
$$
                c=\lfloor h/4\rfloor,\qquad
                t_0=\lceil a/2+h/4\rceil .
$$
Then $d+m\le2d\le h^2/8\le ac$, $H>a/4$, $D\ge h/2$ and $G\le Z$. From (2) and $t_0\ge3h/4$ we obtain
$$
     P<\frac{h}{4Z},\qquad U<\frac{h}{12Z},\qquad
     \frac{B}{H}\le\frac{2dZ}{h+1}<\frac h8 .
$$
In particular $P\le\min(h-3,t_0-c)$, $GU<H/3$ and $B>0$. Indeed $m>a$ gives $P\ge2$ and $d\ge h+1$.

If $Z\ge2$ then $F\le P-1<h/(4Z)$. Both $J$ and $J+(2-G)U$ exceed $h/4-1$. For $G\le2$ this follows directly from the bound on $F$. For $G\ge3$ use $Z\ge3$ and subtract at most $GU<h/12$ from $h/2-h/(2Z)-1$. Hence
$$
                 A/H>(2/3)(h/4-1)>h/8 .
$$

If $Z=1$, we have $G=1$ and $h=a$. Keeping the cost of distinct degrees in (2) gives
$$
          Fh/4+F(F-1)/2\le d-a-1<h^2/16-h .
$$
At $F=3h/16-1$ the left side is $33h^2/512-17h/32+1$, already larger. Thus $F<3h/16-1$, giving $J>h/8$. For the other endpoint in (3),
$$
             (1-U/H)(J+U)>(1-4U/h)(h/8+U)\ge h/8 .
$$
The final quadratic is concave on $[0,h/12]$, with endpoint values $h/8$ and $5h/36$. This proves $A>B$ and completes (1).

## 7. A strict family with many top degrees

Let $a,b,\mu$ be as in Section 1, and put $r=s=2n$. Then $h=a$ and
$$
       d=(a-1)s+r(b-s)=252n^2+4n<a^2/16 .
$$
We show $C_b>0$. Given $a$ sites in dimension $a-1$, write $\Delta_I$ for the determinant with rows indexed in increasing order by $I$, whose columns are the constant one and the first $|I|-1$ coordinates. Use $[a]=\{1,\ldots,a\}$. Consider
$$
             \Delta_{[a]}^s
                      \sum_{\substack{I\subseteq[a]\\ |I|=r+1}}
                                \Delta_I^{\,b-s} .                  \tag{10}
$$
Every determinant is translation invariant by column operations and is a highest vector for the coordinate letters. The exponents are even, so (10) is symmetric in the sites. The highest weight is exactly $(b^r,s^{a-1-r})=\mu$. The cap is at most $b$ since a determinant is affine linear in each site.

Fix any $r$ sites and scale each by its own variable. In the full determinant the coefficient of the product of these variables is a nonzero polynomial. Expand along the constant column using a row outside the selected set. The same holds for $\Delta_I$ whenever $I$ contains the selected sites. Thus the coefficient with exponent $b$ on every selected site in (10) is a nonzero even power times a sum of nonzero even powers, with at least one summand. Over the reals it cannot vanish identically. This proves simultaneous attainment of $r$ top degrees. In particular (10) survives the quotient by cap $b-1$, giving $C_b>0$. Section 6 gives $T>S>0$.

The proof leaves two restrictions visible. The residual character calculation uses $d+m\le ac$. The reverse count is strongest when few values of $j$ are possible. If height and site count are far apart, the output may admit many sums for the two new degrees. The argument gives no general inequality for that situation.
