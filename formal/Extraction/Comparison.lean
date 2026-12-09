import Extraction.Density
import Concentration.Asymptotic

/-! A sufficient lower bound on the normalized target coefficient uses
only the ordinary source character. When source and target normalized
coefficients are both known, their ratio gives the sharper test. -/
namespace FixedRank.Extraction
open Real Concentration
noncomputable section
variable {d a g : ℕ}

theorem compare_iff_scaled (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i)
    (l : Shape (d+1)) :
    Compare a g l ↔ density a g l x * H a g x ≤ density g a l x * H g a x := by
  rw [density_mul a g l x hx, density_mul g a l x hx, mul_le_mul_iff_right₀ (mon_pos x l hx)]
  unfold Compare
  exact_mod_cast (Iff.rfl : coeff a g l ≤ coeff g a l ↔ _)

theorem compare_of_relative {l : Shape (d+1)} (hl : IsShape g a l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) {R : ℝ}
    (hH : R * H a g x ≤ H g a x) (h : density a g l x ≤ R * density g a l x) :
    Compare a g l := by
  apply (compare_iff_scaled x hx l).mpr
  calc
    _ ≤ (R * density g a l x) * H a g x := mul_le_mul_of_nonneg_right h (H_pos _ _ x hx).le
    _ = density g a l x * (R * H a g x) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hH (density_bounds hl x hx).1

theorem compare_of_target {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) {L : ℝ}
    (hH : exp L * H a g x ≤ H g a x) (h : exp (-L) ≤ density g a l x) : Compare a g l := by
  have hl' : IsShape g a l := ⟨hl.1, (hl.2.trans (Nat.mul_comm a g))⟩
  apply compare_of_relative hl' x hx hH
  calc
    density a g l x ≤ 1 := (density_bounds hl x hx).2
    _ = exp L * exp (-L) := by rw [← exp_add]; simp
    _ ≤ _ := mul_le_mul_of_nonneg_left h (exp_pos _).le

theorem diag_pos (q : ℝ) (y : Fin d → ℝ) (hq : 0 < q) (hy : ∀ j, 0 < y j) :
    ∀ i, 0 < (Fin.cons 1 (Fin.cons q y) : Fin (d+2) → ℝ) i := by
  refine Fin.cases ?_ (fun j => ?_)
  · exact zero_lt_one
  · exact Fin.cases hq hy j

theorem bulk_target_suffices (d : ℕ) {p c v : ℝ}
    (hp : 0 < p) (hp1 : p < 1) (hc : 0 < c) (hv : 0 < v) :
    ∃ κ : ℝ, 0 < κ ∧ ∀ᶠ a : ℕ in Filter.atTop,
      ∀ (D : ℕ) (q : ℝ) (y : Fin d → ℝ) (u : Beta d (a+D)) (l : Shape (d+1)),
      0 < D → a+D ≤ a^2 → 0 < q → q ≤ 1 → v ≤ q^a →
      (∀ j, 0 < y j ∧ y j ≤ p^2) → betaDegree u = 1 → c ≤ betaAmp y u →
      IsShape a (a+D) l →
      exp (- (κ * (min D a : ℕ))) ≤ density (a+D) a l (Fin.cons 1 (Fin.cons q y)) →
      Compare a (a+D) l := by
  obtain ⟨κ,hκ,Hgain⟩ := ordinary_character_gain d hp hp1 hc hv
  refine ⟨κ,hκ,?_⟩
  filter_upwards [Hgain] with a ha
  intro D q y u l hD hg hq hq1 hvq hy hone hunit hl hlocal
  apply compare_of_target hl _ (diag_pos q y hq (fun j => (hy j).1)) _ hlocal
  rw [H_diag, H_diag]
  exact ha D q y u hD hg hq hq1 hvq (fun j => ⟨(hy j).1.le, (hy j).2⟩) hone hunit

end
end FixedRank.Extraction
