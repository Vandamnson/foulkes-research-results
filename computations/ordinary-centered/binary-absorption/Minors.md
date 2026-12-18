# Absorbing auxiliary factors by polynomial multiplication

Let $V$ have dimension $s$ and character alphabet $Y$. Write $h_j$ and $e_j$ for the characters of $\operatorname{Sym}^j V$ and $\bigwedge^j V$. Introduce an integer grading $u$ and the symmetric algebra
\[
 \mathcal A=\operatorname{Sym}\left(
    \bigoplus_{i\ge1}u^i V
       \ \oplus\ \bigoplus_{\substack{j\ge2\\i\ge0}}u^i\operatorname{Sym}^j V
                                    \right).
\]
The notation also denotes its character. We fix total $V$-degree $p$ and extract shape $\nu\vdash p$, $\ell(\nu)=s$. All auxiliary factors are tensor factors alongside $\mathcal A$. The output may be a direct sum of several copies of $\mathcal A$, at possibly different integer grades. All the maps below are $GL(V)$-equivariant in characteristic zero.

## 1. Symmetric inputs

To absorb $h_j$ for $j\ge1$, shift every copy of the generator $\operatorname{Sym}^j V$ up by one in the $u$-grading, leaving other generator types unchanged. Put the input into the newly vacated first copy, at grade one for $j=1$ and zero otherwise. This is an injection because the polynomial variables of that first copy are disjoint from the shifted variables. The increase in grade is at most $p+1$, even if there are additional inputs. The number of outputs is one. The shift need not be constant on a homogeneous component. It gives an injection into the direct sum of the allowed grades since the whole map is injective before separating grades.

## 2. Exterior inputs

Take the first $s$ copies of the generator $V$, at grades $1,\ldots,s$. There is an injective map of free $\mathcal A$-modules
\[
          \mathcal A\otimes V\longrightarrow \mathcal A^{\oplus s},
                  \qquad F\otimes v\longmapsto (F v_i)_{i=1}^s ,
\]
where $v_i$ is the corresponding linear generator in copy $i$. In a basis this is a generic square matrix of independent variables, so its determinant is a nonzero polynomial. It is therefore invertible over the fraction field. Taking the $j$th exterior power over $\mathcal A$ gives an injection
\[
        \mathcal A\otimes\bigwedge^j V
                       \longrightarrow\mathcal A^{\oplus\binom{s}{j}}.
\]
Each component is graded up by a sum of distinct integers in $[1,s]$. Thus two exterior inputs together cost at most $4^s$ copies and grade increase at most $s(s+1)$. This uses all the minors simultaneously. An individual minor map would not give the needed injection for arbitrary inputs.

## 3. Arranging a factor of degree two

If $\nu_1\ge2$, any contribution of $\mathcal A$ alone to $[s_\nu]$ at grade $t$ is bounded above by the total multiplicity in $h_2\mathcal A$ at grades at most $t+p+1$, times $(t+1)^2+p(t+1)$. We give the injections for this claim.

First consider monomials with at least one generator of type $\operatorname{Sym}^j V$, $j\ge2$. Split the space into direct summands by the first occupied such type $(j,i)$ in a fixed order. There are at most $p(t+1)$ choices. On that summand polarize one occurrence of this generator out of the symmetric algebra. Multiplication back acts by the positive occupancy, so this is injective also on the sum over positive occupancies. Split its $\operatorname{Sym}^j V$ into $\operatorname{Sym}^2 V\otimes\operatorname{Sym}^{j-2} V$ by polarization, again injectively by multiplication back. Keep $h_2$ and absorb the other input by Section 1, doing nothing at $j=2$. The removed grade $i$ was nonnegative.

On the complementary summand only the linear generators occur. Take all second partial polarizations on copies $i,l\le t$, projecting the two exposed slots to $\operatorname{Sym}^2 V$. The common kernel contains only exterior type. Indeed embed the homogeneous degree-$p$ polynomials by symmetrization into $(V\otimes\mathbb C^t)^{\otimes p}$, with copy indices in $\mathbb C^t$. For each ordered pair of copy indices the projection on the first two $V$ slots is exactly the indicated partial polarization up to a nonzero scalar, with the other slots still symmetric as paired slots. Vanishing for every index pair forces antisymmetry of the first two $V$ slots. Simultaneous permutation of all paired slots gives antisymmetry for every pair. Only $\bigwedge^p V$ can remain. Thus the map into at most $t^2$ copies is injective on the $\nu$-isotypic summand. The grades can only decrease.

All estimates remain true with an index-zero trivial input, and applications to multiplicities use complete reducibility.

