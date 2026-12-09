import EdgeTransfer.Transverse
import EdgeWall.Quadratic

/-! Pointwise transfer from the Gaussian to the grouped torus integrand.
The full shifted gap is present in both the central and the tail estimates. -/
namespace FixedRank.EdgeTransfer
open EdgeWall EdgeNormal Conditioned Shells CompactEdge
noncomputable section

def leading (a : ℕ) (z t L α y w : ℝ) : ℝ :=
  Real.exp (-quad a z 1 t α y w/2) * (2*Real.sin (y/2)*Real.sin (L*y/2)) * (1-t)^2

theorem product_error {J T : ℂ} {P G t E H : ℝ}
    (he : ‖J - (G:ℂ)‖ ≤ E) (hg : |G| ≤ 1) (hp : |P| ≤ H)
    (ht : ‖T‖ ≤ 4) {d : ℝ} (hd : ‖T - ((1-t:ℝ):ℂ)^2‖ ≤ 4*d) :
    ‖J*(P:ℂ)*T - ((G*P*(1-t)^2:ℝ):ℂ)‖ ≤ H*(E*4+4*d) := by
  have hid : J*(P:ℂ)*T - ((G*P*(1-t)^2:ℝ):ℂ) =
      (P:ℂ)*((J-G)*T+(G:ℂ)*(T-((1-t:ℝ):ℂ)^2)) := by push_cast; ring
  rw [hid,norm_mul,Complex.norm_real,Real.norm_eq_abs]
  refine mul_le_mul hp ((norm_add_le _ _).trans ?_) (norm_nonneg _) ((abs_nonneg _).trans hp)
  rw [norm_mul,norm_mul,Complex.norm_real,Real.norm_eq_abs]
  exact add_le_add (mul_le_mul he ht (norm_nonneg _) ((norm_nonneg _).trans he))
    ((mul_le_of_le_one_left (norm_nonneg _) hg).trans hd)

theorem pointwise {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ C : ℝ, 0 < C ∧ ∀ {a b : ℕ}, 2 ≤ a → ∀ (l : Shape 2), Antitone l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 → x 1 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    ∀ ψ : Fin 3 → ℝ, let d := distance a (ψ 0) (ψ 1) (ψ 2)
    ‖corrected a b l z x swaps ψ -
       (leading a z (x 2) (width l) (ψ 0) (ψ 1) (ψ 2):ℂ)‖ ≤
      (width l * (ψ 1)^2/2) * (C*((a:ℝ)+1)*d^3*4 + 4*(|ψ 1|+|ψ 2|)) := by
  obtain ⟨C,hC,h⟩ := EdgeNormal.approximation hr hr1
  refine ⟨C,hC,?_⟩
  intro a b ha l hl z x hz hzr hx0 hx1 hx h2 hb hi hj ψ
  let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
  have hφ : φ 0 = 0 := rfl
  have h1 : φ 1 = ψ 1 := rfl
  have h2' : φ 2 = ψ 2 := rfl
  have he := h a z (ψ 0) x φ hz hzr hx0 hx h2 hφ
  rw [h1,h2',hx1] at he
  have hq : 0 ≤ quad a z 1 (x 2) (ψ 0) (ψ 1) (ψ 2) := by
    have hx' := (hx 2).1
    have heps := mul_pos hz hx'
    have hle := (mul_le_of_le_one_right hz.le (hx 2).2).trans (hzr.trans hr1.le)
    refine le_trans (by positivity) (EdgeWall.lower (a:=a) ha hz (hzr.trans_lt hr1)
      zero_lt_one le_rfl hx' (hx 2).2 heps (by simpa only [one_pow] using hle) le_rfl
      (ψ 0) (ψ 1) (ψ 2))
  have hg := Real.exp_le_one_iff.mpr (show -quad a z 1 (x 2) (ψ 0) (ψ 1) (ψ 2)/2 ≤ 0 by linarith)
  have ht := transverse_bound (hx 2).1.le (hx 2).2 (ψ 1) (ψ 2)
  dsimp only
  rw [grouped l z x ψ hx0 hx1 hb hi hj,hx1,leading]
  exact product_error he (by rwa [abs_of_pos (Real.exp_pos _)])
    (sin_pair_bound _ _ (zero_le_one.trans (width_ge l hl))) ht.1 ht.2

end
end FixedRank.EdgeTransfer
