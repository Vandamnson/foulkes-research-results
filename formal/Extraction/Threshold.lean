import Extraction.Comparison

/-! A polynomial lower bound on the target density suffices once the
degree gap beats its logarithmic cost. For bounded gaps the criterion
instead uses the ratio of the two normalized multiplicities. -/
namespace FixedRank.Extraction
open Real Concentration
variable {d a g : ℕ}

theorem compare_of_polynomial {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) {L : ℝ} (k : ℕ)
    (hH : exp L * H a g x ≤ H g a x)
    (hgap : (k : ℝ) * log ((a : ℝ)+1) ≤ L)
    (ht : 1/((a : ℝ)+1)^k ≤ density g a l x) : Compare a g l := by
  apply compare_of_target hl x hx hH
  calc
    _ ≤ exp (-((k : ℝ) * log ((a : ℝ)+1))) := exp_le_exp.mpr (neg_le_neg hgap)
    _ = 1/((a : ℝ)+1)^k := by rw [exp_neg, exp_nat_mul, exp_log (by positivity), one_div]
    _ ≤ _ := ht

theorem uniform_relative_test (d : ℕ) {p c v : ℝ}
    (hp : 0 < p) (hp1 : p < 1) (hc : 0 < c) (hv : 0 < v) :
    ∃ R : ℝ, 1 < R ∧ ∀ᶠ a : ℕ in Filter.atTop,
      ∀ (D : ℕ) (q : ℝ) (y : Fin d → ℝ) (u : Beta d (a+D)) (l : Shape (d+1)),
      0 < D → a+D ≤ a^2 → 0 < q → q ≤ 1 → v ≤ q^a →
      (∀ j, 0 < y j ∧ y j ≤ p^2) → betaDegree u = 1 → c ≤ betaAmp y u →
      IsShape a (a+D) l →
      density a (a+D) l (Fin.cons 1 (Fin.cons q y)) ≤
        R * density (a+D) a l (Fin.cons 1 (Fin.cons q y)) →
      Compare a (a+D) l := by
  obtain ⟨κ,hκ,h⟩ := ordinary_character_gain d hp hp1 hc hv
  refine ⟨exp κ, one_lt_exp_iff.mpr hκ, ?_⟩
  filter_upwards [h, Filter.eventually_ge_atTop (1:ℕ)] with a ha ha1
  intro D q y u l hD hg hq hu hvq hy hone hunit hl hloc
  let x : Fin (d+2) → ℝ := Fin.cons 1 (Fin.cons q y)
  have hx : ∀ i, 0 < x i := diag_pos q y hq (fun j => (hy j).1)
  have hs := ha D q y u hD hg hq hu hvq (fun j => ⟨(hy j).1.le, (hy j).2⟩) hone hunit
  have h1 : (1:ℝ) ≤ (min D a : ℕ) := by exact_mod_cast (le_min hD ha1 : 1 ≤ min D a)
  have hκ1 := (le_mul_of_one_le_right hκ.le h1)
  apply compare_of_relative (show IsShape (a+D) a l from ⟨hl.1, hl.2.trans (Nat.mul_comm _ _)⟩) x hx _ hloc
  apply (mul_le_mul_of_nonneg_right (exp_le_exp.mpr hκ1) (H_pos a (a+D) x hx).le).trans
  simpa only [x, H_diag] using hs

end FixedRank.Extraction
