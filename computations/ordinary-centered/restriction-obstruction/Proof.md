# When centered restriction misses the capped source

Work over $\mathbb C$. Write $U_n(\rho)$ for the symmetric, translation-invariant highest polynomials of type $\rho$ on $n$ vector inputs, called sites. Write $F_{n,c}(\rho)$ for the subspace of degree at most $c$ in each site on independent inputs. Subtracting the mean identifies $U_n(\rho)$ with the symmetric highest polynomials on configurations of sum zero. Appending $b-a$ zero sites there gives the restriction
$$
                      \pi:U_b(\rho)\longrightarrow U_a(\rho).
$$
The two multiplicity spaces in the ordinary Foulkes problem are
$$
        S=F_{a,b}(\rho)\subset U_a(\rho),\qquad
        T=F_{b,a}(\rho)\subset U_b(\rho).
$$
Indeed, when $\lambda=(ab-|\rho|,\rho)$ is a partition,
$$
               \dim S=[s_\lambda]h_a[h_b],\qquad
               \dim T=[s_\lambda]h_b[h_a].
$$
Set the initial letter equal to one at every site in the symmetric power model. The equations raising another letter to that first letter become simultaneous translation derivatives. The other raising equations prescribe the highest type $\rho$. Homogenization to the prescribed degree at every site reverses the operation.

A sufficient condition for $\dim S\le\dim T$ is that $\pi(T)$ contain $S$. We give an infinite family where this inclusion fails. At $(a,b)=(4,5)$ and $\lambda=(10,8,2)$ we even have
$$
           \dim S=2,\qquad \dim T=\dim\pi(T)=3,\qquad
                              S\cap\pi(T)=0 .                       \tag{1}
$$
This is an obstruction to a particular restriction map. The ordinary inequality holds in (1).

**Proposed theorem.** Let $H\ge2$, $q\ge2$, $a=H+q$, $b=a+g$ with $g\ge1$. Put
$$
 \rho=(q+p,q^{H-1}),\qquad
 p=\begin{cases}
    2J,\quad H<J\le H+g &\text{if $q$ is even},\\
    2H+1+\binom{H-2}{2} &\text{if $q$ is odd}.
 \end{cases}
$$
Then $S\not\subseteq\pi(T)$. In particular **for every $a\ge4$ there is a fixed tail that works simultaneously at every positive gap**. Take $q=2$, $H=a-2$ and $J=H+1$, so $\rho=(2a,2^{a-3})$.

The first part is valid since
$$
         ab-|\rho|-\rho_1=q(q-1)+a(H+g)-2p .
$$
For even $q$ this is at least $q(q-1)+(a-4)(H+g)>0$. For odd $q$ it is at least $aq-4>0$ by $p\le\binom{H+1}{2}+2$. In the even family at $J=H+1$ the sum of the second and third rows is $2a+2$, where [the two-powers argument](../double-power/Proof.md) gives the ordinary comparison. Thus a proof by dimension estimates can work throughout a range where this direct lifting strategy fails.

The proof uses a functional on $U_b$ that descends through $\pi$ and kills $T$. We then construct an element of $S$ on which the descended functional is nonzero. Sections 1–3 treat the even family, [the alternating construction](Odd.md) proves the odd case, and Section 4 gives a separate certificate for (1).

## 1. An evaluation functional

Suppose $q$ is even and $p=2J$. Choose $H$ distinct sites among $b$, indexed by $1,\ldots,H$. Evaluate centered highest polynomials on the $H$ rows
$$
                     v_1-v_2,\quad v_2,\quad v_3,\ldots,v_H,
       \qquad v_i=e_i-\mathbf1/b.
$$
The resulting functional $L$ kills the target. After translating, the first two letters of total degree $(q+2J)+q=2q+2J>2a$ occur only at two input sites. It also kills $\ker\pi$ by the following support calculation. Each singleton uses a marked site and each height-$H$ column uses at most one outside site, so every surviving product has union at most $H+q=a$. Here we use products of initial minors on the centered input, with the columns of $\rho$ prescribing their sizes. Site averaging and linear combinations are understood.

