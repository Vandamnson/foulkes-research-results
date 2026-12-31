# Internal review of the determinant insertion drafts

Reviewed 30–31 December 2026 with OpenAI Codex. These reviews were by AI agents within the same investigation. Independent mathematical review and formal verification are pending.

## Main checks

* Two derivations of the projective argument agreed on the kernel bundle, the cokernel and the negative twist. The relevant projective space parametrizes lines. At height $-u$ the kernel contributes $-j-u$ and the remaining twist is $t-u$.
* Two further readers examined [Proof](Proof.md) and [Types](Types.md), including the duality convention in Borel–Weil–Bott and the identification of the higher differential. The detector is the exterior coproduct by comparison with an exact wedge complex. For $r>1$ its target on the spectral sequence lies inside the kernel of the next global-sections differential.
* The ordinary lift uses two resolutions with invariant connecting maps. To lift from grade $s-1$ the cochain degree on a full capped term is $1+l+l'$. Vertical Pieri limits that degree to $h-1$, which gives the full-site count in the proof. The analogous count at grade $s-1+d$ is smaller by $d$. The common determinant in the cycle has even parity because $h$ is even. The specialization uses complementary pairs with distinct exterior variables.
* The revisions specify the threshold-zero convention, retain the coupled receptor counts in the filtration, give examples at positive insertion depth and include an alternating threshold-three consequence. The even-threshold construction in §6 is for the abstract map with $n=q$. It uses an extra letter on every argument and has no claimed lift to $n\le q-s$.
* Exact rational ranks gave 2,567 dominant weight blocks. Among the 283 nonzero kernel types in this test the bound was exact in 264 cases. Only types with positive kernel multiplicity were compared in that count. For example at $q=3$, $s=2$, $j=p=r=1$ with even markers, the right side of Types (2) for $\alpha=(1^3)$ is one. But $D_{e_1}$ sends $U_1X_{23}-U_2X_{13}+U_3X_{12}$ to $-2X_{12}X_{13}$, so the kernel multiplicity at this type is zero.
* The [reproduction instructions](README.md) cover the cochain checks and coefficient tests as well. They do not imply the general cohomological statements.

## Scope

The leading-piece obstruction rules out an improvement of this particular insertion on those inputs. The target may have many other copies. None of these computations tests the unrestricted ordinary inequality or the canonical map.
