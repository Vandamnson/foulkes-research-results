# Generators with a fourth column

## 1. The comparison at the cutoff

Keep the notation of the [main calculation](Proof.md). Put
$$
      \nu=(4,3^{r-1}),\quad M=r+2,\quad s=M+J,\quad
      \alpha=J(J+1)-2r-1 .
$$
At binary degree $r+1$ consider the generator space
$$
         T=P_{s,r+1}/U_s P_{s,r}
$$
over the symmetric multilinear binary coefficients. Use $U_l=\operatorname{Sym}^l\mathbb C^2$, $[l+1]=U_l$ and $G(l,h)=\operatorname{Sym}^h U_l$.

**Proposition.** For $3\le J\le r$ and $1\le\alpha\le J+4$,
$$
                    T\succeq [\alpha]G(J+1,r+1-J).                           \tag{1}
$$

In this interval a map between two groups at the same internal degree can remove generators from the estimate obtained from the groups separately. We produce the required generators in the quotient itself. The short range $3\le J\le7$ uses a finite calculation in Section 5.

## 2. A projection of the occupied space

Suppose $J\ge8$. Write $R=J+1$ and use this table.

| $R$ | $q$ | $m_1$ | $m_2$ | $k$ | $e$ | $E$ |
|---|---|---|---|---|---|---|
| $2q-1$ | $(R+1)/2$ | $3q$ | $0$ | $r-q-1$ | $3q-4$ | $e$ |
| $2q$ | $R/2$ | $3q$ | $3$ | $r-q-3$ | $3(R+1)$ | $e+12(q-2)$ |

Thus $q\ge5$ and $k\ge3$ by the upper bound on $\alpha$. We give two patterns of site degrees in the transverse letters, with the entries counting sites of degrees one through four,
$$
          d=(m_1,m_2,k,1),\qquad
          f=(m_1-6,m_2+6,k-2,3).
$$
The site counts are $s$ and the total degrees are $3r+1$ and $3r+9$. The larger total includes eight letters that will become binary.

