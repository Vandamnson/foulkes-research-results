# The extreme marker counts for the adjacent comparison

Appendix to the [adjacent comparison](Proof.md) (Sections 2 and 6). Use [One excess box](../one-over/Proof.md) (OE). Work over $\mathbb C$. We use the simultaneous low-position projection of Section 2.2 in the main proof before the least marker count is taken. All markers in this appendix therefore have size exactly $H$.

## 1. Input and insertion

Take $a$ odd, $m\ge1$, $s=H+1$, $q=a+s$, $E=A\oplus V\oplus\mathbb C u$ of dimensions $H,a,1$. Write $u_I$ for the symbol on $I$, of parity $q+|I|$ modulo two as in OE, Section C. Use $B,K$ of the main proof. Within this appendix take the local cutoff $T=s+2$. The numerical conditions needed here are
$$
 T>s+1,\qquad a>B+(T-s)K,\qquad a\ge 2B+4K .
$$
They follow from the bounds there. All our inputs are highest tensors of weight $\rho'$, having $m$ occurrences of $u$ and total $A$ omissions $B$.

At an endpoint take $j=a-k$ markers with $2\le k<K$, $k-w$ small sites of size $s$ and $w$ large sites of sizes at least $s+1$, with $2\le w\le k$. Markers and small sites are inert and the large coefficients are jointly invariant at threshold $s+1$. Set
$$
              N=k+w,\qquad p=j-k+1=a-2k+1 .
$$
We claim a joint injection for all these endpoints into the associated target kernel at fixed $N$. The insertion adds one determinant. Every new site has size $s$ or $s+1$. In particular at most $m$ occurrences of $u$ can be on sites of size at least $T$.

Use labelled exterior sites for the markers. Add one position called the donor. Distribute the volume on $E$ by the exterior coproduct into the following slots, wedging the tag block at each marker on the left of its original letters.
$$
\begin{array}{c|c|c|c}
 \text{slot} & \text{count} & \text{tag size}& \text{resulting size}\\ \hline
 \text{donor}&1&H+2&s+1\\
 \text{shifted marker}&k-1&2&s+1\\
 \text{literal marker}&p&1&s
\end{array}
$$
The total tag size is $H+2+2(k-1)+p=q$. Use the full marker tensor projected to its site character on the $j$ input positions, with any fixed choice of the shifted positions, and the OE site projection and symbol conversion on the output. Multiply by the old active factors. This is an equivariant map with the required determinant twist, and it is even on symbols. In the associated target at $N$ the newly large positions have size exactly $s+1$, where their contractions vanish. The other new positions are small and inert. Thus the insertion sends the stated inputs to joint invariants there without needing a translation-invariant prefix or any marker completion.

## 2. Where the last letter is read

In each nonzero input there is a nonzero component with every copy of $u$ at size at least $T$. Indeed take a monomial of greatest number of such copies. If $u$ is present at a lower position, choose $v\in V$ absent from every position of size less than $T$. This is possible since each marker uses at most its number of missing $A$ letters in $V$, and any one of the other at most $k$ positions below $T$ uses at most its number of missing $A$ letters plus $T-s$. The total cost is at most $B+k(T-s)$. Apply the raising operator replacing $u$ by $v$ to the selected lower position. The resulting monomial is nonzero, since $v$ was absent from all these positions. It has a unique lower donor in the reverse operation, identified by that new $v$. Repeated identical old positions reinforce, since only commuting symbols can repeat. A different preimage would have to replace $u$ on a position of size at least $T$, contradicting maximality. This contradicts the highest condition and proves the assertion.

Suppose a relation at fixed $N$ is given, combining all inputs with the same $k$ first. Choose the greatest $k$ with nonzero input. Read all $m$ old copies of $u$ at sizes at least $T$, and the additional copy at size $s+1$. No new position reaches $T$, so all old copies must indeed be there. Fix the entire monomial at sizes greater than $s+1$ as a spectator. By the preceding paragraph we can take this so the chosen $k$ still contributes nonzero original data.

At the remaining positions distinguish the intersection with $A\cup\{u\}$ and the symbol size. At the chosen $k$ take the greatest number $b$ of markers omitting any letter of $A$ in these data and fix a nonzero component there. There are at most $B$ such markers. Since $j-B\ge k-1$, take $k-1$ of the markers exactly equal to $A$ as shifted positions. All markers omitting a letter of $A$ are then literal. There is a nonzero labelled coefficient for this assignment because all size-$H$ marker symbols commute, and the labelled site character realizes the same marker space.

Use the following fixed output intersections and sizes for this coefficient.
* A set $S$ of $k$ large positions has size $s+1$ and contains all of $A$. Just one position $h\in S$ carries $u$. It has $V$ degree one, the others have $V$ degree two.
* The $b$ positions $M$ from the literal markers omitting some of $A$ are small. Their $A$ intersections are unchanged and their $V$ degrees are $d_i=1+H-|A\cap I_i|\ge2$, with $I_i$ the old marker.
* The remaining old active sites at sizes $s,s+1$ have unchanged intersections. Call a small site plain if it contains all of $A$ and no $u$. Let $r$ be the number of old plain small sites. Group them with the $p-b$ plain literal outputs. Label all other old positions by $O$, with $V$ degrees $d_i$.

