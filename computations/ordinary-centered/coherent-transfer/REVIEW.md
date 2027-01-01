# Internal review and scope

This is an AI-assisted research draft. Two other AI readers checked the pair and determinant constructions in development. The integrated argument received additional internal review at the final constants. External mathematical review and proof-assistant verification remain pending.

## The reduction and the filtration

* Only $D\ge2$ is required in the larger-third-row adjacent argument. At $D=2$ we have $h=s=u_0=0$ above $e=M+1$. Even $r$ gives $k=0$, which forces vanishing. For odd $r$, any omitted active index would need a remaining generator on that index alone, impossible without scalar marks. Full occupancy at $m=0$ is removed. The estimates with $D=3$ also use $k+s\le D-1$.
* The support allowance on $F_M$ is used once, by separating the scalar filtration at $J_{u_0+M+1}$ before restricting to the stabilizer of the ordered pair. The complement respects the descending $v$-degree filtration. At $e=M+1$ the covering test includes a short input at the missing site. For the subsequent levels the long columns already cover all sites in the incidence test.
* In the exchange formula the exact factorials matter when the two total weights agree. The zero-sum families are subtracted on the entire associated level. The projected complement need not be homogeneous for this count.
* In the small-distance case the prior second-row corollary and the covering criterion cover complementary heights. In the remaining range the reduction is used once before propagation, and $q\le(K')^4$ follows for every shifted parameter used in the larger-third-row estimate.

## The projection and the transfer

The [Borel–Weil–Bott convention](https://users.ictp.it/~ssinha1/A_Borel_Weil_Bott_theorem_of_Quot_schemes_on_P%5E1.pdf#page=10) uses the dual quotient bundle. Consequently the positive quotient factor has last entry $-1$. The lower crossing cost is $Q-1$ when that factor is present. The Koszul differential on the exterior generators uses symmetric powers, as in the [super Koszul complex](https://arxiv.org/pdf/2012.02739#page=7).

The coproduct of a traceless form is already traceless on its first group of negative indices. After taking the adjoint there is still a projection to the smaller traceless factor. The contraction of a whole generator occurs before it. The separate adjoint calculation verifies the factorization.

The common determinant lies in the prescribed span before positive-support projection. Singleton identification and the active two-site projection preserve this span, and the whole-generator operation sends it to the appropriate smaller span. The transfer uses orthogonality, with no commutation assumption on the final support projection. The loss of at most $m$ high labels is covered by $H\ge M+m$. Counting by surviving positive free labels recovers $H$ and hence the other parameters after decoding the record.

## Reproduction

* 3,267 exact exchange tests include both parities and the equality case in scalar order.
* 5,628 trace and contraction tests cover dimensions two through seven. Among 641,090 shifted sequences tested, 120,654 have distinct entries. None of the regular sequences satisfies all necessary conditions for the undesired positive cohomology.
* In seven exhaustive small exterior families and twelve sampled families, the projected inputs have the same rank as their transfers. The test checks each permitted removal size separately. Joint detection in the full case uses the geometric proof.
* There are 400,000 checks of the joining and shifted bounds, all 262,144 small distances and 11,340 record round trips.

These checks test the indicated ingredients, with the earlier scalar bounds and matching supplied by the linked drafts. No computational test at small rank establishes the uniform claim. The unrestricted conjecture remains open.
