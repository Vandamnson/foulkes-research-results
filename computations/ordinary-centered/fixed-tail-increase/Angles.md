# Removing the height restriction in the direct increment argument

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. We use the notation of the [direct increment argument](Small.md) (I) and the [linear-site comparison](../singleton-angles/Proof.md) (F). These arguments await independent review.

## 1. Two consequences

**Proposition.** In I (1) the hypothesis $h\le L/4$ can be omitted. The same applies to the small-area corollary there. In particular, for $a\ge2^{32}$ and $1\le g\le s$, the following conditions suffice for $\Delta T\ge\Delta S$ at **every height**:
$$
  d>2a+1,\qquad gd\le a^2/10000,\qquad
            \max(2^{31},1024s^2)\le E\le 2^{-31}a^2 .                 \tag{1}
$$

For tall tails another version requires no lower bound on $E$.

**Proposition.** Let $1\le g\le s$, $L=\lfloor a/32\rfloor\ge 2^{22}$, $h\ge L+1$, $d>2a+1$. The following conditions suffice for the same conclusion:
$$
        H=s-g\le L/32,\qquad gd\le a^2/1024,\qquad d\le L^2/32 .      \tag{2}
$$
A height $h\ge a$ already gives zero source by Pieri. We can work with $h<a$ throughout.

The main issue is that the lifting of large nonlinear grades in F §2.2 used a bound on $h$. In Case A we keep the actual translation kernel, adding linear brackets directly. For the simultaneous injectivity in each group we use F §3.1 and a projection onto two-row summands. Its error is exponentially small in $L$.

## 2. Setup and the other cases

For the first proposition use I (1) without the height constraint. For (2) take $c=D=\lfloor L/4\rfloor$, so $P=\lfloor d/(c+1)\rfloor\le L/8$. In both settings $g\le a^2/(1024d)< a/2048$, $i=N=b=a+g<33L$, $M=i+H<33L$, and $H\le L/32$. For the first proposition $L\ge5120\cdot640$. In both cases $D\ge .249L$ and
$$
          d+M\le 2d<2(P+1)(c+1)\le (L-P-2)c .
$$
All four labels are legal. Use the two formulas of [height and gaps](../height-and-gaps/Proof.md), (4), as in I §2, at cap $i$ versus $i-1$ for the source and cap $a$ on $N$ versus $N-1$ sites for the target. These formulas apply since $d+M\le ac$ and $a<i\le M$. In particular the target uses the **actual** $L_{N-\ell(\beta)}$ at each high profile. Here $L_v$ denotes the kernel on $v$ positive sites of degrees at most $c$ with derivatives out of degree one discarded, as in F. For its filtration by at least $t$ linear sites there is always an inclusion
$$
 \operatorname{gr}^t L_v\ \subseteq\ V_t L^{(2)}_{v-t},
$$
with the right kernel using degrees $2,\ldots,c$ and discarding derivatives out of degree two. We take $\dim V=h$.

On every contributing input grade $h\le\ell+1$ by Pieri. Thus (2) uses only Case A. For the first proposition the ordinary and exceptional constructions of I §3 apply as written. The ordinary transfer already maps between actual grades. On the exceptional inputs the small-region lifting proof there works at every output, including if $\ell'>L$, since it uses $h\le B+1$ on that input and the explicit upper bound on the residual letter degree.

In Cases B and C we have $\ell'\ge\ell+L+1$, so $\ell'-h\ge L$. In F §2.2 the spaces $Q_m$ in the resolution for the relevant lift have
$$
        m=N-\ell(\beta)-t-1-l\ge\ell'-P-h\ge L-P,\qquad 0\le l\le h-1 .
$$
Every type $\xi$ required there satisfies $|\xi|+\xi_1\le d+M\le (m-1)c$. The Laplacian argument of F §2.1 therefore gives the same full grades at these outputs. All placement estimates and counts of I for Cases B and C are unchanged.

## 3. Case A in the actual kernel

Here $\ell\ge L$, $j\le a$, $k=j-\ell$,
$$
 R=j+1,\quad r=\ell+1,\quad t=i-r,\quad
                  0\le k\le t,\quad R\le i .