We use the [top cohomology model for the ambient quotient](../occupied-threes/Generators.md#2-the-quotient-at-fixed-site-degrees). Here are the details with the new degrees. Work first at labeled sites, denoting individual degrees by $d_i$ in either list. Take sections of binary degrees $r+1-d_i$, modulo products of symmetric multilinears with sections in one degree less at all sites. The quotient identifies with the kernel in the top cohomology columns of the multilinear Koszul complex
$$
 \bigwedge^{s+1}U_s\, H^s((r-d_i-s)_i)
        \longrightarrow \bigwedge^s U_s\,H^s((r+1-d_i-s)_i).
$$
Indeed this complex on the product of lines is acyclic before taking cohomology. The only possible intermediate line rows in the spectral sequence occur at common twists one and two. Twist two is acyclic since both patterns have triples. At twist one there must be no pairs, leaving only the first pattern with $R$ odd, in total degree $k+1-r=-q$. That degree is below $-2$, so this row cannot reach the section quotient in degree zero or interfere with the kernel in degree $-1$. The last transgression gives the identification, naturally for maps multiplying by letters.

By line duality use multilinear functions on forms of degrees $J+d_i$, with the sign on permutations from top cohomology. Vanishing under simultaneous restriction to forms sharing a linear factor is exactly the kernel condition, since pure powers span $U_s$. Multiplication by a binary letter on the original sections acts by precomposing one slot with multiplication by that letter.

We recall how to get a map through $T$. At each site use a subset of four exterior colors. For each color replace its symbol at site $i$ by the linear combination of exterior row symbols of that color, with coefficients the entries at $i$ of the two binary rows $X,Y$ and the $r$ transverse rows $Z_1,\ldots,Z_r$. In colors one through three extract the product of all row symbols. In color four extract only those for $X,Y,Z_1$. This gives three full determinants and one three-row determinant, hence a highest polynomial of type $\nu$ in the shear kernel. Include the binary factors of the input, average over sites, keep only occupied terms and further project to pattern $d$. All these maps commute with multiplying by binary multilinears, so the map from the quotient for $f$ to the ambient quotient for $d$ factors through $T$.

Use all four colors on the three input quadruples and only colors one through three elsewhere. To reach $d$, two different quadruples must become triples, and no other triple can be lost. The two removed symbols must be color four, since only the quadruples contain this color and two of its letters must become binary. The remaining six removals are from six distinct pairs. For a direct test of the color projection, at the unique surviving quadruple take the coefficient of $Z_1^4$ there. In all three full determinants this uses the $Z_1$ row at this slot. After deleting the slot the remaining transverse calculation is exactly that for three colors and $r-1$ rows, of determinant type $(3^{r-1})$. The identification in [the three-color calculation](../occupied-threes/Generators.md#3-transverse-slots-and-the-six-contractions) is an isomorphism on the color determinant summand by exterior Cauchy. Thus we can use that projection on the remaining letters. The coefficient test is used only after passage to the occupied space.

## 3. Three quadruples and a binary minor

In the multilinear model the variables from single, double and triple sites in the first three colors are $A_i,B_i,F$, of respective binary degrees $R,R+1,R+2$. The variable from the four-color site is $Z$, of degree $R+3$. The symbols $Z$ and $B_i$ are odd, and $A_i,F$ commute. Indeed swapping sites carries both the exterior sign from the colors and the sign on top cohomology. The change of signs by $(-1)^{\sum_i(i-1)d_i}$ from [the six-contraction calculation](../occupied-threes/Generators.md#3-transverse-slots-and-the-six-contractions) applies to four-color sites too. Deleting the fourth symbol in a quadruple has the same local sign each time. Thus the six removals in the first three colors give the same map as there on the pairs. The remaining two removals, on an alternating form $\chi$ in three quadruple slots, give up to nonzero scalar
$$
                        \chi(Z,XF,YF).                                       \tag{2}
$$
Indeed retaining any one of the slots and alternately assigning $X,Y$ to the other two gives the same alternating evaluation after the signs. Each of the new triple slots is symmetric with the $k-2$ original ones, so the operation on their polynomials is ordinary multiplication. Equivalently (2) extracts the product of two odd parameters in the substitution $Z\mapsto Z+\eta_X XF+\eta_Y YF$ in the exterior cube.

Use the [determinant construction with six substitutions](../occupied-threes/Generators.md#4-a-determinant-vanishing-on-forms-with-a-common-factor) with its index $J$ there equal to $R$ here. We recall precisely the input from that calculation. There are polynomials in $A,B$, of site counts $m_1-6,m_2+6$, vanishing when the input forms share a linear factor. After the six substitutions and color projection their span contains $U_h$ with $e\le h\le E$ and $h\equiv e\bmod 2$. Indeed that construction takes a determinant with $3q$ columns in $U_{3q-1}$, with three extra evaluations on pairs for $R$ even. Its binary weight calculation, including the color projection at even $R$, is entirely in the $A,B$ variables. The triple factors in its application there are separate.

Multiply those inputs by arbitrary $\chi$ and by arbitrary degree $k-2$ polynomials in $F$. They still vanish on forms with a common factor, so they give elements of the kernel of Section 2. The output factors in $A,B$ are independent of the factors in $Z,F$. We can therefore tensor $U_h$ with the representation generated by all products of (2) and degree $k-2$ polynomials in $F$.

The map (2) on $\bigwedge^3 U_{R+3}^*$ is injective. To see this, for fixed $Z$ contract the first slot and use the map
$$
         \bigwedge^2 U_{t+1}^*\longrightarrow \operatorname{Sym}^2 U_t^*,
                        \qquad H\longmapsto H(XF,YF),\qquad t=R+2.
$$
In monomial coordinates its outputs for the basis pairs $0\le i<j\le t+1$ are $F_iF_{j-1}-F_{i-1}F_j$, with out-of-range coordinates zero. These form a triangular basis ordered by difference of indices, proving the assertion. By exterior reciprocity the source of (2) has character $G(3,J+2)$. Let $w$ be its smallest binary order. We have $w\le3$ by the four seeds at $J+2=2,3,4,5$ and multiplication by the quartic invariant of a cubic. Choose the image of a highest vector of order $w$ in (2).

For a genuine character $C$ put $C^{+w}=\sum_l c_l(C) U_{l+w}$, with $c_l$ the multiplicity at $U_l$. Multiplying highest vectors in the polynomial algebra on $F$ by the chosen nonzero image is injective, since at least one coefficient at a coordinate of $Z$ is a nonzero polynomial in $F$. We have proved
$$
                    T\succeq U_h\,G(R+2,k-2)^{+w}.                           \tag{3}
$$

## 4. The binary estimate

Write $t=r+1-J$ and $b_0=\alpha-1$. For $8\le J<40$ the [shift test](shifts.py) checks (1) from (3) for all allowed $h$. For an output $U_v$ the shifted orders must lie in $[|v-h|,v+h]$ with the prescribed parity. For $v\ge E$ the interval for $h=e$ is contained in all others. The calculation uses the difference of two weight coefficients of a Gaussian for each such count. See [the totals](shifts.txt).

Take $J\ge40$. There is a $\delta\le7$ such that
$$
                c_{l+\delta}\big(G(R+2,k-2)^{+w}\big)\ge c_l(G(R,t))
$$
at all $l$. Indeed multiply highest vectors first by a highest vector of order at most two in $G(2,t)$, then, using reciprocity, by one of order at most two in $G(R+2,k-2-t)$, and apply the shift $w$. We have $k-2-t=q-6$ or $q-7$ respectively. For the latter multiplication both Gaussian parameters are at least five. Reduce each to the interval $5,\ldots,8$ by subtracting multiples of four. The [seed test](shifts.py) gives an order at most two there, and one can increase either parameter by four using the scalar in $G(4,j)$ for every $j\ge2$ (use the cases $j=2,3$ and multiply).

Now $h\ge b_0+\delta$ and $h-b_0-\delta$ is even by the central character. For $v\ge h$ simply send the orders $l$ contributing on the right of (1) to $l+\delta$. For $v<h$ first increase $l$ by $h-b_0-\delta$ and then apply the shift. This sends $[|v-b_0|,v+b_0]$ into $[h-v,h+v]$. The first increase preserves a lower bound on multiplicities by the [short-order monotonicity (8)](../long-strings/Proof.md#2-grouping-the-short-constituents) with $L$ the largest odd integer at most $t-1$. In fact
$$
        t\ge (J^2-2J-3)/2,\qquad 2h\le 18J-24\le t-3,\qquad L\ge259.
$$
This proves (1) in this range.

## 5. The small indices

Let $3\le J\le7$. The [main calculation](Proof.md) gives the following formula for the actual generators before any estimate of their size, since there is no negative cohomology in the outer quotient at $J\le r$ and no higher Tor at this internal degree. We use the equality
$$
        T=\sum_{i=0}^{r-2}(-1)^i E_i^{s+1}
                 \sum_{j=0}^J(-1)^j E_j^{r+2-i}\, K_{s-j,r+1-i} ,
                 \qquad E_i^n=\bigwedge^i U_{n-1}.
$$
Here $K$ vanishes in binary degree at most two. We compute each $K_{n,c}$ by the [three-column rule (12)](../four-twos/Proof.md#three-columns-and-a-marked-slot) with $\delta=(3^l)$ for $n=r+2+l$. Only the bound excluding discarded nonpolynomial binary terms needs an adjustment. In that proof their separate slot factor uses a dual shape of at most $l$ rows and degree at most $3l$. If two slots are unused the sign extraction vanishes. Otherwise at least $2(n-1)-3l=2r+2-l>l$ slots have dual weight one, likewise impossible by the sign condition. Here $l\le J\le r$, and $n-2\ge3$ as required for the induction.

The [calculation](window.py) uses the packed three-variable extraction of [the rectangular case](../occupied-threes/Generators.md#6-the-finite-generator-calculation). The function called plain includes the two incidence strips. The negative binary factor in (12) subtracts $U_1$ times the plain extraction and the corner removal subtracts the plain extraction with one box removed, when possible. Marking a slot bearing $h$ letters in the transposed alphabet gives a factor $[c-3+h]$ and removes a horizontal strip of size $h$ from $\delta$ by Pieri. There is just one choice for each allowed $h$. For an empty shape only $h=0$ enters. The marked slot uses one site, so it multiplies the plain formula at $n-1$. The program shifts all second-letter exponents by one until after subtraction to allow the negative binary factor. As in the rectangular calculation the operations on packed values are integer identities. Only the final answer is unpacked, with coefficients bounded by $4(8(c+1))^n 2^{2l}$ by the triangle inequality. Indeed each plain slot has at most eight choices of subset with at most $c+1$ binary weights, and the two incidence strips have at most $2^{2l}$ choices. Marking a distinguished slot respects the same bound and the other two terms cost a factor of at most three together. This is below the base in every evaluation.

The [output](window.txt) gives no negative multiplicities after subtracting the right side of (1) throughout the specified interval. This proves the proposition. $\square$
