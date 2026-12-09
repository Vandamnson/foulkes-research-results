import TiltBridge.Test
import LongEdge.Extend

namespace FixedRank.LongEdge
open TiltBridge Conditioned Extraction Shells
noncomputable section

theorem criterion {a b m : ℕ} {l μ : Shape 2} (hl : IsShape a b l) (hu : IsShape m a μ)
    (h1 : μ 1 = l 1) (h2 : μ 2 = l 2) (hmono : coeff m a μ ≤ coeff b a l)
    {x : Fin 3 → ℝ} {z w R : ℝ} (hz : 0 < z) (hz1 : z < 1) (hw : 0 < w) (hw1 : w < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1) (hR : 0 ≤ R)
    (hr : prefactor a z x * z^m ≤ prefactor b w x * w^a * R)
    (ht : R ≤ (average 3 (corrected a m μ z x {1})).re) : Compare a b l := by
  have hi : R ≤ (integral m a μ z x).re := by
    rw [← joint_correction hu hz hz1 hx {1} (Finset.singleton_nonempty _)
      (by intro π hπ i; rw [Finset.mem_singleton.mp hπ]; rfl)]
    exact ht
  have hmon : mon x μ = mon x l := by
    unfold mon
    refine Finset.prod_congr rfl fun i _ => ?_
    fin_cases i
    · change x 0 ^ μ 0 = x 0 ^ l 0
      rw [hx0,one_pow,one_pow]
    · exact congrArg (fun k : ℕ => x 1 ^ k) h1
    · exact congrArg (fun k : ℕ => x 2 ^ k) h2
  have hmp := mon_pos x l (fun i => (hx i).1)
  have htp := mul_pos (prefactor_pos a hz hz1 hx) (pow_pos hz m)
  have hbound : prefactor a z x * z^m * (mon x l * (coeff a b l : ℝ)) ≤ R := by
    have h := count_mass_le a b hw hw1 hx
    rw [count_mass_eq a b hw hw1 hx] at h
    calc
      _ ≤ prefactor a z x * z^m * H a b x :=
        mul_le_mul_of_nonneg_left (scaled_coeff_le hl x (fun i => (hx i).1)) htp.le
      _ ≤ prefactor b w x * w^a * R * H a b x :=
        mul_le_mul_of_nonneg_right hr (H_pos a b x (fun i => (hx i).1)).le
      _ = prefactor b w x * w^a * H a b x * R := by ring
      _ ≤ _ := mul_le_of_le_one_left hR h
  have hh := hbound.trans hi
  rw [joint_integral hu hz hz1 hx, hmon, ← Complex.ofReal_intCast, ← Complex.ofReal_mul,
    ← Complex.ofReal_mul, Complex.ofReal_re, mul_le_mul_iff_right₀ htp,
    mul_le_mul_iff_right₀ hmp, Int.cast_le] at hh
  exact hh.trans hmono

end
end FixedRank.LongEdge
