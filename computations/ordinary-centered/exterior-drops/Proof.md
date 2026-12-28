# Exterior powers and the ordinary comparison near an even rectangle

Research draft of 28 December 2026. We work over $\mathbb C$, hence in characteristic zero. The argument includes exact finite calculations. Independent mathematical review and formal verification are pending.

## 1. Ordinary comparison

Let $a\le b$ be positive integers, $\lambda=(A,B,\nu)\vdash ab$, $q=\lambda_3$, $4\le L=\ell(\lambda)\le a$, and $m=a-L$. Choose an even $2\le r\le q$ and set
$$
 E=a-(m+1)r-2(q-r)-\sum_{i=3}^L|\lambda_i-r|,
       \qquad z=\#\{i\ge3:\lambda_i=q\}.
$$

**Theorem 1.** Suppose
$$
                E\ge 2\mathbf1_{r=2},\qquad z\ge m .                           \tag{1}
$$
Then
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]                  \tag{2}
$$
whenever $b\ne a+1$ or $A>B$. Thus for $|\nu|$ odd the result holds at every gap. For $r=q$ the second hypothesis in (1) is automatic.

For example, if $r\ge4$ is even, all $L-2$ parts of $\nu$ are $r$, and $a\ge(m+1)r$, the result applies at every gap of at least two. The width and the number of missing rows $m$ can both be unbounded. More generally the deviations in (1) allow parts on either side of the chosen width. If $r=q$, each smaller part costs at least one in the sum, giving $z\ge (r-1)m+r-2+2\mathbf1_{r=2}$.

