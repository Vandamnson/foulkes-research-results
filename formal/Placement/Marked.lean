import FixedRank.Horizontal
import Errors.Repeated
import Layers.Oversize

/-! A distinct marked row with another oversize occurrence left over
can be placed back into the residual core. The row's degree is forced
by the total mass in the Weyl coefficient. -/
namespace FixedRank.Placement
open Errors Layers Finset
noncomputable section
variable {d g T : ℕ}

private abbrev Entry (d T : ℕ) := Σ _ : Core (2*T) (2*T) (d+1), Shape d

private def fullMarks (d T g : ℕ) : Finset (Entry d T) :=
  (univ.filter fun s : Core (2*T) (2*T) (d+1) => mass s.val.sum = T).sigma
    fun s => (over g s.val).filter fun w => 1 ≤ occ g (s.val.erase w)

private def residualMarks (d T g : ℕ) : Finset (Entry d T) :=
  (univ.filter fun s : Core (2*T) (2*T) (d+1) => 1 ≤ occ g s.val).sigma
    fun s => (monomials d (T - mass s.val.sum)).filter fun w => g < mass w

private theorem mem_fullMarks {x : Entry d T} :
    x ∈ fullMarks d T g ↔ mass x.1.val.sum = T ∧
      (x.2 ∈ x.1.val ∧ g < mass x.2) ∧ 1 ≤ occ g (x.1.val.erase x.2) := by
  simp only [fullMarks, mem_sigma, mem_filter, mem_univ, true_and, mem_over]

private theorem mem_residualMarks {x : Entry d T} :
    x ∈ residualMarks d T g ↔ 1 ≤ occ g x.1.val ∧
      mass x.2 + mass x.1.val.sum = T ∧ g < mass x.2 := by
  simp only [residualMarks, mem_sigma, mem_filter, mem_univ, true_and, mem_monomials]
  omega

private theorem put_back (hg : 1 ≤ g) (T : ℕ) (F : Shape d → ℤ) :
    (∑ x ∈ residualMarks d T g, F (x.2 + x.1.val.sum)) =
      ∑ x ∈ fullMarks d T g, F x.1.val.sum := by
  let put (x : Entry d T) (hx : x ∈ residualMarks d T g) : Entry d T :=
    ⟨⟨x.2 ::ₘ x.1.val, by
      rw [mass_cons, (mem_residualMarks.mp hx).2.1]
      omega, by
      intro w hw
      rcases Multiset.mem_cons.mp hw with hw | hw
      · subst w
        have := (mem_residualMarks.mp hx).2
        omega
      · exact x.1.property.2 w hw⟩, x.2⟩
  refine sum_bij put ?_ ?_ ?_ ?_
  · intro x hx
    obtain ⟨ho, hm, hl⟩ := mem_residualMarks.mp hx
    apply mem_fullMarks.mpr
    refine ⟨?_, ⟨Multiset.mem_cons_self _ _, hl⟩, ?_⟩
    · change mass (x.2 ::ₘ x.1.val).sum = T
      rw [mass_cons, hm]
    · change 1 ≤ occ g ((x.2 ::ₘ x.1.val).erase x.2)
      rwa [Multiset.erase_cons_head]
  · intro x hx y hy he
    have hw := congrArg (fun z : Entry d T => z.2) he
    change x.2 = y.2 at hw
    have hs : x.2 ::ₘ x.1.val = y.2 ::ₘ y.1.val :=
      congrArg (fun z : Entry d T => z.1.val) he
    rw [hw, Multiset.cons_inj_right] at hs
    exact Sigma.ext (Subtype.ext hs) (heq_of_eq hw)
  · intro x hx
    obtain ⟨hm, ⟨hw, hl⟩, ho⟩ := mem_fullMarks.mp hx
    have hr := Multiset.cons_erase hw
    have ht : mass x.2 + mass (x.1.val.erase x.2).sum = T := by
      rw [← mass_cons, hr, hm]
    let t : Core (2*T) (2*T) (d+1) :=
      ⟨x.1.val.erase x.2, by omega, fun w hw' =>
        x.1.property.2 w (Multiset.mem_of_le (Multiset.erase_le _ _) hw')⟩
    let y : Entry d T := ⟨t, x.2⟩
    have hy : y ∈ residualMarks d T g := mem_residualMarks.mpr ⟨ho, ht, hl⟩
    exact ⟨y, hy, Sigma.ext (Subtype.ext hr) (heq_of_eq rfl)⟩
  · intro x hx
    change F (x.2 + x.1.val.sum) = F (x.2 ::ₘ x.1.val).sum
    rw [Multiset.sum_cons]

private theorem full_mark_sum (g : ℕ) (μ : Shape d) :
    (∑ s : Core (2*mass μ) (2*mass μ) (d+1),
      (∑ w ∈ over g s.val, if 1 ≤ occ g (s.val.erase w) then (1 : ℤ) else 0) *
        weightTerm μ s.val.sum) =
      ∑ x ∈ fullMarks d (mass μ) g, weightTerm μ x.1.val.sum := by
  conv_rhs => rw [fullMarks, sum_sigma, sum_filter]
  refine sum_congr rfl fun s _ => ?_
  by_cases hm : mass s.val.sum = mass μ
  · conv_rhs => rw [ite_eq_left hm, sum_filter]
    rw [Finset.sum_mul]
    refine sum_congr rfl fun w _ => ?_
    by_cases hw : 1 ≤ occ g (s.val.erase w) <;> simp [hw]
  · have hz : weightTerm μ s.val.sum = 0 := by
      by_contra hn
      exact hm (weightTerm_mass _ _ hn)
    rw [ite_eq_right hm, hz, mul_zero]

/-- Sum over distinct marks, keeping the residual multiset with its
original multiplicities. A repeated row contributes one possible mark. -/
theorem marked_sum (hg : 1 ≤ g) (μ : Shape (d+1)) :
    (∑ s : Core (2*mass μ) (2*mass μ) (d+2),
      (∑ w ∈ over g s.val, if 1 ≤ occ g (s.val.erase w) then (1 : ℤ) else 0) *
        weightTerm μ s.val.sum) =
      ∑ t : Core (2*mass μ) (2*mass μ) (d+2),
        if 1 ≤ occ g t.val then
          ∑ w ∈ monomials (d+1) (mass μ - mass t.val.sum) with g < mass w,
            weightTerm μ (w + t.val.sum)
        else 0 := by
  rw [full_mark_sum g μ, ← put_back hg (mass μ) (weightTerm μ),
    residualMarks, sum_sigma, sum_filter]

end
end FixedRank.Placement
