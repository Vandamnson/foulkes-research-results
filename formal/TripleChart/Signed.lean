import TripleCode.Extract

/-! The alternating evaluation is linear, and it kills any sum of
terms of degree below the selected index. -/
namespace FixedRank.TripleChart
open Finset TripleCode
noncomputable section
variable {ι α : Type} [Fintype ι] {m : ℕ}

theorem odd_mul (c : ℂ) (F : (ι → ℂ) → ℂ → ℂ) (y : ι → ℂ) (t : ℂ) :
    oddSum (fun Y T => c * F Y T) y t = c * oddSum F y t := by
  unfold oddSum
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => mul_left_comm _ _ _

theorem odd_sum (s : Finset α) (F : α → (ι → ℂ) → ℂ → ℂ) (y : ι → ℂ) (t : ℂ) :
    oddSum (fun Y T => ∑ i ∈ s, F i Y T) y t = ∑ i ∈ s, oddSum (F i) y t := by
  unfold oddSum
  simp only [mul_sum]
  rw [sum_comm]

theorem below (F : (ι → ℂ) → ℂ → ℂ) (h : ∀ y, Detects m (F y) 0) (y : ι → ℂ) :
    Detects m (oddSum F y) 0 := by
  classical
  let G (s : ι → Bool) (t : ℂ) :=
    (∏ z, sgn (s z)) * F (fun z => sgn (s z)*y z) t
  have hd (s : ι → Bool) (_ : s ∈ univ) : Detects m (G s) 0 := by
    simpa only [mul_zero] using (h (fun z => sgn (s z)*y z)).mul_left (∏ z, sgn (s z))
  simpa only [sum_const_zero] using! detects_sum univ G (fun _ => 0) hd

theorem odd_detects (s : Finset α) (F : α → (ι → ℂ) → ℂ → ℂ) (y : ι → ℂ)
    (c : α → ℂ) (h : ∀ i ∈ s, Detects m (oddSum (F i) y) (c i)) :
    Detects m (oddSum (fun Y T => ∑ i ∈ s, F i Y T) y) (∑ i ∈ s, c i) := by
  have he : oddSum (fun Y T => ∑ i ∈ s, F i Y T) y = fun t => ∑ i ∈ s, oddSum (F i) y t :=
    funext (odd_sum s F y)
  rw [he]
  exact detects_sum s _ c h

end
end FixedRank.TripleChart
