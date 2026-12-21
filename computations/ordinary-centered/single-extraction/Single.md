# One extraction for ordinary Foulkes multiplicities

Research draft of 20 December 2026. We study the ordinary comparison at $b=a+g$. When the gap is at most the square of the number $L$ of missing rows, one simultaneous extraction gives a residual area bound proportional to $a^2/L^2$, subject to a column condition. The argument allows a second row much longer than $a$. The unrestricted conjecture remains open.

## 1. The result

Work over $\mathbb C$ and let $1\le g<a$. Pad a partition $\lambda$ of $ab$ with zeros to $a$ parts. If there are more than $a$ parts the source multiplicity is zero by Pieri. Write $S^d$ for symmetric power and use stable dimension. Our operator is
$$
 M=\operatorname{Av}_{\mathfrak S_b}\prod_{i=1}^a\prod_{j=1}^g
                 (u_j\cdot\partial_{v_i})
           : S^a(S^b V)\longrightarrow S^b(S^a V).
$$
Each new position receives one letter from each old position. We then average over all $b$ positions. This differs from the canonical Foulkes--Howe map.

**Theorem 1.** Let $L\ge2$ and $t$ be integers. Suppose
$$
 \begin{gathered}
       a\ge16L^2,\qquad 1\le g\le L^2,\qquad
           g+2L(L+1)\le t\le a/4,\\
       \boxed{\qquad\lambda_{a-L}\ge t,\qquad
                  \sum_{i=2}^a(\lambda_i-t)_+\le\frac{a^2}{12L^2}.\qquad}
 \end{gathered}                                                       \tag{1}
$$
Then $M$ is injective on the entire type $\lambda$. In particular
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a] .
$$

