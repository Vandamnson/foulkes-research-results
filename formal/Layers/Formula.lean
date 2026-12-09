import Layers.Gate
import Series.TailKernel
import Series.Refine

/-! An exact compression at every outer degree. For a fixed nonunit
multiset the outer bound can matter only within the range of the first
permutation value. Above that range the remaining sum is a lower-rank
Weyl coefficient. -/
namespace FixedRank.Layers
open Finset Radial.Words
noncomputable section
variable {a b d T : ℕ}

noncomputable instance coreFintype (b T d : ℕ) : Fintype (Core b T d) :=
  Fintype.ofFinite _

def contribution (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)),
    if Accepts a l σ s then (Equiv.Perm.sign σ : ℤ) else 0

theorem coeff_core (a b : ℕ) (hb : 1 ≤ b) (l : Shape d) :
    coeff a b l = ∑ s : Core b (mass (tail l)) d, contribution a l s.val := by
  classical
  unfold contribution coeff
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun σ _ => ?_
  rw [Nat.card_congr (coreEquiv a b hb l σ),Nat.card_eq_fintype_card,
    Fintype.card_subtype,← Finset.sum_boole,Finset.mul_sum]
  simp

theorem contribution_zero (l : Shape d) (s : Multiset (Slot d))
    (h : a + mass s.sum + d < mass (tail l) + s.card) : contribution a l s = 0 := by
  apply sum_eq_zero
  intro σ _
  apply ite_eq_right
  intro he
  have ht := he.1
  have hv := (σ 0).isLt
  omega

theorem contribution_full (l : Shape (d+1)) (s : Multiset (Shape d))
    (h : mass (tail l) + s.card ≤ a + mass s.sum) :
    contribution a l s = ∑ τ : Equiv.Perm (Fin (d+1)),
      if ∀ i, (s.sum i : ℤ) = shifted (tail l) i + (τ i).val
      then (Equiv.Perm.sign τ : ℤ) else 0 := by
  rw [← Series.tail_kernel]
  refine sum_congr rfl fun σ _ => ?_
  have he : Accepts a l σ s ↔ ∀ i, (s.sum i : ℤ) ≤ tailArg (shifted (tail l)) σ i := by
    unfold Accepts
    rw [and_iff_right (h.trans (Nat.le_add_right _ _))]
    apply forall_congr'
    intro i
    simp only [tailArg,shifted,tail,Fin.val_succ]
    omega
  simp only [he]

theorem stable_coeff (a b : ℕ) (hb : 1 ≤ b) (l : Shape (d+1)) (ha : mass (tail l) ≤ a) :
    coeff a b l = fiberSchur (fun s : Core b (mass (tail l)) (d+1) => s.val.sum) (tail l) := by
  classical
  rw [coeff_core a b hb l]
  let X := Core b (mass (tail l)) (d+1)
  have hu (s : X) : mass (tail l) + s.val.card ≤ a + mass s.val.sum :=
    Nat.add_le_add ha (size_le_mass fun v hv => (by have := (s.property.2 v hv).1; omega))
  simp_rw [fun s : X => contribution_full l s.val (hu s)]
  rw [sum_comm]
  unfold fiberSchur
  refine sum_congr rfl fun σ _ => ?_
  rw [Nat.card_eq_fintype_card,Fintype.card_subtype,← Finset.sum_boole,Finset.mul_sum]
  simp

end
end FixedRank.Layers
