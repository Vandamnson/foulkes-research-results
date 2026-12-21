# Counting occupied factors in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The arguments here and in the earlier drafts cited below await independent mathematical review. There is no formal verification. The unrestricted conjecture remains open.

## 1. Crossing one box per factor

Let $b\ge a$ and $\lambda=(ab-B-p,B,\nu)$ be a partition of $ab$. Put
$$
    p=|\nu|,\quad h=\ell(\nu),\quad d=b-a,\quad H=\log a,\qquad
         c_\lambda=[s_\lambda](h_b[h_a]-h_a[h_b]).
$$
We work over the complex numbers. Zero rows are allowed as padding.

**Theorem 1.** Fix $\epsilon>0$. For all sufficiently large $a$ we have
$$
           \boxed{\qquad p\le(2-\epsilon)a,\qquad h\le a/H^3
                    \quad\Longrightarrow\quad c_\lambda\ge0.\qquad}                \tag{1}
$$
By [the area bound](../nearly-linear/Margin.md#1-a-bound-approaching-the-smaller-degree), denoted by M, the restriction on $h$ can be deleted when $p\le(1-\epsilon)a$. The main point of this paper is the range in which $p$ can cross $a$.

**Theorem 2.** Fix $0<\delta<1/8$. Along any sequence with $a\to\infty$, $b>a$ and
$$
 \begin{gathered}
       L=a/\sqrt B\longrightarrow\infty,\qquad L\le H^2,\qquad
       a/2\le p\le (2-4\delta)a,\qquad h\le\sqrt B/\log L,
 \end{gathered}                                                                  \tag{2}
$$
we have $c_\lambda>0$ eventually. Section 7 gives a relative formula. Neither theorem gives a numerical onset.

**Deduction of (1).** Take $\delta$ small enough that $4\delta\le\epsilon$. On any unbounded sequence of failures the diagonal is excluded and M gives $p>a/2$ eventually. By [the second row result](../quadratic-second/Second.md#1-result-and-outline), $B=o(a^2)$. Also $B+p>a^2/(10^7 H)^2$ by [redistribution](../redistribution/Comparison.md#1-the-proposed-bound). Hence $L\le H^2$ and $h\le a/H^3\le\sqrt B/\log L$ eventually. This contradicts Theorem 2.

**Plan.** In the binary extraction a factor is occupied if it uses a letter after the first two. We keep only a specified number of occupied factors and count the exterior letters in the same allowance. The derivative of the interpolated expression has a discrepancy at the boundary. It can be written exactly, and contains a large number of boxes in two kinds of factors that can be combined into new ones. We show that its total contribution, as well as the contribution omitted at the outset, is small relative to the positive terms.

The reason for the constant two is simple. In the absence of factors with just one transverse letter, at most $p/2$ factors are occupied. If many singleton factors are present, all those at a given scalar exponent give just one symmetric power. Their total degree may be distributed among many distinct pairs of scalar and transverse degrees. This argument uses the number of rows to bound the number of exterior letters that have to be distributed with them.

## 2. A positive reference count

Assume (2) and write
$$
   J=\lfloor(1-\delta)a\rfloor,\qquad
   R=\frac{\sqrt B}{(\log L)^{3/4}},\qquad
   \Pi=\prod_{v\ge1}(1-q^v)^{-1}.
$$
Thus $h=o(R)$, $B/a=o(R)$ and $a^{1-\eta}=o(R)$ for every fixed $\eta>0$. Constants may depend on $\delta$. The alphabet $X$ represents the transverse letters. Write $V_i=h_i(X)$ and
$$
                    H_{\ge2}=\sum_{i=2}^J V_i,\qquad u_i=\mathbf 1_{i=1}.
$$
Let $m\ge1$ and $\rho=(\rho_i)_{1\le i\le J}$ be a list of partitions with $j=m+\sum|\rho_i|\le J$. Use M (3)–(6) with these cutoffs. In particular put
$$
 \begin{aligned}
   A_{\rho,m}&=[s_\nu]\,h_m[H_{\ge2}]\prod_{i\le J}s_{\rho_i}[V_i],\\
   E_\rho&=|\rho_1|+\sum_{i\le J}n(\rho_i),\quad n(\tau)=\sum_{j\ge1}(j-1)\tau_j,\\
   K&=B-a-1+m-E_\rho,\qquad
   D_\rho=\prod_{i,\square\in\rho_i}(1-q^{h(\square)})^{-1},
 \end{aligned}                                                                  \tag{3}
$$
where $h(\square)$ is hook length. Our reference number is
$$
            \mathcal B=\sum_{\rho,m:\ K\ge2}
                        A_{\rho,m}\,[q^K]\,\Pi D_\rho.                             \tag{4}
$$
Only $\sum i|\rho_i|+2m\le p$ matters. The restriction $K\ge2$ avoids small zeros after one part is excluded.

An equivalent description without the restriction on $K$ uses pairs $(i,v)$ where $1\le i\le J$ and $v\ge u_i$. Each pair with multiplicity $n_{iv}$ supplies $h_{n_{iv}}[V_i]$. Marked factors of count $m$ use $h_m[H_{\ge2}]$ and carry scalar exponent $-1$ per factor. Including a partition of size $X_0$ from $\Pi$, the grade condition is
$$
                   X_0+\sum v n_{iv}=B-a-1+m .                                  \tag{5}
$$
Take total count $m+\sum n_{iv}\le J$ and extract $s_\nu$. The Cauchy identity followed by principal specialization gives exactly the sum without the restriction. When $X_0\ge2$, the contribution is included in (4) even with the restriction. Indeed in expanding the pair product for fixed $X_0$, every list that occurs satisfies $K\ge X_0$ by the minimum exponent $E_\rho$. We shall produce only outputs with $m=1$, a marked $V_2$, no singleton factors and $X_0\ge2$.

## 3. A counting lemma

We give a uniform estimate for a family of inputs to be used three times. The inputs consist of

* a multiset of retained pairs $(i,v)$ with $2\le i\le J$ and $v\ge0$, having character $\prod h_{n_{iv}}[V_i]$,
* singleton factors recorded as multiplicities $t_v$ at scalar exponents $v\ge0$, giving the product of single rows $\prod_{v:t_v>0} V_{t_v}$, and
* a specified list of $o(R)$ further positive row degrees, giving the product of their $V_i$.

We allow polynomially many possibilities for the further list and any auxiliary labels, uniformly apart from the choices of retained and singleton pairs. More generally $\exp(o(R))$ such choices suffice. A repeated block of $k$ identical rows requires specifying the degree and $k$ only. The number of rows in the list is uniformly $o(R)$. In the following statement $c_0>0$ and $C_0$ are fixed.

**Lemma 3.** Suppose the transverse degrees sum to $p$, and the singletons and further list together have total transverse degree at least $c_0a$. Write $T=\sum v t_v$ and let $X_0\ge0$ satisfy
$$
                   X_0+T+\sum v n_{iv}\le B+C_0 a .                              \tag{6}
$$
Sum the multiplicities of $\nu$ in the input characters weighted by the ordinary partition number $\mathsf p(X_0)$. The total is at most $e^{-cR}\mathcal B$ for some $c>0$. The conclusion also holds with a uniform multiplier $\exp(o(R))$.

**Number of new pairs.** Set
$$
       N=\lceil C_1\max(R,\sqrt T)\rceil,\qquad
       U=\lceil C_2 N^2/a\rceil,\qquad P=NU.
$$
Choose $C_1$ large and then $C_2$ sufficiently large, both constant. We have $N=O(\sqrt B)=o(a)$, $P=o(B)$ and $P/a\to\infty$. We need scalar room $P$ for $N$ pairs of positive scalar exponent at most $U$. The singleton multiplicities already release $T$. If $\sqrt T\ge R$ then $P=o(T)$ since $\sqrt T/a=O(1/L)$. In particular $T\ge3P$ eventually.

**Finding scalar room.** If $T\ge3P$, leave all retained pairs unchanged. Otherwise $N=\lceil C_1 R\rceil$, and there are two possibilities.

* If $X_0\ge B/4$, leave the retained pairs unchanged and allow the final partition size to fall by at most $2P$.
* If $X_0<B/4$, there is already room when the retained scalar sum is at most $B/2$. For a larger retained sum remove
$$
                            m_0=\lceil 24 aP/B\rceil
$$
retained factors of largest scalar exponent, breaking ties by a fixed rule. Their scalar sum is at least $3P$ since there are at most $2a$ factors. If fewer are present remove all of them, which also suffices. The removed factors become further individual rows, by the inclusion of a symmetric power into the tensor product of one factor with the smaller symmetric power.

In the removal case
$$
          m_0=O\left(\frac{\sqrt B}{(\log L)^{9/4}}\right)
                        =o(R/\log L).                                           \tag{7}
$$
This is the reason for taking $R$ somewhat smaller than $\sqrt B$.

**Distributing the rows.** The singleton factors now give at most $1+\sqrt{2T}$ individual rows by counting distinct positive scalar exponents. Together with the further and removed factors this is at most $N/10$ upon increasing $C_1$. Their total degree $Q$ belongs to $[c_0a,2a]$. Use a mark $V_2$ and $N$ further degrees of sum $Q-2$, each in $[D/2,2D]$ where $D=(Q-2)/N$. We have $D\to\infty$ and $2D<J$. Any such ordered list together with the mark is dominated by the original list of rows padded by zeros. Indeed up through the length of that list its prefix averages are at least $10Q/N$ and the new entries are at most $2Q/N$. Thus the old tensor product embeds in the new one by successive unit transfers and Pieri, as in [M, Section 6](../nearly-linear/Margin.md#6-splitting-the-reserved-row).

Choose the new degrees together with their scalar exponents from $1$ to $U$ to give distinct pairs avoiding all remaining pairs. There are at least
$$
                           \frac{(UD/32)^{N-1}}{N!}                              \tag{8}
$$
choices as unordered sets. In fact at most $4a/D=O_{c_0}(N)$ old pairs have degrees in this interval. For the first $N-2$ positions choose each degree within $D/8$ of $D$, on the side opposite the accumulated deviation from the mean, with either side allowed at zero. The deviation stays within $D/8$. This gives at least $UD/32$ choices per position after excluding forbidden pairs, since $UD\ge c_0 C_2 N/2$. For the last two choose a common scalar exponent and one degree within $D/8$ of $D$, forcing the last degree by the sum. It is within $D/4$ of $D$. Each forbidden pair excludes at most two choices, and equality of the last pair with the preceding one excludes at most $U$ choices. This proves (8) for large $C_2$. No new row factor is symmetrized with another, even if their transverse degrees agree.

The output has at most $p/2+N+1\le J$ factors, including the mark. Choose its partition size $X'_0$ by (5). The margins above give $X'_0\ge2$. In fact $X'_0\ge X_0$ except possibly in the first case with $X_0\ge B/4$, when $X'_0\ge X_0-2P$. In that case the [Hardy–Ramanujan formula](https://dlmf.nist.gov/27.14.E8) gives
$$
           \mathsf p(X_0)/\mathsf p(X'_0)
                         \le \exp\big(O(1+P/\sqrt B)\big)=\exp(o(N)).            \tag{9}
$$
Here we used $P/(N\sqrt B)=O(N^2/(a\sqrt B))=o(1)$. In all other cases use monotonicity.

**Counting preimages.** Fix $N,T,Q$ and an output. The new pairs are a subset of the $O_{c_0}(N)$ pairs in the indicated degree interval. This costs at most $\exp(C_3 N)$ choices with $C_3$ independent of $C_2$. The number of singleton profiles is at most $(p+1)\mathsf p(T)$, by recording the zero exponent separately. The logarithm is $O(H+\sqrt T)=O(N)$.

The removed pairs require care when $L$ grows very slowly. For a fixed number $1\le m_1\le m_0$ of removals, the number of possible multisets with degree sums at most $2a$ and $2B$ is bounded using
$$
         \prod_{i\ge1,\ v\ge0}(1-y e^{-u i-zv})^{-1},\qquad
            u=m_1/a,\quad z=m_1/B,\quad y=m_1^3/(aB).
$$
Here $y=o(1)$ by (7), and the log of the product is $O(y/(uz))=O(m_1)$. Each admissible term has weight at least $y^{m_1}e^{-4m_1}$. The log of the count is therefore
$$
       O\left(m_1\left(1+\log\frac{aB}{m_1^3}\right)\right)=o(R),
$$
uniformly by (7), since the expression is increasing up to the bound in (7) for large $L$. At a constant multiple of $\sqrt B/(\log L)^{9/4}$ the logarithm is $O(\log L)$. This avoids recording each pair separately at a cost of order $\log a$.

Once the new and removed pairs, the singleton profile and the further list are known, we have the entire input character. The scalar sizes and all grouping parameters have at most polynomially many choices. By (8) the logarithm of the number of outputs per input is at least
$$
                   N\log(c_0 C_2/64)-O(H).
$$
The constants in the linear costs above are independent of $C_2$. Choose $C_2$ large enough that the number of outputs outweighs all preimage costs and (9) by a factor at least $e^N$ for large $a$. Each output carries at least the input character multiplicity. Summing over the polynomially many groups and using $N\ge R$ proves Lemma 3.

**Positivity.** In (2), $\mathcal B>0$. Use the preceding choice of pairs with $N=\lceil C_1R\rceil$ and total $p$ including the mark, without any old pairs. The list $\nu$ has length $o(N)$, so it dominates the resulting list of degrees by the same prefix argument. Its Schur character occurs in the product with degrees $\nu_i$ by Pieri. The scalar cost is $o(B)$ and (5) leaves a partition size at least two. This proves the assertion.

## 4. Tagging the occupied factors

Use (5) of M with interpolation parameter $s\in[0,1]$, now writing $U_0=q^a$, $V_0=q^b$ and $x=(1-s)V_0+sU_0$. In particular
$$
 \begin{gathered}
    G=\prod_{i=1}^a\frac{1-q^{b+i}}{1-q^i},\qquad
    \mathcal L(z^j)=L_j=
        \prod_{v=0}^{j-1}\frac{(1-U_0q^{-v})(1-V_0q^{-v})}
                                {(1-U_0V_0q^{-v})(1-xq^{-v})},\\
    \mathcal H(X)=\sum_{i\ge0}V_i,\quad H_+=\mathcal H-1,\quad Y=X/q,\quad
          \mathcal S[F]=\sum_{n\ge0}h_n[F].
 \end{gathered}
$$
Use a new letter $y$. Apply all operations through degree $J$ in $y$, then sum its coefficients. Denote this operation by $\mathcal T$. We shall need $\mathcal L$ only on $z^j$ with $j\le J$. Put
$$
        P(z)=\mathcal S\left[yz\sum_{i=1}^J
                     \frac{1-xq^{1-i}}{1-q} V_i\right],\qquad
             E=\frac{1}{\mathcal H(yX)\mathcal H(yY)} .                          \tag{10}
$$
All formulas are in fixed transverse degree $p$. The letter $y$ counts one per occupied factor of any positive transverse degree and one per exterior box, whereas $z$ counts only occupied factors.

Let $c^0$ be the difference obtained by extracting $q^B s_\nu$ from the value at $x=U_0$ minus the value at $x=V_0$ of
$$
                        (1-q)G\,\mathcal T E\,\mathcal L[P(z)] .                  \tag{11}
$$
Here and below $\mathcal T$ acts on the entire product to its right. This is the binary Weyl extraction of M (7) with a cutoff on both the tag and the transverse degree at a single factor. In fact when $j$ occupied factors are specified, $G L_j$ gives the pure binary rectangle of sides $a,b-j$ at $x=U_0$ and $b,a-j$ at $x=V_0$. The occupied factors in (10) have the correct finite scalar levels at either endpoint since $i\le J<a$. The exterior factors record the two sets of roots involving a transverse letter.

**Omitted terms.** We claim $|c_\lambda-c^0|\le e^{-cR}\mathcal B$. To check this, expand the true endpoints into pairs of positive transverse degree $i$ and scalar exponent $v\ge0$, with the actual cap and number of factors. Singleton pairs have $i=1$. Bound the pure rectangle by $\Pi$ coefficientwise by counting partitions. Each of the two exterior degrees is at most $h$ in a term contributing to $\nu$, by the vertical strip rule. Bound each exterior power by that many ordered singleton rows. They use $o(R)$ rows and lower the scalar grade by at most $2h$.

If any $i>J$ occurs, take out all such factors as individual rows by tensor inclusion. There are only a bounded number. Their degrees and scalar exponents can be recorded with polynomially many choices by the grade condition. They supply the required positive fraction of $a$ in Lemma 3. Otherwise let $j$ be the occupied count, $n_1$ the singleton count and $e$ the sum of the exterior degrees. If $j+e>J$ then
$$
                2J<2j+2e\le p+n_1+e,\qquad n_1\ge\delta a                       \tag{12}
$$
eventually by (2). Thus Lemma 3 again applies. This bounds the difference, including both monomials from $1-q$.

**The derivative.** Differentiate (11) as in M (7). After extracting the factor $q^{a+1}(1-q^d)G$, the integrand is
$$
 \begin{aligned}
 &\mathcal T E\,\mathcal L[P(z)C(z)],\\
 C(z)&=\sum_{k\ge1} f_k x^{k-1}
        \left(\frac{P(z/q^k)}{P(z)}-1-
                z^k y^k\sum_{i=1}^J h_i(Y^k)\right),\quad
                      f_k=q^{k-1}(1-q)/(1-q^k).
 \end{aligned}                                                                  \tag{13}
$$
In $Y^k$ the letters are individually raised to the $k$th power. To use the exterior recursions replace $C(z)$ by
$$
       C^\ast(z)=\sum_{k\ge1} f_k x^{k-1}
             \left(\frac{P(z/q^k)}{P(z)}-1-z^k H_+((yY)^k)\right).               \tag{14}
$$
This changes a tag $y^k$ to $y^{ki}$. It is a genuine change. After applying $\mathcal T$ the discrepancy consists exactly of terms with
$$
                        j+e+k\le J<j+e+ki,\qquad 2\le i\le J ,                   \tag{15}
$$
where $j$ is the count in $P(z)$ before multiplication by $z^k$. The terms with $i>J$ in (14) are beyond the cutoff automatically. The next section bounds (15).

## 5. Passing to unrestricted scalar exponents

We state a coefficient bound used twice. For $i\le J$ consider the scalar alphabet
$$
              Z_i=(q^{u_i}-xq^{1-i})/(1-q)
$$
with either $u_1=0$ or $u_1=1$, and all other $u_i=0$. The Cauchy expansion of $\mathcal S[yz\sum_i Z_i V_i]$ has lists $\alpha$ and products as in M (5). Use $E_\alpha=u_1|\alpha_1|+\sum n(\alpha_i)$. Whenever $\sum|\alpha_i|\le J$ and $\sum i|\alpha_i|\le p$ the subtracted terms of
$$
             Q_\alpha=\prod_{i,\square\in\alpha_i}
                                      (1-xq^{1-i-u_i+c(\square)})
$$
start in degree at least $\delta a/2$. Indeed $\max(i,\ell(\alpha_i))\le J$ on a nonempty component and $\min(i,\ell(\alpha_i))\le\sqrt p$. The same bound holds for all subtracted terms defining $L_{j'}$ with $j'\le J$.

For any $k\ge1$ and $0\le l\le B+C_0a$ we have, uniformly in $s$,
$$
  \left|[q^l]\,(1-q^d)f_k\,G L_{j'} Q_\alpha D_\alpha\right|
                     \le \exp(o(R))\,[q^l]\,\Pi D_\alpha.                      \tag{16}
$$
The same bound holds if $f_k$ is omitted. To prove this, take $q_\ast=\exp(-c_1/\sqrt B)$ for a sufficiently small absolute $c_1>0$. By the partition estimate cited in (9), for $0\le v\le X_0\le B+C_0a$ we have
$$
        \mathsf p(X_0-v)/\mathsf p(X_0)\le a^{C}\,q_\ast^v .
$$
Apply this to the residual partition size after each monomial from $D_\alpha$. The sum of absolute coefficients of the remaining corrections at $q_\ast$ is bounded by
$$
     \frac{4}{1-q_\ast}\exp\{O((a+\sqrt B)e^{-c_2 L})\}=\exp(o(R)).
$$
For the quotient $G/\Pi$ use its two tails as in M, for $L_{j'}$ and $Q_\alpha$ the preceding lower bounds on exponents, and for $f_k$ a single geometric series. Convex expansion of $x$ preserves the estimate. This proves (16).

**Using the bound.** At fixed $j$ and transverse degree, the right sides of (16) can be summed over $\alpha$ with the factors $q^{E_\alpha}$ and the transverse multiplicities restored. By Cauchy and principal specialization the result uses exactly the unrestricted scalar exponents $v\ge u_i$ with multiplicities $n_{iv}$ and character $\prod h_{n_{iv}}[V_i]$. This passage is an equality of positive sums after applying the bound. It needs no estimate on the number of lists. Restrictions involving just the counts or the transverse degree persist in the passage.

**The discrepancy (15).** Bound $h_i(Y^k)$ by the character of $k$ ordered rows $V_i$, with shift $-ki$, by the trace of a cycle. After removing the $e$ exterior letters as in Section 4, the actual power $z^{j+k}$ gives $L_{j+k}$. In applying (16) expand $x^{k-1}$ first. Its powers start at $a(k-1)$ and its absolute coefficient sum is one. Since $ki+e\le p$, only $k\le (B+p)/a+1=o(R)$ can contribute. We now have (6) with the further list consisting of the $k$ ordered rows and the exterior letters. Indeed $2J<2j+2e+2ki\le p+n_1+e+ki$, hence $n_1+ki\ge\delta a$. Use Lemma 3, summing over the polynomially many choices of $i,k,e,j$, the exterior split and the scalar shift. Thus replacing (13) by (14) costs at most $e^{-cR}\mathcal B$, uniformly before integration.

## 6. The shifted terms

We apply [the exterior recursions of A](../linear-area/Area.md#3-removing-the-exterior-factors) as organized in [M, Section 3](../nearly-linear/Margin.md#3-counting-levels-and-rows). Here A denotes the linear area draft cited in M. We explain the changes in detail.

Replace the two exterior alphabets by $yX,yY$, keep (10) as $P$ and use (14) for the initial expression. The column projection of $C^\ast$ vanishes. Indeed only the singleton part of $P$ contributes to a column, and $(yY)^k$ is exactly the substitution in the column identity of A. For the ratio $P(z/q^k)/P(z)$ the two levels at depth $v$, $1\le v\le k$, are now
$$
         \mathcal S\left[yzq^{-v}\sum_{i=1}^J V_i\right],
         \qquad \mathcal S\left[-yzxq^{1-v}\sum_{i=1}^J q^{-i} V_i\right].      \tag{17}
$$
Their positive singleton portion is $\mathcal H(yzq^{-v}X)$. Thus exactly the same divisions by singleton portions apply as in A (7). In particular the quotient of the cycle trace by the mean has numerator $\mathcal H((yY)^k)$, which explains the choice of (14).

The moment identity A (9) is used on terms $(1-z)F$. The $z$ degree of every term in $F$ is strictly less than its $y$ degree. Indeed a divided difference loses at least one $z$ power relative to the maximum, and the term $[k]_z H_+((yY)^k)$ also has this property. In the projection correction the same holds after division by $z-1$, with the cancellation at one taken first at each $x,y$ degree. All other factors have $z$ degree at most $y$ degree, and shifts preserve the two degrees. Hence $L_{J+1}$ is never needed. This verifies the recursions through the tag cutoff.

The factor left untouched by these recursions is
$$
      A(z)=P(z)/\mathcal H(yzX)=\mathcal S\left[yz\sum_{i=1}^J Z_i V_i\right],
                 \qquad u_1=1 .
$$
The main term, with the common multiplier in (13), is
$$
           \mathcal T\mathcal L\left[A(z)
                       \big(\mathcal S[yz q^{-1}H_{\ge2}]-1\big)\right].
$$
Consequently its contribution before integration is
$$
        \sum_{\rho,m} A_{\rho,m}\,[q^K]\,(1-q^d)G D_\rho Q_\rho L_j,              \tag{18}
$$
with exactly the cutoff of (3). The sum here includes $K=0,1$.

**Tag charges.** As in M, give a remainder term order $r=k-1+\sum h'+\sum l\ge1$, with shifts $h'$ and negative level occupations $l$. The symbol $h'$ has no relation to the height $h$ in (2). There is an outside factor of degree at least $ra$, total absolute coefficient sum at most $C^r$ including choices, and the one factor $f_k$ of (13). The remaining factors besides $A(z)$ are the positive levels $h_n[H_{\ge2}]$ and at most $C r$ individual rows, each of the latter with at most its size as a numerical weight. Write $W$ for the total size of the individual rows.

For clarity, the charge of a factor in the following list means its exponent of $y$. Constant factors may be dropped.

* A positive level at depth $v\le r+1$ has charge $n$ and downward shift $vn$. There is at most one such level per depth.
* A singleton portion, a divided difference, or an ordinary row from the quotient of a cycle trace has charge equal to its size $i$ and shift at most $(r+1)i$. The trace bound is homogeneous in $y$. A projected column is bounded by singleton rows with the same total charge. Each box of such a column costs one tag since only singleton terms can contribute to it.
* An ordered row of size $i$ from a negative level in (17) has charge one and downward shift $v-1+i\le r+i$.

These are precisely the factors of M (8)–(9), including the projected correction. In particular the raw downward shift is at most $(r+1)J+W$, and any contributing term satisfies
$$
                   r=O(B/a),\qquad E_\alpha\le B+O(a)                           \tag{19}
$$
for the initial list $\alpha$ in $A(z)$. Here $W\le p$, $a-J\ge\delta a$ and the other factors of (16) start at nonnegative powers. This gives formal convergence and component heights $O(\sqrt B)$.

**Large total size of individual rows.** Suppose $W>r(a-J)/2$. Then $r=O_\delta(1)$ and $W\ge\delta a/2$. Use (16) on the initial lists without any further assignments. All individual rows can be kept as the further list of Lemma 3. Their numerical weights and the choices of their sizes, powers of $z$ and scalar shifts cost only a polynomial. They are bounded in number. We can omit the noncolumn restriction for this upper bound.

Expand the other positive levels into their factors at scalar exponents $-v$, one depth at a time. For each transverse size $i\ge2$ these give pairs distinct from those at nonnegative exponents in $A(z)$. Translate all the scalar exponents for $i\ge2$ up by $r+1$. The increase is $O(a)$ and no new coincidences occur. Singleton exponents from $A(z)$ are already positive. The result satisfies (6), with polynomially many choices of the depths, their total occupations and the count from $A(z)$. There is no need to record a separate choice for each size at a depth. After translation the scalar exponent identifies the old depth or tells us it came from $A(z)$. Thus Lemma 3 bounds all these terms by $e^{-cR}\mathcal B$.

**Small total size of individual rows.** Suppose $W\le r(a-J)/2$. Keep the deepest nonempty positive level as the mark, or form an artificial marked pair when there is no such level, exactly as in M, Section 3. For the latter step delete the column part of the auxiliary product, justified by the projected identities at fixed tag. Insert the other positive levels by strips as in M (11). Insert individual rows by single boxes as in M (12)–(13). All individual sizes are at most $J$, either by tag degree or by (17). In particular no index beyond the allowed cutoff is introduced. The new count $j$ is at most the original tag, since every inserted row costs at least one tag and a marked pair taken from two singletons costs only one in the output. No tag constraint is placed on reverse sums used only as positive upper bounds.

The essential improvement over charging by $p$ is the following. At the intermediate strip list let $j_2$ count all factors of sizes at least two there, including those of the initial list. The strips cost $rj_2$ in scalar shift, as in M (11). The retained level costs $rm$ relative to its marked weight, or zero in this estimate for an artificial mark. By the charges above the individual rows cost at most $r$ times their original tag plus $W$. These three tag counts are disjoint. Thus the total downward charge in the comparison is at most
$$
                       rJ+W\le ra-r(a-J)/2.                                     \tag{20}
$$
The same estimate for starting degrees costs in addition $O(r\sqrt B)$ for the individual box insertions, since the heights are $O(\sqrt B)+O(r)=O(\sqrt B)$ by (19). This gives a delay of at least $r(a-J)/3$ relative to the main term.

For use on any positive radius $q_0=e^{-t}$ with $1/t\le C\sqrt B$, put $F_\rho=q^{E_\rho}D_\rho Q_\rho$. In M (11)–(13) the numerator and moment bounds now use the minimum exponent $\delta a/2$ proved in Section 5. In particular each weighted box insertion costs at most
$$
               \frac{(1-q_0)p\exp(O(t\sqrt B))}{1-\exp(-\delta at/2)}
                                  \le\exp(o(at)).
$$
This uses $at\gtrsim L\to\infty$ and $p\le2a$. The change of moment costs at most $\exp(O(r e^{-\delta at/2}))$ since all positive levels count in the original $z$ degree, and the strip numerator correction costs $\exp(O(rtp e^{-\delta at/2}))$. As in M assign to lists before specializing the radius, by splitting absolute transverse multiplicities under their positive bounds. With the common outside factors and $f_k$ set aside, the sum assigned to a final list at order $r$ is bounded by
$$
              A_{\rho,m}\, q_0^{-m}F_\rho(q_0)L_j(q_0)
                                         \exp(-c_\delta rat).                   \tag{21}
$$
All constants raised to the power $r$ are absorbed here since $at\to\infty$.

## 7. Relative comparison

Write $Z=G D_\rho Q_\rho L_j$ and define
$$
 \begin{aligned}
   \mathcal M&=\sum_{\rho,m} A_{\rho,m}\int_0^1 R_{\rho,m}(s)\,ds,\\
 R_{\rho,m}(s)&=
 \begin{cases}
 [q^K]\,(1-q^d)\Pi D_\rho,&K\le a^{19/10},\\[3pt]
 \displaystyle \frac{e^{tK}(1-e^{-td})Z(e^{-t})}{\sqrt{2\pi \sigma^2}},
                                               &K>a^{19/10}.
 \end{cases}
 \end{aligned}                                                                  \tag{22}
$$
The cutoff is $j\le J$, $i\le J$ as in (3), with coefficients at negative indices read as zero. For large $K$ use the positive solution of $-\partial_t\log Z(e^{-t})=K$ with $cK/(p+\sqrt K)\le1/t\le C\sqrt K$ and put $\sigma^2=\partial_t^2\log Z(e^{-t})$.

The main calculation (18) together with (21) is $(1+o(1))\mathcal M$ by [M, Section 7](../nearly-linear/Margin.md#7-coefficient-extraction). We give the parameter checks for that use. Through $K<(a-J)/3$ there are no assigned terms and all upper corrections start later. The minimum degree $\delta a/2$ suffices here, since $(a-J)/3\le(\delta a+1)/3$. At larger $K$ all lists use $O(a)$ hooks and at most $J$ moments. The log corrections on the disk there are $O((1/t+a)e^{-c_\delta at})=o(1/t)$. For $K>a^{19/10}$ the circle has $1/t\gtrsim a^{9/10}$, and the loss for the error integral relative to the main one is $O(\sqrt{1+pt})$, absorbed by (21). For $K\le a^{19/10}$ the small-index circles give $at\gtrsim a^{1/20}$. The polynomial losses and the possible lower-bound loss $\exp(2ta^{4/5})$ in M (26) are again absorbed by (21). The Gaussian inversion, the small-mean shift and the lower bounds in M only require $p=O(a)$ in the estimates on the hook part. The separate comparison for splitting a large row in M is unnecessary here.

**Comparison to the reference count.** Uniformly in (2),
$$
                            \mathcal M\ge e^{-o(R)}\mathcal B.                     \tag{23}
$$
For $K\ge2$ in the small range removal of the part $d$ costs at most a factor $K+1$. If there is a hook, use a hook of length one to see that $(1-q^d)\Pi D_\rho$ has nondecreasing coefficients and sum its shifts by multiples of $d$. Without hooks the same argument works for $d>1$. For $d=1$ use monotonicity of partitions without ones starting at two, with the count at zero at most that at two. In the large range the elementary bound
$$
      [q^K]\,\Pi D_\rho\le e^{tK}\Pi(e^{-t})D_\rho(e^{-t})
$$
compares to (22) at the very same radius. The variance and $(1-e^{-td})^{-1}$ cost at most polynomial factors. The log correction is bounded by $O(a e^{-c_\delta L})=o(R)$. This proves (23).

Adding the three contributions bounded by Lemma 3 gives
$$
                  c_\lambda=(1+o(1))\mathcal M+O(e^{-cR}\mathcal B)
                             =(1+o(1))\mathcal M>0.                              \tag{24}
$$
Strictness uses the positivity after Lemma 3. This proves Theorem 2.

## 8. Examples and limitations

Here is a family above $p=a$ with a positive source and a growing number of rows. Set
$$
 \begin{gathered}
 b=a+1,\quad B=2\left\lfloor a^2/(2\log a)\right\rfloor,\qquad
       h=\left\lfloor a/(\log a)^3\right\rfloor,\quad w=2\lfloor3a/8\rfloor,\\
               \nu=(w,w,2^{h-2}),\qquad p=2w+2(h-2).
 \end{gathered}
$$
Here $p/a\to3/2$, $L\sim\sqrt{\log a}$ and (2) holds for every fixed $\delta<1/8$. For large $a$ take a squared initial determinant on $h+2$ vector arguments and an initial four by four determinant to the power $w-2$. The highest weight begins with four parts equal to $w$ followed by $h-2$ twos. Every argument used so far has degree at most $w$.

Use disjoint pairs of the $a$ arguments for binary determinants with even powers at most $2\lfloor(b-w)/2\rfloor$, summing to $B-w$. There is room eventually since $b-w\sim a/4$ and $B=o(a^2)$. Complete to degree $b$ on each argument using the first coordinate. The new weight is $(ab-B-p,B,\nu)$. On generic real arguments with positive first coordinates every summand of the symmetrization is positive. We obtain
$$
                        0<[s_\lambda]h_a[h_b]<[s_\lambda]h_b[h_a]
$$
eventually. These partitions approach first-row fraction one.

The height hypothesis in (2) is used when the two exterior powers are bounded by lists of individual rows. For the terms subject to Lemma 3, those lists must fit alongside the compressed singleton groups. Also, at area $2a$ the inequality (12) ceases to force a positive fraction in singletons. It would be necessary to control groups of transverse degree two or to use a different comparison there.

The [finite calculations](crossing.txt) include cases with $p\ge a$ and positive equal multiplicities. They give no numerical onset for strictness. The argument does not settle the case of arbitrary height at $p=a$ or exclude either limiting first-row fraction in [the earlier reduction](../binary-minors/Minors.md#11-consequences-for-possible-failures).
