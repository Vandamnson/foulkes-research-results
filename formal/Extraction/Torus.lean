import Arc.Fourier
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Field

/-! Normalized iterated Fourier extraction of a multi-index from a
finite sum. Each elimination of one coordinate uses only integrability
of a single exponential on the real interval. -/
namespace FixedRank.Extraction
open Finset
noncomputable section

def mean (F : ℝ → ℂ) : ℂ :=
  (∫ x : ℝ in -Real.pi..Real.pi, F x) / (2 * (Real.pi : ℂ))

def average : (r : ℕ) → ((Fin r → ℝ) → ℂ) → ℂ
  | 0, F => F Fin.elim0
  | r+1, F => average r (fun θ => mean (fun x => F (Fin.cons x θ)))

def mode {r : ℕ} (m k : Fin r → ℤ) (θ : Fin r → ℝ) : ℂ :=
  ∏ i, Complex.exp (((m i - k i : ℤ) : ℂ) * Complex.I * (θ i : ℂ))

theorem mean_mode (A : ℂ) (m k : ℤ) :
    mean (fun x => A * Complex.exp (((m-k : ℤ) : ℂ) * Complex.I * (x : ℂ))) =
      if m = k then A else 0 := by
  have hp : (2 * (Real.pi : ℂ)) ≠ 0 :=
    mul_ne_zero (by norm_num) (Complex.ofReal_ne_zero.mpr Real.pi_pos.ne')
  unfold mean
  rw [intervalIntegral.integral_const_mul]
  by_cases h : m = k
  · rw [ite_eq_left h, sub_eq_zero.mpr h, Arc.integral_exp_int_zero, mul_div_cancel_right₀ _ hp]
  · rw [ite_eq_right h, Arc.integral_exp_int_ne _ (sub_ne_zero.mpr h), mul_zero, zero_div]

theorem mean_sum {ι : Type*} (S : Finset ι) (f : ι → ℝ → ℂ)
    (hf : ∀ i ∈ S, IntervalIntegrable (f i) MeasureTheory.volume (-Real.pi) Real.pi) :
    mean (fun x => ∑ i ∈ S, f i x) = ∑ i ∈ S, mean (f i) := by
  unfold mean
  rw [intervalIntegral.integral_finsetSum hf, Finset.sum_div]

theorem mode_cons {r : ℕ} (m k : Fin (r+1) → ℤ) (x : ℝ) (θ : Fin r → ℝ) :
    mode m k (Fin.cons x θ) =
      Complex.exp (((m 0 - k 0 : ℤ) : ℂ) * Complex.I * (x : ℂ)) *
        mode (fun i => m i.succ) (fun i => k i.succ) θ := by
  simp only [mode, Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ]

private theorem eliminate {r : ℕ} {ι : Type*} (S : Finset ι) (A : ι → ℂ)
    (m : ι → Fin (r+1) → ℤ) (k : Fin (r+1) → ℤ) (θ : Fin r → ℝ) :
    mean (fun x => ∑ j ∈ S, A j * mode (m j) k (Fin.cons x θ)) =
      ∑ j ∈ S with m j 0 = k 0, A j * mode (fun i => m j i.succ) (fun i => k i.succ) θ := by
  let B (j : ι) := A j * mode (fun i => m j i.succ) (fun i => k i.succ) θ
  let f (j : ι) (x : ℝ) := B j * Complex.exp (((m j 0 - k 0 : ℤ) : ℂ) * Complex.I * (x : ℂ))
  have he (x : ℝ) : (∑ j ∈ S, A j * mode (m j) k (Fin.cons x θ)) = ∑ j ∈ S, f j x := by
    refine sum_congr rfl fun j _ => ?_
    rw [mode_cons]
    dsimp only [f, B]
    ac_rfl
  calc
    _ = mean (fun x => ∑ j ∈ S, f j x) := congrArg mean (funext he)
    _ = ∑ j ∈ S, mean (f j) := mean_sum S f (fun j _ => Arc.term_intervalIntegrable _ _)
    _ = _ := by
      rw [sum_filter]
      exact sum_congr rfl fun j _ => mean_mode (B j) (m j 0) (k 0)

theorem average_extract {r : ℕ} {ι : Type*} (S : Finset ι) (A : ι → ℂ)
    (m : ι → Fin r → ℤ) (k : Fin r → ℤ) :
    average r (fun θ => ∑ j ∈ S, A j * mode (m j) k θ) =
      ∑ j ∈ S with m j = k, A j := by
  induction r generalizing S with
  | zero =>
    have he (j : ι) : m j = k := funext fun i => Fin.elim0 i
    simp [average, mode, he]
  | succ r ih =>
    let U := S.filter (fun j => m j 0 = k 0)
    let m' (j : ι) (i : Fin r) := m j i.succ
    let k' (i : Fin r) := k i.succ
    have hf : U.filter (fun j => m' j = k') = S.filter (fun j => m j = k) := by
      ext j
      simp only [U, mem_filter]
      constructor
      · rintro ⟨⟨hj, h0⟩, ht⟩
        exact ⟨hj, funext fun i => Fin.cases h0 (fun v => congrFun ht v) i⟩
      · rintro ⟨hj, hm⟩
        exact ⟨⟨hj, congrFun hm 0⟩, funext fun v => congrFun hm v.succ⟩
    change average r (fun θ => mean (fun x => ∑ j ∈ S, A j * mode (m j) k (Fin.cons x θ))) = _
    calc
      _ = average r (fun θ => ∑ j ∈ U, A j * mode (m' j) k' θ) :=
        congrArg (average r) (funext (eliminate S A m k))
      _ = ∑ j ∈ U with m' j = k', A j := ih (S := U) (m := m') (k := k')
      _ = _ := by rw [hf]

end
end FixedRank.Extraction
