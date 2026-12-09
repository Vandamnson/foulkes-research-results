import TripleCode.Extract

namespace FixedRank.TripleChart
open Finset TripleCode
open scoped Classical
noncomputable section
variable {ι : Type} [Fintype ι]

theorem cancel_missing (z : ι) (G : (ι → ℂ) → ℂ)
    (hG : ∀ Y Y' : ι → ℂ, (∀ j, j ≠ z → Y j = Y' j) → G Y = G Y')
    (y : ι → ℂ) :
    (∑ s : ι → Bool, (∏ i, sgn (s i)) * G (fun i => sgn (s i) * y i)) = 0 := by
  let flip := fun (s : ι → Bool) (i : ι) => if i = z then !(s i) else s i
  have hs (s : ι → Bool) : (∏ i, sgn (flip s i)) = -(∏ i, sgn (s i)) := by
    have he : (∏ i ∈ univ.erase z, sgn (flip s i)) = ∏ i ∈ univ.erase z, sgn (s i) := by
      refine prod_congr rfl fun i hi => ?_
      simp only [flip,ite_eq_right (mem_erase.mp hi).1]
    have hz : sgn (flip s z) = -sgn (s z) := by
      simp only [flip,ite_true]
      cases s z <;> simp [sgn]
    rw [← mul_prod_erase _ (fun i => sgn (flip s i)) (mem_univ z),
      ← mul_prod_erase _ (fun i => sgn (s i)) (mem_univ z),he,hz,neg_mul]
  refine sum_ninvolution flip ?_ ?_ (fun _ => mem_univ _) ?_
  · intro s
    have he := hG (fun i => sgn (s i) * y i) (fun i => sgn (flip s i) * y i)
      (by intro j hj; simp only [flip,ite_eq_right hj])
    rw [hs,he,neg_mul,add_neg_cancel]
  · intro s _ he
    have h := congrFun he z
    simp only [flip,ite_true] at h
    cases hs' : s z <;> simp [hs'] at h
  · intro s
    funext i
    by_cases hi : i = z <;> simp [flip,hi]

end
end FixedRank.TripleChart
