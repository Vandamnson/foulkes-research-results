import Variation.Bounds

/-! At every angle, the change from the positive value at zero has
a bound independent of the number of additional diagonals. -/
namespace FixedRank.Variation
open Finset Shells Conditioned Margin
noncomputable section

def zeroValue (a b : ℕ) (z q t : ℝ) := ∏ r ∈ Ioc a b, scalar z q t r

def size (b : ℕ) (ψ : Fin 3 → ℝ) := |ψ 0| + (b:ℝ)*|ψ 1| + |ψ 2|

theorem variation {ρ κ : ℝ} (hρ : 0 ≤ ρ) (hρ1 : ρ < 1) (hk : 0 < κ) :
    ∃ K : ℝ, 0 < K ∧ ∀ a b : ℕ, a < b → ∀ (z : ℝ) (x : Fin 3 → ℝ),
      0 < z → z ≤ ρ → 0 < x 1 → x 1 ≤ 1 → 0 ≤ x 2 → x 2 ≤ ρ →
      (∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ Real.exp (-κ)) →
      0 < zeroValue a b z (x 1) (x 2) ∧ zeroValue a b z (x 1) (x 2) ≤ Real.exp (-κ) ∧
      ∀ ψ, ‖multiplier a b z x ψ - (zeroValue a b z (x 1) (x 2) : ℂ)‖ ≤ K * size b ψ := by
  obtain ⟨C,hC,hEnv⟩ := majorant hρ hρ1
  refine ⟨C/κ,div_pos hC hk,?_⟩
  intro a b hab z x hz hzr hq hq1 ht htr hsmall
  have hp := radius_bounds hz (hzr.trans_lt hρ1) hq hq1 ht (htr.trans hρ1.le)
  have hs (r : ℕ) : 0 < scalar z (x 1) (x 2) r :=
    div_pos hz (prod_pos fun j _ => sub_pos.mpr (hp r j).2)
  refine ⟨prod_pos (fun r _ => hs r),?_,?_⟩
  · calc
      _ ≤ ∏ _r ∈ Ioc a b, Real.exp (-κ) := prod_le_prod₀ (fun r _ => (hs r).le) hsmall
      _ ≤ Real.exp (-κ) := by
        rw [prod_const,Nat.card_Ioc,← Real.exp_nat_mul,Real.exp_le_exp]
        have h : (1:ℝ) ≤ ((b-a:ℕ):ℝ) := by exact_mod_cast (show 1 ≤ b-a by omega)
        linarith only [mul_le_mul_of_nonneg_right h hk.le]
  intro ψ
  let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
  let X := |ψ 0| + (b:ℝ)*|ψ 1|
  have hX : 0 ≤ X := by unfold X; positivity
  have hE : 0 ≤ C * size b ψ := mul_nonneg hC.le (add_nonneg hX (abs_nonneg _))
  rw [multiplier,extra,zeroValue,Complex.ofReal_prod,div_mul_eq_mul_div]
  refine accumulate _ _ _ hk hE (fun r hr => (diagonal_le hz (hp r) (wave_norm _).le
    (fun j => (angles_norm _ _ r j).le)).trans (hsmall r hr)) ?_ ?_
  · intro r hr
    rw [Complex.norm_of_nonneg (hs r).le]
    exact hsmall r hr
  intro r hr
  have hrad (j : ℕ) : 0 ≤ radius z (x 1) (x 2) r j ∧
      radius z (x 1) (x 2) r j ≤ ρ ∧ radius z (x 1) (x 2) r j ≤ ρ^j := by
    have hu := mul_le_of_le_one_left (mul_nonneg hz.le (pow_nonneg ht j))
      (pow_le_one₀ hq.le hq1 (n:=r-j))
    exact ⟨(hp r j).1,hu.trans ((mul_le_of_le_one_right hz.le
      (pow_le_one₀ ht (htr.trans hρ1.le))).trans hzr),hu.trans
      ((mul_le_of_le_one_left (pow_nonneg ht j) (hzr.trans hρ1.le)).trans
        (pow_le_pow_left₀ ht htr j))⟩
  have hangle (j : ℕ) :
      ‖angles φ (ψ 0) r j - 1‖ ≤ X + (j:ℝ)*|ψ 2| :=
    angle_bound φ (ψ 0) (mem_Ioc.mp hr).2 j
  have he := hEnv (r+1) _ (fun j => ‖angles φ (ψ 0) r j - 1‖) X |ψ 2| hX (abs_nonneg _)
    hrad (fun j => ⟨norm_nonneg _,hangle j⟩)
  have hw : ‖wave (ψ 0) - 1‖ ≤ X :=
    (wave_bound _).trans (le_add_of_nonneg_right (mul_nonneg (Nat.cast_nonneg _) (abs_nonneg _)))
  refine (single hz (hp r) (wave_norm _).le (fun j => (angles_norm _ _ r j).le)).trans ?_
  exact (mul_le_mul_of_nonneg_left ((add_le_add_left hw _).trans he) (hs r).le).trans
    (mul_le_mul_of_nonneg_right (hsmall r hr) hE)

end
end FixedRank.Variation
