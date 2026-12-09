import Boundary.Family
import Square.Decomposition

/-! Isolate a whole family of active profiles, so that the sign of
everything left over is handled by product positivity. -/
namespace FixedRank.Boundary
open Layers Square Series Radial.Words Finset
noncomputable section
variable {T d a b c j m w : ℕ}

theorem family_sum (hlo : 2 ≤ c+j) (hhi : c+j ≤ T) (hm : m*2 ≤ T) (t : Shape d) :
    (∑ p ∈ univ.filter (Family (T:=T) (d:=d) c j m), weightTerm t (pairWeight p)) =
      timesH j (clear (weights m 2)) (shifted t) := by
  let _ := finite_rows m d
  let _ := Fintype.ofFinite (Rows m d)
  let e := familyEquiv (d:=d) hlo hhi hm
  have h : (∑ y : Letter d j × Rows m d,
      weightTerm t (plusLetter j (rowWeight m d) y)) =
      timesH j (clear (weights m 2)) (shifted t) := by
    rw [← row_counts m d,← letter_clear]
    unfold weightTerm fiberSchur
    rw [sum_comm]
    exact sum_congr rfl fun σ _ => signed_count _ _
  rw [← h]
  refine sum_bij (fun p hp => e ⟨p,(mem_filter.mp hp).2⟩) (fun _ _ => mem_univ _) ?_ ?_ ?_
  · intro p hp q hq he
    exact congrArg Subtype.val (e.injective he)
  · intro y _
    exact ⟨(e.symm y).val,mem_filter.mpr ⟨mem_univ _,(e.symm y).property⟩,e.apply_symm_apply y⟩
  · intro p hp
    exact congrArg (weightTerm t) (familyEquiv_weight hlo hhi hm ⟨p,(mem_filter.mp hp).2⟩)

theorem active_closed {p q : CorePair T d} (he : profile q = profile p) :
    active a b w (q.1.val.sum 0) q.2.val.card ↔
      active a b w (p.1.val.sum 0) p.2.val.card := by
  obtain ⟨A,B,he',ha',hb'⟩ := pairEncode_closed p.1 p.2 (pairEncode q.1 q.2) he
  obtain ⟨hA,hB⟩ := pairEncode_inj he'
  rw [← hA,← hB,ha',hb']

def gainSum (T a b w : ℕ) (t : Shape d) : ℤ :=
  ∑ p : CorePair T d, if active a b w (p.1.val.sum 0) p.2.val.card then
    weightTerm t (pairWeight p) else 0

theorem gain_nonneg (T a b w : ℕ) {t : Shape d} (ht : Antitone t) :
    0 ≤ gainSum T a b w t := by
  rw [gainSum,← sum_filter]
  refine closed_nonneg _ ?_ _ ht
  intro p hp q he
  exact mem_filter.mpr ⟨mem_univ _,(active_closed he).mpr (mem_filter.mp hp).2⟩

theorem gain_one (hac : active a b w c m) (hlo : 2 ≤ c+j) (hhi : c+j ≤ T)
    (hm : m*2 ≤ T) {t : Shape d} (ht : Antitone t)
    (hex : ∃ μ : Shape d, Antitone μ ∧ mass μ = 2*m ∧ (∀ i, Even (μ i)) ∧
      Interlaces t μ ∧ mass t = mass μ + j) :
    1 ≤ gainSum T a b w t := by
  let S := univ.filter (fun p : CorePair T d => active a b w (p.1.val.sum 0) p.2.val.card)
  have hsub : S.filter (Family c j m) = univ.filter (Family (T:=T) (d:=d) c j m) := by
    ext p
    simp only [S,mem_filter,mem_univ,true_and]
    exact and_iff_right_of_imp fun h => by rw [h.2.1,h.2.2.2.1]; exact hac
  have hn : 0 ≤ ∑ p ∈ S.filter (fun p => ¬ Family c j m p), weightTerm t (pairWeight p) := by
    refine closed_nonneg _ ?_ _ ht
    intro p hp q he
    obtain ⟨hS,hf⟩ := mem_filter.mp hp
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,
      (active_closed he).mpr (mem_filter.mp hS).2⟩,fun hq => hf (family_closed hq he.symm)⟩
  rw [gainSum,← sum_filter]
  change 1 ≤ ∑ p ∈ S, weightTerm t (pairWeight p)
  rw [← sum_filter_add_sum_filter_not S (Family c j m),hsub,family_sum hlo hhi hm]
  apply le_add_of_le_of_nonneg _ hn
  rw [pieri_count m j t ht (square_coeff m)]
  let A := {μ : Shape d // Antitone μ ∧ mass μ = 2*m ∧ (∀ i, Even (μ i)) ∧
      Interlaces t μ ∧ mass t = mass μ + j}
  obtain ⟨μ,hμ⟩ := hex
  have hpos : 0 < Nat.card A := Nat.card_pos_iff.mpr ⟨⟨⟨μ,hμ⟩⟩,pieriFinite m j t⟩
  change 1 ≤ (Nat.card A : ℤ)
  omega

end
end FixedRank.Boundary
