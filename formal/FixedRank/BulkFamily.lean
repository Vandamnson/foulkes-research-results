import FixedRank.BulkUniformity
import FixedRank.Coefficients

/-! Actual rank-three labels for the uniformity test. -/
namespace FixedRank.BulkCheck

def label (a m : ℕ) : Shape 2 :=
  fun i => if i.val = 0 then a*m - a^2 - a else if i.val = 1 then a^2 else a

theorem label_fits {a m : ℕ} (ha : 1 ≤ a) (hm : 3*a ≤ m) :
    IsShape a m (label a m) ∧ label a m 1 = a^2 ∧ label a m 2 = a ∧
      ∀ i, 0 < label a m i := by
  have hsmall : a ≤ a^2 := by nlinarith
  have hfit : 2*a^2 + a ≤ a*m := by nlinarith [Nat.mul_le_mul_left a hm]
  refine ⟨⟨?_,?_⟩,rfl,rfl,?_⟩
  · intro i j hij
    unfold label
    have : i.val ≤ j.val := hij
    split_ifs <;> omega
  · simp [Fin.sum_univ_succ,label]
    omega
  · intro i
    unfold label
    split_ifs <;> omega

/-- The original outer degree is (B+1)a and the reduced degree is Ba.
Both labels fit, B is arbitrarily large, and K=y=1. -/
theorem family {a B : ℕ} (hB : 18 ≤ B) (ha : B < a) :
    let b := (B+1)*a
    let n := B*a
    a < n ∧ n < b ∧ b ≤ a^2 ∧
      IsShape a b (label a b) ∧ IsShape a n (label a n) ∧
      label a b 1 = a^2 ∧ label a b 2 = a ∧ (∀ i, 0 < label a b i) ∧
      2*a^2+a ≤ a*n := by
  have h3 : 3*a ≤ B*a := Nat.mul_le_mul_right _ (by omega)
  have hb : B*a < (B+1)*a := by rw [Nat.add_mul,one_mul]; omega
  have ha' : 1 ≤ a := by omega
  obtain ⟨hshape,hl,hs,hpos⟩ := label_fits ha' (h3.trans hb.le)
  refine ⟨by omega,hb,?_,hshape,(label_fits ha' h3).1,hl,hs,hpos,?_⟩
  · rw [sq]
    exact Nat.mul_le_mul_right a ha
  · nlinarith [Nat.mul_le_mul_left a h3]

end FixedRank.BulkCheck