All lower positions except $h$ are free of $u$. The actual origin of the displayed positions in other terms is not imposed in the test.

## 3. Transposition at the actual rank

Fix the spectator in Section 2. Restrict each source summand to the remaining positions with the allowed intersections, including all alternatives compatible with the chosen output. For the greatest $k$ impose the bound of at most $b$ nonplain markers. These are direct summands distinguished by $A,u$ data, sizes and the prescribed slot characters, so are natural in $V$ once the spectator is removed. The total remaining old $V$ degree is
$$
 r+L,\qquad L=\sum_{i\in M}(d_i-1)+\sum_{i\in O}d_i\le B+2k .
$$
Indeed the $V$ degree of each marker is its $A$ omission count, and on the remaining old low positions there are at most two extra letters per position. The total degree is the same for all the preimages in this reading, by subtraction of the $a$ determinant letters of $V$ from the display.

Use the low tensor insertion with an independent argument $\bigwedge^a V$ in place of the volume of $V$. At rank $a$ this argument is a line. The given relation is in the kernel for the whole line. This kernel on old data is a $\mathrm{GL}(V)$ submodule since the low map is equivariant. In particular it contains an irreducible copy with nonzero projection to the chosen old configuration. Here and below all other components of this copy are kept. The fact that the specified spectator coefficient need not itself be a highest tensor has no bearing on this step.

Extend this copy by the same multiplicity vector to stable rank. Tensor the multilinear $V$ positions with the sign representation, that is, transpose all their polynomial types. For clarity, every map in use is a sum of permutations on tensor powers with the usual exterior and site projectors. On an irreducible multiplicity space its matrix is unchanged on specialization as soon as the type has at most $a$ rows. Conversely every omitted type has more than $a$ rows. The stable insertion on the chosen old copy tensored with $\bigwedge^a V$ therefore has no output of length at most $a$, since at rank $a$ its entire restriction is zero. After transposition the tag argument is $\operatorname{Sym}^a$, and the ordinary output can have only types with **first part greater than $a$**.

Represent ordinary old letters by variables $Y$, and evaluate the tag argument at $x^a$ with $x$ a fresh letter. For the new letter write $x_i$ in slot $i$, and write $Y_i$ for the variables of that slot in the old alphabet. Use a sufficiently large old alphabet and an old vector with nonzero projection to the chosen configuration, possible since that projection stays nonzero on transposition. Work in labelled positions with the prescribed site characters. In these coordinates a transposed exterior slot becomes a symmetric slot. The character on interchange of two equal slot types acquires the extra sign of exchanging their $V$ blocks, so its exponent is
$$
                 q+|I\cap(A\cup\{u\})|\pmod 2 .
$$
This applies to old and new slots. In particular plain small sites with no $u$ have character exponent $q+H$ even, and are symmetric slots of degree one. Merge these slots by ordinary multiplication into position $0$ of degree $p-b+r$. This is faithful since these slots are symmetric under their permutations. Keep all other positions labelled. Denote the resulting polynomial by $F$. These operations are equivariant in the full ordinary alphabet containing $x,Y$ and hence preserve the stated first-part exclusion.

## 4. Reading the forced slots and signs

Temporarily retain only terms of $F$ having at least one $x$ in every slot of $S\cup M$. Since only $k'$ large positions are inserted by a summand with index $k'\le k$, the $k$ requirements on $S$ force $k'=k$ and all of $S$ to be the inserted large positions. The donor is thus in $S$ and has all of $A$ in it. It has no original letters. It must consume the entire $A$ block of the determinant. All remaining marker slots consequently retain their $A$ intersection. Each shifted marker was exactly $A$. Requiring $x$ in $M$ forces these slots to be literal markers missing some letter of $A$, exhausting the bound $b$ at $k$. No slot of $O$ can now be newly inserted. These include old large positions and old small positions missing at least one letter of $A$. The old configuration and its active slots are recovered, with the exception of the harmless ordering of identical slot types.

The corresponding part of $F$ is
$$
 c\, x_0^{p-b}\, x_h \!\!\prod_{i\in S\setminus\{h\}}\! x_i^2
             \prod_{i\in M}x_i\,G(Y_0,(Y_i)_{i\in M\cup O}),
 \qquad c\ne0.                                                    \tag{1}
$$
Here $G$ is the chosen nonzero old polynomial with its $r$ plain slots multiplied into position $0$. It has multidegrees $r$, $d_i-1$ for $i\in M$, and $d_i$ for $i\in O$. To justify the scalar, first fix a reading with labels and a donor choice. The exterior tag coproduct on $V$ becomes the symmetric coproduct, and wedging at individual sites becomes multiplication up to a common sign from the fixed ordering. On $x^a$ the required coproduct coefficient is nonzero, for example $a!/(2!)^{k-1}$ in the unnormalized coproduct convention.

