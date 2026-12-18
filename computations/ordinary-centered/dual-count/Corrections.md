# Exact correction terms with a small complementary alphabet

Work with one orientation $h_j[h_d]$, $j\ge2$, $d\ge1$, and a tail $\rho$ with $\ell(\rho)\le j-1$ and first part $w$. Assume $L=jd-|\rho|\ge w$ and set $k=w-d$. All series below are degreewise. Write
\[
 H=\sum_{l\ge0}h_l,\quad E=1/H,\quad H_{\le d}=\sum_{l=0}^d h_l,\quad
 H_{>d}=H-H_{\le d},\quad A_m= E h_m[H].
\]
The centered multiplicity is $[s_\rho]A_j$ as follows from Cauchy by splitting the permutation representation into its standard representation and the trivial line. The trivial line contributes the factor $H$. The capped multiplicity is
\[
 [s_{(L,\rho)}] h_j[h_d]=[s_\rho] E h_j[H_{\le d}].
\]
Indeed first-row Weyl extraction with that first variable set to one contributes the cross factor $E$, with its exponent fixed by total degree. Equivalently this is the highest-vector model at the start of [Height.md](Height.md).

If $k\le0$ the cap has no effect. Otherwise define the signs and alphabets by
\[
   P_i=\begin{cases} h_i& w\text{ odd},\\ e_i& w\text{ even},\end{cases}
   \qquad C_i(\nu)=[s_\nu] P_i[H_{\le k-1}].
\]
For $i\ge1$ let $\nu$ run through partitions in $(w^i)$, including the empty partition, and put
$\mu=(w-\nu_i,\ldots,w-\nu_1)$, padding $\nu$ to $i$ rows. Write $U_m(\rho/\mu)$ for the average of $s_{\rho/\mu}$ on the standard representation of $\mathfrak S_m$, with zero for $\mu\not\subseteq\rho$. Then the answer is
\[
 \boxed{\displaystyle
      U_j(\rho)+
      \sum_{i=1}^{\lfloor|\rho|/(d+1)\rfloor}(-1)^i
                 \sum_{\nu\subseteq(w^i)} C_i(\nu)\,
                                        U_{j-i}(\rho/\mu).}       \tag{18}
\]
The index is strictly below $j$. It need **not** be bounded by $\ell(\rho)$.

To verify (18), invert the outer generating series on the discarded alphabet $H_{>d}$. The unsigned term at $i$ is $[s_\rho] A_{j-i}e_i[H_{>d}]$. Only shapes $\mu\subseteq\rho$ with at most $i$ rows can occur in the second factor, by horizontal Pieri before antisymmetrization. To compute its multiplicity use Cauchy on $i$ sites, retaining degrees at least $d+1$ on every site and the sign character for their permutations. The multiplicity is precisely the dimension of this subspace in $\mathbf S_\mu\mathbb C^i$. Complementation in $(w^i)$ takes the Schur module to its dual twisted by $\det^w$. It exchanges each site degree $l$ with $w-l$, hence replaces the lower bound by the upper bound $k-1$. The selected permutation character changes from sign to $\operatorname{sgn}^{w+1}$. Applying Cauchy in reverse gives $C_i(\nu)$. The other factor contributes $U_{j-i}(\rho/\mu)$ by the Schur expansion of $A_{j-i}$ and the Littlewood–Richardson rule. This proves the identity. One may stop once $\sum_{t=1}^i \rho_t < i(d+1)$, since the prefix averages decrease.

At $k=1$, only the empty $\nu$ is possible and the even $w$ case also requires $i=1$. At $k=2$, for odd $w$ the list is the single rows of sizes $0$ through $i$. For even $w$ the list is the columns of lengths $i$ and $i-1$. All these coefficients equal one, by splitting off the scalar in $1+h_1$. Thus (18) is inexpensive for narrow excess even when many rows tie at the maximum. A zero part of $\mu$ can occur if $\nu_1=w$. This is why dropping all indices above $\ell(\rho)$ can give the wrong answer.

## Reproduction

[small.py](small.py) implements (18) by exact integers. The skew functions are Jacobi–Trudi determinants evaluated class by class, using
\[
                     (1-t)\prod_{\text{cycles }C}(1-t^{|C|})^{-1}
\]
as the generating series of complete symmetric functions on the standard representation. For $k>2$ the finite small coefficients are computed by direct enumeration of monomials of total degree below $k$, in $i$ variables, using symmetric or exterior powers and the Weyl alternant.

An independent monomial calculation for the original plethysm uses up to four letters and both parameters from two to six. In that grid the check includes every valid partition of length at most $\min(4,j)$ and width $w\le d+4$. The 1,836 comparisons include $\lambda=(12,9,9)$ at $j=6,d=5$ where the third correction index must be allowed despite the two-row tail. The additional sample calculations in [small.txt](small.txt) test numerical consequences of [Height.md](Height.md), with the source, unrestricted centered source, target and unsigned correction terms printed in that order. They are separate from the independent grid.


## An exact formula using minimum degrees instead of caps

Suppose now $w\ge d$, $q=w-d\ge0$, $L\ge w$. Complement $\rho$ in $(w^{j-1})$ to obtain $\zeta$. For each $m$ let $P_m^\chi$ denote $h_m$ if $\chi$ is trivial, $e_m$ for the sign choice. Take the parity choice $\chi=\operatorname{sgn}^w$. Then
\[
          [s_{(L,\rho)}]h_j[h_d]
            =[s_\zeta]\, E P_j^\chi[H_{\ge q}].                 \tag{26}
\]
Here $H_{\ge0}=H$ and $|\zeta|=jq+L-w$. Formula (26) gives an exact character. It does not require asserting that arbitrary intersections of ideals of the site lines equal their product in all degrees.

