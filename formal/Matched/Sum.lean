import Matched.Separation

/-! The individual comparison survives summing over profiles with
arbitrary nonnegative common weights. The retained source mass is
an explicit hypothesis. -/
namespace FixedRank.Matched
open Finset Real

theorem retained_gain {ι κ : Type*} [Fintype ι] {a D : ℕ} {q δ R : ℝ}
    (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a)
    (S T : Finset κ) (hsub : S ⊆ T) (m : κ → ι → ℕ) (t : ι → ℕ) (u : ι)
    (w : κ → ℝ) (hw : ∀ j ∈ T, 0 ≤ w j)
    (ht : ∀ i, t i ≤ a) (hone : t u = 1)
    (hgood : ∀ j ∈ S, (∑ i, m j i) ≤ a ∧ (∀ i, t i ≤ m j u + 1) ∧
      δ*(a:ℝ)^2 ≤ (m j u:ℝ)*((m j u:ℝ)-1))
    (hret : R ≤ ∑ j ∈ S, w j * profile q a (a+D) (m j) t) :
    exp (δ * q^(4*a) * (min D a:ℕ) / 6) * R ≤
      ∑ j ∈ T, w j * profile q (a+D) a (m j) t := by
  apply le_trans (mul_le_mul_of_nonneg_left hret (exp_pos _).le)
  rw [mul_sum]
  apply le_trans _ (sum_le_sum_of_subset_of_nonneg hsub
    (f := fun j => w j * profile q (a+D) a (m j) t)
    (fun j hj _ => mul_nonneg (hw j hj) (profile_pos hq _ _ _ _).le))
  refine sum_le_sum fun j hj => ?_
  obtain ⟨hk,ht',hm⟩ := hgood j hj
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left
    (matched_gain hq hu ha (m j) t u hk ht ht' hone hm) (hw j (hsub hj))

end FixedRank.Matched
