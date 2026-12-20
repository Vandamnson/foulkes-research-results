# Independent receivers in the Foulkes comparison

Research draft of 20 December 2026. At one row below full height, a marked original slot can be confused with any of the new ones during averaging. We construct a polynomial that distinguishes the marked slot. A differential identity then reduces the number of repeated extractions to two, independently of the gap between the degrees. The ordinary comparison follows on a family of regions of quadratic size. The unrestricted conjecture remains open.

## 1. The comparison

Let $S^r$ denote symmetric power and $[U]_\lambda$ a Schur multiplicity. Work over $\mathbb C$ in stable dimension. Write $b=a+g$ with $g\ge1$, and let $\lambda$ partition $ab$ with at most $a$ rows, padded by zeros. The map studied here is
$$
     M:S^a(S^b V)\longrightarrow S^b(S^a V).
$$
In the polynomial model there are $a$ old arguments $v_i$ and $g$ fresh arguments $u_j$. Apply the product of all $ag$ commuting transfers $u_j\cdot\partial_{v_i}$ and average over all $b$ arguments. In particular one letter goes from every old position to every fresh one.

Choose an integer $t$ with
$$
  \max(5,g+2)\le t\le\min(a-3,\lambda_{a-1}) .
                                                              \tag{1}
$$
We also allow $g=1,t=4$ under the same upper bound. Set
$$
 \theta_i=\min(t,\lambda_i),\quad \mu_i=\lambda_i-\theta_i,\quad
 d=b-t,\quad e=a-t-2,\quad p_k=\sum_{i=2}^{k+1}\mu_i .
$$
The sums start below the first row of the diagram remaining after the first $t$ columns are removed.

**Theorem 1.** Suppose there are integers $k,l$ satisfying both tests
$$
 \boxed{\begin{aligned}
 p_k &< ke-\binom{k}{2}           &&(1\le k\le e),\\
 p_l &< l(d-l)    &&(1\le l\le\lfloor d/2\rfloor).
 \end{aligned}}                                                   \tag{2}
