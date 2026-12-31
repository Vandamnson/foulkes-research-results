# A direct comparison of the two fixed-tail increments

Research draft of 31 December 2026, developed with OpenAI Codex. Independent review and formal verification are pending. We use the notation and supporting proofs of [transfers to linear sites](../singleton-angles/Proof.md) (F) and [two transfers](../area-transfers/Proof.md) (A). This argument is conditional on their finite lemmas. All vector spaces are over $\mathbb C$.

## 1. A finite criterion

Fix $\mu$ of size $d$ and height $h$ with first part $M=a+s$. Set $b=a+g$ and suppose $1\le g\le s$ and $d>2a+1$. Write
$$
 f(v,w)=[s_{(vw-d,\mu)}]h_v[h_w],
 \qquad
 \Delta S=f(a,b)-f(a,b-1),\quad
 \Delta T=f(b,a)-f(b-1,a).
$$
Declare invalid labels to have coefficient zero. For any integer $c$ put
$$
 L=\lfloor a/32\rfloor,\quad D=\lfloor L/4\rfloor,\qquad
 P=\lfloor d/(c+1)\rfloor,\quad B=s+\max(s,c),\quad E=d-M.
$$

**Proposition.** Suppose
$$
  c\ge640,\quad L\ge5120B,\quad h\le L/4,\quad P\le L/20,\quad
  E\ge256B^2,\quad gd\le a^2/10000.                                  \tag{1}
$$
Then $\Delta T\ge\Delta S$.

Here $B$ need not dominate $h$. We only use $h\le B+1$ on a nonzero exceptional input, where this follows by Pieri. Also one can count the levels affected by the shift and the large values of $X$ in Case C using $2d/a$, substantially smaller than $P$ for small $c$.

### Corollary for small area

Take $a\ge2^{32}$, $1\le g\le s$, $d>2a+1$, $h\le L/4$, $gd\le a^2/10000$, and
$$
                   \max(2^{31},1024s^2)\le E\le 2^{-31}a^2 .
$$
Then (1) holds at $c=\lceil640d/a\rceil$. In fact $s\le a/640$ and $c\le642+640E/a\le1282\cdot2^{-31/2}\sqrt E\le\sqrt E/32$. Thus $E\ge256B^2$. Also $P<a/640<(L+1)/20$ and $a\ge640d/c\ge640\cdot256B$, giving the stated integer bounds for $L,P$.

## 2. Upper and lower spaces

Use $i=N=b$, $n=a$, $\delta=i-N=0$ and $H=M-i=s-g$. Use $a=i-g$ as target cap. Here $N$ denotes the site count, and $q$ below counts low sites. Both are local to this argument. All four labels are valid since $d\le a^2/10000$ and $M\le a+s<33L$. The estimate
$$
         d+M\le2d<2(P+1)(c+1)\le(L-P-h-2)c                          \tag{2}
$$
follows from (1). Use [height and gaps](../height-and-gaps/Proof.md) (4), equivalently the two lines of F (5) with the target difference and cap changed as follows. The spaces on the two lines use $1+\ell(\alpha)+q\le a$ with high levels $c<x\le i$ on the source and $N=b$ with high levels $c<x\le a$ on the target. For the target the exact quotient is by the constant bracket from **$N-1$** sites. The numerator and subtracted term on this line are therefore $f(N,a)$ and $f(N-1,a)$, respectively. The Laplacian bound at cap $a$ and the separation of high profiles hold by (2). F §2.2 gives the full nonlinear graded spaces for $N-t\ge L+1$ by (2). The smaller target region is handled by the actual grades as in A.

Here $j=1+\ell(\alpha)+q\le a$ is the occupied count, $k$ the number of linear positions in the corresponding input grade and $\ell=j-k$. The nonlinear count $\ell$ includes the donor of degree $i$. Thus $q-k=\ell-1-\ell(\alpha)$ and the source grade is bounded by
$$
                     V_i W_\alpha V_k L_{q-k}^{(2)}
$$
on type $\mu$. A nonzero input requires $h\le\ell+1$ by Pieri, as in F §2.3. This also handles $h=2$ when it occurs.

## 3. Inputs with $j<4L$, $\ell<L$ and all $\alpha$ levels at most $a$

These are the inputs of A §§2–3, now with the indicated change of cap. Their high factors already fit the target cap. For $\ell>B$, the operator $Z_1^{N-j}$ creates the linear brackets and leaves a high position $x=j$ with $c<x<4L<a$. The output has $t=N-\ell$ and $r=i-t=\ell>H$. Also $r+H<2L$. The Koszul test F (7) applies to all such placements and they map into the actual grades exactly as in A §2.

For $\ell\le B$ use the two exceptional constructions of A §3. All the numerical requirements there hold with $D_0=s$, $H\le s\le B/2$, $\delta=0$ and $N=i$. In the second exceptional construction $d-i-k\ge E-k\ge255B^2$, so there is a high slot $v\ge255B$. Its new degree $y=v-2p-\lfloor p/8\rfloor$ is at most $v\le a$. In both constructions the newly added levels $x,z'$ are below $r=\ell+p+1<2L<a$. The low nonlinear count is $q-k+p$ as required. In the small-region lift of A §3.2 we use $h\le\ell+1\le B+1$. Since $p\ge6.4B$ and $c\ge640$, one has
$$
       (p-h-1)c\ \ge\ (p-B-2)c\ \ge\ 2Bc+4p,
