# Separation with excess one below the cutoff

Local draft for review. Use S for [the cap separation paper](../cap-separation/Separation.md), F for [the four-position test](../next-derivative/Four.md), and P for [the paired derivative lemma](Powers.md).

## 1. The extra degree on four independent arguments

For $N\ge8$, F Section 1 holds through degree $2N+2$ if the polynomial is symmetric in the four independent positions. We justify the change.

First, P Section 1 extends to $C=N+2$ on $s\ge4$ centered positions. Here is the detailed variant. Assume all graph evaluations with valences below $N$ vanish. Successively for $b=N,N+1,N+2$ assume all those with maximum below $b$ vanish. Take $b$ spokes from a fixed position $i$ and $C-b\le2$ edges among the other positions. Impose valences at most $N-1$ away from $i$. The endpoint change in P Section 1 again makes the evaluation independent of the spoke endpoints. The correction has maximum at most $b-1$. The total capacity away from $i$ is at least $3(N-1)-4>b$, so the allowed assignments are connected as there.

For any directions one can assign the spokes with at most $N-3$ per endpoint, since $3(N-3)\ge N+2$. Thus the same spoke assignment works with all off-edges simultaneously. The evaluations give a symmetric $b$-linear form of the spoke directions with values in symmetric $(C-b)$-linear forms of variations fixing $i$. Indeed the triangle relations in each off-edge follow using this common assignment. Extend the latter forms to all centered variations. Evaluating the first group at $v_i$ and the second group on the tuple, then dividing by $b!(C-b)!$, gives a polynomial in $J_i^b$ matching all these evaluations. Subtract such a term for each $i$.

This takes care of every graph of maximum $b$ with no second vertex of valence at least $N$. For two vertices of valence at least $N$, they share at least $N-2$ edges and the total valence elsewhere is at most four. Split a shared edge through a third vertex. In each summand one large valence drops by one and the third remains at most five. Induction on the sum of the excesses over $N-1$ now kills the remaining graphs with maximum $b$, since the maximum never increases. This completes the three subtractions and proves the extension.

For F Section 1, use the lowest degree $b\ge N$ in $v=-\sum_i u_i$. The coefficient on the centered quartet has degree $C\le N+2$ and is positive and symmetric. It vanishes on the restricted graphs because the remaining capacity is at least
\[
                    4(N-1)-2(2N+2-b)\ \ge\ b .
\]
Thus it is high by the extended graph lemma and P Section 1. The four powers are direct in this degree by S Section 4.1. On setting any one site to zero the remaining three powers are still direct since $2(N+2)\le3N-2$. Consequently each high summand vanishes separately when any other position is zero, and is symmetric in the other three positions by uniqueness. In independent coordinates consisting of its high position and two more, the summand can only have degrees $(N,1,1)$. Its symmetric bilinear factor in the latter positions vanishes when their sum equals the negative of the high position. The quadratic part after substituting one as minus the other minus the high position shows that the diagonal bilinear value is zero. Polarization gives zero. This contradicts the nonzero lowest coefficient, as required.

## 2. The last possible error in the two-site test

Use the notation of F Section 2. Let $p\ge11$, $N\ge8$, $L=p+N+E$, $E=N-1$, and suppose
\[
                            2(N+E-p+6)\le3N-2 .                   \tag{S}
\]
Take coefficient spaces in the restriction kernels on $p$ sites detected modulo $\mathcal D_{p-2}$. Put $r=p-2$ for the final two-site test. In the lowest degree $q=N$ we may need to discard a subspace of the coefficient space with character bounded by
\[
                       s_{(r-1,N)}h_2                             \tag{J}
\]
when $r-1\ge N$. If $r-1<N$ there is no discard. With that possible exception the spaces separate simultaneously modulo $\mathcal D_{p+1}$ as in F. The factor $h_N$ on the distinguished position is applied **after** this bound.

To prove it use the polynomial $T$ of S (7) with $k$ free positions and $R=p-k$ fixed positions $z$. First show vanishing modulo $\mathcal D_R$ through $z$ degree $R+E-1=R+N-2$. A distinguished $z$ site needs $R+N-1$, so at the lowest surviving degree the independent $u$ positions carry one high term and the sum of those positions also has degree at least $N$ in its coordinate ideal, as in F. For $k=4$ the total $u$ degree is at most $2N+2$ since $z$ degree is at least $R+1$. The polynomial is symmetric in $u$, so Section 1 suffices.