To justify the calculation, the kernel of $\pi$ is spanned by such products using more than $a$ distinct labels. Indeed on unrestricted sites a symmetric polynomial vanishing on the centered locus lies in the ideal of row sums, with symmetric coefficients by averaging. Lift a kernel element to unrestricted $b$ sites by subtracting the mean. After appending zeros to $a$ unrestricted sites this lift belongs to that ideal. Each symmetric coefficient on $a$ sites lifts to $b$ sites by the same monomial orbit sums, counting distinct monomials once. Subtract the lifted ideal expression. The result is unchanged on centered sites and restricts to zero on $a$ unrestricted sites. It is therefore a linear combination of orbit sums using more than $a$ labels, because sums at smaller supports restrict to distinct nonzero sums.

Take the letter-highest projection at fixed degree, meaning the isotypic projection followed by projection to weight $\rho$. This preserves site multidegrees and commutes with centering and restriction. On unrestricted sites the highest space is spanned by products of initial minors, by Cauchy decomposition. In detail the products are highest, form a nonzero subspace stable under changes of sites, and the highest space is the irreducible Schur module in the site variables. At each site multidegree use only the products with that multidegree, by the diagonal site torus. Centering and then averaging proves the asserted spanning claim. The same lift of monomial orbit sums on unrestricted sites gives surjectivity of $\pi$ after projection and centering. Thus $L$ descends to a functional on $U_a$ vanishing on the target image.

## 2. A source polynomial and a lift

Use $x$ for the first letter. For $H+2$ distinct ordered positions $(A,B,C_3,\ldots,C_H,E,T_0)$ take
$$
 \begin{aligned}
 D&=\det(A-E,\ B-E,\ C_3-E,\ldots,C_H-E),\\
 f&=D^q\big((x_A-x_E)(x_B-x_{T_0})\big)^{J-1}
                         (x_A-x_{T_0})(x_B-x_E).
 \end{aligned}
$$
Here position names in a vector expression stand for the site vectors. When $H=2$ the list of $C$ positions is empty. Sum $f$ over all injections into $a$ sites to obtain $P$. These expressions are translation-invariant and highest of the required type. Each affine determinant has degree at most one in each of its positions, including $E$, as is seen by adjoining a row of ones. The four displayed scalar positions occur $J$ times each, so every site degree is at most $q+J\le b$. Thus $P\in S$.

For $b$ centered sites $X$, adjoin $z$ extra copies of the zero vector and sum the same expression over all injections into this enlarged list. For nonnegative integral $z$ this sum is polynomial in $z$, since using a given set of $t$ positions in the extra copies contributes the falling factorial $(z)_t$. Evaluate that polynomial at $z=-g$. The result defines a symmetric highest polynomial on the $b$ centered sites, thus an element of $U_b$ after subtracting the mean on independent inputs. Appending $g$ zeros to $a$ centered sites replaces $z$ by $z+g$ in the corresponding polynomial on $a$ sites. At $z=-g$ this gives $P$, so the construction is a lift.

## 3. Evaluation with a negative number of zero sites

To evaluate the lift on the flag, add the second letter to the first inside the determinant only. This has determinant one and puts the sites into $H+2$ classes. The $x$-value in the singleton factors remains the original first letter. Write $w=b-H=q+g$ and $u=-\mathbf1_H/b$.

| Site vector in the determinant | Multiplicity | Original $x$ |
|---|---:|---:|
| $e_1+u$ | $1$ | $1$ |
| $e_2+u$ | $1$ | $-1$ |
| $e_i+u$, $3\le i\le H$ | $1$ each | $0$ |
| $u$ | $w$ | $0$ |
| $0$ | $-g$ | $0$ |

The $H+1$ determinant positions must use distinct classes. Omitting the zero class gives absolute determinant one. Omitting $u$ gives $1-H/b=w/b$, by the rank-one determinant formula. Omitting any $e_i+u$ gives $1/b$ by taking differences from $u$.