$$
which suffices for the Laplacian bound there. No general hypothesis $h\le B$ is needed. At fixed $(\beta,t)$ both transfer orders are common, the placement bounds in A §3.3 hold and the ordinary candidates have degree at least $r$, separate from $z'<r$.

The counting argument of A §3.4 therefore bounds the exceptional contributions by a fraction $9/B+(B+1)/(49B)<1/16$ of each grade modulo the ordinary contributions in the small region, or of each full grade in the large region. The use of at least $g$ linear insertions when $j\le a$ is harmless. The constructions use $N-j=i-j$ with no requirement that $N=n+1$.

## 4. The remaining inputs

Use the table and maps of F §5 with the following changes.
$$
\begin{array}{c|l|c|c|c|c}
 &\text{conditions}&p&R&\ell'=N-t& y\\\hline
 A&\ell\ge L&0&j+1&\ell+1& y\in I_R\\
 B&\ell<L,\ j\ge4L&L&j+1-p&\ell+p+1&y\in I_R\\
 C&\ell<L,\ j<4L,\ v=\max\alpha>a&8L&j+v-p&\ell+p&5L\le y\le6L
\end{array}
$$
Here $I_R=(L/4,5L/8]$ for $R\le2L$, and $I_R=(5L/8,L]$ otherwise. In Case C polarize one $V_v$ out of $W_\alpha$ and write $\widetilde\alpha=\alpha\setminus\{v\}$. In the other cases set $\widetilde\alpha=\alpha$. In all cases $L+1\le\ell'\le N$, using $j\le a$ and $N\ge a+1$. Write $r=i-t=\ell'$.

Take an integer threshold $u\in[i-D,i-g]$ for which $\widetilde\alpha$ contains none of $u+1,\ldots,u+g$. Lower each old level above $u$ by exactly $g$, writing the new profile as $\alpha'$, and put
$$
 \Delta=g\,\#\{z\in\widetilde\alpha:z>u\},\qquad
 x=R-y,\qquad X=x+\Delta .
$$
All shifted levels remain strictly above $u$ and are at most $a$. Undoing the shifts is unique. There are at most $2d/a$ old positions above $u$, since $u\ge i-D>a/2$. Thus $\Delta\le2gd/a\le .0066L$. Require $X\notin\alpha'$ and $X\ne y$, and put $\beta=\alpha'\sqcup\{X,y\}$.

Both newly formed levels lie in $(c,u]$. In A and B, $L<R\le i$, with the upper bound using $j\le a$. If $R\le2L$, then $x>3L/8$ and $X\le2L+\Delta$. If $R>2L$, then $x>L$ and $X<i-5L/8+\Delta$. In C,
$$
       i-9L<R<i-4L,\qquad
       x>i-15L>a/2,\qquad X<i-9L+\Delta,
$$
since $a<v\le i$, $g\le L/5120$ and $j<4L$.

At fixed $(\beta,t,u,X,\text{case})$ also fix **$v$ in C**. Then $\Delta=g\,\#\{z\in\beta:z>u\}$ fixes $x$. The low nonlinear count $q-k+p=N-\ell(\beta)-t$ is fixed as well. Given a candidate $y$, recover $j$ from $R=x+y$ and the appropriate table row, and $\ell$ from $\ell'$. Recover $k=j-\ell$, the original high profile $\alpha$ by removing $X,y$, reversing all shifts and restoring one $v$ in C, and finally $q$. This recovers the input and assignment.

In A and B all operations of F §5 apply. In B we have $k>3L$ and $k'=k-2L>L>q-k$, as required for Veronese transfer. The common order
$$
 r_0=\max(D+1,r-x)\le\min(y,r,i-x)
$$
satisfies $H<r_0$, $r_0\le L$. The labelled independence test uses $m\le P$, $H\le L/5120$ and $3(5L/4+P)+4L<M$.

In C insert the $p=8L$ quadratics from the separated $V_v$. Here $v-2p\ge16L>q-k$. Put
$$
              r_0=i+v-2p-t-x=y-k.
$$
This identity follows from $x+y=j+v-p$ and $t=i-\ell-p$, and it is common to the fixed group. We have $L<r_0\le6L$ since $k<4L$. Also $8L<r<9L$. The order-$r_0$ transfer $V_iV_k\to V_{i-r_0}V_y$ satisfies F (7) since $H\le L/5120$, the factor $1+H/(r_0-1)$ is at most $5/4$ and
$$
                  \tfrac32(6L+L/4+P)+\tfrac52(6L)< M .
$$
The common second transfer $V_{i-r_0}V_{v-2p}\to V_tV_x$ is injective. The totals agree, $i-r_0\ge t$ since $r_0\le r$, and $i-r_0\ge x$ since $t\ge v-2p$ by $v\le i$ and $r<2p$.