For a proof, in the unsigned $i$th correction of (18) use the split into $i$ and $j-1-i$ variables of the rectangular duality identity for $s_\rho$ on $j-1$ variables. For shapes $\mu,\delta$ in the two rectangles of width $w$, it gives
\[
                    c_{\mu,\delta}^{\rho}
                    =c_{\mu^\vee,\delta^\vee}^{\zeta}.
\]
Indeed expand on the disjoint alphabets by Littlewood–Richardson, invert each alphabet and multiply by the $w$th power of its determinant. Here $\mu^\vee=\nu$ as in (18). The second shape $\delta$ comes from the standard representation on $j-i$ sites of rank $j-i-1$. Complementing it replaces the trivial character multiplicity by the $\chi$ multiplicity for $\delta^\vee$, since the determinant of that representation is sign. These multiplicities are the Schur coefficients of $E P_{j-i}^{\chi}[H]$ by splitting off the trivial line. Conversely any contributing label in the latter series has at most $j-i-1$ rows, and any label contributing to $\zeta$ has width at most $w$. The argument includes $i=0$ and rank zero.

Thus the $i$th term before its sign is the $\zeta$ coefficient of
\[
        E P_{j-i}^\chi[H]\ P_i^{\chi\cdot\operatorname{sgn}}[H_{<q}].
\]
For $i=j$ the same expression has zero coefficient, since in $j-1$ variables its maximum degree is $j(q-1)+j-1<|\zeta|$ for $q>0$. At $q=0$ the discarded alphabet is empty. For clarity one may use the full $i=0,\ldots,j-1$ sum in (18), since the degree-truncated terms vanish separately. Summing the signed terms now proves (26) by inversion of the symmetric or exterior series.

## Why the upper bound in Complement needs the cap

Let $a\ge4$ be even, $b=a+1$, $W=a+2$ and $\lambda=(W^{a-1},2)$. Then
\[
                    S=T=1,\qquad
         I_a((W^{a-2},2))=\#\{\text{partitions of $a$ with all parts at least two}\}>1 .
\]
Indeed for (26) the source has $\zeta=(a)$ and minimum degree one. The target has $\zeta=(W,a)$ and minimum degree two. In both cases the total degree is the minimum possible, so $E$ contributes only its constant. The source reduces to $h_a[h_1]$ and the target uses the even label $(a+2,a)$ in $h_{a+1}[h_2]$, of multiplicity one by Section 2 of [Complement.md](Complement.md). Dropping the source cap, rectangular duality gives the invariant dimension in $\operatorname{Sym}^a V_a$ with $V_a$ the standard representation. The invariant ring on the sum-zero hyperplane is a polynomial ring on elementary symmetric functions of degrees two through $a$, by the fundamental theorem of symmetric polynomials and averaging. The two partitions $(a)$ and $(a-2,2)$ already give strict inequality.

Consequently a proof by surjection onto the unrestricted centered source cannot work on this infinite family. The ordinary comparison holds with equality. This is an obstruction only to that stronger step.

[near.py](near.py) computes (26) by direct weight enumeration with minimum degrees, the Weyl alternant and $E$. It checks both orientations against (18) for 287 shapes with at most three complementary rows, and tests the upper bound of Section 1 of Complement by dropping the last line. The two enumeration grids in the present folder need not be disjoint. The saved output [near.txt](near.txt) also checks the displayed tie for even $a$ through 16.


## A short adjacent lift and its limit

Here is a check from the other choice of complement, using the first row as width. It is subsumed by the range of the older adjacent bottom-row drafts. Let $b=a+1$, $a\ge2$, $\lambda_a\ge a$, $L=\lambda_1$, and $m=L-b$. Complement the full partition in $(L^a)$ to obtain $\eta$, of width at most $m+1$. Complementation in $(L^b)$ then gives $(L,\eta)$. The common degrees in the two slot models become $m,m+1$ respectively, with permutation character $\chi=\operatorname{sgn}^L$.

Take a highest polynomial $f$ of type $\eta$ homogeneous of degree $m$ in each of $a$ sites and transforming by $\chi$. Start on $b$ sites with $f(x_1-x_b,\ldots,x_a-x_b)$ and sum its translates with the character signs over coset representatives swapping $b$ with each site, including the identity. This is translation invariant, transforms by $\chi$ and has type $\eta$. At the base site the degree is at most $\eta_1$ by horizontal Pieri, at the others it is at most $m$. Hence the sum can be homogenized to common degree $m+1$ and gives the required highest type $(L,\eta)$ since $b(m+1)-am=L$.

Set $x_b=0$ and keep degree $m$ at each remaining site. In a summand with base site $i\ne b$, every input other than $i$ must contribute its full degree from $x_j$ for $j\ne i,b$. Thus the shift by $-x_i$ is unused there, and position $i$ in $f$ has input $-x_i$. The answer is $(1+a(-1)^{m+L})f$, nonzero for $f\ne0$. This proves injectivity in this range. The construction by itself gives no justification for the degree bound at the base site when $\lambda_a<a$.

