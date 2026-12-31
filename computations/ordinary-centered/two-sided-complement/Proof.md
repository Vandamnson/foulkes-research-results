# Two-sided rectangle comparisons by a matrix integral

Research draft of 31 December 2026, developed with OpenAI Codex. Work in characteristic zero. This proposed proof uses the [shifted matrix estimate](../shifted-matrix/Proof.md) (M), the [character moments](../first-order-torus/Proof.md) (Q) and the accompanying [two-sided character calculation](Extraction.md) (E). Independent mathematical review and formal verification are pending.

## 1. Statement

Let $\lambda\vdash ab$ have at most $a$ rows, with $a<b$, padding by zeros. Set
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad g=b-a .
$$
Choose an integer width $q=a+s$ with $t=q-b=s-g\ge1$. We allow rows to extend beyond $q$. Put
$$
 \begin{gathered}
 m=\binom{2s-1}s,\qquad m'=\binom{2t-1}t,\qquad
 D=\sum_{i=1}^{a-t}|\lambda_i-q|,\qquad
 B=\sum_i(q-\lambda_i)_+\,\mathbf 1_{\{i\le a-t\}},\qquad
 N=\sum_i(\lambda_i-q)_+ .
 \end{gathered}
$$
Here $v_+=\max(v,0)$, and the last two sums run through $1\le i\le a$. Under our hypotheses the bottom $t$ rows have lengths less than $q$, and $D=B+N$.

**Theorem (proposed).** Assume
$$
 s\ge40,\qquad a\ge2^{40}s^4,\qquad
 D\le\min\left(\frac{m}{64s},\frac{b}{2^{20}s}\right).
 \tag{1}
