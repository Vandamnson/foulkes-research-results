# Fixed intervals on both sides of the rectangle

Research draft of 25 December 2026, developed with OpenAI Codex. The argument and its project inputs await independent mathematical review and formal verification. Work in characteristic zero.

## 1. Result

Fix integers $r,L,K\ge0$. Let $a<b$, $g=b-a$ and $\lambda\vdash ab$. For $\ell(\lambda)\le a$ pad by zeros and write
$$
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
   C=\sum_{i\le a-r}\big((b-L-\lambda_i)_++(\lambda_i-b-K)_+\big).
$$
Longer partitions have $S=0$.

**Theorem 1.** There are $\eta>0$ and $a_0$, depending only on $r,L,K$, such that
$$
                  \boxed{\quad a\ge a_0,\quad g\ge2,\quad C\le\eta a
                                 \quad\Longrightarrow\quad S\le T .\quad}
$$

Thus for all gaps at least two, the fixed interval can extend any fixed distance on either side. The same interval works if $g>L$ by [the preceding result](../sliding-window/Proof.md#1-a-comparison-for-all-gaps), which also covers gap one with lower endpoint $b=a+1$. All constants are nonexplicit. The unrestricted conjecture remains open here.

At a lower endpoint $p\le a$ the target site shift $p-a$ can be zero or negative. There are two difficulties. The degrees may fail to record site count, and the generators used to solve the equations at positive shifts may disappear altogether. We include a determinant character on every site and work with a higher exterior power whose core degree is two or three.

## 2. Reduction to a fixed gap

Suppose failures exist with $a\to\infty$ and $C=o(a)$. We need only the finitely many fixed gaps $2\le g\le L$. Fix one such gap. By [disjoint transfer](../disjoint-transfer/Surplus.md) we may take $\lambda_a<13g$. Follow [the reduction below the rectangle](../sliding-window/Proof.md#2-choosing-the-reference), moving bottom rows of limiting proportion one into the counted rows. Here the initial reference is $b-L$. Raise it through the leading columns with only $o(a)$ missing counted positions, stopping at $a+1$ if reached. In that event the previous result applies.

On a subsequence we therefore have fixed integers
$$
    p=b-l=a-d,\quad g\le l\le L,\qquad d=l-g\ge0,\qquad
                   t\ge1,\quad f=t+g\ge3,
$$
where $t\le r$ is the number of remaining bottom rows $\delta$, with $\Delta=|\delta|$ and $\delta_1/a\to\bar\delta_1<1$. Fix the parity of $p$. For the excess and deficit lists $\alpha,\beta$ at $p$ above the last $t$ rows use
$$
    J=|\alpha|,\quad E=|\beta|,\quad \alpha'=(\gamma,\sigma),
          \quad \gamma/a\to\tau,\quad k=\ell(\gamma),\quad H=|\sigma|,
$$
retaining the columns of positive limiting proportion. We have $E+H=o(a)$, $1>\tau_1\ge\cdots\ge\tau_k>0$ and
$$
         -la+J-E+\Delta=tp,\qquad -db+J-E+\Delta=fp.                       \tag{1}
$$
In particular $\sum\tau_i>l$.

Use [the signed site model](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) with shifts $-l,-d$ and core dimensions $t,f$ respectively. In particular, in the target the site generators with row degree $i$ and deficit degree $u$ have spaces
$$
          \operatorname{Sym}^{i-d-u} F\otimes
                 \bigwedge^i(U\oplus V)\otimes\operatorname{Sym}^u W,
                 \qquad\text{parity }p+i\bmod2 ,
$$
omitting negative degrees. Here $F=\mathbb C^f$ and $U,V,W$ have labels $\gamma,\sigma,\beta$ and dimensions their lengths. The core label in either dimension $v$ is $\mu_v=(p-\delta_v,\ldots,p-\delta_1)$ with zero padding. The same mixed character proof applies to a negative shift on either side.

All but $o(a)$ source sites are commuting initial sites, supported on subsets of parity $p$ and size at least $l$. The total cost outside them in sites and letters is $o(a)$. Thus $k\ge l+2$. Indeed $k\le l$ is excluded by $\sum\tau_i>l$, and at $k=l+1$ all such subsets have size $l$ or all have size $k$, both impossible. In particular
$$
                                k\ge d+4 .
$$
Every subset $A$ of opposite parity has limiting distance
$$
                   \sum_{i\in A}(1-\tau_i)+\sum_{i\notin A}\tau_i\ge1.       \tag{2}
$$

At equality take an initial segment of size $j$. The [neighbor and rank argument](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) gives $j\ge l+2$ and $t\ge2$. That argument uses no positive target shift before the change of reference. At the new odd reference $p+j$ the shift is $j-d\ge g+2$. Apply [the fixed two-matrix comparison](../sliding-window/Fixed.md#4-a-tight-set) directly. Its smaller form degree is $q=j-d-1\ge g+1$ with old degree $q-g=j-l-1\ge1$. Its rank, moment and exact degree checks all use these shifted degrees. This excludes equality.

## 3. Recording the site count

It remains to assume every inequality (2) strict. Let
$$
  \mathcal I=\{d\le i\le k:i\equiv p\pmod2\},\qquad
          h\in\{d+2,d+3\},\quad h\equiv p\pmod2,\qquad q=h-d.
$$
We have $2\le h\le k-2$. Indeed if $h=k-1$, then $k=d+4$, $g=2$ and $h=d+3$. All supported source sizes must equal $k-1$ by parity and the lower bound $l=d+2$. The full set would have distance one, excluded here. Thus both $h,h+2$ are available and $q\in\{2,3\}$. Write $P_i=\dim\operatorname{Sym}^{i-d}F$ and $P_{0i}=\dim\operatorname{Sym}^{i-l}\mathbb C^t$, with $P_{0i}=0$ if $i<l$. Set
$$
   R=\sum_{i\in\mathcal I}\binom ki P_i,\qquad
   R_0=\sum_{i\in\mathcal I}\binom ki P_{0i}.
$$
Use the full polynomial algebra of commuting initial sites, with a one-dimensional determinant factor attached to **each site**, including residual ones. Concretely for $D=d+1$ the space of initial polynomial generators becomes
$$
      \mathcal R=\bigoplus_{i\in\mathcal I}
           (\det F)^D\otimes\operatorname{Sym}^{i-d} F\otimes\bigwedge^i U .
$$
This just twists the action at site count $n$ by $(\det F)^{Dn}$. The equations preserve the number of sites, and the solution spaces and projections are unchanged as vector spaces. The target highest label is now
$$
                   \Lambda_a=(\mu_f+(Db)^f,\ \gamma)
$$
where $(Db)^f$ denotes the constant list. If $e,x$ denote the current twisted core degree and initial row degree at $n$ sites, then
$$
             e-x=c n+H-E,\qquad c=fD-d>0.                                \tag{3}
$$
This remains valid at $d=0$. Thus the two degrees determine the count even in that case, and homogeneous components are finite dimensional. By (1) the desired degrees force exactly $b$ sites.

The kernel of the $\mathrm{GL}(F)\times\mathrm{GL}(U)$ action on $\mathcal R$ consists of scalar pairs $(z,w)$ with
$$
                        (zw)^2=1,\qquad z^c(zw)^h=1 .                     \tag{4}
$$
Indeed size $h$ forces both matrices scalar since its symmetric degree is positive and the exterior action on an intermediate size determines all $h$-planes. The sizes $h,h+2$ then give (4). For a representation at the current degrees, its central action agrees with $\Lambda_a$ precisely when
$$
                          |\gamma|-x\equiv h(b-n)\pmod 2 .                 \tag{5}
$$
This follows by (3), since $zw$ can be either sign. This bookkeeping does not give a comparison map on the original plethysms.

## 4. Comparison in the strict case

Set aside all pure initial factors in the source. Let $N$ be the maximum free dimension of the residual at fixed site count and initial row degree with the prescribed later highest types. It uses $o(a)$ sites and letters. A monomial on the initial commuting generators and a bounded choice of exterior factors determine the residual degrees. Imposing the core complement before forgetting conditions gives
$$
                                   S\le C_1 N a^{R_0}.
$$

By [the higher exterior power construction](Lift.md) we have a torsion-free leading module over $\operatorname{Sym}\mathcal R$ with equivariant lifts. It has a homogeneous subrepresentation of combined degree $o(a)$ containing $N$ vectors independent over the polynomial field, with (5). By [the moment and stabilizer checks](Moments.md), the limit of $\Lambda_a/a$ is a regular moment and the generic finite-order avoidance holds. Thus we can use [interpolation at a regular moment](../odd-support/Interpolation.md#1-a-statement-for-modules) with (3)–(4). Its norm identity for the limiting moment uses the trace difference divided by $c$, since the later sizes are $o(a)$. The new representation is polynomial and the kernel finite, so the orbit extension, rational rounding and Cauchy loss use exactly the same argument.

Multiply first by the full spaces in degree $\lfloor\epsilon a\rfloor$ on every sector separately, for sufficiently small fixed $\epsilon>0$. Field independence gives dimension at least a constant times $N a^{R-|\mathcal I|}$. The kernel character is preserved. Interpolation and equivariant lifting yield
$$
                       T\ge C_2 N a^{R-|\mathcal I|-f^2-k^2},
                                \qquad C_2>0 .
$$
Indeed the labels force $b$ sites and the two later highest types combine with the initial block by the addition equations. In size $h$ the old core degree is at most $q-2$. For $q=2$ the old core dimension is at most one, and for $q=3$ it is at most $f-2$. Hence this one size contributes to $R-R_0$ at least
$$
                      \left(\binom{f+1}2-1\right)\binom k2
                                    > f^2+k^2+k .
$$
Here $|\mathcal I|\le k$. The strict inequality starts at $30>29$ for $f=3,k=4$. Its margin increases in each variable since the respective differences are $(f+1)\binom k2-2f-1$ and $(\binom{f+1}2-1)k-2k-2$. This excludes all failures and proves the theorem. $\square$

## 5. A family below the previous endpoint

For $v\ge2$ take $b=24v$, $a=b-4$ and
$$
              \lambda=\big((b+6)^{15v-4},(b-6)^{9v-4},(20v)^3,0\big).
$$
The counts sum to $a$ and $6(15v-4)-6(9v-4)=36v$ balances the last four deficits. Every part is even. The [squared flag minor argument](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint) gives $S\ge1$. Explicitly, pair columns of equal height, use that many consecutive distinct slot indices cyclically for each pair and square the corresponding initial minor. All slot degrees are $b$. The product stays highest after symmetrizing the slots and has strictly positive value at a generic real matrix.

For $r=4,L=K=6$ the counted rows are all in the interval. Their distance from the earlier interval $[a+1,b+6]$ totals $3(9v-4)$, of linear size. We can take $p=b-6=a-2$ directly. We have $t=4,f=8,d=2,l=6,k=12,h=4$, and all twelve limiting proportions are $5/8$. The least opposite-parity distance is $19/4$ at size eleven. Thus the strict case applies directly, without assuming a failure. The dimensions are
$$
               R_0=\sum_{i=6,8,10,12}\binom{12}i\binom{i-3}3=8268,\qquad
               R=\sum_{i=2,4,\ldots,12}\binom{12}i\binom{i+5}7=1616384 .
$$
In particular the estimates give
$$
                      T/S\ge c_* a^{1607902}
$$
for some $c_*>0$ and sufficiently large $v$, subtracting $6+8^2+12^2$ from the dimension difference. This is a lower bound with no effective onset.

## 6. The smallest dimensions at gap two

Let $a=4v$, $b=4v+2$, $v\ge2$, and take
$$
                         \lambda=\big((b+2)^{3v},(b-2)^{v-1},0\big).
$$
Again the counts and area are exact and all parts are even, so $S\ge1$. Here $r=1,L=K=2$, $p=a$, $t=1$, $f=3$, $d=0$ and $k=4$. The distance through row $a-1$ from $[a+1,b+2]$ is $v-1$. All four proportions are $3/4$ and the least opposite-parity distance is $3/2$.

The commuting sizes are $0,2,4$. We obtain $R_0=6+1=7$ and $R=1+6\cdot6+15=52$. Thus the same proof gives $T/S\ge c_{**} a^{17}$ eventually, with $c_{**}>0$. This example uses the zero shift, the linear padding step and the smallest dimension in the finite-order calculation.