$$
Then $M$ is injective on the entire type $\lambda$. In particular
$$
                [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda .
$$
The two indices can differ. If $\lambda_a\ge2$, the first test alone suffices under (1).

**Area bound.** With $l=\lfloor d/2\rfloor$ it suffices that
$$
        \sum_{i=2}^a\mu_i<
             \min\left\{\binom{e+1}{2},\ \lfloor d^2/4\rfloor\right\}.
                                                                    \tag{3}
$$
In particular, take $t=g+2$ and $g/a\to\alpha$ with $0<\alpha<1$. Dividing the threshold in (3) by $a^2$ gives a limit of $\min((1-\alpha)^2/2,1/4)$. This holds even for exactly $a-1$ rows. Section 7 gives examples at both heights with unbounded source multiplicity and $g/a\to1/3$.

The earlier project draft *An ordinary comparison from the first rows below the top* uses a repeated extraction of order $g+2$ when one row is missing. In the regime just described its corresponding prefix thresholds grow only linearly in $a$. We reuse the separation by minors. The change is to keep the receiving directions independent when eliminating a possible exchange. The rank statement concerns $M$. The canonical Foulkes–Howe map is a different map.

## 2. The two equations left by averaging

We recall the separation argument in detail. In the polynomial model the arguments are covectors. We write $x(z)$ for the value of a linear coordinate $x$ on an argument $z$. Equivalently one may use dual coordinates for the arguments of a functional. In Sections 3 to 6 the variables in a test polynomial will be the vectors defining powers in the input.

Suppose a nonzero highest vector in type $\lambda$ is killed. Use two matrices of variables $X,Y$ with $b$ columns each. On the slot labels take the Cartan inclusion
$$
   \mathbf S_\lambda\mathbb C^b\longrightarrow
     \mathbf S_\theta\mathbb C^b\otimes\mathbf S_\mu\mathbb C^b .
$$
For clarity, matrix Cauchy decomposition realizes these slot modules as spaces of highest vectors in the coordinate alphabets. In the separated alphabets the product of the two leading bideterminants generates an irreducible copy of slot type $\lambda$. Setting $X=Y$ takes its generator to the nonzero leading bideterminant of that type, and hence gives an isomorphism on this copy. Invert it. All transfers and permutations act on the slots, so the separated vector is still killed when a transfer acts by the sum of its $X$ and $Y$ actions. This vector has degree $b$ in each old slot, is symmetric in the old slots and has no new variables.

Put $c=\min(t,\lambda_a)$. Let $\Delta$ be the full determinant on the $a$ old $X$ columns and $z_i$ the signed maximal minor on their first $a-1$ rows omitting $i$. Our separated vector has the unique expansion
$$
                 \Delta^c\sum_{|r|=t-c} z^r F_r(Y).                  \tag{4}
$$
Indeed the $X$ shape has $c$ full columns and $t-c$ of height $a-1$. Products of the indicated minors span by slot changes applied to the leading product. The $a$ cofactors are algebraically independent since the cofactor vector of an $(a-1)$ by $a$ matrix takes every nonzero value by changes of basis and scaling. Each coefficient is highest of type $\mu$ and has degrees $d+r_i$.

After averaging, put $X=0$ in the $g$ new positions. For each allocation of the new roles take the permutation interchanging the displaced old labels with displaced new ones in pairs. Separate symmetry within the two groups gives all allocations equal weight.

If $j$ old labels move, every occurrence of such a label $i$ in a determinant must be replaced by a live receiving column. There are $t-r_i$ occurrences and just $j$ possible destinations, each usable once from $i$. This forces $j(t-j)\le t-c$, impossible for $2\le j\le g$ by (1). Indeed $(j-1)t>j^2$ for these $j$.

For a single exchange at $i$, necessarily $r_i\ge t-1$. Any compulsory replacement in a determinant containing $i$ restores that determinant with positive sign after the swap. No other replacement there is possible. In a copy of $z_i$ one can replace a column $h\ne i$, giving a signed $z_h$ after the swap. Each $h$ can be used just once, so exponents away from $i$ in the output are at most two.

Choose a nonzero coefficient $F_r$ first with $r_i=t$ if possible, then with $r_i=t-1$ if possible, then any remaining one. Write $F=F_r$, put $D=\prod_{j,i}(u_j\cdot\partial_{v_i})$ in $Y$ alone, let $D^{(-ji)}$ omit the indicated edge and let $s_{ji}$ interchange its endpoints. Since $t-1>2$, extracting this cofactor monomial gives, respectively,
$$
 \begin{array}{ll}
 \mathrm{A}:& DF+\sum_{j=1}^g s_{ji} DF=0,\\
 \mathrm{B}:& DF+\sum_{j=1}^g s_{ji} D^{(-ji)}F=0,\\
 \mathrm{C}:& DF=0 .
 \end{array}                                                        \tag{5}
$$
In A and B no extra replacement in a $z_i$ is possible at the indicated exponent. In B exactly one edge restores the determinant containing $i$. This also covers $c=1$, when that determinant is $\Delta$. For $c\ge2$ only C is possible.

## 3. Removing the transfers from a test

We give two elementary kernel bounds. They use the two-slot commutator from [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) and the argument with [partial extractions](../alternating-recovery/Recovery.md#2-what-a-repeated-factor-forces).

**Lemma 2.** Consider one marked slot and $a-1$ ordinary slots. The same statement holds with fewer ordinary slots provided there are at least $e$ of them. Extract one letter from each slot into each of $s$ independent receivers. Suppose the starting degrees are at least $s$ on the mark and $e+s$ on every other slot. Under the first test of (2), the transfer is injective on the sum of types $\gamma\subseteq\mu$, where containment means diagram containment. For $s=0$ the statement is automatic.

**Proof.** At a first failed receiver the mark has degree at least one and the others at least $e+1$. The previous receivers are spectators. By complete reducibility and Littlewood–Richardson, some type $\nu\subseteq\gamma$ must occur in the donor kernel at this step. Take a highest vector of this type.

In any of its monomials order the first-letter exponents of the ordinary slots as $w_1\le\cdots\le w_{a-1}$ (shorten the list if there are fewer slots). We claim $w_j\le j$ for $1\le j\le e$. Extract first from the mark and then from the $j-1$ slots with smallest exponents. This is injective since each donor starts with degree greater than the receiver's current degree. It preserves a nonzero coefficient at the specified outside monomial.

At the first basis covector the partially filled receiver differentiates in the first letter. Every monomial surviving at this specialization must have a zero first exponent at some remaining slot. Otherwise the final first-letter derivatives give a nonzero term with no other preimage. To return to the general receiver $u=(u_1,u')$, the highest equations replace transverse coordinates $y_i$ by $y_i-x_i u'/u_1$ and multiply by $u_1^j$, where $x_i$ is the first coordinate in slot $i$. Polynomiality leaves only terms of degree at most $j$ in $u'$. Thus some outside exponent is at most $j$, proving the claim.

Fixing the profile of first-letter exponents preserves the highest equations in the other letters. The $k$ selected ordinary slots contribute transverse degrees at least $e+1-w_j$. By multiplying these symmetric powers first, Pieri puts their entire size in at most $k$ rows. The other factors cannot shorten those rows. Hence $\sum_{i=2}^{k+1}\nu_i\ge ke-\binom{k}{2}$, a contradiction.

**Lemma 3.** If every starting degree is at least $d$, the simultaneous extraction of two letters per slot into one common receiver is injective on type $\mu$ under the second test of (2).

**Proof.** Use the same argument without a mark. Before the $j$th selected donor the receiver has degree $2(j-1)$. The second power of the transfer is injective when $2j\le d$, since the weight difference is at least two on the two-slot $\mathfrak{sl}_2$ strings. After $j-1$ selected donors, a surviving outside monomial at the first covector must have an exponent at most one. Returning to the general receiver gives $w_j\le2j-1$ on the ordered list of all slots. Summing the first $l$ transverse degrees gives at least $l(d-l)$ boxes below the first row in the indicated prefix, contrary to (2).

Case C of (5) is already impossible by Lemma 2 with $s=g$ and any mark. We will use the same lemma to remove the receivers in A and B.

## 4. A polynomial that isolates the mark

In cases A and B put $\epsilon=0,1$ respectively and $n=a-\epsilon$. The marked degree in $F$ is $n+g$ and the other degrees are $d_i\ge d$. Relabel the ordinary positions by $1,\ldots,a-1$. Use test variables $z,v_i\in V$ for the mark and these positions. Write
$$
                 U=v_1\cdots v_{a-1},\qquad L=Uz .
$$
For a degree-$a$ form $P$ use $P(L)$ for its polarization on $v_1,\ldots,v_{a-1},z$ and $P(z^a)$ for its ordinary value. Products such as $Uz$ here belong to the symmetric algebra on $V$.

A test polynomial of the slot degrees of $F$ pairs with $F$ by polarization. Thus pairing it with the pure tensor of powers defined by $z,v_i$ evaluates it at those vectors. Write $H\equiv0$ for a polynomial of possibly lower multidegree if every multiple of $H$ of the required multidegree pairs to zero. This condition is closed under further multiplication within the degree limits.

A useful consequence of Lemma 2 is the following rule. Start with a polynomial $H$ of degree $n+g-s$ at $z$ and degree $h_i$ at $v_i$, with $d_i-h_i\ge e+s$. Suppose
$$
           H\prod_{j=1}^s P_j(L)\equiv0
                    \quad\text{for all degree-}a\text{ forms }P_j.   \tag{6}
$$
Then $H\equiv0$. Indeed, transpose multiplication by $H$ on tests to obtain a tensor from $F$. The new degrees are $s,d_i-h_i$. Its types are contained in $\mu$ by Littlewood–Richardson applied to the adjoint splitting of the input degrees before contraction. Equation (6) says its transfer to $s$ fresh slots is zero, as is seen on pure powers. This proves the rule under the first inequality of (2), without any symmetry requirement on the remaining donors.

The equations A and B say that for all degree-$a$ forms $P_j$ and degree-$n$ forms $B$,
$$
 B(z^n)\prod_j P_j(L)
       +a^{-\epsilon} B(Uz^{1-\epsilon})
          \sum_i P_i(z^a)\prod_{j\ne i}P_j(L)\equiv0 .                \tag{7}
$$
To check this, evaluate the transpose on powers. Each ordinary donor gives one letter to each receiver. The mark normally does the same. After a swap, the tested receiver has the retained pure power of the mark. In B the receiving slot before that swap lacked the edge from the mark. Its product was $U$ and one less derivative at the mark divides the coefficient by $a$. The remaining degrees at the ordinary positions allow arbitrary multipliers of degrees $d_i-g$.

Fix a linear form $x$ and put
$$
          x_i=x(v_i),\qquad w=x(z),\qquad
          X=\prod_i x_i,\qquad \bar v=\sum_i v_i/x_i .
$$
Here $X$ is a product of scalar coordinates, unrelated to the matrix in Section 2. Work first where the denominators are nonzero. For an arbitrary degree-$a$ form $T$ define another such form in $y$ by
$$
 Q_T(y^a)=X^2 T(y^a)-aX x(y)^{a-1}T(Uy)
                          +X x(y)^a T(U\bar v).                    \tag{8}
$$
It is polynomial, of degree two in each ordinary variable. Its defining property is
$$
                              Q_T(Uy)=0\qquad\text{for all }y.       \tag{9}
$$
Indeed the polarization of $x^{a-1}T(U,-)$ on $Uy$ equals $X(T(Uy)+x(y)T(U\bar v))/a$. This gives (9) after cancellation.

In A use $B=Q_T$. In B use $P_1=Q_T$ and keep $B$ arbitrary. In either case only one term of (7) remains by (9). Coefficients depending on the ordinary variables are allowed, by expanding in a fixed basis of forms. Two degrees per ordinary slot are available since $d_i-g\ge a-t\ge3$. Rule (6) with $s=g-\epsilon$ gives
$$
 \begin{array}{ll}
    \mathrm A:& Q_T(z^a)\equiv0,\\
    \mathrm B:& B(U)Q_T(z^a)\equiv0\qquad\text{for all } B .
 \end{array}
$$
Indeed $h_i=2+\epsilon$ and $d_i-h_i\ge e+g-\epsilon$.

In B remove the last factor $B(U)$ as well. Transpose multiplication by $Q_T(z^a)$ and regard the marked slot, of remaining degree $g-1$, as a spectator. The degrees on the other $a-1$ slots are at least $d-2=e+g$. Their transfer to one receiver is zero by the displayed equation. All types on these slots are contained in $\mu$, by the same splitting argument as for (6). Apply Lemma 2 to these $a-1$ donors with any of them designated as the mark and with one receiver. The proof still applies since $k\le e\le a-3$. Consequently both equations give
$$
                              Q_T(z^a)\equiv0 .                    \tag{10}
$$

## 5. One fixed receiver

We first show that
$$
                               Xw^{n+1}\equiv0 .                    \tag{11}
$$
In (7) put $B=x^n$ and fix one receiver at $P_g=x^a$. Leave $s=g-1$ receivers free. Put $P=\prod_{j=1}^s P_j(L)$ and $C=a^\epsilon+1+as$. Multiply (7) by $a^\epsilon$. The direct term and the exchange with the fixed receiver give $(a^\epsilon+1)Xw^{n+1}P$. The other exchanges give
$$
              X^2 w^{2-\epsilon}\sum_{i=1}^s P_i(z^a)
                                      \prod_{1\le j\le s,\ j\ne i} P_j(L).
$$
For each summand use (10) with $T=P_i$, multiplied by $w^{2-\epsilon}$ and the remaining factors. When $s=0$ the sum is empty. The result is
$$
              X w^{n+1}(CP-w\partial_{z,\bar v}P)\equiv0 .          \tag{12}
$$
Here $\partial_{z,\bar v}$ differentiates only in $z$ along $\bar v$. The coefficient $as$ comes from the middle term of (8).

We need (12) with $P$ replaced by any degree-$s$ form $Z(z)$. Transpose the whole linear operator
$$
                  Z\longmapsto Xw^{n+1}(CZ-w\partial_{z,\bar v}Z)
$$
on tests, allowing arbitrary coefficients in the ordinary slots of degrees $d_i-1$. The resulting tensor has degrees $s,d_i-1$. Its types are contained in $\mu$. Indeed, the construction is equivariant with a parameter $x$, and the output depends polynomially and homogeneously on $x$ of degree $(a-1)+(n+1)=a+n$. Before evaluation at $x$ it is therefore an equivariant map into the tensor product of the residual space with $S^{a+n}V$. Pieri proves the containment. The pole in $\bar v$ has been cleared by $X$.

Applying the transpose transfer to tests on $s$ new receivers supplies exactly the products $P$ with arbitrary ordinary multipliers. Thus (12) kills the transfer of the tensor. Lemma 2 applies since $d_i-1\ge e+s$. We conclude that
$$
             Xw^{n+1}(CZ-w\partial_{z,\bar v}Z)\equiv0
                        \qquad(Z\text{ of degree }s).               \tag{13}
$$

Let $y$ be another linear form. We prove by induction for $0\le p\le s$ that
$$
                        X w^{n+g-p} y(z)^p\equiv0 .
$$
At $p=0$ put $Z=w^s$ into (13). The coefficient is $C-(a-1)s>0$. For $p>0$ put $Z=w^{s-p}y(z)^p$ in (13). Differentiate the preceding induction identity in $x$ along $y$, with all free multipliers fixed. This gives
$$
 X y(\bar v)w^{n+g-p+1} y(z)^{p-1}
              +(n+g-p+1)X w^{n+g-p}y(z)^p\equiv0 .
$$
Eliminating $y(\bar v)$ from (13) leaves the positive coefficient
$$
                   C-(a-1)(s-p)+p(n+g-p+1).
$$
This completes the induction. At $p=s$, powers of $y$ span all degree-$s$ multipliers at the mark, which proves (11).

## 6. Returning to all receivers

Differentiate (11) in $x$ along the linear form $T(U,-)$. This uses one additional ordinary degree in every slot. To justify a direction depending on the slots, first differentiate along fixed basis directions and then multiply each identity by its coefficient in $T(U,-)$. The result is
$$
              Xw^{n+1} T(U\bar v)+(n+1) Xw^n T(L)\equiv0 .
$$
Subtract this from $w^{1-\epsilon}Q_T(z^a)\equiv0$ in (10). This gives
$$
               X^2 w^{1-\epsilon}T(z^a)
                         -(a+n+1)X w^n T(L)\equiv0 .               \tag{14}
$$
Both sides of the comparison in (14) use $n+1$ marked degrees. This fits even at $g=1$.

Return to (7) with $B=x^n$ and all $g$ receivers free. Multiply by $a^\epsilon X$. Each exchange now contains the first term of (14), so
$$
       \big(a^\epsilon+g(a+n+1)\big)Xw^n\prod_{j=1}^g P_j(L)\equiv0 .
$$
The coefficient is positive. Rule (6) with $s=g$ and $h_i=1$ gives $Xw^n\equiv0$. By (14),
$$
                           X^2 w^{1-\epsilon} T(z^a)\equiv0
                                      \qquad\text{for all } T.
$$
At total degree $n+g$ in $z$, the multiples of $w^{1-\epsilon}$ are spanned by $w^{1-\epsilon}T(z^a)$ times forms of degree $g-1$. This includes every multiple of $w^2$. Hence $(Xw)^2\equiv0$ for every $x$.

This is exactly the vanishing of extraction of two letters from each slot into one common direction. Lemma 3 forces $F=0$. All cases of (5) have now been excluded. This proves Theorem 1.

## 7. A family with growing gap

For integers $N\ge2$ and $N\le m\le 3N-2$ set
$$
 \begin{aligned}
   a&=12N,\quad b=16N-2,\quad t=4N,\\
   \lambda&=(132N^2-16N-6Nm,\ 6Nm+8N,\ (6N)^{6N-2},\ (4N)^{6N-1}).
 \end{aligned}                                                       \tag{15}
$$
There are $a-1$ positive parts. Also take $\lambda^+$ obtained by moving three boxes out of row one, two to row two and one to a new last row. The residual areas in (3) are $12N^2+6Nm$ and $12N^2+6Nm+2$. Both are less than the thresholds $(8N-2)(8N-1)/2$ and $(6N-1)^2$, since these exceed $30N^2-12N$ by $2N^2+1$ and $6N^2+1$. For $N=2,m=4$ we have $(a,b)=(24,30)$ and
$$
   \lambda=(448,64,12^{10},8^{11}),\qquad
   \lambda^+=(445,66,12^{10},8^{11},1).
$$

**Corollary 4.** For $\rho=\lambda$ or $\lambda^+$ in this construction,
$$
     \lfloor N/2\rfloor+1\le [S^a(S^b V)]_\rho
                                  \le [S^b(S^a V)]_\rho .
$$

For the lower bound at $\lambda$ start with an initial minor of length $a-1$ raised to $4N$ and a minor of length $6N$ raised to $2N$. Multiply by $m$ two-row minors on disjoint pairs of slots, each raised to $6N$. The largest degree used at any slot is at most $12N\le b-2N$. Pad each slot with the first letter to degree $b-2N$ and symmetrize. The resulting highest vector is nonzero since all powers of minors are even and one may use generic real points with positive first coordinates.

In the first two letters $x,y$ put $z_i=y(v_i)/x(v_i)$ and $P_j=\sum_{i<h}(z_i-z_h)^j$. Multiply the common vector by each of
$$
          \left(\prod_i x(v_i)^{2N}\right)P_2^{N-2s}P_4^s,
                       \qquad 0\le s\le\lfloor N/2\rfloor .
$$
These are polynomials of degree $2N$ in each slot. Simultaneous translations of the $z_i$ leave them invariant, giving the highest equations. Their second weight is $2N$, which completes the weight in (15). On a tuple with $j$ ones and the rest zero the ratio $P_4/P_2^2$ is $1/(j(a-j))$. These values are distinct for $1\le j\le\lfloor N/2\rfloor+1$, giving independence by the Vandermonde determinant. Testing just these binary factors suffices since the common factor is a nonzero polynomial.

For $\lambda^+$ use the same construction with the exponent $4N$ reduced by two and the padding degree $b-2N$ reduced by three. There is enough room since $12N-2\le b-2N-3$. Multiply the result by the product of the full determinant and the determinant evaluating the following $a$ monomials on the $a$ slots,
$$
                          x^2,\ xy,\ xx_3,\ldots,xx_{a-1},\ y^2 .
$$
Each determinant is alternating. The second is nonzero by linear independence of the monomials and highest since their span is stable under raising. Their product has degree three in each slot and weight $(a+1,4,2^{a-3},1)$. This gives precisely the change of weight stated above. The same binary factors still give independence.

## 8. Comparing the bounds

In both families $g/a$ tends to $1/3$. At $m=3N-2$ the number of boxes outside the first row divided by $a^2$ tends to $13/24$. Removing the first $4N$ columns reduces this ratio to $5/24$ in the limit, below the threshold $2/9$ in (3).

At height $a-1$, the earlier argument mentioned in Section 1 uses the following prefix inequality when all rows in the prefix meet the first $t$ columns,
$$
             \sum_{i=2}^{h+1}\lambda_i
                        <h(b+1)-(g+2)\binom{h+1}{2}.
$$
At $t=4N$ this applies to all prefixes allowed by that test, since $h=1$ or $h(g+2)\le d+1$. Even maximizing over all positive integers $h$ gives only $24N-3$, at $h=3$. For $N\ge3$ this is less than $\lambda_2$. Keeping the receivers independent removes the factor $g+2$ from the repeated extraction while retaining a separate inequality for cancelling the receivers.

The [earlier matching test](../alternating-recovery/Matchings.md#1-the-comparison) requires full height. At $\lambda^+$ its row thresholds have maximum $8N+11$, attained at $k=2$, below the second part alone. Its area thresholds are at most $8N+11+2a$, below the area $60N^2-8N+6Nm+3$ outside row one.

**What remains.** The mechanism in (8) distinguishes one marked slot by killing every unwanted occurrence of the common product. Two or more missing rows can leave several marked slots at once, so the same elimination does not yet give the result there. Even for one missing row, the bottom-row and prefix conditions exclude many shapes. The [calculations](README.md) and [internal review](REVIEW.md) accompany this partial argument. Independent review and formal verification are pending.