For $k=3$ first discard $z$ degrees $R+1,R+2$ by moving either of two singleton positions to the free group, as in F. Both degrees are at most $2R-3$ and moving a singleton lowers the cutoff by one. Degrees $R+3$ and above leave total $u$ degree at most $2N-1$, covered by S Sections 4.1–4.2. For $k=2$ the same intersection argument through $2R-3$ and condition (S) in higher degrees apply exactly as in F.

Now keep $k=2$ and consider just the next $z$ degree $r+N-1$. The total $u$ degree is $N+2$. Except on the $z$ profile $(N,1^{r-1})$ the argument by powers still applies since $2(N+2)\le3N-2$. The exceptional $z$ part, symmetric over the sites, has ambient character $h_{r-1}h_N$. Its quotient by the partial ideal is the cokernel of one transfer $V_r\otimes V_{N-1}\to V_{r-1}\otimes V_N$. Indeed only the high position can carry the multiplier, and the other donor slots polarize at the singletons. The cokernel is exactly $s_{(r-1,N)}$ when $N\le r-1$, and zero otherwise.

Substitute $u_1=t$, $u_2=-t-\sum z_i-y$. The $y$ degree $N$ coefficient is the lowest distinguished coefficient evaluated on the centered $p$ sites. It is a polynomial of degree at most two in $t$ modulo $\mathcal D_r$ by the shortened cutoff. Its quadratic part uses only the exceptional $z$ profile, since its $z$ degree is exactly $r+N-1$ and substitution cannot lower this degree. If the quadratic part is zero, the affine symmetry and positivity argument of F forces the whole coefficient to vanish. Thus the subspace of detected coefficients whose reductions obey these constraints injects by their quadratic parts into (J). All constraints are on the $p$-site coefficient alone, with the variable $y$ external. For a tensor-valued coefficient take its individual $y$ coefficients. Discard this subspace by choosing a complement. A relation would now have to start in distinguished degree at least $N+1$, where F Section 2 applies with excess $E-1$ and a larger cutoff. This proves the claim.

## 3. Application to the later allocations

For $L=3a$, $a\ge11$, $2\le j\le a-3$, set
\[
            p=a+j,\quad c=\lceil j/2\rceil,\quad N=a+1-c,\qquad
            E=a-1-j+c .
\]
Here $N\ge8$ and $p-E=1+2j-c\ge4$, with equality at $j=2$. Both S Sections 3 and 5 allow this endpoint. Condition (S) holds since $N+E-p+6=a-2j+6$ and $3N-2-2(a-2j+6)=a-11+4j-3c\ge0$. The coefficient spaces $Z_{p,L-p-q}$ for $q\ge N$ are all detected by S Section 3. If $j$ is even then $E=N-2$ and F suffices. If $j$ is odd then $E=N-1$ and Section 2 applies. The only affected coefficient space is at $q=N$, which is below the charged range $q\ge a+1$. At this position only copies from
\[
                        s_{(p-1,2)}P_{N-2}
\]
are used by S Section 6. They have first part at least $p-1=r+1$. The only possible type of this width or larger in (J) is $(p-1,N)$, once by Pieri, since both added boxes must be in its first row.

In the odd case $c\ge2$. Within the free algebra profile decomposition in S Section 6 there is an unused copy of $(p-1,N)$. Choose a profile of $N-2$ consisting entirely of twos if that degree is even, or three threes followed by twos if it is odd and at least nine. Equal two largest parts exclude every original allocation, whose first gap is at least $c-1$, and every repair, whose first two parts are strictly decreasing. For $N-2=7$ use $(3,2,2)$. Here $N=9$ implies $c\ge3$, so gap one is too small for an original allocation. A repair requires its second part strictly above a part of size at least two. These cases exhaust $N\ge8$. Each chosen profile contains the one-row summand $h_{N-2}$ by multiplication on a single letter. Its product with $s_{(p-1,2)}$ contains $(p-1,N)$. Thus losing at most one such coefficient copy still leaves every requested multiplicity. This is a comparison of characters, with complements chosen before symmetrizing over the extra site.

For clarity, the allocation in S Sections 6.1–6.2 now uses $s=a-2$. The bound becomes $B\le E-1\le u-2$. In the four specified choices of intermediate shape the second part ranges from $B$ to $B+2\le u<q$, while $z\le g<B$ and $q\ge u+2$. All interlacings used there hold. The exceptional reservation for $j=2$ uses $a=p-2$ as before. The rectangle repair has second part $j+v\le p-1$ since $u=a-v\ge8$, and its residual profile size is still $s+2-2j$. Its gap conditions depend only on $j,t,v$. Consequently the S (10) allocation is available even after the discard.