The sum in (1) counts the boxes below the first row after removing the first $t$ columns. For instance, if $a=64L^3$ and $t=a/4$, the second row may equal $a/4+aL$. In Section 6 we give a family with this row, exactly $a-L$ rows, and at least $a/8+1$ independent source copies. It falls outside the [previous finite test](../square-root-height/Height.md#5-allowing-a-longer-second-row) for every cut and every choice of its parameters once $L\ge17$.

**Idea.** A column separation confines the ambiguity from averaging to at most $L$ old positions. We specify a single letter on all receivers and follow the coefficients that can enter a given equation. At the end, every old position supplies the same number $q$ of letters to one common receiver. We can test this extraction using the first few rows of the remaining diagram. The earlier recursive proof frees the receivers separately, which is useful when the gap is large. Keeping them together here gives $q\le g+L^2+L$.

## 2. A finite test

Choose $1\le L<a$ and $1\le t<a$. Define
$$
 \begin{aligned}
 \theta_i&=\min(t,\lambda_i),& \mu_i&=\lambda_i-\theta_i,&
                 P_k&=\sum_{i=2}^{k+1}\mu_i,\\
 d&=b-t,& q&=g+F(L)+L,& K&=\lfloor d/q\rfloor ,
 \end{aligned}
$$
with $\mu_{a+1}=0$. For $p=ng+r$, $0\le r<g$, put
$$
                 F(p)=\frac{p^2+ng^2+r^2}{2},\qquad D(p)=F(p)+p.
$$
This is the function $F_g$ of the [preceding matrix argument](../square-root-height/Height.md#2-choosing-the-positions-that-may-move). It satisfies
$$
        F(p)\le p^2,\qquad F(p+j)-F(p)\ge j(p+j)
                       \quad (1\le j\le g).                           \tag{2}
$$
Indeed, $F(p)$ is the maximum of $\sum_h j_h(j_1+\cdots+j_h)$ over compositions of $p$ into parts at most $g$, with $F(0)=0$. The objective is $(p^2+\sum_h j_h^2)/2$, maximized by concentrating the parts up to the cap. Append $j$ for the second inequality.

**Theorem 2.** Suppose $d\ge q$ and
$$
 \left(\frac{a+1}{a-L+1}\right)^g<2
                         \qquad\text{or}\qquad 16gL^2\le a^2 .       \tag{3}
$$
The conclusion of Theorem 1 holds provided
$$
 \begin{aligned}
      \sum_{i=a-l+1}^{a}\theta_i &> F(l)
                              && (L<l\le\min(a,L+g)),\\
             P_k &< k(d+1)-q\binom{k+1}{2}
                              &&\text{for some }1\le k\le K .
 \end{aligned}                                                       \tag{4}
$$
Here $K\le a$ since $t\ge1$ and $q\ge g$. The second test can also be written
$$
          \sum_{i=2}^{k+1}\max(\lambda_i,t)
                         < k(b+1)-q\binom{k+1}{2} .
$$
Thus a few large rows may suffice to check it.

**The area bound.** Under (1), $L+g<a$ and for $l=L+j$, $1\le j\le g$, the first sum in (4) is at least $jt$. We have
$$
                jt-l^2\ge j(g-j)+(2j-1)L^2>0 .
$$
Also $16gL^2\le a^2$, $d\ge3a/4$ and $q\le 5L^2/2\le5a/32$. Write $d=qK+r$ with $0\le r<q$. At $k=K$ the second threshold is
$$
        K+\frac{d(d-q)+r(q-r)}{2q}
           \ \ge\ K+\frac{57a^2}{640L^2}
           \ >\ \frac{a^2}{12L^2} .
$$
This proves Theorem 1 from Theorem 2.


## 3. Separating the columns

Suppose there is a nonzero highest vector in the kernel of $M$ on type $\lambda$. On the $b$ labels of the arguments take the Cartan inclusion
$$
     \mathbf S_\lambda\mathbb C^b\ \longrightarrow\
        \mathbf S_\theta\mathbb C^b\otimes\mathbf S_\mu\mathbb C^b .
$$
Use coordinate highest vectors with independent alphabets $E$ and $V$ for the two factors. We recall the [separation argument](../square-root-height/Height.md#2-choosing-the-positions-that-may-move). By the Cauchy decomposition the coordinate highest vectors realize the indicated irreducible label representations. Identifying the alphabets and multiplying takes the product of the two leading bideterminants to the leading one for $\lambda$. It is therefore an isomorphism on the Cartan copy. Invert it there. The label actions intertwine both the permutations and the infinitesimal changes of labels used in $M$.

The separated vector is still symmetric in the old positions, of degree $b$ in each and independent of all new positions. It is still killed by averaging after the transfers, which now act in both alphabets. Each monomial has at most $t$ letters of $E$ at any old position and at least $\sum_{i=a-l+1}^a\theta_i$ on any $l$ old positions. Indeed an initial minor of height $h$ in the first factor uses $h$ distinct old positions, at least $(h+l-a)_+$ of them in the chosen set. We count every letter of the first alphabet.

**Choosing the marks.** Take $p\le L$ maximal such that some monomial has at most $F(p)$ letters of $E$ on some $p$ old positions. Zero is allowed. Mark these positions and take the smallest possible total $e$ there. Look at a fixed group of $p+g$ output positions in total $E$-degree $e$. If $j>0$ receivers move outside, then $p+j$ old positions occur inside. Their initial $E$-degree was at most
$$
                      e+j(p+j)\le F(p+j),
$$
since each of them can send at most $j$ letters out. This contradicts maximality or the first line of (4). All receivers therefore stay inside. Minimality of $e$ excludes incoming $E$ letters from the other old positions.

Fix a nonzero coefficient of the outside $E$ letters in this minimal component. We obtain
$$
      0\ne G\in S^p(S^b W)\otimes\bigotimes_{i=1}^{a-p} S^{d_i}V,
                   \qquad W=E\oplus V,\qquad d_i\ge d .             \tag{5}
$$
The kernel equation now sends one letter from every old position to each of $g$ new ones and averages just the $p+g$ inside positions. All assignments of the outside labels have equal contributions by old symmetry. Only $V$ letters move from the outside, and differentiation in that alphabet commutes with the coefficient just taken. In particular $G$ is highest of type $\mu$ in $V$. At each mark the $E$-degree is still at most $t$.

## 4. Recovering a common power

Here we prove an assertion about (5) without any highest weight requirement. For a form $x\in V^\vee$ extend $x$ by zero on $E$. Choose $x\ne0$ and extend it to a basis of $W^\vee$ using a basis of $E^\vee$ and other forms on $V$. A list at a position is a multiset of basis forms other than $x$, called transverse forms. It specifies a monomial test by filling the remaining degree with $x$.

**Lemma 3.** Suppose the smaller average of (5) vanishes, $p\le L$, all outside degrees are at least $q$, and (3) holds. Every input test with at least $g+D(p)$ copies of $x$ at each of the $a$ positions pairs to zero with $G$.

**The matrix used below.** Consider $l$ symmetric donors of degree $b$ and $g$ receivers, each already supplied with $a-l$ first letters. Make the one-letter transfers and average these $l+g$ positions. On total transverse size $v\le F(l)$, keeping just outputs with at least $g$ pure positions determines the input. A pure position uses only the first letter, dual to the form $x$. Indeed $F(l)\le F(L)\le a$ by $d\ge q$. This is exactly the matrix of [Sections 3 and 4 of the preceding paper](../square-root-height/Height.md#3-a-normalized-averaging-matrix), applied with $l\le L$. To recall the first test, delete $g$ empty lists in a retained output. Divide the columns by the contribution from moving only first letters and scale the lists of size $i$ by $1/\binom ai$. The remaining column mass is at most $((a+1)/(a-l+1))^g-1$. For the second test the [output substitution](../square-root-height/Height.md#4-cancelling-the-linear-term) bounds the column error from the identity by $\exp(6gl^2/a^2)-1<1$. The empty group requires only its scalar equation.

**Proof of Lemma 3.** We use the [list induction](../several-free-slots/Several.md#6-counting-exchanges-among-the-movable-slots) with a different degree allowance. For $0\le l\le p$ and $0\le v\le F(l)$ set
$$
             B_l(v)=D(p)-D(l)+v,\qquad 0\le B_l(v)\le D(p).
$$
Designate $l$ marked lists of total transverse size $v$. We claim vanishing with these lists whenever

* each of the other $p-l$ marked lists has size at most $a-B_l(v)$,
* each outside test contains at least $g+B_l(v)$ copies of $x$.

Use decreasing $l$ and, at fixed $l$, increasing $v$. The terms outside the original $p+g$ positions will be called outside throughout. Among those $p+g$ positions prescribe $p-l$ exterior outputs with the other marked lists, padded to degree $a$. Use all tests of size $v$ on the inner $l+g$ outputs with at least $g$ pure positions. At each outside output use the desired test with $g$ copies of $x$ removed. This fits the outside degree $d_i-g$ and leaves at least $B_l(v)$ copies there. These are original output tests, so their pairings vanish.

Suppose $j$ receivers occur at exterior outputs. There are $h=l+j$ old marks in the inner group. In the expansion count the transverse letters sent

* from inner marks to exterior receivers by $n_1$,
* from exterior marks to inner receivers by $n_2$,
* from outside donors to inner receivers by $n_3$.

The total transverse size on the $h$ inner marked inputs is $v'=v+n_1-n_2-n_3$. Since $n_1\le jh$, (2) gives $v'\le F(h)$ and
$$
          B_l(v)-B_h(v')
               =F(h)-F(l)+j-n_1+n_2+n_3\ge j+n_2+n_3 .              \tag{6}
$$
For $j=0$ this follows from the same expression with $n_1=0$. An exterior marked input gains at most $j+n_2$ transverse letters over its prescribed list. Its new size is at most $a-B_h(v')$. Each outside donor supplies at least $g-j-n_3$ further copies of $x$, so the outside input has at least $g+B_h(v')$ copies. Thus if $j+n_2+n_3>0$ the term is zero by an earlier assertion, with either $h>l$ or $h=l$ and $v'<v$.

In the remaining terms the exterior lists are unchanged and all $a-l$ positions outside the inner group give only first letters. After fixing their input tests, the unknown coefficients form a symmetric tensor on the $l$ marked positions. The retained matrix above acts on it, up to the common nonzero factors for first-letter differentiation and the assignment of exterior roles. The differentiation factors are nonzero since the fixed input tests have at least $g$ copies of $x$. The matrix gives vanishing for every designated list. This proves the claim.

At $l=v=0$, the marked tests have at least $b-(a-D(p))=g+D(p)$ copies of $x$. The same count is available at the outside positions. This proves the lemma.


## 5. One extraction on every position

**Proof of Theorem 2.** Increase the required number of first letters in Lemma 3 to $q=g+D(L)$. Take a nonzero coefficient of all remaining $E$ letters at the marks in (5). Use arbitrary $V$ tests on the remaining degrees. The separation of the two alphabets and the choice $x|_E=0$ give a nonzero tensor
$$
       H\in\bigotimes_{i=1}^a S^{m_i}V,\qquad
          m_i\ge b-t=d,\qquad H\text{ highest of type }\mu .
$$
Indeed the $E$-degree in every old position was at most $t$, and taking these coefficients preserves all highest equations in $V$. By Lemma 3 the pairing vanishes with $x^q$ at every position and arbitrary completing factors for every $x\in V^\vee$. Equivalently
$$
                   \prod_{i=1}^a(u\cdot\partial_{v_i})^q H=0 .       \tag{7}
$$
The equivalence follows by evaluating the new argument at $x$ and polarizing the remaining degrees. This step uses the same $q$ at each position, including the marks.

We include the [partial extraction argument](../transfer-jets/Jets.md#3-extraction-from-a-finite-taylor-expansion) for (7). In a monomial with nonzero coefficient in $H$, order the exponents of the first letter of $V$ as $w_1\le\cdots\le w_a$. For $1\le j\le k$ transfer from the first $j-1$ positions. At each step the donor degree exceeds the current receiver degree by at least $q$ since $kq\le d$. The transfer and its reverse generate the two-position $\mathfrak{sl}_2$ action. Each string at that weight has at least $q$ steps available, so the partial transfer is injective. The coefficient of the specified monomial on the untouched positions stays nonzero because it can be taken before the partial transfer.

At the first coordinate covector for $u$, any surviving term of the partial result has some untouched exponent below $q$. Otherwise applying the remaining first-letter derivatives gives a nonzero term with no competing preimage in (7). Now use that the partial result is still highest. For $u=(1,\xi)$ and $v_i=(x_i,z_i)$ the raising equations express it by its value at $u=(1,0)$ with $z_i$ replaced by $z_i-x_i\xi$. The receiver has degree $(j-1)q$. Hence every surviving coefficient can gain at most $(j-1)q$ first letters in total in this expansion. Some untouched exponent must be below $jq$, so $w_j\le jq-1$.

On the first $k$ selected positions the number of letters other than the first is therefore at least
$$
                        k(d+1)-q\binom{k+1}{2}.
$$
It is at most $P_k$, since an initial minor of $\mu$ of height $h$ contributes at most $\min(k,h-1)$ such letters. This contradicts (4) and proves the theorem.

**What changes from the earlier proof.** In [Several missing rows](../several-free-slots/Several.md#7-completing-the-comparison) the marks were transferred first, leaving a filled receiver for the ordinary positions. Here we keep the $g$ original factors on the outside, which avoids dividing the tests. We can then select the first $k$ positions anywhere among all $a$, using precisely the prefix bound for $\mu$. The price is that $q$ includes $g$. At large gaps the [two-direction argument](../square-root-height/Height.md#7-counting-the-positions-returned) can give a larger range.

## 6. Examples beyond the preceding finite test

For integers $L,J\ge17$ let
$$
 \begin{aligned}
      a&=64L^2J,& 1&\le g\le L^2,& b&=a+g,\\
      m&=a-L,& t&=a/4,& S&=aJ,\\
      \lambda&=\big(ab-(m-1)t-S,\ t+S,\ t^{m-2}\big).
 \end{aligned}                                                        \tag{8}
$$
These are partitions since $a(b-t)>2S$. They satisfy (1) since $S=a^2/(64L^2)$ and $t\ge g+2L(L+1)$. In fact
$$
                \frac a8+1\le [s_\lambda]h_a[h_b]
                                   \le [s_\lambda]h_b[h_a] .         \tag{9}
$$
Taking $J=L$ gives the scale $a^{4/3}$ for the second row. Taking $J=17$ and increasing $L$ gives $\sqrt{a/1088}$ missing rows and second row $69a/4$.

**Positive source.** We recall the [highest vector construction](../square-root-height/Height.md#8-families-with-growing-multiplicity). Take $n=a/8$ and $r=4J-2$. Raise a leading minor of height $m$ to power $t$ and multiply by binary brackets on $2n$ disjoint pairs, each to power $r$. Complete each degree to $b-4n$ by first coordinates. This fits since $4n\le m$ and $t+r+4n\le b$. Average over all old positions. Both exponents on the minors are even, giving a nonzero highest vector by evaluation on generic real points with positive first coordinates.

For first two coordinates $x_i,y_i$ write $A_s=\sum_{i<j}(y_i/x_i-y_j/x_j)^s$. Multiply the common vector by each of
$$
                \left(\prod_i x_i^{4n}\right) A_2^{2n-2h} A_4^h,
                              \qquad 0\le h\le n .
$$
The denominators cancel, translation invariance gives the highest equations, and the second weight is $t+2nr+4n=t+S$. For independence cancel the common factor and put $x_i=1$. With $j$ ones and $a-j$ zeros among the $y_i$ we have $A_2=A_4=j(a-j)$. The $n+1$ distinct nonzero values for $1\le j\le n+1$ give a Vandermonde matrix after scaling.

**All choices in the previous test.** Write $M_0$ for its missing-row parameter, $t'<a$ for its cut and $k'$ for the index in the last inequality of [Theorem 3 of the preceding paper](../square-root-height/Height.md#5-allowing-a-longer-second-row). If $M_0<L$, its bottom sum at $M_0+1$ is zero. Otherwise its last threshold is at most $k'(a+1)$. The prefix is at least
$$
        \lambda_2-t'> a(J-3/4)>(J-1)(a+1).
$$
Hence $k'\ge J$. But the cost $A$ of that test satisfies
$$
       A>4\min(k',M_0)M_0^2(k'-1)
          \ge 4\min(J,L)L^2(J-1)\ge64L^2J=a .
$$
The first inequality follows by substituting its $B=2D(k'-1)+C$ with $D\ge2M_0^2$. The last uses $J,L\ge17$. This contradicts the required positive remaining degree. This exclusion concerns that particular test.

**A numerical instance.** At $L=J=17$ and $g=1$,
$$
    (a,b)=(314432,314433),\qquad
    \lambda=(74146996000,\ 5423952,\ 78608^{314413}).
$$
The source has at least $39305$ copies. At $k=1379$ the threshold in (4) is $162495844$ and the actual prefix is $5345344$. The same proof works throughout $1\le g\le289$ with the first part adjusted.


## 7. The distinction at short second rows

For context, the ordinary inequality already holds for every $b\ge a$ and $\lambda_2\le a$ by a short argument. The [earlier linear family](../square-root-height/Height.md#1-an-adjacent-comparison) in that range proves injectivity of the specified $M$. The multiplicity comparison alone needs no bottom sum there.

Indeed take a highest polynomial in the source and set the first coordinate of every old position to one. The resulting polynomial is symmetric in $a$ vector variables, invariant under simultaneous translations, and highest of weight $(\lambda_2,\lambda_3,\ldots)$ in the remaining coordinates. Translation invariance is the family of raising equations into the initial coordinate. Dehomogenization is injective since all slot degrees are prescribed. Each site has degree at most $\lambda_2$, as is seen by counting the columns of height at least two in products of initial minors.

Average over injections of the $a$ variables into $b$ variables. On symmetric monomial orbits this appends $b-a$ empty positions, so distinct orbits stay distinct. The operation preserves translations and the remaining highest equations. When $\lambda_2\le a$, homogenize each of the $b$ positions to degree $a$ in its initial coordinate. The total initial weight is again $\lambda_1$. This gives an injection on highest spaces and the comparison. See also the [site description](../polarized-quotient/Comparison.md#1-two-increasing-bounds).

The family (8) has $\lambda_2>a+1$. The tests of the present paper still need substantial bottom rows and a bound on a prefix below row one. The general ordinary comparison remains open. The [guide](README.md) and [review](REVIEW.md) describe the computational evidence.
