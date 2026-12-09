import Matched.Base
import Matched.Line
import Matched.Slots
import ProfileGain.Gain

/-! Matching the zero-vector Gaussian with the nonzero-vector Gaussians.
The common transverse monomial is omitted from both weights. -/
namespace FixedRank.Matched
open Tilt Finset ProfileGain
noncomputable section
variable {ι : Type*} [Fintype ι] {a k D : ℕ} {q : ℝ}

def profile (q : ℝ) (n g : ℕ) (m t : ι → ℕ) : ℝ :=
  realG q (n - ∑ i, m i) g * ∏ i, realG q (m i) (g - t i)

def sep (m t : ι → ℕ) (e : Fin k ≃ Slots m) (i : Fin k) : ℕ :=
  i.val + (e i).2.val + 1 - t (e i).1

theorem profile_pos (hq : 0 < q) (n g : ℕ) (m t : ι → ℕ) :
    0 < profile q n g m t :=
  mul_pos (realG_pos hq _ _) (prod_pos fun _ _ => realG_pos hq _ _)

theorem profile_ratio (hq : 0 < q) (m t : ι → ℕ) (hk : (∑ i, m i) = k)
    (ha : k ≤ a) (ht : ∀ i, t i ≤ a) (e : Fin k ≃ Slots m)
    (he : ∀ i : Fin k, t (e i).1 ≤ i.val + (e i).2.val + 1) :
    profile q (a+D) a m t / profile q a (a+D) m t =
      ∏ i : Fin k, ratio q (a-i.val) D (sep m t e i) := by
  have hline :
      (∏ i, realG q (m i) (a-t i)) / (∏ i, realG q (m i) (a+D-t i)) =
      ∏ i : Fin k, br q (a-t (e i).1+(e i).2.val+1) /
        br q (a-t (e i).1+(e i).2.val+1+D) := by
    rw [← prod_div_distrib]
    refine Eq.trans ?_ (prod_slots m e (fun i j =>
      br q (a-t i+j+1) / br q (a-t i+j+1+D)))
    refine prod_congr rfl fun i _ => ?_
    rw [show a+D-t i = a-t i+D by have := ht i; omega]
    exact line_ratio hq _ _ _
  unfold profile
  rw [hk, mul_div_mul_comm, base_ratio hq ha, hline,
    ← Fin.prod_univ_eq_prod_range (fun i => br q (a-i+D) / br q (a-i)) k,
    ← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  have hi := i.isLt
  have ht' := ht (e i).1
  have he' := he i
  rw [ratio, sep, div_mul_div_comm]
  have h1 : a-i.val + (i.val + (e i).2.val + 1 - t (e i).1) =
      a-t (e i).1+(e i).2.val+1 := by omega
  have h2 : a-i.val+D + (i.val + (e i).2.val + 1 - t (e i).1) =
      a-t (e i).1+(e i).2.val+1+D := by omega
  rw [h1,h2]

end
end FixedRank.Matched