Different donor choices give equal maps for the prescribed reading. Check this before transposition in labelled exterior coordinates. The ordered blocks on $S$ consist of a single $A$ block at the donor and one two-letter block at every slot, using $V\cup\{u\}$ for those pairs. In moving the donor, all necessary pair exchanges and moves of $A$ past a pair have even sign. In each shifted position the two tag letters also commute past the $H$ old letters with positive sign. All the shifted inputs equal $A$, and both these inputs and the $s+1$ outputs have even symbol parity. Thus every donor choice gives the same sign, including when the pair containing $u$ is moved from donor to shifted role. The choice and permutation of shifted positions do not cost a sign. Permuting literal positions gives the same sign twice, from the determinant singletons and the odd output symbols, while the marker inputs have even parity. Equivalently the prescribed insertion on the literal blocks already has its required site character.

For clarity, among slots with equal intersections the old and new assignments require symmetrization on the final positions. After transposition, permuting positions within $M$ of one intersection type acts with the same character on their old slots as on their output slots, because $q+|I\cap A|$ is unchanged. Multiplication by the corresponding $x_i$ therefore preserves that character. On the selected positions in $S$ without $u$ the new polynomial is symmetric. Permutations interchanging prescribed slots with other slots of $O$ fail the requirement on $x$ unless they already preserve the chosen sets. On the plain small group, the remaining symmetrization is just multiplication as in Section 3, and on old slots alone one already has the prescribed character. This proves (1) with a common nonzero normalization.

## 5. A rank test by commuting differential operators

Since $r\le k-w\le k-2$, choose $C\subseteq S\setminus\{h\}$ of size $r$. For each $i\in C\cup M\cup O$ introduce a separate auxiliary direction $Y_i'$ in the old letters and put
$$
 B_i = \partial_{x_i}(Y_i'\cdot\partial_{Y_0})
            -\partial_{x_0}(Y_i'\cdot\partial_{Y_i}).
$$
Apply the commuting differential
$$
 \mathcal D=
  \partial_{x_h}
  \prod_{i\in S\setminus(C\cup\{h\})}\partial_{x_i}^2
  \prod_{i\in C\cup M}\partial_{x_i}
  \prod_{i\in C} B_i
  \prod_{i\in M} B_i^{d_i-1}
  \prod_{i\in O} B_i^{d_i}.
$$

This operator must vanish on $F$. Indeed, the polynomial has total degree $a+r+L$ and there are $r+L$ bracket factors $B_i$. Under the factorial pairing, testing any monomial of the residue is equivalent to pairing with a product of $r+L$ two-letter alternating minors and the remaining $a-r-L$ single letters. Such products have first part at most $a$ because they are images of the tensor product of $r+L$ exterior squares and $a-r-L$ copies of the defining representation, each having first part one. This contradicts the support required for a nonzero pairing by Section 3.

On the other hand the explicit single-letter derivatives require $x$ in all of $S\cup M$, so only (1) enters. After those derivatives there is a single remaining $x_i$ at each $i\in C$, with no $Y_i$ there. Hence each corresponding $B_i$ must take its first term. Each $B_i$ for $i\in M\cup O$ must take its second term because its $x_i$ is absent. There are enough copies at position zero, since
$$
 p-b=a-2k+1-b\ge B+2k\ge L .
$$
The result is a nonzero scalar times $x_0^{p-b-L}$ times the full polarization of $G$ in $Y_0$ into the $r$ directions indexed by $C$, with $Y_i'$ substituted for $Y_i$ at every other old position. This is nonzero by polarization in characteristic zero. The contradiction proves joint injectivity at fixed $N$.

In particular at $k=2$ one has $w=2$, $r=0$ and $C$ empty. The forced set $S$ consists of just a donor and one shifted position. Its two donor choices have the same sign by Section 4. The test uses $\partial_{x_h}\partial_{x_{i}}^2$ there, with $i$ the other position, and needs no bracket on $S$. No minimum number of pairs other than the stated two positions is used.

## 6. Finite checks

The companion [endpoint test](endpoint.py) verifies 91,904 exterior donor and assignment signs, including $k=2$. At $H=1$ it also computes the low-site insertion in the original exterior alphabet, keeping exactly two spectators above $s+1$, all displayed large slots full in $A$, and at most two nonplain small slots. For the selected small ranks $a=5,7,9$ it checks columns of 11 nonempty old weight blocks modulo $1000003$, including three mixed-$k$ blocks, with 252,375 unshuffle terms before removing local zeros. Separately, it expands the bracket differential on two old colours over 75 degree profiles with 1,715 columns, including empty $C$ and empty $M,O$. See the [recorded counts](endpoint.txt). These component checks use the local hypotheses for the displayed reading. They do not test the full width bounds or replace the stable-rank argument.
