import Concentration.Transport

/-! The unit letter omitted from the list of weights contributes one to
the total. Thus the intrinsic tilt has bounds in terms of the whole
alphabet and, when available, a lower bound from a marked subalphabet. -/
namespace FixedRank.Concentration
open SourceMode Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem total_entries {n : ℕ} (w : Fin (n+1) → ℝ) (h1 : w (Fin.last n) = 1) :
    total (entries w) = ∑ i, w i := by
  unfold total entries
  rw [Fin.sum_ofFn, Fin.sum_univ_castSucc w, h1, add_comm]

theorem tilt_spec {a : ℕ} (o : ι) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    (h1 : w o = 1) (ha : 0 < a) :
    0 < tiltAt o w a ∧ tiltAt o w a ≤ 1 ∧
      tiltAt o w a * (∑ i, w i) ≤ a ∧
      (a:ℝ) ≤ tiltAt o w a * ((∑ i, w i) + ((a:ℝ)-1)) := by
  let e := enumeration o
  have hl : (w ∘ e) (Fin.last (rest o)) = 1 := (congrArg w (enum_last o)).trans h1
  have ht : total (entries (w ∘ e)) = ∑ i, w i :=
    (total_entries (w ∘ e) hl).trans (e.sum_comp w)
  have h := radius_spec (entries_good (w ∘ e) (fun i => hw (e i))) ha
  rw [ht] at h
  exact h

theorem tilt_marked {a : ℕ} (o : ι) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    (h1 : w o = 1) (ha : 0 < a) (P : Finset ι) {C : ℝ}
    (H : (∑ i, w i) + (a:ℝ) - 1 ≤ C*(∑ i ∈ P, w i)) :
    (a:ℝ) ≤ C*(tiltAt o w a * ∑ i ∈ P, w i) := by
  have h := tilt_spec o w hw h1 ha
  have he : (∑ i, w i) + ((a:ℝ)-1) ≤ C*(∑ i ∈ P, w i) := by
    simpa only [add_sub_assoc] using H
  calc
    (a:ℝ) ≤ tiltAt o w a * ((∑ i, w i) + ((a:ℝ)-1)) := h.2.2.2
    _ ≤ tiltAt o w a * (C*(∑ i ∈ P, w i)) := mul_le_mul_of_nonneg_left he h.1.le
    _ = _ := mul_left_comm _ _ _

end FixedRank.Concentration
