# Keeping both degree caps beyond the sum bound

Use the notation and pair lemma of [Sum](Sum.md). We compare the **full ordinary multiplicities** at every height. The proof here retains the caps in the two correction terms. It does not require the cancellation identity of that note.

**Theorem.** Let $b>a\ge3$, $s=\lceil a/2\rceil$, and $E\ge1$. Choose an integer $N\ge1$ with $s+N\le a$ and set

$$
 F=a+Ns+\binom N2,\qquad B=b+1-F.
$$

Suppose

$$
 sN\ \ge\ 2E+3\left\lfloor\frac{E}{s-1}\right\rfloor,\qquad
 B-E\ \ge\ 2\left\lceil\frac{B}{a}\right\rceil,\qquad B\ge E .      \tag{1}
$$

Then for every $\lambda\vdash ab$ in characteristic zero,

$$
 ab-\lambda_1\le b+1+E
    \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
                                                                    \tag{2}
$$

For example $a=64$, $b=1024$, $E=230$, $N=16$ give $s=32$, $F=696$, $B=329$. The range reaches 1255 boxes below the first row, compared with $a+b=1088$.

**Asymptotic consequence.** Suppose $a\to\infty$, $a=o(b)$ and $b=o(a^2)$. For each fixed $0<\eta<1/3$, the comparison holds eventually, simultaneously for all shapes with
$d=ab-\lambda_1\le(1+\eta)b$. Indeed take $E=\lfloor\eta b\rfloor$ and the smallest $N$ satisfying the first inequality of (1). Then $sN=2E+o(b)$, $N=O(b/a)=o(a)$, and $F=2E+o(b)$. The second inequality follows from $B-E=(1-3\eta)b+o(b)$ and $\lceil B/a\rceil=o(b)$.

## 1. The character needed from the smaller set of sites

Write $V=\langle x\rangle\oplus Y$, $\lambda=(ab-d,\rho)$ and $\rho=(d-p,\nu)$ as in [Sum, Sections 2–3](Sum.md). Retain the space killed by raisings into $x$ at marked degree $p$. We write $\succeq$ for coefficientwise comparison in the Schur basis. The generator sizes in $P_a$ run from 2 to $a$, and $K_a$ denotes the relations on $a$ centered sites before capping.

For $d\le b$ the comparison follows from [Sum, equation (4)](Sum.md). Otherwise put $d=b+1+e$ with $0\le e\le E$. In particular $b+1=F+B\ge a+3e$, so $2e\le b+1-e$ and $d<2(b+1)$.

Write $S,T$ for the two ordinary multiplicities in the order of (2). On the given tail we have

$$
                   T-S=[s_\rho]\left([K_a]_d-C+D\right),             \tag{3}
$$

where $C$ is the loss from imposing the bound of $b$ sites in $P_a$, and $D$ is the loss from imposing the degree cap $b$ on $A_a$. To verify (3), start with the uncentered orbit formula and apply the alternating sum for the first letter as in [Sum, Section 2](Sum.md). For the target start from the unlimited number of sites with size at most $a$, which after alternation gives $P_a$. Subtract the alternating character of the orbits with more than $b$ positive sites of sizes at most $a$. This is $C$. For the source start from $a$ sites with unlimited size, giving $A_a$. There is at most one site of size above $b$, so the character to subtract is exactly

$$
                    D=\sum_{j=0}^e [V_{d-j}]\,[A_{a-1}]_j .          \tag{4}
$$

Indeed after distinguishing the unique high site, the residual $a-1$ sites have unrestricted degrees. Grouping terms with the same high size centers the residual sites by alternation. In particular $D$ is Schur positive.

For $p>2e$, $C$ contributes zero. In the term with exterior power $i$ the total excess $f$ above one per positive site is at most $e-i$. At most $f$ sites are nonlinear. The remaining singleton sites give a symmetric power of degree at least $d-i-2f$, so $p\le i+2f\le2e$ is necessary by Pieri.

For $p\le2e$ every singleton power in this calculation has degree at least $b+1-e\ge p$. By the first-row calculation of [Sum, Section 3](Sum.md), the marked character of $C$ is the degree-$p$ part of

$$
 [u^e]\ \mathcal S\big(u(\mathbf1\oplus\operatorname{Sym}^2 Y)\big)
               \prod_{m=2}^{a-1}\mathcal S(u^m H_{m+1}),             \tag{5}
$$

where $H_j=\bigoplus_{l=0}^j\operatorname{Sym}^lY$ and
$\mathcal S(u^m W)=\sum_{t\ge0}u^{mt}[\operatorname{Sym}^t W]$.
The upper limit $a-1$ keeps the cap in the calculation. Explicitly the slack in $f\le e-i$ gives $1/(1-u)$, and the exterior powers contribute $\sum_i(-u)^i[\wedge^i(\mathbf1\oplus Y)]$. These cancel the slack factor and the degree-one marked summand in the size-two slot.

The high size in (4) is also at least $p$. Its marked character is obtained by evaluating the residual character on $\mathbf1\oplus Y$ and taking degree $p$. On $a-1$ centered sites the generators

$$
                p(x^m),\quad p(x^{m-1}y_j),\qquad 2\le m\le a-1
$$

are algebraically independent as $j$ ranges over a basis of $Y$. The scalar ones are independent by Newton identities. At distinct scalar coordinates the linear forms on each centered vector of marked coordinates are a basis by the Vandermonde determinant, using the centering equation for the constant row. This proves independence over the scalar field and hence the assertion. Consequently the marked character of $D$ contains the degree-$p$ part of