The input for (1) is the resolution from the [common-root argument](../common-roots/Mixed.md#1-statement). That argument supplied all even gaps and some odd gaps. Here we treat the odd gaps by classifying the negative multiplicities in successive exterior differences. The limitation at adjacent degrees with $A=B$ is explicit in the proof. The unrestricted conjecture remains open in this work.

## 2. Binary modules

Use binary special linear characters $U_j=\operatorname{Sym}^j\mathbb C^2$ and $G(i,j)=\operatorname{Sym}^j U_i$, zero if $j<0$. Write $\mu_k$ for the coefficient of $U_k$ in a virtual character. A genuine character has $\mu_k\ge0$ for all $k$, and $X\succeq Y$ means $X-Y$ is genuine.

**Theorem 2.** Take $n\ge1$, $a=n+u$, $b=a+d$, $u,d\ge1$. Let $\mathcal N$ be a graded equivariant torsion-free module over $\operatorname{Sym}(U_n)$ with a finite free resolution of length at most $n$. Assume the shifts in position $j$ are at most $c+j$ for some
$$
                               c\le n-u-1.
$$
The same hypothesis on the truncation from degree $c$ suffices. Then
$$
              \mathcal N_a G(a,u+d)-\mathcal N_b G(b,u)                       \tag{3}
$$
is genuine for every $d\ge2$. At $d=1$ only its trivial multiplicity can be negative.

**Deduction of Theorem 1.** On $n$ sites, let $P_{n,g}$ be the transverse multiplicity space of type $\nu$ in the binary shear invariants of $h_n[h_g]$, projected to monomials using transverse letters at all $n$ sites. Write $K_{n,g}$ for the space before projection. Its coefficient at $U_{A'-B'}$ is the ordinary multiplicity for $(A',B',\nu)$, $A'+B'=ng-|\nu|$, with $A'\ge B'\ge q$.

For $b>a$ use [the separation of sites](../common-roots/Many.md#2-separating-the-numbers-of-sites) and [the mixed resolution](../common-roots/Mixed.md#2-reduction-to-a-bound-for-the-resolution). Under (1) these give
$$
       K_{b,a}-K_{a,b}\succeq
       \sum_{n=L}^a \big(P_{n,a}G(a,b-n)-P_{n,b}G(b,a-n)\big).
$$
Indeed the source has the exact occupied expansion, and lifts of the occupied terms multiplied by pure binary generators give independent contributions on the target. At fixed $n$ the module in binary degree is torsion-free. Its truncation has the required resolution with
$$
                        c=a-r(a-n)-E.
$$
At $n=a$ the assertion follows by generation. At $n<a$ one has $(r-2)(a-n)+E\ge1$, as required for Theorem 2. Apply that result and take the coefficient at $U_{A-B}$. If $b=a+1$ then $ab$ is even, so $|\nu|$ odd rules out $A=B$. At $a=b$ (2) is equality.

## 3. The exterior differences

Let $h\ge2$, $D=2h-1$ and put
$$
 B_j=\bigwedge^j U_{D-1}=G(j,D-j),\qquad Z_j=B_j-B_{j-1}\qquad(1\le j<h),
 \qquad B_0=1.
$$
Removing a staircase from the exterior indices gives the Gaussian formula.

**Theorem 3.** For $h\ge23$ the following list gives every negative multiplicity in $Z_j$. Each is $-1$.

| Exterior index | Highest weight of the negative entry |
|---|---|
| $j=1$ | $0$ |
| $j=2$, $h$ odd | $2h-2$ |
| $j=3$ or $4$, $h-j$ odd | $2$ |
| $j=h-1$ | $h(h-1)-2$ |

For each listed loss at $R>0$, both $U_{R-2}$ and $U_{R+2}$ have positive multiplicity. In the row for $j=3,4$ we also have
$$
                    \mu_{2(h-j)+a}(Z_j)\ge1\qquad (a=-2,0,2).               \tag{4}
$$
For $2\le h\le22$ the complete list is the [small table](finite.txt), where the last column gives pairs of highest weight and signed multiplicity.

The proof is in [the coefficient calculation](Coefficients.md). It uses the estimates for [tableaux with two long rows](../hook-coefficients/Proof.md), with a single denominator prefix and different exceptional parameters. We first deduce a convenient consequence.

**Lemma 4.** Let $h\ge23$, $1\le K<J<h$ and $J-K\ge2$. Then $B_J-B_K$ is genuine, with the sole exception $(J,K)=(4,2)$. In that case the only loss is $-1$ at two, with positive multiplicities at zero and four.

**Proof.** For the top difference, $Z_{h-2}$ has highest weight $h(h-1)-2$ with multiplicity one, so it covers the loss in $Z_{h-1}$. The intervening differences from $j=5$ through $h-2$ are genuine. It suffices to check the comparisons up through $B_5$.

In $B_3=G(3,2h-4)$, the multiplicity of $U_{2h-2}$ counts solutions to $2x+3y=2h-5$ in nonnegative integers. Indeed the deficit from the top in steps of two is $2h-5$, so the width constraint is inactive and weight subtraction removes parts of size one. Thus $B_3\succeq B_1$. Also
$$
                   B_2= U_{4h-6}+U_{4h-10}+\cdots+U_2
$$
by the binary tensor rule on the alternating square. The only possible loss in $B_4-B_2=Z_4+Z_3$ is at two, and there it equals $-1$ since $B_4$ has no $U_2$. The latter fact also follows from the calculation in [Section 2 of the coefficient proof](Coefficients.md#2-small-exterior-indices). In particular $B_4\succeq B_1$. In $G(4,2h-5)$ there are copies at zero and four. For the former multiply the cubic invariant of $U_4$ by powers of the quadratic one. For the latter multiply a highest vector of $U_4$ by powers of the quadratic invariant. The two invariants follow from the weight differences in $G(4,2)$ and $G(4,3)$.

Finally $\mu_2(B_5)\ge1$. This holds by direct weight subtraction in $G(5,40)$ and $G(5,42)$ and persists on increasing the second index by four via multiplication by an invariant in $G(5,4)$. These [base values](layers.txt) give $B_5\succeq B_2$. The only other cases up through $B_5$ now follow by transitivity or $Z_5\succeq0$. $\square$

## 4. Applying the classification

**Proof of Theorem 2.** The even case follows from [the binary comparison theorem](../common-roots/Binary.md). Let $d$ be odd. Set
$$
        D=2u+d=2h-1,\quad J=\min(u+i,u+d-i),\quad K=u-i .
$$
By (2) of that theorem, (3) is bounded below by
$$
        \sum_{i=1}^{\min(u,n)} V_i T_i,\qquad T_i=B_J-B_K.                    \tag{5}
$$
Here $V_i$ is called $Z_i$ in that proof. It is a genuine space of sections for the map $\pi_i:\mathbf P^{n-i}\times\mathbf P^i\to\mathbf P^n$ multiplying two binary forms, with sheaf the pullback of the module sheaf twisted on the two factors by $(n+D,n-i)$.

We recall the two properties of the section spaces from [the odd-gap argument, Section 1](../common-roots/Odd.md#1-the-last-two-factors). They apply since $n-i-c\ge1$ at every index in (5).

1. There is a genuine $W_i$ for which $V_i$ is a quotient of $W_i U_i$, using multiplication by linear coefficients of the second form. If $U_s$ occurs in $W_i$ with multiplicity $m_s$, the quotient contains $m_s$ copies of $U_{s+i}$. Indeed the presentation by the free generators spans the sections and leaves at least one factor of degree one on $\mathbf P^i$ to reserve. Multiplying highest vectors by its highest linear coefficient is injective by torsion-freeness.
2. There are genuine $L_j$ with $V_1=\sum_{j\ge0} L_j U_{\ell+j}$, where $\ell=n-1-c\ge u$. For this assertion first push to the last projective line with twists $(n+D,c)$. The pushforward is torsion-free and generated by sections. In the free resolution the first twist in position $j$ is at least $-j$, so positive direct images of degree at least $j$ vanish, giving generation from position zero. Splitting the bundle into lines of nonnegative degrees and grouping maximal degrees successively gives equivariant quotients $L_j\otimes\mathcal O(j)$. Restore the twist $\ell$ and take sections.

At $i=u$, $T_i=G(2i,d)-1$. The first term contains $U_{2i}$ by multiplying by powers of the quadratic invariant on $U_{2i}$. Also $V_i U_{2i}\succeq V_i$. Indeed constituents $U_w$ at $w\ge i$ cover themselves. For $w<i$ the multiplicity in $V_i$ is at most the sum of $m_s$ for $i-w\le s\le i+w$ with $s\equiv i+w\bmod2$. Each of those $U_{s+i}$ contributes at $w$ in the product.

Use the following elementary observation for the other indices. For $R\ge2$ put
$$
                         Q_R=U_{R-2}-U_R+U_{R+2}.
$$
For $e>0$ the product $U_e Q_R$ is genuine except when $e=R$, when the sole loss is one at zero and there is a copy at two. Indeed the two neighboring Clebsch–Gordan intervals cover the middle interval except for the common scalar endpoint when $e=R$. Also $(U_2-U_0)U_k\succeq0$ for $k\ge1$. Consequently even after multiplication of $U_e Q_R$ by any genuine character only a loss at zero is possible.

### Large exterior dimensions

Assume $h\ge23$ and $i<u$. If $d\ge3$, $K\ge1$ and $J-K=\min(2i,d)\ge2$. Lemma 4 leaves only $J=4,K=2$, hence $u=3,i=1$. Here $T_1\succeq Q_2$ and the second property gives a factor $U_e$ in each summand with $e\ge3$. This proves the claim.

For $d=1$ we have $T_i=Z_{h-i}$. At $i=1$ Theorem 3 gives $T_1\succeq Q_R$ with $R=h(h-1)-2$. The same second property proves the required comparison away from zero.

At $i>1$, only $j=h-i=2,3,4$ can cause a loss. In those cases with a loss let $R$ be its weight in Theorem 3, so $T_i\succeq Q_R$. Consider the contribution from each $U_s$ in $W_i$. We can keep the entire $U_{s+i}$, and some subset of the lower terms
$$
                   U_{s+i-2l},\qquad 1\le l\le\min(s,i),                     \tag{6}
$$
by the first property and semisimplicity. The assertion concerns multiplicities, so any assignment of the remaining constituents within these bounds suffices.

At positive outputs the only possible loss occurs for $s=i$ from $U_0$ in (6), and has size one at $R$. It suffices that $\mu_R(U_{2i}T_i)\ge1$. For $j=2$, $R=2i+2$ and $U_{R-2},U_{R+2}$ in $Q_R$ both contribute. For $j=3,4$ this follows from (4). This proves the assertion for all positive outputs. In fact at $j=3,4$ the same argument also works at zero. A loss there from $U_2$ requires $s=i-2,i,i+2$ and is covered by $\mu_{s+i}(T_i)\ge1$ from (4). We leave the possible scalar loss at $j=2$ and at $i=1$.

### The finite test

For $2\le h\le22$ the [calculation](layers.py) tests all $1\le i<u$ and both properties with the weakest bound $\ell\ge u$. The [output](layers.txt) covers 1,540 triples. In detail write the weights of $T_i$ at exponents $P-2j$ as $v_j$ for $0\le j\le P$ where $P=J(D-J)$. The program checks nonnegativity of these weights. Direct subtraction gives
$$
               \mu_{P+e-2j}(U_e T_i)=v_j-v_{j-e-1}\qquad(P+e-2j\ge0)
$$
with zero outside the weight list, so $e\ge P$ gives a genuine product.

For $i=1$ take $u\le e<P$. At a negative multiplicity we require $d=1$, output zero, and at least the missing number of copies at two. As above this allows any further genuine multiplier away from output zero. For $i>1$ and $0\le s\le P+i$, take $U_{s+i}T_i$ and at each required output subtract the sum of all possible losses from (6). At higher $s$ there can be no loss. The tests give nonnegativity at every required output, including zero for $d\ge3$. This completes Theorem 2. $\square$