$$
Keep the threshold $u$ and the shifts of I §4. Use the slightly changed intervals
$$
      y\in (L/4,5L/8]\text{ for }R\le2L,\qquad
      y\in (L/2,7L/8]\text{ for }R>2L .
$$
Both have length $3L/8$. Write $x=R-y$, $X=x+\Delta$ as in I and impose the same exclusions $X\notin\alpha'$, $X\ne y$. Indeed $\Delta\le 2gd/a\le a/512\le .065L$, so $X\le u$ also with these intervals. We have $x>3L/8$ for $R\le2L$ and $L<x<i-L/2$ for $R>2L$. Both $x,y$ exceed $c$, and $y\le u$. The high profile $\beta=\alpha'\sqcup\{X,y\}$ uses cap $a$.

Apply the operator $Z_1^{i-j-1}$ of F §4 to the donor $V_i$ and the actual kernel $L_q$. It commutes with the projected derivatives and adds exactly $i-j-1=t-k\ge0$ linear brackets. The remaining donor degree is $R$. Polarize this donor into degrees $x,y$, average the $y$ slot with equal old slots, and apply the common shifts of I §4 into $x$. Thus this is a genuine map into the grade at $(\beta,t)$ because $q-k=N-\ell(\beta)-t$. On the larger space before averaging and shifts it acts up to nonzero scalars by
$$
         V_i V_k\longrightarrow V_R V_t\longrightarrow V_x V_y V_t
                                                                    \tag{3}
$$
tensored with $W_\alpha L^{(2)}_{q-k}$. The first transfer is injective since $t\le i$, and the second map is polarization. It remains to prove **joint** injectivity at fixed $(\beta,t,u,X)$.

As in I, $x$ is fixed and the intermediate high profile $\alpha\sqcup\{y\}$ is recovered by deleting $X$ and undoing the shifts. A candidate value $y$ recovers $j$ and hence $\ell,k,\alpha,q$. Work with labelled positions in this intermediate profile. There are at most $P$ candidates counting all repeated positions. Each placement is (3) with fixed $t,x$, using a different candidate slot for $y$. Other slots are spectators. The shifts after (3) remain a common injection. It suffices to show independence for these labelled placements before averaging on type $\mu$. We may work on the larger spaces of (3), then restrict to the actual grades.

### The maximal second part

At each candidate decompose $V_i V_k$ by two-row type $(i+k-e,e)$. By containment in $\mu$ and by $y<r$,
$$
   k-H\le e\le k,\qquad k=x+y-r<x,\qquad e\le t .
$$
In a nontrivial relation take the largest $e$ with nonzero input at any candidate. Project the two common output positions $V_t V_x$ to type $(T,e)$ with $T=t+x-e$. Contributions with smaller second part vanish by Pieri. The component of (3) with this second part maps injectively after projection. Indeed take its highest vector in $V_R V_t$ with variables $U,v$,
$$
          [U,v]^e U_1^{R-e} v_1^{t-e},\qquad
                    [U,v]=U_1v_2-U_2v_1 .
$$
Splitting $U$ into variables $A,Y$ of degrees $x,y$ by substitution $U=A+Y$ and taking that bidegree, the coefficient of $Y_1^y$ is
$$
   \sum_{l=0}^e (-1)^l\binom el\binom{R-l}y
          A_1^{x-l} A_2^l v_1^{t-e+l}v_2^{e-l}.
$$
Its inner product with $[A,v]^e A_1^{x-e}v_1^{t-e}$ is strictly positive in the factorial metric. Indeed the latter has identical signed coefficients apart from the positive factors $\binom{R-l}y$, since $l\le e<x$. This latter vector belongs to the indicated common type. Therefore the orthogonal projection is nonzero and injective on the irreducible input.

Identify the common type isometrically with its copy in $V_T V_e$ in variables $w,z$, using factorial metrics. The projected image at the candidate is the copy of type $(T+y,e)$ in that type times $V_y$. Its highest vector is proportional to
$$
                  [w,z]^e w_1^{T-e}Y_1^y .                           \tag{4}
