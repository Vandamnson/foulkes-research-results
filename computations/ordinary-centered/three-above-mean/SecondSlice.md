# The line calculation exactly at the size of the residual type

Use the notation and argument of [the binary-line calculation](../two-above-mean/LineSlice.md)
with
$$
 s=m+3=|\rho|,\qquad \rho=\nu-(1^m),\qquad
 q=\nu_1\ge5,\qquad k=\ell(\rho)\ge5,\qquad m\ge48,\qquad N=\sum_i(\nu_i-2)_+\ge15.
$$
Assume $\nu_m=1$ and that every nonzero positive shuffle at every
inner degree has final cut $t=m$ in the pure-site resolution.
We have $\delta=-3$, $r=2$ and $q\le s+2-k\le s-3$.

**Proposition.** The conclusions (10)–(11) and generation through
degree $s$ of [the occupied calculation](../mean-two/GeneralRow.md#5-why-the-relations-separate)
still hold, with the additional summands
$$
       \sum_{d=3}^{q-2} C_d\big(U_sG(s,c-d-1)-G(s,c-d)\big)                 \tag{1}
$$
at $c\ge s$, for genuine characters $C_d$. The $e_M$ in those
formulas are still the uncapped increments.

## 1. The sections

Follow [the line calculation §§1–2](../two-above-mean/LineSlice.md#1-the-projection),
first on the global sections complex. In the horizontal homology
at $M=s-j$ we have $M+c\ge s=|\rho|$ since $j\le c$. An
excluded site in the positive-site terms of (1) there requires
$M+c=s$, $v=0$, one site of degree $c+1$, and only singletons
elsewhere. Such terms lie in $\operatorname{Sym}^{c+1}X\otimes
\operatorname{Sym}^{M-1}X$, with no constituent of length $k$.
Thus the cap is again automatic.

Nonzero $e_M$ require $M\ge k+1$ by the rank of the centered
points. They also require
$$
                    M\le s-\left\lceil (k-1)/2\right\rceil .              \tag{2}
$$
In fact the positive-site terms at degree $s=|\rho|$ have at
least $2M-s$ singletons, which are symmetric and require a row
of that length. Use $\rho_1\le s-k+1$ and the positive-site kernel
description in the cited proof.

Consequently the repeated-root modules
$$
 B_{M,c}=G(J,c-J)U_{Mc-3-J},\qquad J=s-M,
$$
have $J\ge2$, $M\ge6$ and $Mc-3-J\ge0$ at $c\ge J$.
The proof there gives these modules in the quotient by the shear
kernels, with total degree $m-J=M-3\ge3$. Returning to the occupied
sections complex, this gives $P_s$ in degree zero, the $e_M B_M$
in degrees $M-3$, and nothing else, since the kernel subcomplex
has no positive degrees.

## 2. A second binary line

We now compare the occupied sections complex with the full complex
on the product of lines. At $c\le0$ the usual bounds apply since
$|\nu|=m+s<2s$. For $c\ge1$ let $l$ be the number of singletons,
$z$ the number of sites with first line cohomology, $u$ the shear
degree. The counting inequalities from
[the occupied calculation §2](../mean-two/GeneralRow.md#2-a-single-shuffle-and-the-small-degrees)
are
$$
              m+s\ge2s-l+cz+u,\qquad m\le c+s-l+u .
$$
Thus $z\le1$. At $z=1$ equality throughout forces one exceptional
site of degree $c+2$, $l=c+3+u$ singletons and
$n-u=m-c-1-u$ remaining doubles, where $n=m-c-1$.
In particular $c\le q-2$ by Pieri.

We calculate the differential along this row. For the calculation
enlarge the transverse alphabet to $X\oplus Y$, with $\dim Y=m$ and
$\dim X\ge m$. Every type in the row has height at most $m$ by
the equality case of the second inequality. We can therefore
extract $\det Y$ first and then take type $\rho$ on $X$.
Indeed a vertical strip of size $m$ in such a type must use every
row, recovering exactly $\nu$ from $\rho$.

To attain this vertical strip the exceptional site and each double
must use one $Y$ letter, the shear duals $u$ such letters and the
singletons exactly $c$ of them. Those $c$ contribute the trivial
binary factor $\bigwedge^c U_{c-1}$. Alternating the $Y$ letters
reverses the symmetry on the remaining doubles and on the shear
duals. Thus at $0\le u\le n$ the row is the $\rho$ part of
$$
 \operatorname{Sym}^{c+1}X\otimes
 \bigwedge^{n-u}(U_{c-2}\otimes X)
       \otimes\operatorname{Sym}^{u+3}(U_{c-1}\otimes X)
       \otimes\operatorname{Sym}^u U^*.                                    \tag{3}
$$
The differential differentiates a $Y$ in a regular double.
Indeed differentiating a singleton is zero in the occupied quotient,
differentiating the exceptional site reaches twist $-1$, and
the new shear dual must use $Y$. The remaining $X$ letter from
that double enters the symmetric singleton factor.
Concretely take the multilinear part in $m$ distinct $Y$ letters
and project with their alternating sum. Selecting a given double
moves its $Y$ label through the earlier double labels into the shear
list, giving the alternating coproduct sign. Permuting the shear
labels cancels the wedge sign, so adding a new one gives symmetric
multiplication. Thus the differential is the Koszul differential
for multiplication by a binary linear form on the $U_{c-2}$ factors,
up to nonzero normalizations of consecutive terms.

On the line of binary linear forms take the injection
$$
   (U_{c-2}\otimes X)\mathcal O(-1)
                    \longrightarrow (U_{c-1}\otimes X)\mathcal O .
$$
Its cokernel is $X\mathcal O(c-1)$ by binary evaluation at the root
of the form. This includes $c=1$ with zero left term.
Take the degree $n+3$ Koszul resolution of the symmetric algebra
of that cokernel, twist by $n$, tensor with $\operatorname{Sym}^{c+1}X$
and take type $\rho$. The resolved term vanishes since the transverse
product has at most two rows. The resulting complex is exact,
with terms (3) for $-3\le u\le n$ after replacing the last factor
by $\mathcal O(u)$.

Taking the cohomology of the individual terms gives (3) as the
sections row, and only columns $-3,-2$ can have first cohomology.
By acyclicity of the total complex the sections row is exact above
degree zero. Its kernel at zero is a quotient of the first line
cohomology in column $-2$. This last space vanishes for $c=1,2$,
since $U_{c-2}$ has dimension at most one while
$n+2=m-c+1>k$ at those twists. Here
$k=|\rho|-N\le m-12$.

Call the kernel at zero in (3) $C_c$. In the hypercohomology on
the product of lines this row therefore contributes only at total
degree one, with no possible differential since §1 has no sections
cohomology at degree two. In particular it gives a canonical
identification with the degree-one hypercohomology.
It is killed by multiplication by every symmetric multilinear binary
form since the exceptional site's line twist moves from $-2$ to $-1$.
All rows in §1 are unaffected, including their multiplications.

## 3. Koszul interaction

Apply the base-point-free Koszul argument over
$\mathcal R=\operatorname{Sym}U_s$ as in
[the occupied calculation §5](../mean-two/GeneralRow.md#5-why-the-relations-separate).
The signs separating the positive rows $e_M B_M$ apply unchanged
at $\delta=-3$. None can map to the $C$ row either.
In fact from column $-i$ of height $M-3$ a differential into
height one must land at column $-i+(M-3)$. By (9) of that calculation
the internal degree at its source is $J+i$ or $J+i+1$.
Thus the required twist at the target is at least
$$
                      J+M-3=s-3=m>q-2 ,
$$
while $C$ is killed by $U_s$ and supported only through $q-2$.

Consequently, besides the contributions giving (10)–(11) there,
we add just $\operatorname{Tor}_{i+2}C$ to $\operatorname{Tor}_i P_s$
at each $i\ge0$. As there, terms from height $\ge s$ cannot reach
the relevant positive columns of the Tor calculation, meaning the
terms in height $j>0$ and column $\le-j-1$. Their contributions
to generators at the bottom are in degrees at most $s$.
The extra generators from $C$ have degrees at most $q$. The extra
terms in the Hilbert expansion at degrees $\ge s$ are precisely
(1) by the second syzygy calculation for a module killed by $U_s$.
This proves the proposition. $\square$
