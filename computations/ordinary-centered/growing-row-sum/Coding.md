# Two scalar alphabets on a permutation space

Let $D\ge2$ and $q\ge2D$. Put
$$
 R=\lceil\sqrt q\rceil,\quad
 L=\lceil\log_2 R\rceil,\quad
 M=\left\lceil\log_2\left((D+1)\binom{R+2D}{D}\right)\right\rceil
$$
and
$$
 H=q+DR+(R+D)(2D+M+L+1)+M(2R+M)+(L+1)R .                    \tag{1}
$$
In particular $H=q+O(\sqrt q\log q)$ for fixed $D$. For $D\le R$, the estimate $\binom{R+2D}D\le(\mathrm e(R+2D)/D)^D$ gives $M=O(D\log(2R/D))$.

**Lemma.** Suppose $N\ge H$. Write $V_N$ for the sum-zero subspace on $N$ labels, and $R_i=\operatorname{Sym}^i V_N^*$. There is an injection of $\mathfrak S_N$-modules
$$
   \bigoplus_{\substack{u,v\ge0\\2u+v\le D-1}}
           \ \bigoplus_{r=0}^q R_v\otimes R_r
                  \ \longrightarrow\ \bigoplus_{j=0}^H R_j .       \tag{2}
$$

Use the full permutation representation $U_N$ on the left, which contains $V_N^*$. The right side is $\operatorname{Sym}^H U_N$ by splitting off the trivial line. We construct an injection between these permutation modules by assigning monomial orbits.

A source orbit specifies $u$ and a multiset of $N$ pairs $(\alpha_i,\beta_i)$ of nonnegative integers with sums $v,r$ respectively. We will encode this data by a multiset of $N$ nonnegative integers of sum $H$, assigning an output exponent to each original label. Equal output exponents must come from identical input pairs. Then, for each pair orbit, the stabilizer of the chosen output is a subgroup of the stabilizer of the input. The projection between the corresponding coset sets is onto, so the linear map sending each basis element to the sum over its fiber is injective and equivariant. Recoverability of the orbit data ensures these maps have disjoint images.

## Recording the pairs

Call a pair marked when $\alpha_i>0$. Keep every unmarked pair with $\beta_i<R$ at exponent $\beta_i$ for now. The remaining list has at most $R+D$ terms since at most $D$ are marked and at most $q/R\le R$ unmarked terms can have $\beta_i\ge R$.

Assign to a term in the list the key $\beta_i+R$ if marked and $\beta_i$ otherwise. Sort by increasing key, with ties broken by increasing $\alpha_i$. Reserve the exponents
$$
             R,\quad R+2^j\ (0\le j<L),\qquad
                      2R,2R+1,\ldots,2R+M-1.
$$
These are distinct because $R\ge2$ and $2^{L-1}<R$. On the integers at least $R$ use the increasing bijection $\psi$ to the integers at least $R$ excluding the reserved values. It increases an integer by at most $M+L+1$.

For a key $b$ preceded by $t$ marked terms in this order, use the output exponent
$$
                       \psi(b+2t+\mathbf1_{\mathrm{marked}}).
$$
The arguments of $\psi$ are nondecreasing. Consecutive terms are strictly separated if either is marked. Hence equal exponents in the list correspond to identical unmarked pairs.

Record $u$ and the ordered sequence of the $\alpha_i$ in this list, extended with zeros at the end to length $R+D$. There are at most $(D+1)\binom{R+2D}D$ choices by stars and bars. Assign each choice a distinct string of $M$ bits, for instance by lexicographic indexing starting at zero. For bit $j$ equal to one, $0\le j<M$, give a fresh zero pair exponent $2R+j$.

## Completing the degree

The total used is at most
$$
               q+DR+(R+D)(2D+M+L+1)+M(2R+M).
$$
The remaining weight is at least $(L+1)R$. Write it as $u'R+v'$ with $0\le v'<R$. Use $u'$ new zero pairs of exponent $R$ and increase one of them by $2^j$ for each set bit of $v'$, with a different pair for each bit. This is possible because $u'>L$. There are enough zero pairs for both operations since the total number of positive output exponents is at most their sum $H\le N$ and every initially nonzero pair already has a positive exponent.

Remove the reserved exponents to recover the ordered list and read the bits from the interval beginning at $2R$. Knowing the $\alpha_i$ in order gives the corrections $2t+\mathbf1_{\mathrm{marked}}$ after inverting $\psi$. The original $\beta_i$ are then determined. Nonreserved positive exponents below $R$ give all the other nonzero pairs. All remaining labels were zero pairs. The data are thus recoverable and the stabilizer condition holds. This proves the lemma. $\square$