$$
Indeed this tensor is highest, and the Pieri multiplicity is one. Put
$$
 D_0=i-T=y-k+e,\qquad r_0=\lfloor .9D_0\rfloor .
$$
These are common across the projected candidates. They satisfy
$$
 L/5<D_0\le 7L/8,\quad y-H\le D_0\le y,\qquad
 r_0\ge L/6,\qquad e/T\le1-1/264 .                                   \tag{5}
$$
For the last inequality use $T-e\ge T-t=r-D_0\ge L/8$ and $T\le i<33L$.

### Bounding the overlap of different placements

At each candidate let $\Pi_Y$ be orthogonal projection on the $w,Y$ factors to the image of transferring $r_0$ letters from degree $i'=T+r_0$ into degree $y-r_0$, with $z$ and all other positions treated as spectators. By two-position strings this projection keeps precisely pair types of second part at most $y-r_0$. We have
$$
     H'=M-i'=H+D_0-r_0\le r_0/3,\qquad r_0\le y\le i'/7 .
$$
Indeed $H\le L/32<D_0/6$, $r_0\ge .9D_0-1$ and $i'\ge31L$. The number of candidates is at most $P\le L/8\le4r_0/3$. Thus the pairwise normalized inner products of vectors from different such transfer images on type $\mu$ are at most $(2/3)^{r_0}$ in absolute value by F §3.1.

We show that on the projected copy with highest vector (4),
$$
             \|(1-\Pi_Y)F\|\le \epsilon\|F\|,\qquad
                         \epsilon=\exp(-L/26400).                  \tag{6}
$$
It suffices to check (4). Indeed the restriction followed by its adjoint gives an invariant Hermitian form on this irreducible copy and hence is scalar. The norm bound then holds also with arbitrary spectators. In (4) the $w,Y$ part has only two letters, with all occurrences of the second in $w$. A term with $n$ such occurrences can contribute to the discarded pair types only when $n\ge y-r_0+1$. This follows by weight dominance. The squared norms of its mutually orthogonal terms are proportional to
$$
       a_n=\binom en^2(T-n)!\,n!\,n!\,(e-n)!
            =(e!)^2\frac{(T-n)!}{(e-n)!},\quad 0\le n\le e .
$$
The consecutive ratio is $(e-n)/(T-n)\le e/T$. Hence the fraction of squared norm from $n\ge K=y-r_0+1$ is at most $(e/T)^K$ by comparing the term $n$ with the term $n-K$. Since $K\ge D_0/10\ge L/50$, (5) proves (6).

For two different candidates, project both vectors by their respective $\Pi_Y$. The pairwise estimate of F and (6) bound the original normalized inner product in absolute value by
$$
                (2/3)^{r_0}+2\epsilon\le 3\exp(-L/26400).
$$
Multiplying by $P\le L/8$ still gives less than one for $L\ge5120\cdot640$. Expanding the squared norm of a sum therefore proves independence, including among placements of equal degrees. This contradicts the existence of the proposed relation at the maximal second part. Thus the labelled placements are jointly injective. Averaging the new position only sums its different placements with identical nonzero coefficients, giving joint injectivity on the grouped inputs as well.

## 4. Completing the count

For the first proposition all outgoing counts, reverse counts and ratios of I §5 still hold. Case A now maps into the actual grades of the second target region. The exceptional and B,C comparisons need full grades only where the lifting argument in §2 supplies them. Thus every comparison charges dimensions that are present, and the sum gives the first proposition.

For (2), only Case A contributes. The outgoing count is at least
$$
               (D-3gd/a)(3L/8-2-P)
$$
by the same exclusions. The incoming count at each output is at most $PD$. These bounds suffice since $gd/a\le a/1024\le .032L$, $D\ge .249L$ and $P\le L/8$. Indeed
$$
      \frac{PD}{(D-3gd/a)(3L/8-2-P)}
           \le\frac{1/8}{(1-.096/.249)(1/4-.001)}<1 .
$$
Summing the dimensions over assignments proves the second proposition. $\square$

## 5. An alternative test using two prefix sums