$$
              [u^e]\ \frac1{1-u}
                        \prod_{m=2}^{a-1}\mathcal S(u^m(\mathbf1\oplus Y)).
                                                                    \tag{6}
$$

Subtracting (6) from (5) leaves exactly the following list of spaces to supply in $K_a$.

* Use original slots of sizes $m+1$ with $1\le m\le a-1$, with sum of the $m$ equal to $e$. Let $L$ be their number.
* Each slot has a marked degree from zero to its size. Size two excludes marked degree one. At least one slot must have marked degree at least two.
* Each choice contributes the tensor product (5) of [Sum](Sum.md), using symmetric powers among equal sizes with equal marked degrees.

No assertion that (6) exhausts (4) is needed. The total marked degree is at most $e+L$.

## 2. Providing distinct slots for the marked letters

For each original profile keep its $L$ sizes. Add one slot of size $a$ and one of each size

$$
                           s,s+1,\ldots,s+N-1 .
$$

These additions have total degree $F$. Finally add $U=\lceil B/a\rceil$ slots of sizes from 2 to $a$ with sum $B-L$. This is possible since $2U\le B-E\le B-L\le aU$. Fix one such multiset for each $L$. The resulting degree is
$e+L+F+B-L=d$. The total number of slots determines $L$ since $1+N+U$ is fixed. After subtracting the fixed additions one recovers the original profile. Thus different original profiles do not overlap.

The challenge is that some original slots may already have size $a$. We will set the marked coordinates on **every** size-$a$ slot to zero in a test of independence. We must first give the marked entries from original size-$a$ slots different positions.

Call a size in the displayed interval available if it is absent among the originals. Only those $N$ distinguished additions will be used at available sizes. The last $U$ slots can have the same sizes since they always carry pure $x$ powers. Let $h$ be the number of original slots in the interval, counted with repetition, and let $m$ be the number of original size-$a$ slots. There are at least $N-h$ available sizes. The excess budget implies

$$
       h+m\le \left\lfloor e/(s-1)\right\rfloor,\qquad
       e\ge L+(s-2)h+(a-2)m .
$$

It follows that

$$
 \begin{aligned}
    e+L+s(h+2m)
       &\le 2e+2h+(2s-a+2)m\\
       &\le 2e+3\lfloor e/(s-1)\rfloor \le sN .                    \tag{7}
 \end{aligned}
$$

In particular, after setting aside $2m$ distinct available sizes, the other available sizes have total capacity at least $e+L$.

Use the first $2m$ available sizes in ordered pairs, one pair for each original size-$a$ slot. These choices depend only on the sizes, with marked degrees sorted within a size. Represent the polynomial on a slot of marked degree $j$ by its polarization on its pair in degrees

$$
      (2,0)\quad\text{if }j=2,\qquad
      (\lceil j/2\rceil,\lfloor j/2\rfloor)\quad\text{otherwise}.
$$

Both degrees are at most $s$, and if $j\ge2$ at least one of them is at least two. Putting the two arguments equal returns the original form. When marked degrees on the size-$a$ slots agree, use the symmetric tensor in the corresponding labeled positions. This is an injection before polarization. The degrees on each pair recover $j$, so different choices of these marked degrees remain separate. The original size-$a$ slots will now carry only powers of $x$.

## 3. Producing relations and recovering their inputs

Dehomogenize as in [Sum, Section 3](Sum.md). The marked entries are now on original slots smaller than $a$ and on the set-aside pairs. Choose a slot with at least two entries, which exists by the list in Section 1 and the choice of polarizations. On two entries in this slot replace its coordinate $w_i$ by $w_i-w_A$, where $A$ is the added size-$a$ slot. Replace each remaining marked entry $w_j$ by $w_j-w_R$, with $R$ chosen from the unused available sizes. Distribute these assignments within the capacities guaranteed by (7). Assignments are made on labeled positions, fixed for each list of degrees. Use the normalized polarization of each symmetric power to implement them linearly.

Homogenizing is possible at each slot since the assignments respect its degree. The resulting vectors are killed by all raisings into $x$ because they are polynomials in differences. They lie in the relation space for this profile by [the pair lemma](Sum.md), since two minors use the same pair with size $a$. Symmetrize equal sizes. The whole construction commutes with $\mathrm{GL}(Y)$.

To check joint injectivity, set to zero the marked variables at all size-$a$ slots and at all sizes used for $R$. This evaluation commutes with equal-size symmetrization. The differences return the marked entries in their assigned positions. For each size, extra pure powers are multiplication by a fixed monomial in the symmetric algebra on $H_j$, which is injective. At a set-aside size, there is one assigned slot and any additional slots have only pure $x$ powers. Thus its marked degree and the corresponding form are recoverable. The other original sizes are disjoint from these and from the sizes used for $R$. Their marked degrees are recovered as multisets. After removing the pure factors, identifying each set-aside pair recovers the original size-$a$ data. All these recovery steps are on a fixed original profile and are compatible with its prescribed equal-size symmetries.

The construction supplies the whole difference of (5) and (6) in the associated graded of $K_a$. Summing the profile contributions proves (2) by (3). This comparison leaves open the ranges where there are too few degrees to make the assignments and the remaining cases of the unrestricted ordinary conjecture.
