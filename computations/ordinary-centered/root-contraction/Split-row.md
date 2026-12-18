# Splitting a row into four sites

Local research draft, independent review pending. This continues [Generators.md](Generators.md). We give a direct construction in a **projected** target space. It avoids estimating the difference of two large target characters.

**Proposed theorem.** Suppose $a\le b$ and $\lambda=(A,B,4^p,3^s,2^t,1^r)\vdash ab$ has exactly $a$ rows with $p\ge1$. Then the ordinary Foulkes comparison holds if $t\ge40$. Together with [Generators.md](Generators.md), the remaining row counts at third part four satisfy
\[
        r\le2,\qquad t\le39,\qquad -3\le p-t-r\le1.
\]
In particular $p\le42$. The number $s$ of threes remains unrestricted. The later [Width-four.md](Width-four.md) treats the remaining cases.

We may assume
\[
        r\le2,\qquad -3\le p-t-r\le1,\qquad t\ge40.
\]
Set $w=p-1$, $M=a-2-w=s+t+r+1$, $\nu=(4^p,3^s,2^t,1^r)$. Thus $a=M+p+1$, $p\ge t-3$ and $p\le M$. Write $U_j=\mathrm{Sym}^j\mathbb C^2$ and $G(i,j)=\mathrm{Sym}^j U_i$.

## 1. A small upper bound

By [Generators.md, Section 2](Generators.md) it suffices to dominate the binary space
\[
  \mathcal B=[\,\beta\,]\bigwedge^a\mathrm{Sym}^2(V\oplus Z),
  \qquad \beta=(3^r,2^t,1^s),\quad V=U_1,\quad \dim Z=\ell(\beta)
\]
by $P_{a+1,a}$, the image on retaining positive transverse degree at every site. Each weight in $\mathcal B$ has parity $|\nu|$ and absolute value at most
\[
                    2a-|\beta|=a+2+p-t-2r\le a+3.
\]
Moreover **each irreducible has multiplicity at most 24**. Indeed, the exterior identity there gives multiplicity one for each shape $\rho$ before restriction. Its Durfee size is at most two and the two column lengths sum to $a+1$. There are at most three choices for $\rho'_1$, since $\beta'_1\le\rho'_1\le\beta'_1+2$, and this determines $\rho$ by the arm and leg formula.

For a fixed $\rho$, the two horizontal strips used in restriction give independent intervals for the intermediate row lengths $\gamma_i$, as in Section 3 of that draft. The binary character is therefore a tensor product of strings $U_{d_i}$ with $d_i$ the differences between upper and lower endpoints. Indeed the enumerator is a product of intervals with step two in the binary weight, and it is centered by exchange of the two binary letters. For $i=2$ the interval length difference is at most $\beta_1-\rho_3$, and the sum for $i\ge3$ is at most $\sum_{i\ge3}(\rho_i-\rho_{i+1})=\rho_3$. Thus $\sum_{i\ge2}d_i\le3$. By Clebsch–Gordan the multiplicity of any fixed type in the product is at most $\prod_{i\ge2}(d_i+1)\le8$. This proves the bound.

## 2. The determinant product

Use $a+1$ sites of degree $a$ in $a$ letters with two binary coordinates at each site. Write $u_i$ for the binary vector and $[i,j]$ for its bracket with $u_j$. Choose one transverse row of length four to be split, namely the first transverse row. For each other transverse row of length $j$ use one site in a group $C_j$. Thus the four groups $C_4,C_3,C_2,C_1$ have sizes $w,s,t,r$. Use four more sites $R_1,\ldots,R_4$. For $k=1,2,3,4$ form the initial-row determinant $D_k$ on the ordered columns
\[
              C_4,C_3,\ldots,C_k,\quad
              R_1,\ldots,\widehat R_k,\ldots,R_4 .
\]
The height is $2+\nu'_k$. The product $\prod_k D_k$ has transverse highest type $\nu$ and is invariant under the shears. Each $C_j$ site has degree $j$ and each $R_i$ site has degree three.

We describe the binary factors before symmetrizing. Fix a linear form $L$ on the binary plane and let $z_L$ be defined by $[u,z_L]=L(u)$. For the group $C_4$ put
\[
                F(u)=\prod_{x\in C_4}[u,u_x].
\]
Include the following factors.
* On $C_2$ take $\prod_{y\in C_2}F(u_y)$ times any $g\in G(M,t)$, realized as a symmetric polynomial in the $t$ points of degree $M$ each.
* On $C_1$ take
\[
   \Delta(C_1)\prod_{y\in C_1}
        \left(\partial_{z_L}F(u_y)\ L(u_y)^{a-w-r+1}\right),
\]
where the derivative is in the argument of $F$ and $\Delta$ is the product of pair brackets in the chosen order. This has degree $a-1$ at each such site.
* On $C_4$ the remaining degree is $E_4=a-4-t-r=p+s-2$. Fill it with the symmetric polynomial $B_{w,E_4}$ defined below.
* On the ordered group $C_3,R_4$ take the alternating polynomial
\[
        \Phi=\Delta(C_3,R_4) B_{s+1,E_3}(C_3,R_4),
                       \qquad E_3=a-3-s .
\]
On $R_1,R_2,R_3$ take $L(u_i)^{a-3}$ at each site.