Using the hypotheses of the second proposition of §1 before its equation (2), we can replace (2) by a condition on two initial segments of the partition. Retain $L=\lfloor a/32\rfloor\ge2^{22}$, $1\le g\le s$, $M=a+s$, $i=a+g$, $d>2a+1$, $h\ge L+1$, $D=\lfloor L/4\rfloor$. Write $A_t=\max\{k\ge0:\sum_{j\le k}\mu_j\ge k(t+1)\}$ with zero padding, and set
$$
    P_*=A_D,\qquad U=A_{i-D}.
$$
A sufficient condition for $\Delta T\ge (373/250)\Delta S$ is
$$
    s-g\le L/32,\qquad P_*\le L/8,\qquad gU\le L/16 .
$$
This includes (2). Indeed $P_*\le d/(D+1)\le L/8$, $gU\le gd/(i-D+1)\le a/1016<L/16$ there.

Take $h\le a-1$ since otherwise $\Delta S=0$. As $M\ge i$, $P_*,U\ge1$. Thus $g\le L/16$, $i,M<33L$. All contributing profiles have at most $P_*$ positions of degree above $D$, even prior to symmetrizing, by Pieri applied to these positions first. Also $d+M\le aD$ by the argument of height-and-gaps §2. In detail, the average of parts 2 through $a-1$ is bounded above by that of parts 2 through $P_*+1$, which by the first failed prefix is less than $D+1-(M-D-1)/P_*$. Thus
$$
 d+M-aD < a+\left(2-\frac{a-2}{P_*}\right)(M-D-1)<0 .
$$
This suffices to use the two increments from height-and-gaps (4) at $c=D$. No other lifting hypothesis is needed since only Case A applies.

The number of positions of degree above $i-D$ in the old $\alpha$ is at most $U-1$ by Pieri, as the separated degree-$i$ donor must be counted too. At most $g(U-1)$ thresholds in $[i-D,i-g]$ are forbidden, so there are at least $D+1-gU$ choices. The shift consumes at most $g(U-1)\le L/16<.065L$ letters. All estimates of §3 hold with $P_*$ in place of $P$, including the first-row allowance and $T\le i<33L$. Every input has at least $(D-gU)(3L/8-2-P_*)$ assignments and each output receives at most $P_*D$ groups. The ratio of latter to former is at most
$$
 \frac{1/8}{(1-(1/16)/.249)(1/4-.001)}=\frac{250}{373}
$$
as $D\ge.249L$. This proves the stated increment bound, subject to the lemmas used in the draft. As $U$ is nonincreasing in $g$, the same argument gives ordinary positivity whenever the three conditions hold also at each smaller positive gap. A simple sufficient condition at all smaller gaps is $s\le L/32$, $P_*\le L/8$, $gA_{a+1-D}\le L/16$.

## 6. The linear bound without a height condition

The height constraint can also be omitted from I §6, (3). Keep $d>2a+1$, $1\le g\le s$, $c=\lceil640d/a\rceil$, $B=s+\max(s,c)$. Thus it suffices that
$$
                a\ge2^{24}B,\qquad gd\le a^2/10000 .                \tag{7}
$$
In fact $P\le L/20$ and $L\ge2^{19}B$. The bound $d+M\le(L-P-2)c\le ac$ in §2 gives the actual increment formulas. For Case A use §3 on the actual grades, and for B and C use $\ell'-h\ge L$ as in §2. These input grades are only a subset of the ones previously compared because of the initial occupancy restriction in I §6, and the same group counts suffice. The alternative small region of I §6 uses only the lifts up to $J+1$, guaranteed independently of height by $3(J+1)<L$ and $a-3(J+1)>c+4$. In particular it does not require the full lift of the large-count grades from I §2. This proves the assertion.

For example if $a\ge2^{40}$, $s\le2^{-26}a$, $d\le2^{-36}a^2$ and $gd\le a^2/10000$, then $c\le640\cdot2^{-36}a+1\le2^{-26}a$ and (7) holds for $d>2a+1$. At smaller $d$ use [pairs and triples](../sparse-increments/Blocks.md) (2). The comparison holds at every preceding positive gap as well, since $d+M\le a^2$ here. Thus this gives ordinary positivity throughout the indicated range.