The four scalar differences are the edges between the two pairs $\{A,B\}$ and $\{E,T_0\}$. Every edge has positive exponent. Since there are only two nonzero $x$-values, a nonzero product has them both on the first pair or both on the second pair. In either case its sign and value are $(-1)^J$. The determinant power has no sign because $q$ is even.

* With $A,B$ the nonzero pair there are $2(H-1)!$ assignments to the determinant positions for each eligible set of classes, and $q-1$ choices for $T_0$ counted with multiplicities. Indeed the total multiplicity after using $H+1$ positions is $a-H-1=q-1$. One may omit $0$, $u$, or one of the $H-2$ marked classes of $x$-value zero. The corresponding products of determinant-position multiplicities are $w,-g,-gw$.
* With $E,T_0$ the nonzero pair one of the two nonzero classes is missing from the determinant. There are two choices of this class, $H!$ assignments of the remaining zero-valued positions and multiplicity product $-gw$. The missing class is used at $T_0$.

Consequently the value of the descended functional on $P$, divided by $2(-1)^J(H-1)!$, is
$$
 (q-1)\left(w-g\left(\frac wb\right)^q\right)
 -\frac{gw}{b^q}\left((H-2)(q-1)+H\right).                         \tag{2}
$$
This exceeds $q(q-1)$ since
$$
 b^q-w^q\ge qH w^{q-1}\ge qHw,\qquad
                 qH>H-2+\frac H{q-1}.
$$
Thus $P$ lies outside $\pi(T)$. This proves the even case. In particular at $H=q=2$, $J=3$, $g=1$, formula (2) gives $12/5$ and the unnormalized value is $-24/5$.

## 4. A five by five certificate

Here is a direct verification of (1) independent of the flag construction. Number the sites from zero. For an ordered list $C$ of six pairs $ij$, sum
$$
         \det(X_0-X_2,X_1-X_2)^2\prod_{ij\in C}(x_i-x_j)
$$
over all permutations of the sites, with $X_i=(x_i,y_i)$. Take these five lists in order.

| Sites | Pairs |
|---|---|
| 4 | 01 01 02 13 23 23 |
| 4 | 01 01 03 13 23 23 |
| 5 | 01 01 23 23 34 34 |
| 5 | 01 01 34 34 34 34 |
| 5 | 03 03 13 13 24 24 |

The first two are in $S$, the remaining three in $T$, by counting degrees and using translation invariance and the determinant. Evaluate at the following four-site configurations, appending $(0,0)$ for the last three polynomials.
$$
\begin{array}{rrrr}
 (0,-2)&(-2,2)&(0,1)&(2,-1)\\
 (1,2)&(0,-1)&(-1,0)&(0,-1)\\
 (-2,-2)&(1,1)&(-2,2)&(3,-1)\\
 (1,0)&(-2,-1)&(-2,2)&(3,-1)\\
 (1,-1)&(1,2)&(1,-1)&(-3,0)
\end{array}
$$
Each configuration has sum zero. The evaluation matrix reduced modulo seven is
$$
 \begin{pmatrix}
  2&2&0&0&0\\
  1&0&2&4&1\\
  6&3&3&3&0\\
  1&3&6&4&4\\
  0&0&2&4&1
 \end{pmatrix}
 \quad\text{with determinant }4\bmod 7 .
$$
The five polynomials after restriction are therefore independent in characteristic zero.

For completeness let $c_{n,d}(\alpha)$ count multisets of $n$ triples of nonnegative integers, each of sum $d$, with vector sum $\alpha$. This counts the monomial weight basis of the iterated symmetric power. Multiplying its character by the Weyl alternant gives the desired multiplicity as
$$
 \sum_{\sigma\in\mathfrak S_3}\operatorname{sgn}(\sigma)\,
   c_{n,d}\big((10,8,2)+(2,1,0)-\sigma(2,1,0)\big).
$$
The [direct enumeration](witness.py) gives two and three for $(n,d)=(4,5),(5,4)$ and reproduces the displayed matrix. Hence we used bases of both spaces. Their restricted spans have zero intersection. $\square$