Here $B_{n,E}$ is a symmetric polynomial of degree $E$ at each of $n$ points. For $n\ge2$ let $I_n$ be the sum over orderings of the product of **squared** brackets along a cycle through the points, including the closing edge. This has degree four per point also at $n=2$, where the edge is used twice. Set
\[
       B_{n,E}= I_n^{\lfloor E/4\rfloor}\prod_i L(u_i)^{E\bmod 4},
       \qquad B_{1,E}(u)=L(u)^E .
\]
For distinct generic real directions $I_n$ is positive. It remains positive when two directions are each repeated twice among otherwise distinct points, provided there is a cyclic ordering with no equal neighbors. Such an ordering exists here on $C_4$ by alternating the two repeated pairs before appending the remaining points.

Multiply the determinants by all the binary factors and symmetrize in the $a+1$ sites. All site degrees are $a$. The dependence on $L$ is homogeneous of degree
\[
 \begin{split}
 J={}&3(a-3)+w(E_4\bmod4)+r(a-w-r+2)+J_3,\\
 J_3={}&
 \begin{cases}(s+1)(E_3\bmod4),&s\ge1,\\
                 a-3,&s=0 .
 \end{cases}
 \end{split}                                                    \tag{1}
\]
By polarization this yields an equivariant map out of $U_J\otimes G(M,t)$. We next prove that even its image after projection is injective.

## 3. Extracting a coefficient

Label the output sites in groups of the same sizes as above. Take the transverse coefficient which at each unsplit row of length $j$ uses its transverse letter to the power $j$ at its assigned output site, and at the four remaining output sites uses the split letter once each. It lies in the retained projection.

Specialize the **output** binary vectors as follows. In the group for fourth powers take two copies each of two generic independent vectors $x,y$, with all remaining directions distinct and generic. Include $r$ specified simple roots $v_i$ among those remaining directions, possible since $w\ge4+r$. At the output sites for the unsplit singletons take these $v_i$. At the four split sites take $x,x,y,y$. Leave the output sites for squares and cubes free. The family of specializations is invariant under the binary special linear group.

Examine any surviving summand in the symmetrization.

1. The sites bearing fourth powers must be $C_4$, since only those occur in four determinants. The polynomial $F$ is consequently fixed.
2. A $C_2$ site cannot carry a cube and cannot be assigned to a singleton or split site by the factor $F$. It follows that all square sites are exactly $C_2$. Thus $g$ factors out with its independent output variables.
3. A $C_1$ site must carry a single letter. It cannot be at a split site because $\partial_{z_L}F$ vanishes at the double roots $x,y$. It follows that the unsplit singletons are exactly $C_1$. At the simple roots the derivatives are nonzero for generic $L$.
4. A cube uses the first three determinants, since its transverse row occurs in precisely these. The only remaining sites in all three are the $s+1$ sites of $C_3,R_4$. The $s$ cube sites come from this block. Permuting the block changes the determinant product and $\Phi$ by the same sign, so we may assume the remaining site is $R_4$. Similarly the $C_j$ permutations give equal contributions because their sign in the determinant product is compensated at odd $j$.

With this assignment, in each determinant all the unsplit transverse choices are forced. Removing the assigned rows and columns leaves a three-by-three determinant on the three indicated $R$ sites, with rows the two binary coordinates and a formal split coordinate. The product of the signs incurred in these removals is fixed, independent of the assignment of the four split sites. Indeed the internal order of each $C_j$ can be fixed as above and the unsplit columns all precede the $R$ columns.

The coefficient of the four distinct split coordinates in the product of the four three-by-three minors of a three-by-four matrix is symmetric in its four columns. An adjacent swap interchanges the two corresponding deleted-column minors and negates each of the other two. At $(x,x,y,y)$ the coefficient is $4[x,y]^4$, as seen by using $x=(1,0)$ and $y=(0,1)$ and expanding. Thus, up to fixed nonzero constants and the factors on $C_1,C_2,C_4$, the resulting binary coefficient is
\[
 [x,y]^4\left(
       \Phi(C_3,x)L(x)^{a-3}L(y)^{2(a-3)}
      +\Phi(C_3,y)L(y)^{a-3}L(x)^{2(a-3)}
            \right).                                          \tag{2}
\]
For $s=0$ the two terms agree. Otherwise one may specialize a cube direction to $y$, leaving the others generic. This kills the second term while the first is nonzero for generic $L$. All other required factors are nonzero on a common open set by the choices above.

For precision about rank, after this coefficient extraction and specialization the output equals
\[
            \Big(\prod_{y'\in C_2}F(u_{y'})\Big)
                      \,g(C_2)\,\Psi_L
