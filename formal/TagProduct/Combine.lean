import TagProduct.Product
import BinaryLoss.Uniform

namespace FixedRank.TagProduct

theorem lift_loss (J : ℕ) {δ : ℝ} (hδ : 0 < δ) :
    ∃ N C : ℕ, ∀ a b B m : ℕ, N ≤ a → b ≤ a^2 → b = B+m → m ≤ J*a →
    ∀ ν μ : Shape 2, IsShape B a ν → ν 2 = 0 → IsShape m a μ →
    C*a^2 ≤ (ν+μ) 1 →
    (binaryCount a b ((ν+μ) 1) : ℝ) * (coeff m a μ : ℝ) ≤
      Real.exp (δ*a) * ((a+m).choose a : ℝ) * (coeff b a (ν+μ) : ℝ) := by
  obtain ⟨N,C,h⟩ := BinaryLoss.uniform J hδ
  refine ⟨N,C,?_⟩
  intro a b B m ha hb he hm ν μ hn hz hu hr
  have hs := hu.2
  have ht := hn.2
  rw [Fin.sum_univ_three] at hs ht
  have hma : m*a ≤ J*a^2 := by
    rw [sq,← Nat.mul_assoc]
    exact Nat.mul_le_mul_right a hm
  have htot : (ν+μ) 1 ≤ a*b := by
    rw [he,Nat.mul_comm a,Nat.add_mul,Pi.add_apply]
    omega
  have hnear : (ν+μ) 1 ≤ ν 1 + J*a^2 := by rw [Pi.add_apply]; omega
  have h1 := h a b B ((ν+μ) 1) ha hb (by omega) (by omega) htot hr ν hn hz hnear
  have h2 : (coeff m a μ : ℝ) * (coeff B a ν : ℝ) ≤
      ((a+m).choose a : ℝ) * (coeff b a (ν+μ) : ℝ) := by
    rw [he]
    exact_mod_cast coefficient_product hn hu hz
  have hu0 : 0 ≤ (coeff m a μ : ℝ) := by exact_mod_cast Extraction.coeff_nonneg hu
  refine (mul_le_mul_of_nonneg_right h1 hu0).trans ?_
  rw [mul_assoc,mul_comm (coeff B a ν : ℝ),mul_assoc]
  exact mul_le_mul_of_nonneg_left h2 (Real.exp_pos _).le

end FixedRank.TagProduct
