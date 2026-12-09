import FixedRank
import Quadratic.Frontier
import Quadratic.Descend
import Quadratic.ShuffleHighest
import OAI.RepresentationTheory.FoulkesHowe.FoulkesMultilinear
import OAI.RepresentationTheory.FoulkesHowe.FoulkesDiagonal
import OAI.RepresentationTheory.FoulkesHowe.ProductVanishing

/-! The transpose of the canonical map, on coordinate grids. On a
basis tuple the value of a lifted functional is the normalized shuffle.
The upstream product-vanishing theorem gives injectivity in the quadratic
range. Transferring highest weights then compares actual coefficients. -/
namespace FixedRank.Radial.Words
noncomputable section
open OAI.Problem346
variable {a b d : ℕ}

theorem lift_shuffle {f : GridFun a b d}
    (L : SymPow a (SymPow b (Letters d)) →ₗ[ℂ] ℂ)
    (hL : ∀ w : Grid a b d, L (gridGen w) = f w)
    (w : Grid b a d) :
    L (foulkesMultilinear a b (Letters d) (fun p => letterBasis d (w p))) =
      ((a.factorial : ℂ) ^ b)⁻¹ • shuffle f w := by
  rw [foulkesMultilinear_apply, foulkesFormula, map_smul, map_sum]
  unfold shuffle
  congr 1
  exact Finset.sum_congr rfl fun σ _ => hL (w ∘ siteSwap σ)

theorem shuffle_kernel (ha : 1 ≤ a) (hb : 1 ≤ b) (hab : a * (a-1) ≤ b)
    (f : GridFun a b d) (hf : f ∈ invariant a b d) (h : shuffle f = 0) : f = 0 := by
  obtain ⟨L,hL⟩ := liftGrid f hf
  have hzero : L.compMultilinearMap (foulkesMultilinear a b (Letters d)) = 0 := by
    apply Module.Basis.ext_multilinear (fun _ => letterBasis d)
    intro w
    simp only [LinearMap.compMultilinearMap_apply, lift_shuffle L hL, h, Pi.zero_apply,
      smul_zero, zero_apply]
  have hvan : L = 0 := by
    apply (monomialFunctional_eq_zero_iff a b (Letters d) L).mp
    apply vanishing_on_products_aux (Letters d) a b ha hb hab _
      (monomialFunctional_symmetric a b (Letters d) L)
    intro u
    have hu := DFunLike.congr_fun hzero (fun p => u p.1)
    simpa only [LinearMap.compMultilinearMap_apply, foulkesMultilinear_apply,
      foulkesFormula_diagonal, zero_apply, monomialFunctional_apply] using hu
  funext w
  exact (hL w).symm.trans (by simp only [hvan,LinearMap.zero_apply,Pi.zero_apply])

theorem quadratic_compare {l : Shape d} (hl : IsShape a b l)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hab : a * (a-1) ≤ b) : Compare a b l :=
  compare_of_shuffle hl (shuffle_kernel ha hb hab)

end
end FixedRank.Radial.Words

/-! The smaller degree is eventually at least the ambient rank.
The only remaining interval for the larger degree has a quadratic
upper bound and lies below or at the second part. -/
namespace FixedRank
open Sample

def Sample.Remaining {d : ℕ} (x : Sample d) : Prop :=
  x.Frontier ∧ x.b < x.a * (x.a-1) ∧ d+3 ≤ x.a

theorem fixedRank_iff_no_remaining_escape :
    FixedRankFoulkes ↔ ∀ d : ℕ, ¬ Escape (Failing (@Remaining d)) Sample.a r s := by
  rw [fixedRank_iff_no_frontier_escape]
  apply forall_congr'
  intro d
  apply restrict_escape
  refine ⟨d+3, fun x ha => ?_⟩
  constructor
  · intro h
    refine ⟨⟨h.1,?_,ha⟩,h.2⟩
    by_contra! hb
    have had := h.1.1
    have hab := had.2.1
    exact h.2 ((compare_iff_increment hab.le x.l).mp
      (Radial.Words.quadratic_compare had.2.2.1 (by omega) (by omega) hb))
  · exact fun h => ⟨h.1.1,h.2⟩

theorem schur_iff_no_remaining_escape :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ¬ Escape (Failing (@Remaining d)) Sample.a r s :=
  schur_iff_no_escape.trans (fixedRank_iff_no_escape.symm.trans fixedRank_iff_no_remaining_escape)

theorem schur_of_remaining_estimates (H : ∀ d, RestrictedEstimates (@Remaining d)) :
    ∀ rank : ℕ, 0 < rank → SchurAsymptotic rank :=
  schur_iff_no_remaining_escape.mpr fun d =>
    no_escape_of_restricted (fun _ h => h.1.1) (H d)

end FixedRank

#print axioms FixedRank.Radial.Words.quadratic_compare
#print axioms FixedRank.schur_iff_no_remaining_escape
