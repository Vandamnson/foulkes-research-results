import Concentration.Factors
import Concentration.Enumerate
import Concentration.Large

/-! Both discarded events are estimates for actual multisets of size a.
The alphabet is enumerated with the weight-one cell last. -/
namespace FixedRank.Concentration
open SourceMode Finset Real
noncomputable section
variable {n a : ℕ} {w : Fin (n+1) → ℝ}
def zstar {n : ℕ} (w : Fin (n+1) → ℝ) (a : ℕ) := radius (entries w) a

theorem low_bound (P : Finset (Fin (n+1))) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    (h1 : w (Fin.last n) = 1) (ho : Fin.last n ∉ P) (ha : 0 < a) (m : ℕ) :
    (∑ s : Sym (Fin (n+1)) a with markedCount P s.val ≤ m, mass w s.val) ≤
      (2:ℝ)^m * ((((n+1)*a:ℕ):ℝ)+1) * exp (-(zstar w a * ∑ i ∈ P, w i)/4) *
        charSum w a := by
  let z := zstar w a
  have hg := entries_good w hw
  have hz : 0 < z := (radius_spec hg ha).1
  have hzu : z ≤ 1 := (radius_spec hg ha).2.1
  let w' := markedWeight P w
  have hw' (i : Fin (n+1)) : 0 ≤ w' i ∧ w' i ≤ 1 := by
    by_cases h : i ∈ P
    · simp only [w',markedWeight, h, ite_true]
      constructor <;> linarith [(hw i).1,(hw i).2]
    · simpa only [w',markedWeight,ite_eq_right h] using hw i
  have h1' : w' (Fin.last n) = 1 := by simp [w',markedWeight,ho,h1]
  have he := coefficient_upper hz (entries_good w' hw') a
  rw [← charSum_entries w' h1', partition_entries w' h1'] at he
  have hc := conditioning hg ha
  rw [partition_entries w h1, ← charSum_entries w h1] at hc
  have hlen : (entries w).length = n := by simp [entries]
  rw [hlen] at hc
  have hp := partition_half P w ha (fun i =>
    ⟨mul_nonneg hz.le (hw i).1, (mul_le_of_le_one_left (hw i).1 hzu).trans (hw i).2⟩)
  have hm := (he.trans hp).trans (mul_le_mul_of_nonneg_left hc (exp_pos _).le)
  apply le_trans (low_sum P w (fun i => (hw i).1) a m)
  apply (mul_le_mul_iff_right₀ (pow_pos hz a)).mp
  change z^a * (2^m * charSum w' a) ≤ z^a *
    (2^m * _ * exp (-(z * ∑ i ∈ P, w i)/4) * charSum w a)
  change z^a * charSum w' a ≤ exp _ * (_ * (z^a * charSum w a)) at hm
  linarith only [mul_le_mul_of_nonneg_left hm (show 0 ≤ (2:ℝ)^m by positivity)]

theorem high_bound (T : Finset (Fin (n+1))) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    (h1 : w (Fin.last n) = 1) (ha : 0 < a) :
    (∑ s : Sym (Fin (n+1)) a with ∃ i ∈ T, i ∈ s.val, mass w s.val) ≤
      ((∑ i ∈ T, w i)*zstar w a) * charSum w a := by
  have h := marked_mass_le ha w (fun i => (hw i).1) T
  have he : zstar w a * charSum w a = charSum w (a-1) := by
    rw [charSum_entries w h1, charSum_entries w h1, zstar, radius,
      div_mul_cancel₀ _ (coeffs_pos (entries_good w hw) a).ne']
  rw [mul_assoc, he]
  convert! h using 2
  ext s
  simp

end
end FixedRank.Concentration
