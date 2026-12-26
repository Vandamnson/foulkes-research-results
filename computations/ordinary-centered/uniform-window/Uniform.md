# A linear allowance independent of the gap

Research draft of 25 December 2026, developed with OpenAI Codex. Independent review and formal verification of this proof and its project inputs are pending. The result concerns ordinary multiplicities in characteristic zero.

## 1. Result

For $1\le a\le b$, $\lambda\vdash ab$ of length at most $a$, pad by zeros and write
$$
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
    C_{r,K}=\sum_{i\le a-r}\big((b-\lambda_i)_++(\lambda_i-b-K)_+\big).
$$
Longer partitions have $S=0$.

**Theorem 3.** For fixed integers $r,K\ge0$ there exist $\eta>0$ and $a_0$, depending only on $r,K$, such that
$$
              \boxed{\quad a_0\le a\le b,\quad C_{r,K}\le\eta a
                                \quad\Longrightarrow\quad S\le T .\quad}
$$
In particular, any sequence of failures with $a$ tending to infinity would have to keep a positive fraction of $a$ boxes outside every such interval after omitting any fixed number of bottom rows. Neither constant is explicit. This leaves the unrestricted conjecture open.

The [preliminary comparison](Proof.md#1-statement) uses a polynomial cost in the gap per exceptional letter. It leads to a separate [multiplicity estimate](Limit.md) for separated sizes. Here the key extra input is a bound on the **spread** of the core labels, the difference between the first and last part. The construction uses [projections of the core inputs](Balanced.md) and has a constant cost per exceptional letter in spread, up to a polynomial overhead paid once.

## 2. The reduction with linear margins

For $a=b$ we have equality. Negate the theorem and take failures with $a\to\infty$ and $C_{r,K}=o(a)$. Apply [the same large-gap and fixed-gap results](Proof.md#2-passing-to-separated-sizes). Thus $g=b-a$ tends to infinity and is $O(\log a)$.

Run Sections 2–3 of [the preliminary comparison](Proof.md#2-passing-to-separated-sizes), now separating $o(a)$ from quantities bounded below by a positive constant times $a$. This follows by taking limits after division by $a$ on subsequences, allowing infinite limits. The steps of that reduction up to and including the choice of retained variables use just sums of boundedly many such errors and fixed multiples. Specifically move the bottom rows with deficit $o(a)$, raise $b$ through columns missing $o(a)$ positions and retain the columns of positive limiting proportion. If at most one bottom row remains, the same uniform increment applies since the full deficit is at most $b+o(a)$.

In the resulting notation $t\ge2$, $m,k$ and the parity of $p=b+m$ are fixed, $s=g+m$ and $f=g+t$. We have $E+H=o(a)$, and for some $\kappa>0$ the following inequalities hold whenever the indices occur,
$$
        p-\delta_1\ge\kappa a,\qquad
        \gamma_i,\ a-\gamma_i\ge\kappa a .
$$
Every opposite-parity distance obeys $d(A)\ge a-o(a)$ by the same monomial count. Either all distances exceed $a$ by at least $\kappa a$, reducing $\kappa$ as needed, or there is a tight initial segment with $d(A)=a+o(a)$. Use precisely the cases of [the table](Proof.md#3-classification-of-the-retained-columns), including its rule in ties. At a tight set the sum of the costs of all sites outside the indicated families in the source is $o(a)$, with letters counted as in that proof. At $j\ge2$ the $j$ initial deficit columns in reversed order have lengths $a-t-\gamma_i$ and therefore linear lower bounds. All offsets of form degrees from core dimension are fixed integers.

The free estimate is $S\le N a^{O_{r,K}(1)}$ with $N$ taken as in [the residual spaces](Lift.md#1-free-inputs). The [bounded-spread construction](Balanced.md#1-the-lifting-statement) gives a homogeneous representation $L_0$ inside the corresponding torsion-free leading module on the retained target variables. It contains $N$ vectors independent over the retained polynomial field. Its site count and initial degrees are $o(a)$, and all its core types have spread $o(a)$. Its core degree may be as large as $o(fa)$. The [exact scalar identities](Lift.md#4-exact-counts) hold. We verify that these estimates suffice for completion.

## 3. Changes to interpolation and rounding

We keep all the constructions of [the first two sections of the completion](Completion.md#1-two-uses-of-interpolation). The width multiplier and the rounding errors have size polynomial in $f$, hence $o(a)$. For the exact remaining weights we use (C1) with **core spread** in place of total core degree on each irreducible type. Indeed, twisting off the least entry leaves a polynomial representation whose weights have largest entry bounded by the spread. This is exactly the hypothesis in [the tuple estimate (I3)](../odd-bottom/Interpolation.md#2-growing-dimensions). The twist changes no core congruence. Tensoring with the polynomialized dual of a partition of spread $D$ adds at most $D$ to the bound on the largest weight after the same twist on the first factor. The exterior row embedding leaves the core unchanged. In particular the interpolation length may be comparable to $a$ whenever core spread and row costs are $o(a)$ and divisibilities hold.

Take $u=\lfloor c a\rfloor$ with sufficiently small fixed $c>0$ on this sequence. Retain the free products of degree $z=\lfloor u/f^2\rfloor$ in one sector as in [the counting step](Completion.md#3-the-last-exact-weights). They add $O(fz)=o(a)$ to core spread even by the total degree bound. They supply a factor at least $a^{2f^3}$ eventually because $z/f^4\ge a^{1/2}$ and at least $f^4$ variables are available. We will only need this one free sector.

### Matrices

Use [Section 4 of the completion](Completion.md#4-the-matrix-cases). Every matrix label has smallest part at least $\kappa' a$ for some $\kappa'>0$, including the formal count at the empty matrix. After reserving width $u$ on each matrix, (C2) follows from
$$
        |\mu|-\sum_{j=1}^t(f-j)(\delta_j-\delta_{j+1})
                    =f(p_*-\delta_1)\ge\kappa f a .
$$
The reduction in core size is at most $O_{r,K}(cf a)+o(fa)$ since $e_0=o(fa)$ and every initial degree is $o(a)$. After rounding, each row spread and the remaining core spread are polynomial in $f$. The remaining lengths are $r_i u+o(a)$ with $r_i$ the respective row dimensions. Keep the free products in the first matrix, and move fewer than $f$ sites of the second, if present, into the coefficient to make the second interpolation length divisible by $f$. This costs $O(f^2)$ core degree. The interpolation lengths remain linear and all coefficient bounds just given fit. The congruences and the use of separate row groups are unchanged.

### All sectors of one parity

Use [Section 5 of the completion](Completion.md#5-all-sectors-of-one-parity), with sizes $i_0=1,i_1=3$ at odd width and $i_0=2,i_1=0$ at even width. Choose an integer $v=o(a)$ dominating the preliminary site and row counts and every rounding error, in the sense that each is $o(v)$. For example, if $M_*$ bounds their sum including a fixed polynomial bound on rounding errors, take $v=\lceil\sqrt{a(1+M_*)}\rceil$. Such a bound can be fixed before rounding because the finite choices and their common multipliers are independent of $v$.

Subtract the same two constant row lists of lengths $u,v$ in sites. The losses in the tested inequalities are $O_k(ca)+o(a)$, and the core size reduction in (C2) is $O_{r,K}(cfa)+o(fa)$. These fit the strict margins for small $c$. The resulting large highest polynomial leaves polynomial spread on the remaining labels, and the exact length equations still give
$$
                  n_1=v+o(v),\qquad n_2=u+o(v).
$$
Here $n_1$ uses size $i_1$ and $n_2$ size $i_0$. An arbitrary product of length $n_1$ could have excessive core spread. Instead take the highest basis vector in $\bigwedge^{i_1}U$ as the row for a single form. Use a core invariant on that one form of degree a multiple of $f$ in sites, and take fewer than $f$ extra sites. Such an invariant at the largest multiple of $f$ below or equal to $n_1$ exists by (C1) for the trivial coefficient, since $v\ge\sqrt a$ exceeds every polynomial in $f$. For $i_1=0$ use the scalar row. This product has core spread $O(f^2)$ and row cost $O_k(n_1)=o(a)$ on its whole group span. Multiplication by it is injective by torsion-freeness.

Now use the free products of length $z$ on size $i_0$. The coefficient, including the remaining dual types, has core spread and row cost $o(a)$ as required. The length $n_2-z$ is linear, and the core and row congruences are exact as in that completion.

## 4. Counting the copies

In both cases apply the evaluation and multiplicity argument of [Section 3](Completion.md#3-the-last-exact-weights). The input dimension including the free products is at least $N a^{2f^3}$. The sum of squared dimensions costs at most $a^{O(f^2)}$ since even the full core degrees are $O(fa)$, and the row dimensions are fixed. Multiplying by the large highest polynomial restores the labels injectively. Lifting and combining the row blocks therefore gives
$$
                              T\ge N a^{f^3}
$$
eventually. Since $f\to\infty$ and $S>0$, this contradicts the free estimate, proving Theorem 3. $\square$

## 5. Deviations larger than the preliminary allowance

Use the [outlier family](Limit.md#6-outliers-beyond-every-fixed-interval) with
$$
    v=4^{n^2},\qquad b=24v,\qquad a=b-n,\qquad
                    w=2\left\lfloor\frac{v}{1+\lfloor\log_2 n\rfloor}\right\rfloor .
$$
The partition
$$
      \lambda=\big(b+4+w,\ (b+4)^{9v-1},\
                  b^{15v-n-5},\ b-w,\ (20v)^3,\ 0\big)
$$
is ordered since $w\le2v$. The area and the positive source proof are unchanged. The cost $C_{4,4}=2w$ is $o(a)$ but exceeds **every** fixed multiple of $a/(1+g)^B$ eventually for every $B>0$, since $g=n$ and $2w/a\sim1/(6\log_2 n)$. The strict margins are unchanged. The proof of Sections 2–4 therefore yields
$$
                     T/S\ge a^{(n+4)^3-O(1)}
$$
eventually on this family. In using that proof directly, the growing logarithmic gap, the positive source and the stated margins are given, so no assumption of failure is needed.
