import Boundary.Profile
import Square.Rows

/-! A prescribed left singleton and quadratic right rows give the
ordinary product of one complete function and a square character.
The bounds ensure both multisets belong to the required cores. -/

namespace FixedRank.Boundary
open Layers Series Square
noncomputable section
variable {T d c j m : ℕ}

private def headed (c : ℕ) (v : Shape d) : Slot (d+2) := Fin.cons c v

private theorem headed_tail (c : ℕ) (v : Shape d) : tail (headed c v) = v := by
  funext i
  simp [headed, tail]

private theorem headed_restore (v : Slot (d+2)) : headed (v 0) (tail v) = v := by
  funext i
  cases i using Fin.cases <;> simp [headed, tail]

private def singletonCore (hlo : 2 ≤ c+j) (hhi : c+j ≤ T) (w : Letter d j) :
    Core T T (d+2) := by
  have he : mass (headed c w.val) = c+j := by
    rw [mass_tail, headed_tail, (mem_monomials _).mp w.property]
    rfl
  refine ⟨{headed c w.val}, ?_, ?_⟩
  · rw [Multiset.sum_singleton, he]
    exact hhi
  · intro v hv
    rw [Multiset.mem_singleton.mp hv, he]
    exact ⟨hlo, hhi⟩

private def quadraticCore (ht : 2 ≤ T) (hm : m*2 ≤ T) (r : Rows m d) :
    Core T T (d+1) := by
  refine ⟨r.val, ?_, ?_⟩
  · rw [total_mass r.property.2, r.property.1]
    exact hm
  · intro v hv
    rw [r.property.2 v hv]
    exact ⟨le_rfl, ht⟩

private def assembleFamily (hlo : 2 ≤ c+j) (hhi : c+j ≤ T) (hm : m*2 ≤ T)
    (z : Letter d j × Rows m d) : {p : CorePair T d // Family c j m p} := by
  refine ⟨(singletonCore hlo hhi z.1, quadraticCore (hlo.trans hhi) hm z.2),
    Multiset.card_singleton _, ?_, ?_, z.2.property.1, z.2.property.2⟩
  · change ({headed c z.1.val} : Multiset (Slot (d+2))).sum 0 = c
    rw [Multiset.sum_singleton]
    rfl
  · change mass (tail ({headed c z.1.val} : Multiset (Slot (d+2))).sum) = j
    rw [Multiset.sum_singleton, headed_tail]
    exact (mem_monomials _).mp z.1.property

/-- The first output is the tail of the unique left letter. -/
def familyEquiv (hlo : 2 ≤ c+j) (hhi : c+j ≤ T) (hm : m*2 ≤ T) :
    {p : CorePair T d // Family c j m p} ≃ Letter d j × Rows m d where
  toFun p :=
    (⟨tail p.val.1.val.sum, (mem_monomials _).mpr p.property.2.2.1⟩,
      ⟨p.val.2.val, p.property.2.2.2⟩)
  invFun := assembleFamily hlo hhi hm
  left_inv p := by
    apply Subtype.ext
    refine Prod.ext (Subtype.ext ?_) (Subtype.ext rfl)
    change ({headed c (tail p.val.1.val.sum)} : Multiset (Slot (d+2))) = p.val.1.val
    obtain ⟨v, hv⟩ := Multiset.card_eq_one.mp p.property.1
    have hc := p.property.2.1
    rw [hv, Multiset.sum_singleton] at hc ⊢
    rw [← hc, headed_restore]
  right_inv z := by
    refine Prod.ext (Subtype.ext ?_) (Subtype.ext rfl)
    change tail ({headed c z.1.val} : Multiset (Slot (d+2))).sum = z.1.val
    rw [Multiset.sum_singleton, headed_tail]

theorem familyEquiv_weight (hlo : 2 ≤ c+j) (hhi : c+j ≤ T) (hm : m*2 ≤ T)
    (p : {p : CorePair T d // Family c j m p}) :
    pairWeight p.val = plusLetter j (rowWeight m d) (familyEquiv hlo hhi hm p) := rfl

end
end FixedRank.Boundary
