import TiltIntegral.Error
import TiltGain.Interior

/-! Uniform regularity of the tilted alphabet in the interior.
The degree comparison is needed only to bound the count by the degree. -/
namespace FixedRank.TiltIntegral
open Finset Extraction Concentration Decay WeightedCycles
noncomputable section

theorem power_transfer {ι : Type*} {a g A : ℕ} {c : ℝ} {x : ι → ℝ}
    (hc : 0 ≤ c) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (h : ∀ i, c ≤ x i ^ a)
    (hg : g ≤ A*a) : ∀ i, c^A ≤ x i ^ g := by
  intro i
  calc
    _ ≤ (x i ^ a)^A := pow_le_pow_left₀ hc (h i) A
    _ = x i ^ (A*a) := by rw [← pow_mul, Nat.mul_comm]
    _ ≤ _ := pow_le_pow_of_le_one (hx i).1 (hx i).2 hg

theorem uniform_regular (d A : ℕ) (hd : 1 ≤ d) {c : ℝ} (hc : 0 < c) :
    ∃ K : ℝ, 0 < K ∧ ∃ N : ℕ, ∀ a g : ℕ, N ≤ a → d+2 ≤ g → a ≤ A*g →
      ∀ x : Fin (d+2) → ℝ, (∀ i, 0 ≤ x i ∧ x i ≤ 1) → (∀ i, c ≤ x i ^ g) →
        Regular a g x (c^(d+2)) K := by
  let K := 9 * ((A:ℝ)+1)^2 * (factor d:ℝ)^2 / c^(d+2)
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  have hK : 0 < K := by unfold K; positivity
  obtain ⟨N,hN⟩ := exists_nat_gt K
  refine ⟨K,hK,N,?_⟩
  intro a g ha hg hag x hx h
  have hKa : K ≤ (a:ℝ) := hN.le.trans (Nat.cast_le.mpr ha)
  have hag' : (a:ℝ) ≤ ((A:ℝ)+1)*g := by
    exact_mod_cast hag.trans (Nat.mul_le_mul_right _ (Nat.le_succ A))
  have hKc : c^(d+2) * K = 9 * ((A:ℝ)+1)^2 * (factor d:ℝ)^2 := by
    rw [mul_comm]
    exact div_mul_cancel₀ _ (pow_pos hc _).ne'
  have hs : 9*(a:ℝ)^2 ≤ K * total (@basisWeight d g x) := by
    apply le_of_mul_le_mul_left _ (pow_pos hc (d+2))
    rw [← mul_assoc (c^(d+2)) K, hKc]
    calc
      _ ≤ c^(d+2) * (9 * (((A:ℝ)+1)*g)^2) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
          (pow_le_pow_left₀ (Nat.cast_nonneg _) hag' 2) (by positivity)) (by positivity)
      _ = 9 * ((A:ℝ)+1)^2 * (c^(d+2) * (g:ℝ)^2) := by ring
      _ ≤ 9 * ((A:ℝ)+1)^2 * ((factor d:ℝ)^2 * TiltGain.weightSum g x) :=
        mul_le_mul_of_nonneg_left (TiltGain.weight_lower hd hg hc.le hx h) (by positivity)
      _ = _ := (mul_assoc _ _ _).symm
  refine ⟨?_,hg,?_,hs⟩
  · intro v
    constructor
    · rw [← Fintype.card_fin (d+2), ← Finset.card_univ, ← Finset.prod_const]
      refine prod_le_prod₀ (fun _ _ => hc.le) fun i _ => (h i).trans ?_
      apply pow_le_pow_of_le_one (hx i).1 (hx i).2
      exact (slot_le_mass (expandLetter v) i).trans_eq (expandLetter_mass v)
    · unfold basisWeight mon
      exact prod_le_one₀ (fun i _ => pow_nonneg (hx i).1 _)
        (fun i _ => pow_le_one₀ (hx i).1 (hx i).2)
  · apply le_of_mul_le_mul_left _ hK
    have hm := mul_le_mul_of_nonneg_right hKa (show 0 ≤ (a:ℝ) by positivity)
    linarith only [hm, hs, sq_nonneg (a:ℝ)]

end
end FixedRank.TiltIntegral