The old high positions immediately after forming $y$ and before shifting are the same multiset $\widetilde\alpha\sqcup\{y\}$ throughout the fixed group, obtained by deleting $X$ and reversing the shifts. Thus the averaging and joint injectivity argument of F §5 applies, including repeated old values of $y$. After the common transfer making $x$, transfer $g$ letters from each old position above $u$ into that receiver. Every donor ends strictly above $u$, and the receiver ends at most $u$, so each transfer is injective by the two-position strings. They commute for distinct donors and preserve all old equal-degree symmetries. No shifted levels collide with unshifted ones. These common maps preserve joint injectivity.

## 5. Number of groups

Each old degree in the relevant range excludes at most $g$ thresholds, so there are at least
$$
       D-g+1-2gd/a\ \ge\ D-3gd/a
$$
choices of $u$ using $d>2a$. At each threshold at least $3L/8-2-P$ possible values of $y$ remain, as in F §6.

For any contributing output $(\beta,t)$ there are at most $2PD$ groups from A and B together. In C there are at most $g$ choices for $v$ and at most $2d/a$ choices of $X$ in $\beta$, by $X>a/2$ there. Thus the fraction of the second target region used in this count is at most
$$
  \frac{(2P+2gd/a)D}{(D-3gd/a)(3L/8-2-P)}
     <\frac12 .
$$
Indeed $gd/a\le a/10000\le .0033L$, $D\ge .249L$, $P\le.05L$, and $L\ge5120\cdot640$. This proves the estimate by summing the dimensions over all assignments and using joint injectivity separately in each group. Adding the exceptional fraction from §3 and using the disjointness of the two target regions finishes the proof. $\square$

## 6. An alternative when the area below the second row is small

**Proposition.** Keep $1\le g\le s$, $d>2a+1$ and set $c=\lceil640d/a\rceil$. The following suffice for $\Delta T\ge\Delta S$, without a lower bound on $E$:
$$
          a\ge2^{24}B,\qquad h\le L/4,\qquad gd\le a^2/10000 .       \tag{3}
$$

Use the [linear second-row argument](../linear-second-row/Proof.md) (LS) to replace §3. Here $c\ge640$, $P\le L/20$, $L\ge2^{19}B$, so (2) and the two increment descriptions apply. We explain the adaptation because LS sums over different steps. For this proposition the two allocations in LS arrive at the **same** site count and cap.

* Use $n=a$, $N=i=b$, $\delta=0$, $D_0=s$ and $H=s-g$. Start with the source filtration of LS §2.1, taking high degrees before occupancy. Put $U=16B$, $V_*=1024U$, $J=V_*+s+3$. For $\max\alpha\le V_*$ retain the whole subspace through occupancy $J$ before separating higher occupancies. This gives LS (3) by projection away from linear brackets. LS §3.1 assigns these terms to $i$ sites of cap $n$, exactly the gain $\Delta T$ here. Its profiles have at most $J-1$ nonlinear positions, all of degrees between $3$ and $V_*+1$.
* The rest satisfies LS (4). Use the small region of LS §2.2 when $j<4L$ and $\max\alpha\le a$, reserving the actual subspace supported at fewer than $L$ nonlinear positions. The quotient is covered by §§4–5 above. Indeed for $j<4L$ and $\max\alpha\le a$ the quotient has leading grades with at least $L$ nonlinear positions when filtered by least linear count. At $j\ge4L$ or $\max\alpha>a$ no such reservation is made. This is precisely the input split in the table of §4.
* On the reserved subspace use the **least nonlinear count** and retain the actual grades for the ordinary map as in LS §§2.2, 3.2. The threshold for the ordinary operation is $\ell>U$ here. The marker has degree $j$ and $N-j$ singletons are created. The possible overlap with the first allocation is exactly the projection in LS (8). The full coefficient spaces with zero or one quadratic at counts at most $J+1$ are available by LS (6), since $J+1<L/30$ and $a-3(J+1)>c+4$. The lifts stay supported at counts at most $L$.
* Apply LS §§4–7 to the boundary projection and the remaining inputs with $\ell\le U$. The hypotheses there hold since $H\le B/2$, $\delta=0$, $P\le L/20$, $L\ge2^{19}B$. The levels added in LS §§3 and 5 are at most $\max(V_*+2,5L)<a$. In LS §6 the threshold $u$ lies between $i-4U$ and $i-2U<a$, since $g\le s$. The old levels already fit the cap and all levels increased by one stop at most at $u$. The separated old level, if any, decreases, and the two new high levels are below $5L$. Thus the change in cap preserves every placement, both tests in the harmonic quotient and the inverse counts. No step uses $h\le 2s$ once (2) provides the global cohomology bound.

As in LS §7 the dimensions on the small region add, taking complements to the projections of the ordinary images at the relevant profiles. The larger region uses only grades with more than $L$ nonlinear positions. Its comparison is unchanged by the sharper first source filtration, which can only remove inputs there. This proves (3). $\square$
