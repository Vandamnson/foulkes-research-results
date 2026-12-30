# Splitting the ordinary markers at full height

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## 1. Result

Fix a tail $\mu$ of length $a-1$, and put
$$
   q=\mu_1=a+s,\quad s\ge2,\quad H=s-1,\qquad
   S=\sum_i(\mu_i-a-1)_+,\qquad B=S+H .
$$
Write $\lambda(N)=(N-|\mu|,\mu)$.

**Theorem (proposed).** If $a\ge2B+22$, then for every $b\ge a+2$
$$
\begin{aligned}
 [s_{\lambda(ab)}]h_a[h_b]
 &\ \le\ [s_{\lambda(aq)}]h_a[h_q]\\
 &\ \le\ [s_{\lambda(a(a+2))}]h_{a+2}[h_a]\\
 &\ \le\ [s_{\lambda(ab)}]h_b[h_a].
\end{aligned}                                                        \tag{1}
$$
Thus the single condition $a\ge\max(2B+22,4S+18)$ gives the ordinary comparison at all $b>a$, using the [adjacent result](../adjacent-all-levels/Proof.md) at gap one whenever the label is a partition. For example, if $\mu_2\le a+1$, the condition $a\ge4(s-1)+22$ suffices. There is no restriction on the number of parts equal to $a+1$.

This sharpens [Two extra sites](../full-height-all-gaps/Proof.md), abbreviated TS. It removes the $3B$ requirement there. The changes concern which markers are inserted separately, the rank of the first reading at a split, and the degree bounds on the polynomial used for the second reading. The proof given here uses no chain of minors for (1). The unrestricted conjecture remains open here.

## 2. Selecting the two groups

Use TS, Sections 1–3. Dominance of all three labels follows as there since $a>B$. In the unrestricted source of type $\rho'$, with
$$
                 \rho=(q-\mu_{a-1},\ldots,q-\mu_1),
$$
there are $a$ sites on $E=A\oplus V\oplus\mathbb C u$, with $\dim A=H$ and $\dim V=a$. The last letter $u$ is absent. The number of omissions of $A$ is $B$. For the leading tensor at $j$ markers of sizes at most $H$, write
$$
 \beta_i=H-|I_i|,\quad
 \beta=\sum_i\beta_i,\quad
 t=\#\{i:\beta_i>0\},\quad
 \gamma=\sum_i\lfloor\beta_i/2\rfloor .
$$
Let $w$ count the active sites larger than the minimum $s$. We have $2\gamma\le\beta\le B$ and $t+\gamma\le\beta$. As in TS, filter by the least tuple $(\beta,t,\gamma,w)$, take linear complements, and use the entire vector of the chosen complement in each construction.

At $j\ge2$ use the single cutoff
$$
                n_0=\max\{4,t,\lceil(B-w-\beta+t)/2\rceil\}.         \tag{2}
$$
For $j\le n_0$ take $p=0$ and $n=j$. For $j>n_0$ let $p$ be the greatest odd integer at most $j-n_0$ and $n=j-p$. Thus $n\ge t$, and in a split $n=n_0$ or $n_0+1$.

Use the same nominal omission pairs, prefixes and coefficient readings as in TS, with the smaller polynomial degree bounds below. In detail, put $D=2(n+\gamma)$. The unsplit pair is $(D/2-1,D/2+1)$, of equal parities, while the split pair has odd entry $p$ and even entry $D$. At a fixed reading these determine the construction, including $p$. In the split case the first group of $p$ markers receives one distinct tag per marker at the first maximum, so all those markers have size $H$. All the deficiency occurs on the $n$ spectator markers.

## 3. Fresh letters for the first reading

Consider any split in Section 2 at a nonzero selected tuple. Take $d$ greatest among its nonzero monomials, where $d$ counts markers missing a letter of $A$, including all $t$ deficient markers. Project the coproduct onto terms where the first $p$ markers are ordinary and the $n$ remaining markers contain exactly $\min(d,n)$ markers missing a letter of $A$. The projection is nonzero. Indeed on a monomial at $d$ one can choose these spectators to contain every deficient marker since $t\le n$. Multiplying back counts all allowed choices positively since the signed coproduct and the product use the same permutation signs. The result is a diagonal map in the old monomial basis.

Fix the spectator tuple and freeze the nonsmall active factors. Their nonzero projections into this block combine before taking the first reading. The first reading preserves these choices, including the number of spectators missing a letter of $A$.

On the first $p$ markers and the old small sites let $N'=a-n-w$ be the number of positions and $f$ their total omissions of $A$.

If $d\ge n$, every spectator misses at least one letter of $A$. All deficient markers are among these spectators, so they cost at least $\beta+n-t$ omissions in total. Thus
$$
                    N'+f\le a+B-w-\beta+t-2n\le a .
$$
The degree in $V$ at these remaining positions is $N'+f-p\le a-p$. Choose $p$ different letters of $V$ avoiding those in one supporting monomial. The resulting small symbols with tags must all be inserted since the tags each occur exactly once, at distinct small positions. Removing them recovers the old monomial. The labelled permutations reinforce by the site character, as in TS, Section 6.