\]
up to a nonzero scalar. Here $\Psi_L$ uses no square-site variables. The map from $U_J$ to functions of the remaining vectors given by $\Psi_L$ is equivariant and nonzero by (2), hence injective by irreducibility. The square-site variables are independent, and the common multiplier is a nonzero polynomial on the parameter space, so multiplication by it is injective. This proves the promised inclusion
\[
                         P_{a+1,a}\succeq U_J\,G(M,t).          \tag{3}
\]

## 4. Paying for the obstruction

We show that (3) contains each required type $U_\omega$ with multiplicity at least 24. We may assume $0\le\omega\le a+3$ and $\omega\equiv|\nu|\pmod2$. Put $v=J-\omega$. The central sign in (3), or the total binary degree $a(a+1)-|\nu|$, gives $v\equiv tM\pmod2$. The bounds needed are
\[
                      2M+t\ \le\ v\ \le\ 13M .
\]
For the lower bound, $J\ge3(a-3)$ gives $v\ge2a-12=2M+2p-10\ge2M+t$. For the upper bound, $w+s+1=p+s\le M$, $r(a-w-r+2)\le2M+4$ and $a\le2M+1$. Even allowing an extra $a-3$ for $s=0$, (1) gives $J\le4(a-3)+3M+2M+4\le13M$.

In the binary polynomial algebra $\mathrm{Sym}(U_M)$, degree four contains at least $\lfloor M/6\rfloor$ independent invariants. Indeed by Hermite reciprocity the character equals $\mathrm{Sym}^M U_4$. In the Gaussian product the central first difference is the coefficient of $x^{2M}$ in
\[
 \frac{(1-x^{M+1})(1-x^{M+2})(1-x^{M+3})(1-x^{M+4})}
                 {(1-x^2)(1-x^3)(1-x^4)} .
\]
It equals the number of solutions of $2i+3j=M$. To verify this last identity let $P(n)$ count solutions using $2,3,4$, zero for $n<0$. The coefficient is $P(2M)-\sum_{l=1}^4P(M-l)$. In $P(2M)$ the coefficient of three must be even, so the generating function in $M$ of the difference is
\[
 \frac1{(1-y)(1-y^2)(1-y^3)}
   -\frac{y+y^2+y^3+y^4}{(1-y^2)(1-y^3)(1-y^4)}
       =\frac1{(1-y^2)(1-y^3)} .
\]
The solution count is at least $\lfloor M/6\rfloor\ge6$. Products of five elements of this invariant space span at least $5(6-1)+1=26$ independent invariants in degree 20. For a proof choose six polynomials with distinct increasing leading monomials in a monomial order. Starting with five copies of the first, replace one factor at a time by the next until reaching five copies of the last. Each replacement strictly increases the leading monomial.

It remains to produce a single highest vector of weight $v$ in degree $t-20$. Put $c=3$ for odd $t$ and $c=4$ for even $t$, and $n=(t-20-c)/2\ge8$. In $\mathrm{Sym}^c U_M$ both weights
\[
                       cM-2D,\qquad D=M,M-1
\]
occur. Up to deficit $M$ the first differences of the Gaussian are counted by partitions with parts $2,\ldots,c$, and both deficits are sums of twos and threes. Choose the one weight $z$ making $v-z\equiv2nM\pmod4$, possible by parity. We have $M\le z\le2M+2$. Products of $n$ quadratic highest vectors give all weights
\[
       2nM-4i,\qquad 0\le i\le n\lfloor M/2\rfloor,
\]
by the symmetric square decomposition and the domain property. The least is at most $2n$ and the largest is at least $16M$. Since $v-z\ge t-2\ge2n$ and $v-z\le13M$, this produces $v-z$ and hence $v$ after multiplying by the chosen degree-$c$ vector.

Finally multiply by the 26 independent invariants of degree 20. This proves that $G(M,t)$ contains at least 26 copies of $U_v$. Each gives $U_\omega$ in $U_J U_v$ by Clebsch–Gordan, proving the claim. Together with Section 1 and the generator comparison, this proves the stated result subject to independent review of the arguments.

## 5. Independent checks of the coefficient

[split.py](split.py) evaluates the coefficient over placements of the sites in six small examples. It factors out permutations of the forced fourth powers and their binary factor. It expands the remaining determinant cofactors on labelled positions, with the assignment of the split coordinates summed over $4!$ possibilities. The result agrees in absolute value with (2) times the indicated factors and ordering counts. The sign convention for the ordering of the fixed unsplit columns only affects an overall sign. The examples use small $t$ to make the sums practical, separately from the analytic bound $t\ge40$.

The same script checks the integer bounds for 8,505 choices in the claimed range and, at four choices, compares the exterior branching obstruction directly with the Gaussian multiplicities at $J-\omega$. These are consistency tests of the argument. See [split.txt](split.txt).
