import Extraction.Full
import Extraction.Weights

/-! The ratio of two staircase monomials removes the Weyl shift on each
weight fiber. Summing the resulting real weights with signs recovers the
ordinary integer plethysm coefficient times the target monomial. -/
namespace FixedRank.Extraction
open Finset
open Concentration (Letters)
noncomputable section
variable {d a g : ℕ}

def idx (σ : Equiv.Perm (Fin (d+1))) : Shape d := fun i => (σ i).val

def ratio (x : Fin (d+1) → ℝ) (σ : Equiv.Perm (Fin (d+1))) : ℝ :=
  mon x (idx 1) / mon x (idx σ)

private theorem mon_times (x : Fin (d+1) → ℝ) (u v : Shape d) :
    mon x u * mon x v = mon x (fun i => u i + v i) := by
  simp only [mon, pow_add, prod_mul_distrib]

theorem hit_weight (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i)
    {l : Shape (d+1)} {σ : Equiv.Perm (Fin (d+2))} {s : Sym (Letters d g) a}
    (hs : hit l σ s) :
    ratio x σ * Concentration.mass (basisWeight x) s.val = mon x l := by
  have hd : mon x (idx σ) ≠ 0 := by
    unfold mon
    exact (prod_pos (fun i _ => pow_pos (hx i) _)).ne'
  have he : mon x (fullSum s) * mon x (idx 1) = mon x l * mon x (idx σ) := by
    rw [mon_times, mon_times]
    exact congrArg (mon x) (funext fun i => hs i)
  rw [mass_fullSum, ratio, div_mul_eq_mul_div]
  exact (div_eq_iff hd).mpr ((mul_comm _ _).trans he)

theorem weighted_hit_sum (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i)
    (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2))) :
    ratio x σ * (∑ s : Sym (Letters d g) a with hit l σ s,
      Concentration.mass (basisWeight x) s.val) =
    mon x l * (Nat.card (Full a g l σ) : ℝ) := by
  classical
  let S := (univ : Finset (Sym (Letters d g) a)).filter (hit l σ)
  have hc : S.card = Nat.card (Full a g l σ) := by
    rw [← card_hit, Nat.card_eq_fintype_card, Fintype.card_subtype]
  change ratio x σ * (∑ s ∈ S, Concentration.mass (basisWeight x) s.val) = _
  rw [mul_sum]
  calc
    _ = ∑ _s ∈ S, mon x l := sum_congr rfl fun s hs =>
      hit_weight x hx (mem_filter.mp hs).2
    _ = _ := by rw [sum_const, nsmul_eq_mul, hc, mul_comm]

theorem signed_sum {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    (∑ σ : Equiv.Perm (Fin (d+2)), ((Equiv.Perm.sign σ : ℤ) : ℝ) * ratio x σ *
      (∑ s : Sym (Letters d g) a with hit l σ s, Concentration.mass (basisWeight x) s.val)) =
    mon x l * (coeff a g l : ℝ) := by
  rw [coeff_eq_alternant hl, alternant, Int.cast_sum, mul_sum]
  refine sum_congr rfl fun σ _ => ?_
  rw [mul_assoc, weighted_hit_sum x hx l σ, Int.cast_mul, Int.cast_natCast]
  ac_rfl

end
end FixedRank.Extraction
