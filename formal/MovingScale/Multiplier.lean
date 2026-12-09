import MovingScale.Diagonal

namespace FixedRank.MovingScale
open CompactEdge Tilt Shells Finset
noncomputable section

theorem shrink {B ε δ : ℝ} (hB : 0 < B) (he : 0 < ε) (hd : 0 < δ) (hd1 : δ ≤ 1) :
    ∃ D : ℝ, 0 < D ∧ ∀ a b : ℕ, 0 < a → a < b → (b:ℝ) ≤ B*a →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z < 1 → (∀ i, 0 < x i ∧ x i ≤ 1) →
      ε ≤ x 1^(a+1) → tri a (weight z (x 1) (x 2)) = b →
    ∀ s : ℝ, s = tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) →
      s ≤ a*(b:ℝ) → D*a ≤ s → z ≤ 1/2 ∧ ∀ ψ, ‖multiplier a b z x ψ‖ ≤ δ := by
  obtain ⟨k,hk⟩ := exists_nat_gt B
  have hk1 : 1 ≤ k := Nat.cast_pos.mp (hB.trans hk)
  let K := 2*B/ε
  let W := Real.exp (2*(k*K))
  have hw : 0 < W := Real.exp_pos _
  obtain ⟨D,hD,h⟩ := small hB he (lt_min (by norm_num : (0:ℝ) < 1/2) (div_pos hd hw))
  refine ⟨D,hD,?_⟩
  intro a b ha hab hb z x hz hz1 hx hq hm s hs hs1 hd'
  have hu := h a ha z (x 1) (x 2) hz hz1 (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 hq
    (hm.le.trans hb) s hs (by rw [hm]; exact hs1) hd'
  obtain ⟨hz2,hzW⟩ := le_min_iff.mp hu
  have hK : z*br (x 2) (a+1) ≤ K := budget hB he hz hz1
    (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 hq (hm.le.trans hb)
  have hbk : b ≤ k*a := by
    have hh := hb.trans (mul_le_mul_of_nonneg_right hk.le (Nat.cast_nonneg a))
    exact_mod_cast hh
  refine ⟨hz2,multiplier_bound hab hz hz1 hx hd hd1 ?_⟩
  intro r hr
  have hh := extend_width (hx 2).1 (hx 2).2 hk1 ((mem_Ioc.mp hr).2.trans hbk)
  refine (diagonal_bound hz hz2 (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 r).trans ?_
  apply le_trans _ ((le_div_iff₀ hw).mp hzW)
  apply mul_le_mul_of_nonneg_left _ hz.le
  apply Real.exp_le_exp.mpr
  linarith only [mul_le_mul_of_nonneg_left hh hz.le,mul_le_mul_of_nonneg_left hK (Nat.cast_nonneg k)]

end
end FixedRank.MovingScale
