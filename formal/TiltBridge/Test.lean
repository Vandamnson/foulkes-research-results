import TiltBridge.Source
import TiltBridge.Ratio
import Shells.Common

namespace FixedRank.TiltBridge
open Conditioned Extraction Shells
noncomputable section

theorem criterion {a b : ℕ} {l : Shape 2} (hl : IsShape a b l)
    {x : Fin 3 → ℝ} {z w R : ℝ} (hz : 0 < z) (hz1 : z < 1) (hw : 0 < w) (hw1 : w < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hR : 0 ≤ R)
    (hr : prefactor a z x * z^b ≤ prefactor b w x * w^a * R)
    (ht : R ≤ (integral b a l z x).re) : Compare a b l := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  have hmp := mon_pos x l (fun i => (hx i).1)
  have htp := mul_pos (prefactor_pos a hz hz1 hx) (pow_pos hz b)
  have hbound : prefactor a z x * z^b * (mon x l * (coeff a b l : ℝ)) ≤ R := by
    have h := count_mass_le a b hw hw1 hx
    rw [count_mass_eq a b hw hw1 hx] at h
    calc
      _ ≤ prefactor a z x * z^b * H a b x :=
        mul_le_mul_of_nonneg_left (scaled_coeff_le hl x (fun i => (hx i).1)) htp.le
      _ ≤ prefactor b w x * w^a * R * H a b x :=
        mul_le_mul_of_nonneg_right hr (H_pos a b x (fun i => (hx i).1)).le
      _ = prefactor b w x * w^a * H a b x * R := by ring
      _ ≤ _ := mul_le_of_le_one_left hR h
  have hh := hbound.trans ht
  rw [joint_integral hl' hz hz1 hx, ← Complex.ofReal_intCast, ← Complex.ofReal_mul,
    ← Complex.ofReal_mul, Complex.ofReal_re, mul_le_mul_iff_right₀ htp,
    mul_le_mul_iff_right₀ hmp, Int.cast_le] at hh
  exact hh

theorem target_test {ρ ε κ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) (he : 0 < ε)
    (hk : 0 < κ) (hk1 : κ ≤ 1) :
    ∃ c : ℝ, 0 < c ∧ ∃ A : ℕ, ∀ a b : ℕ, A ≤ a → (1+κ)*a ≤ (b:ℝ) →
    ∀ (l : Shape 2), IsShape a b l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z < 1 → (∀ i, 0 < x i ∧ x i ≤ 1) → x 0 = 1 →
      x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
    ∀ S : Finset (Equiv.Perm (Fin 3)), S.Nonempty → (∀ π ∈ S, ∀ i, x (π i) = x i) →
      Real.exp (-c*a) ≤ (average 3 (corrected a b l z x S)).re → Compare a b l := by
  obtain ⟨c,hc,A,h⟩ := prefactor_bound hr hr1 he hk hk1
  refine ⟨c,hc,A,?_⟩
  intro a b ha hb l hl z x hz hz1 hx hx0 ht hq hu S hS hs htarget
  obtain ⟨w,hw,hw1,hw'⟩ := h a b ha hb z x hz hz1 hx hx0 ht hq hu
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  apply criterion hl hz hz1 hw hw1 hx (Real.exp_pos _).le hw'
  rw [← joint_correction hl' hz hz1 hx S hS hs]
  exact htarget

end
end FixedRank.TiltBridge
