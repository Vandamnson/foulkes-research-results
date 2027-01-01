# Internal review

The draft was checked in separate model passes on the incidence argument, the signed counting construction and the powers used to compare their costs. These passes included the author of the initial two-positive-row method. No independent human review or formal verification has taken place.

## Scope and correction

An early version claimed universal positivity of the target in the proposition. This fails for fixed signed alphabets of bounded mean degree. Section 8 gives a family with both multiplicities zero at negative sign and positive source at positive sign. The current proposition gives a multiplicative comparison, hence strict inequality for positive source. The theorem in (1) gives only the ordinary inequality. The case of a common value larger than $b$ is outside that theorem.

## Main checks

1. Under (2), $p\ge1$ and $f=p+1$. A vector of distinct nonzero entries with sum zero admits the required full-rank annihilator. The auxiliary one-row module restricts injectively there, and the top power of the deformation parameter detects the placement of its sites. Both strip removals obey Pieri.
2. The compressed trace on a repeated atom involves $m_x(m_y+1)$. The separation of the highly repeated types bounds this by a constant times $a^{0.1}(m_x+m_y)$. The resulting exponent is $1+0.1+0.2+0.01=1.31$, below $2(0.67)$. Projection keeps the common weight. Its zero entries bound the support length of the types, and the active capacities survive sorting.
3. The distinct degree correction uses $m$ symmetric factors on each side, with the two prescribed sums differing by $ms$. The two sets of degrees stay below $D$. Their size separation from the retained sites makes the character projection injective.
4. At positive sign the filler degrees use $u=s+g\ge0$ and $-s\le g$. When $|s|=1$, the special bound at $Y_1$ is necessary since a mixture of unit powers could violate the separation condition. The preliminary decreases supply that reserve.
5. At negative sign the initial discards require $O(a^{0.925})$ distinct fillers of cost $O(a^{0.931})$. The 500 extra reserves at exponent $0.934$ cover this after strip removal. The transfer conflict estimate and the separate decrease and increase rules keep the atoms distinct.
6. The record costs have exponent $0.965$ up to logarithms, below the choice exponent $0.971$. List counts at exponent $0.985$ up to logarithms are absorbed by the independent positive-sign construction at $0.988$. Filler multiplicities can be subtracted before decoding even if they overlap retained atoms.

The reduction uses three earlier drafts as stated. The [checks](README.md#reproduction) test local steps and the two finite inequalities. The earlier proofs and the full asymptotic argument remain subject to independent review.
