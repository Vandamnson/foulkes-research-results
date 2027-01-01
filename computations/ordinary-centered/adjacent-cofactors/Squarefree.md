# Four distinct omissions

Keep the notation of [the square calculation](MarkedSquare.md).
Suppose $p_j^2F=0$ for every $j$, $BF=0$ and $q\ge4$.
We give a direct proof of $F=0$ for $n\ge5$, in either parity.
Use the signed minors of [the cubic calculation](Cubic.md).
For $S\subset[n]$ write
$$
             H_S=\prod_{j\in S}p_j F,\qquad Z_S=D_{u,[n]-S}H_S.
$$
Here the product denotes application of the product of the differential operators to $F$.

## 1. The three-slot relations

For $|S|=3$ the [path calculation](MarkedSquare.md#2-a-path-with-three-edges)
gives
$$
 E_{ij}H_S=0,\qquad E_{ui}E_{uj}Z_S=0\qquad(i\ne j\in S).
$$
These hold also for a zero $H_S$. Commuting $E_{ji}$ into the
second equation gives $E_{ui}^2 Z_S=0$ since $E_{ji} Z_S=0$.
The degree at $i$ exceeds the degree at $u$ by one. Hence the
two-slot strings give $E_{iu} Z_S=0$.

For $|S|=4$ we still have
$$
              E_{ij}H_S=0,\qquad E_{iu}Z_S=0\qquad(i\ne j\in S).       \tag{1}
$$
For the first equality choose $s\in S-\{i,j\}$ and apply $p_s$
to the three-slot equality. For the second apply $p_s$ to
$E_{iu}Z_{S-s}=0$. The commutator replaces the $i$ column of
$p_s$ by a $u$ column. It must differentiate a transfer from $s$,
since all other donors already occur in this minor. This yields a
factor $p_i$ up to sign, which kills $H_{S-s}$.

## 2. A fourth edge

Fix five distinct slots $p,q',r,s,a$. Write $J$ for the remaining
$n-5$ slots and abbreviate
$$
 R_{p q' r s}^{a}=D_{u,J}H_{\{p,q',r,s\}},\qquad
 X_{ps}^{a}=E_{up}E_{uq'}E_{us}R_{p q' r s}^{a}.
$$
In $X$ the two indices $q',r$ are held fixed. We claim
$$
                         X_{ps}^{a}+X_{pa}^{s}=0.                    \tag{2}
$$
Apply $[u,p][u,q'][r,a][r,s]$ to $BF=0$. The first two factors
kill every swapped term as in the path calculation. In the unswapped
term the last two determinants each supply one $u$-derivative.
For $[r,a]$ the donor is $r$ or $a$, giving respectively
$p_a$ or $-p_r$ after choosing a common sign for this bracket.
Indeed order the other columns increasingly and put $u$ first,
then sort after replacing $u$ by the donor. The omitted-index signs
of the two sorted determinants differ by a further minus sign.
Use the same convention on $[r,s]$. Using $r$ twice is impossible,
and avoiding it in both choices gives $p_r^2$. The two remaining
choices have the same sign and give (2).

The quantity $X_{ps}^{a}$ is symmetric in the displayed lower indices.
Applying (2) with the three permutations cycling $p,s,a$ therefore
gives $X_{ps}^{a}=0$.

## 3. The width contradiction

Take $S=\{p,q',r,s\}$, $a\notin S$ and $R=R_{p q' r s}^{a}$.
All transfers between distinct indices in $S$ kill $R$ by (1).
Section 2 gives
$$
               E_{ui}E_{uj}E_{uk}R=0\qquad(i,j,k\text{ distinct in } S).
$$
Commuting $E_{ji}$ and then $E_{ki}$ through this equation gives
$E_{ui}^3 R=0$. Put $d=n-4$. The degrees at $u,i$ in $R$ are
$d-1,d+1$. On a two-slot string with difference two, vanishing of
the third transfer into the smaller slot forces the opposite transfer
to vanish. Thus $E_{iu}R=0$. Because $Z_S=E_{ua}R$, equation (1)
now gives
$$
                 0=E_{iu}Z_S=E_{ia}R=D_{u,J} E_{ia}H_S .
$$
There are $d-1$ donors in $J$, all of degree $d$, so these
transfers cancel by strict injectivity. Hence $E_{ia} H_S=0$ for
every $a\notin S$.

If $F\ne0$, the adjoint-minor argument of the path calculation
works for four steps since $q\ge4$, giving a nonzero $H_S$.
For any $i\in S$ all transfers into $i$ kill this vector.
The first-slot rule at $i$ and matrix Cauchy now give
$\mu_1-4=d+1$, or $\mu_1=n+1$. This contradicts
$n^2=|\mu|\le(n-1)(n+1)$. $\square$