$$
Then
$$
                T\ge(1+b/m)^{.9999m-m'}S
                  \ge(1+b/m)^{.746m}S.                               \tag{2}
$$

There is also strict target positivity if $q$ is even or $b/m\le .26$. If $q$ is odd and $b/m>.26$ then $S=0$. The [exterior appendix](Exterior.md) gives further nonvanishing criteria even when the occupied fraction tends to one. All decimal constants are exact.

In M the width is the first row. Here the width can be an interior row. In fact (1) forces at least $a-t-D$ rows of length $q$. For given nonnegative areas $B,N$ with $B+N$ within (1) and $N\le st+B$, any pair of shapes of these areas can occur. Place the excess at the top, the reversed deficit at the bottom of the first $a-t$ rows and distribute the remaining $st+B-N$ boxes in any partition of length at most $t$ below that block. These rows fit because $st+B\le q-B$ by (1). The theorem treats first legal orders, since $a-t\ge2$ and $\lambda_1-\lambda_2\le D<a$. The examples in §5 allow independent choices of the two shapes on either side of the rectangle at fixed equal areas. For context on qualitative overlap with asymptotic results see [the discussion of Liu's preprints](../growing-excess/Proof.md), §7. The unrestricted conjecture remains open.

## 2. The two remaining conditions

The sum of the bottom $t$ parts is $st-\sum_{i\le a-t}(\lambda_i-q)$, hence at most $st+D<q$. Thus $D=B+N$. Use $\rho_i=q-\lambda_{b+1-i}$ with $\lambda$ padded to $b$ terms as in E (2), and write
$$
 \rho=(\tau,\zeta,0,\ldots,0,-\kappa_{\ell(\kappa)},\ldots,-\kappa_1).
$$
The first $s$ entries form $\tau$, starting with $g$ copies of $q$. They are all positive. The other positive entries form $\zeta$, with $|\zeta|=B$. The excess partition $\kappa$ has size $N$. Thus
$$
       |\tau|=sb-B+N,\qquad sq-|\tau|=st+B-N .
$$
Take $U$ of dimension $s$, and $Z,R$ of dimensions at least $\max(1,\ell(\zeta))$ and $\max(1,\ell(\kappa))$ respectively. Let $F$ denote symmetric powers for even $q$ and exterior powers for odd $q$. Set
$$
 \begin{aligned}
 W&=\operatorname{Sym}^s U,\qquad
 A=\bigoplus_{\substack{0\le l\le B,\ 0\le h\le N\\l+h>0}}
   \operatorname{Sym}^{s+h-l}U\otimes
     \operatorname{Sym}^l Z\otimes\operatorname{Sym}^h R,\\
 C_0&=\mathbb C,\qquad C_-=U^*\otimes Z,\qquad C_+=U\otimes R,\\
 Y_{p,j}&=\operatorname{Hom}_{GL(Z)\times GL(R)}
       (\mathbf S_\zeta Z\otimes\mathbf S_\kappa R,F^p A\otimes C_j),\qquad
 d_{p,j}=\dim Y_{p,j}\quad (j=0,-,+),\\
 R_j&=\sum_{p=0}^D[F^{b-p}W\otimes Y_{p,j}]_\tau .
 \end{aligned}                                                         \tag{3}
$$
Negative symmetric powers are zero. By [the highest vector argument](Harmonics.md) at $k=0$ we have
$$
                        T\ge R_0-R_--R_+.                              \tag{4}
$$
The two costs come from raising a $Z$ letter to $U$ and contracting a $U$ and an $R$ letter. Their commutator gives the remaining $Z,R$ contraction. Thus the cross factor $D(z,r)$ in E (4) is needed for the exact alternating identity, but adds no further cost to (4).

Equation E (7) gives the source upper bound by omitting the two costs on the old alphabet. Its hypotheses hold since $\tau_s\ge q-st-D>B+2N$ and $b-s-\ell(\kappa)>B$. Here the old even dimension is $t$ and $W^-$ has dimension $m'$. The embedding of $A^-$ in $A$ then yields
$$
                  S\le\sum_{p=0}^D\dim F^{a-p}W^- \ d_{p,0}.
$$
In particular if $q$ is odd and $S>0$ then $a\le m'+D$, giving $b/m\le.26$ as in M §2. We may henceforth assume $q$ even or $b/m\le.26$.

Use the parameters $r,v,L,h,H,\Lambda,M_0,P$ from M §2, writing $M_0=\min(b,m)$ for its $M$. Here $L$ and $h$ now denote the scale and power parameter of M, and $r=b/m$. In particular, with $\epsilon=(-1)^q$,
$$
 h=r/(1+\epsilon r)<1,\quad H=(1-\epsilon h)^{-\epsilon}\ge1+b/m,
 \qquad
 S\le h^{-a}H^{m'}\sum_{p=0}^D h^p d_{p,0}.                         \tag{5}
$$
This last inequality follows by the power generating function at $h$. The sum is positive. At $p=D$ use $B$ different monomials from $\operatorname{Sym}^{s-1}U$ with one $Z$ letter each, and $N$ different monomials from $\operatorname{Sym}^{s+1}U$ with one $R$ letter each. Each label space has dimension at least $m/2>D$. The occupancy-one summand contains $Z^{\otimes B}\otimes R^{\otimes N}$, giving the required types in either sign.

## 3. Normalized multiplicities and variance

Use $D_*=b/(2^{14}s)$, $T_*=D_*^2/L^2$, $J_*=C_s L^{-s^2}$ of M §§3–6. Thus $D\le D_*/64$. Each $Y_{p,j}$ has scalar weight $sp-B+N$ on $U$. For such a weight $\xi$ write
$$
  F_p(\xi)=\frac{h^{b-p}H^{-m}[F^{b-p}W\otimes V_\xi]_\tau}
             {\dim\mathbf S_\tau U\,\dim V_\xi}.
$$
Here $V_\xi$ is the irreducible rational module of decreasing highest weight $\xi$. Denote its dimension-weighted average on a module $Y$ by $\mathcal F_p(Y)$, counting all constituents with multiplicity.

The integral in M §§3–5 uses $B$ only for the scalar match
$s(b-p)+|\xi|=|\tau|$, where the sum of the signed entries is meant. Thus M (15) applies unchanged with these weights. The estimates for the displacements in M §6 continue to hold because
$$
      \|\tau_0\|\le sq-|\tau|=st+B-N\le s^2+D,\qquad 0\le p\le D .
$$
Here the subscript zero removes the scalar part. Use the same definition of near as in M §6. On near pairs $(p,\xi)$ with $p<D$, if $\xi'$ has scalar weight $s(p+1)-B+N$ and $\|\xi-\xi'\|\le s+2$, then
$$
                        F_p(\xi)\le 2F_{p+1}(\xi').                   \tag{6}
$$
Indeed the change in the joint displacement has norm at most $\sqrt{1+(s+2)^2/c}\le s+1$, $c=2s/(s+1)$, by M (8), so M (13) still applies. For pairs outside the near range M (17) gives $F_p(\xi)\le2J_*e^{-T_*/32}$.

For every $Y_{p,0}\ne0$ we claim
$$
                \mathcal F_p(Y_{p,0})\ge\tfrac12 J_*e^{-T_*/64}.     \tag{7}
$$
We check the new variance bound, since the even degrees of the auxiliary factors in (3) can now exceed $s$. Give each summand of $A$ its own label group acting on $E_j=\operatorname{Sym}^j U$, $j=s+h-l\ge0$, with $h$ here the local $R$ degree. As in Q §6 decompose $Y_{p,0}$ for these groups. In any one tensor product of Schur modules let $u$ denote the local Schur degree, suppressing the index $(l,h)$ in sums. Then
$$
             \sum u=p,\qquad\sum uh=N,\qquad j\le s+h .
$$
For a unit traceless diagonal on $U$ the weight variance of this product is bounded by
$$
   \sum_{j\ge1} 2(u+u^2/\dim E_j)\frac{j(j+s)}{s(s+1)}
                    \le 5D+\frac{10D^2}{s^2}.                        \tag{8}
$$
Here the sum ranges over local summands with $j\ge1$, including repetitions of $j$. For the first bound use Q (16) on each Schur module. Its argument is the traceless action on $E_j$ of squared norm $(\dim E_j)j(j+s)/(s(s+1))$ by the same formula.

For the terms linear in $u$, use $j(j+s)\le 2s^2+3sh+h^2$, $\sum u h^2\le N^2$ and $s\ge40$. They contribute at most $5D+2D^2/s^2$. For the other terms $\dim E_j\ge sj/2$ holds for every $j\ge1$ by the binomial formula and successive ratios. Hence these contribute at most
$$
              \frac{4\sum u^2(2s+h)}{s^2(s+1)}
                 \le\frac{4(2sp^2+pN)}{s^2(s+1)}\le 8D^2/s^2.
$$
This proves (8), also for the whole module since all means are zero.

By Q (16), as in M §6, the dimension-weighted constituent satisfies
$$
             \mathbb E\|\xi_0\|^2\le5s^2D+10D^2\le D_*^2/400,
$$
using $D_*\ge 2^{26}s^3$ and $D\le D_*/64$. With probability at least $1-13^2/400$ we have $\|\xi_0\|\le D_*/13$. In this range the normalized displacement in M (8) satisfies
$$
        \frac{|d|}{D_*}\le\frac1{64}+
             \frac{1/13+1/64+1/1024}{\sqrt{80/41}}<\frac1{12}.
$$
Thus M (12), (15) give (7) since $2/12^2<1/64$ and $.98(1-13^2/400)>1/2$.

## 4. Pairing the two costs

For $j=-,+$ respectively choose
$$
 \begin{array}{c|c|c|c}
 j&E&X&P_0\\ \hline
 -&\operatorname{Sym}^{s-1}U&Z&U^*\\
 +&\operatorname{Sym}^{s+1}U&R&U
 \end{array}
$$
so that $E\otimes X$ is the local one-letter part of $A$ and $C_j=P_0\otimes X$. If the corresponding partition $\zeta$ or $\kappa$ is empty then $R_j=0$ by degree, and we omit that sign. Put $n_j=\dim E\ge m/2$.

We claim for $p<D$,
$$
  [F^{b-p}W\otimes Y_{p,j}]_\tau
  \ \le\ \frac{3sD}{h(n_j-D)}
            [F^{b-p-1}W\otimes Y_{p+1,0}]_\tau .                    \tag{9}
$$
Indeed split $A=(E\otimes X)\oplus A_>$. With $\bar\nu=\nu$ for symmetric powers and $\bar\nu=\nu'$ (transpose) for exterior powers, define
$$
  C_{\nu,l}=\operatorname{Hom}_{GL(Z)\times GL(R)}
        (\mathbf S_\zeta Z\otimes\mathbf S_\kappa R,\,
                     \mathbf S_{\bar\nu} X\otimes F^l A_>) .
$$
Cauchy and the one-box rule on $X$ give M (20) with the indicated changes,
$$
 \begin{aligned}
 Y_{p+1,0}&=\bigoplus_{|\nu|+l=p+1}\mathbf S_\nu E\otimes C_{\nu,l},\\
 Y_{p,j}&=\bigoplus_{|\nu|+l=p+1}\ \bigoplus_{\mu\nearrow\nu}
          P_0\otimes\mathbf S_\mu E\otimes C_{\nu,l}.
 \end{aligned}
$$
For each edge with nonzero auxiliary space, the projection to $\mathbf S_\nu E$ in $E\otimes\mathbf S_\mu E$ has scalar partial trace over $E$. The projection coupling of M §7 therefore applies to both pairs of spaces above. Given the intermediate type of $\mathbf S_\mu E\otimes C_{\nu,l}$, the target type adds $s-1$ or $s+1$ boxes. The cost type removes or adds one. The resulting types differ in Euclidean norm by at most $s+2$, as required in (6).

Use (6) on near pairs and the remote estimate following it on the rest. The target dimension times the averaged normalized multiplicity controls each edge as in M (21), with an additive error $2J_*e^{-T_*/32}$ in the average. Summing uses
$$
 \sum_{\mu\nearrow\nu}\frac{s\dim\mathbf S_\mu E}{\dim\mathbf S_\nu E}
    \le\frac{sD}{n_j-D},
$$
since $|\nu|\le D<n_j$. The result before removing the normalization is
$$
 d_{p,j}\mathcal F_p(Y_{p,j})\le
 \frac{sD}{n_j-D}d_{p+1,0}
  \left(2\mathcal F_{p+1}(Y_{p+1,0})+2J_*e^{-T_*/32}\right).
$$
If the positive module vanishes the cost module does also. Otherwise (7) absorbs the error into one more copy of the positive average. This proves (9).

The factor in (9) is at most $9sD(1/m+1/b)<1/4$ by (1), and $Y_{D,j}=0$ for either cost. Thus $T\ge R_0/2$. By (7),
$$
       T\ge\tfrac14 J_*e^{-T_*/64}h^{-b}H^m \sum_{p=0}^D h^p d_{p,0}>0.
$$
Comparing with (5) now gives (2) by the same numerical estimate as in M §8. $\square$

## 5. A nonvanishing criterion and examples

In addition to (1) assume
$$
 t\ge40,\qquad D\le m'/(64t),\qquad
            q\text{ even or } a/m'\le .26 .
$$
Then $S>0$ for every partition in the theorem. Apply the strict target positivity argument to the old signed list $\rho^-$ with order $a$, degree $t$, top label $\tau^-=(\tau_{g+1},\ldots,\tau_s)$ and the same $\zeta,\kappa$. Since $bt<as$, we have $D\le a/(2^{20}t)$. The centered label and scale satisfy
$$
 \|(\tau^-)_0\|\le tq-|\tau^-|=st+B-N\le s^2+D,\qquad
 s^2+2t^{3/2}\le \frac1{1024}\frac a{2^{14}t}
$$
by $a\ge2^{40}s^4$. Thus the displacement arguments of §3 apply, as do the estimates for the mixed factors and the two costs. The harmonic calculation (4) uses only the signed list and the choice of sign. The construction after (5) and (6)–(9) yield strict positivity without requiring any further source.

Take $g=1$, $t=s-1$ and $s$ sufficiently large. Choose $a$ between $2^{40}s^4$ and $2^{41}s^4$ with either parity of $q=a+s$. For any integer
$$
           1\le j\le a/(2^{22}s)
$$
take any two partitions $\zeta,\kappa$ of $j$, independently. Form
$$
   \rho^-=(a^t,\zeta,0,\ldots,0,-\kappa_{\ell(\kappa)},\ldots,-\kappa_1)
$$
of length $a$ and recover $\lambda_i=q-\rho^-_{a+1-i}$. This has size $ab$ and all parts are positive. Its first row exceeds $q$. We have $D=2j$ and (1) holds since $m$ grows exponentially with $s$. Thus (2) applies, with the two diagrams each allowed to have area of order $b^{3/4}$. The earlier test in M always fails for these examples. At width $\lambda_1$ one would remove the last $t+\kappa_1$ rows. The remaining rows still include at least $a-2t-3j>a/2$ copies of $q$, each with deficit at least one.

Here $m'$ grows exponentially as well. Thus $D\le m'/(64t)$ and $a/m'\le .26$ eventually. The criterion above proves $S>0$ in both parities.

These are comparisons of ordinary multiplicities. They do not assert injectivity of a particular map.

## 6. At the average width

The comparison (2) and the target positivity criterion also apply at $q=b$, with $s=g$, $t=0$, $m'=1$ and $D=\sum_{i=1}^a|\lambda_i-b|$ satisfying (1). Here $B=N$ by total size. The top $s$ entries of the target list are all $b$, so the centered label is zero and the target argument is unchanged. We explain the source upper bound separately since there is no old $U$ alphabet.

Apply [the unsigned bound of the harmonic calculation](Harmonics.md) §3 directly with positive alphabet $Z$, negative alphabet $R$ and $a$ slots at weight zero. The signed list is $(b-\lambda_a,\ldots,b-\lambda_1)$ of sum zero. Determinant twisting as in E (2) still gives the required slot character, because the actual complement width is $b+\kappa_1$ with the empty case interpreted as zero excess. The old space for a single slot is now
$$
           W^-=\mathbb C,\qquad
           A^-=\bigoplus_{l=1}^{B}\operatorname{Sym}^l Z
                          \otimes\operatorname{Sym}^l R
$$
through the required degrees. Multiplying each local summand by the product of all $s$ even letters embeds it into the corresponding summand in (3), including the constant into $W$. This gives (5) with $m'=1$. Since $1/m\le40/158$ the same final estimate holds.
