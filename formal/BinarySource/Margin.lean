import BinarySource.Compositions
import BinarySource.Source
import TagProduct.Combine

namespace FixedRank.BinarySource
open BinaryBridge

theorem schur_upper {a b : ℕ} {l : Shape 2} (ha : 1 ≤ a) (hl : IsShape a b l) :
    (coeff a b l : ℝ) ≤ (binaryCount a b (l 1) : ℝ) * ((l 2+a-1).choose (a-1) : ℝ) := by
  have hs := source a b l
  rw [word_card _ _ ha] at hs
  have h := (Extraction.coeff_le_weightCount hl).trans (Int.ofNat_le.mpr hs)
  exact_mod_cast h

def Gain (δ : ℝ) (m a : ℕ) (μ : Shape 2) : Prop :=
  Real.exp (δ*a) * ((a+m).choose a : ℝ) * ((μ 2+a-1).choose (a-1) : ℝ) ≤ (coeff m a μ : ℝ)

theorem sufficient (J : ℕ) {δ : ℝ} (hδ : 0 < δ) :
    ∃ N C : ℕ, ∀ a b B m : ℕ, N ≤ a → b ≤ a^2 → b = B+m → m ≤ J*a →
    ∀ l ν μ : Shape 2, IsShape a b l → IsShape B a ν → ν 2 = 0 →
    IsShape m a μ → ν+μ = l → C*a^2 ≤ l 1 → Gain δ m a μ → Compare a b l := by
  obtain ⟨N,C,hN⟩ := TagProduct.lift_loss J hδ
  refine ⟨N+1,C,?_⟩
  intro a b B m ha hb he hm l ν μ hl hn hz hu hlm hr hg
  have h := hN a b B m (by omega) hb he hm ν μ hn hz hu (by rw [hlm]; exact hr)
  rw [hlm] at h
  have hx : l 2 = μ 2 := by rw [← hlm,Pi.add_apply,hz,zero_add]
  let A := Real.exp (δ*a) * ((a+m).choose a : ℝ)
  have hc : 0 < ((a+m).choose a : ℝ) := Nat.cast_pos.mpr (Nat.choose_pos (by omega))
  have hA : 0 < A := mul_pos (Real.exp_pos _) hc
  have hle : (coeff a b l : ℝ) ≤ coeff b a l := by
    apply le_of_mul_le_mul_left _ hA
    have hs := schur_upper (by omega : 1 ≤ a) hl
    rw [hx] at hs
    refine (mul_le_mul_of_nonneg_left hs hA.le).trans ?_
    rw [mul_left_comm]
    exact (mul_le_mul_of_nonneg_left hg (Nat.cast_nonneg _)).trans h
  unfold Compare
  exact_mod_cast hle

end FixedRank.BinarySource