If $d<n$, the chosen spectators exhaust all $d$ nonfull markers. Every first-group marker must therefore be $u_A$ by maximality of $d$. The small sites whose $A$ intersection is proper are unchanged and can be fixed. Write $x_v=u_{A\cup\{v\}}$ for the other small variables, of parity $a$. At odd $a$ the first reading with omitted set $C$ acts on their product by multiplication by $\prod_{v\in C}x_v$ up to a nonzero fixed normalization and ordering sign. In fact the alternating tag coproduct and the ordering of the exterior $x_v$ yield the same signs. Varying $C$ of size $p$ detects every nonzero exterior polynomial of old degree $r\le a-j$, because $r+p\le a$ and for a chosen old monomial one can take $C$ disjoint from its support. At even $a$ the full marker is exterior, so necessarily $p=1$ in a nonzero component. The $x_v$ are then polynomial and multiplication by any one is injective. This proves the first reading also.

There is no extra filtration by $d$. It is chosen only on the selected tuple. Any term of the same tuple surviving the first maximum necessarily has $p$ ordinary first markers. The spectator tuple and remaining nonsmall monomial fix $\beta,t,\gamma,w$ exactly, so the other tuples cannot contribute to this first coefficient. Other values of $j$ are excluded later, just as in TS, Section 4, by minimal total deficiency and then maximal $j$.

## 4. Direct recovery and letter counts

For the $n$ remaining markers put $w_i=2+2\lfloor\beta_i/2\rfloor$ as in TS. The $w_i$ sum to $D$, since all first-group markers at the reading are ordinary. The direct test has at least $N=a-B+\beta$ letters available after its compulsory exclusions. We check the choices in two ranges.

* When $2n+w+\beta-t\le B+3$, we have
$$
            D+w\le B+3-\beta+t+2\gamma\le B+3+\gamma\le B+3+\beta .
$$
Thus $N-w\ge D$. The graph in TS has at most $w$ edges. Deleting one endpoint for each leaves room for all the letters, including the $2(n-t)$ that must avoid both endpoints occurring together.
* Otherwise $n\le\max(4,t)+1$, since a split gives $n\le n_0+1$ and (2) would yield the preceding inequality if the ceiling term attained the maximum. In the unsplit case the corresponding bound is $n\le\max(4,t)$. Thus $Q=n-t\le5$, and $Q=5$ needs a split with $j\ge6$. The independent-set estimate (4) in TS uses only $a\ge2B+22$ and applies verbatim. If $n\le5$ then $D\le B+10$. Otherwise $n\le t+1$ and $D\le2\beta+2$. In either case $N\ge D$.

Consequently (5)–(6) of TS recover every selected tuple as before. At one marker the only numerical change is the bound on the number of choices of omitted letters. With $l=a-B\ge B+22$ we have $\binom lB\ge\binom l2>2l\ge a$. Thus the one-marker exclusion remains available.

## 5. Bounds for the inserted sites

In TS, Section 5, for $n\ge6$ restrict the even degree profiles in the definition of $P$ to
$$
                w_i\le K=\min(H+2,2B-D+6)
$$
and substitute $K$ for $H+2$ in the definition of $M$. This choice depends only on $n,D$ and the fixed partition.

To check that all required profiles still occur, first suppose $2n+w+\beta-t\le B+3$. We have $D\le B+3+\gamma\le2B+2$. Also $w_i\le\beta-t+3$ since there are $t$ deficient markers, each with positive deficiency. Therefore $D+w_i\le B+6-w+2\gamma\le2B+6$. Otherwise $n\le t+1$, hence $D\le2\beta+2\le2B+2$. The values $2\beta_i-w_i$ are nonnegative at positive deficiency and $-2$ at the at most one ordinary marker. Thus on each deficient marker
$$
             w_i-4\le 2\beta_i-w_i\le 2\beta-D+2,
$$
and the ordinary marker also satisfies the bound on $w_i$.

At $n\ge6$ it now suffices for (7) of TS to show
$$
              D+M+\frac{M+H+1}{n-1}\le2B+22,\qquad
              M=\max\{K,2\lceil D/(2\lfloor n/2\rfloor)\rceil\}.
$$

* If $B\le4n$ then $D\le B+2n\le6n$, so the second argument of the maximum is at most $14$. Thus $D+M\le2B+16$ and $M\le\max(2n+2,14)$. Using $H\le2n$ gives $(M+H+1)/(n-1)\le6$.
* If $B>4n$ then $D<3B/2$ and $M\le B/2+3$. The left side minus $2B$ is bounded by $2n+3-B/2+(B+4)/(n-1)$, decreasing in $B$ and hence at most $3+(4n+4)/(n-1)<9$.

At $n=3,4,5$ the bounds $2B+25/2$ and $11B/6+59/3$ of TS already suffice. At $n=2$ use the upper bound $h'=\min(H,2H-\beta)$ for the size of each marker in the **entire** chosen vector. Indeed the group is unsplit and no monomial of the vector has deficiency below $\beta$. In the ceiling test preceding (7) of TS use this $h'$ in place of the final additive $H$, keeping $q$ unchanged. With $M'=D$ and $R=D/2+1$ the requirement becomes
$$
                    a\ge 2D-H+3+2h'.
$$
The right side is at most $3H+11$ by $D\le4+\beta$ and $h'\le2H-\beta$.

The first group in any split still has $p(a-p)\ge2(a-2)\ge q$ when $p\ge2$, and uses the same one-marker operation when $p=1$. The simultaneous maxima and all size separations of TS therefore hold. At a common nominal pair, least $\beta$ across all counts and then greatest $j$ still force the direct sites and the whole marker tuple. Section 3 supplies the first reading when needed. The two full-site derivatives of TS, Section 2, give (1). $\square$
