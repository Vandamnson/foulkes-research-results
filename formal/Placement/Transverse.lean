import Errors.Remainder
import Layers.Oversize

/-! Transverse error bounds. Each nonzero error term forces the residual
mass beyond the first two coordinates to be bounded by the corresponding
residual of the shape. -/

namespace FixedRank.Placement
open Layers Finset Errors

variable {d n : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}

theorem contribution_tail (h : contribution n l s ≠ 0) :
    mass (tail s.sum) ≤ mass (tail (tail l)) := by
  unfold contribution at h
  obtain ⟨σ, _, hσ⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  have ha : Accepts n l σ s := by
    by_contra hn
    rw [ite_eq_right hn] at hσ
    exact hσ rfl
  have hle : ∀ i ∈ (univ : Finset (Fin (d+1))),
      s.sum i.succ + i.succ.succ.val ≤ l i.succ.succ + (σ i.succ.succ).val :=
    fun i _ => ha.2 i.succ
  have hs := Finset.sum_le_sum hle
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib] at hs
  have sum2 (f : Fin (d+3) → ℕ) :
      ∑ i, f i = f 0 + (f 1 + ∑ i : Fin (d+1), f i.succ.succ) := by
    rw [Fin.sum_univ_succ,Fin.sum_univ_succ (fun i : Fin (d+2) => f i.succ),
      Fin.succ_zero_eq_one]
  have hperm := Equiv.sum_comp σ (fun i : Fin (d+3) => i.val)
  rw [sum2,sum2 (fun i : Fin (d+3) => i.val),Fin.val_zero,Fin.val_one] at hperm
  have hne : (σ 0).val ≠ (σ 1).val := fun h' =>
    (zero_ne_one : (0 : Fin (d+3)) ≠ 1) (σ.injective (Fin.ext h'))
  change ∑ i : Fin (d+1), s.sum i.succ ≤ ∑ i : Fin (d+1), l i.succ.succ
  omega

theorem charge_tail (h : chargeSum n l s ≠ 0) :
    mass (tail s.sum) ≤ mass (tail (tail l)) := by
  unfold chargeSum at h
  obtain ⟨ρ, _, hρ⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  have hc : Charged n l s ρ := by
    by_contra hn
    rw [ite_eq_right hn] at hρ
    exact hρ rfl
  have key : ∀ M S L T C x y r : ℕ, M = x + S → L = y + T →
      M + n + 1 + r = L + C → x + n + 1 = y + C → S ≤ T := by
    intros
    omega
  refine key _ _ _ _ _ _ _ _ (mass_tail _) (mass_tail (tail l)) hc.total ?_
  exact hc.1

theorem weight_tail (h : weightTerm (tail l) s.sum ≠ 0) :
    mass (tail s.sum) ≤ mass (tail (tail l)) := by
  have hm : mass s.sum = mass (tail l) := weightTerm_mass _ _ h
  unfold weightTerm at h
  obtain ⟨σ, _, hσ⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  have he : ∀ i : Fin (d+2), (s.sum i : ℤ) = shifted (tail l) i + (σ i).val := by
    by_contra hn
    rw [ite_eq_right hn] at hσ
    exact hσ rfl
  have h0 : (s.sum 0 : ℤ) = (tail l 0 : ℤ) - ((0 : Fin (d+2)).val : ℤ) + ((σ 0).val : ℤ) :=
    he 0
  have key : ∀ M S L T x y z r : ℕ, M = x + S → L = y + T → M = L →
      (x : ℤ) = y - z + r → z = 0 → S ≤ T := by
    intros
    omega
  exact key _ _ _ _ _ _ _ _ (mass_tail _) (mass_tail (tail l)) hm h0 (by simp)

theorem remainder_tail {g : ℕ} (he : remainder n g l s ≠ 0) :
    mass (tail s.sum) ≤ mass (tail (tail l)) := by
  by_contra hn
  have hc : contribution n l s = 0 := by
    by_contra h; exact hn (contribution_tail h)
  have hw : weightTerm (tail l) s.sum = 0 := by
    by_contra h; exact hn (weight_tail (l:=l) (s:=s) h)
  have hq : chargeSum n l s = 0 := by
    by_contra h; exact hn (charge_tail h)
  exact he (by simp [remainder,hc,hw,hq])

end FixedRank.Placement

