import Thin.Comparison
import FixedRank.Reduction

namespace FixedRank
open Thin
variable {d : ℕ}

theorem Sample.gain_iff_scalar {x : Sample d} (had : x.Admissible)
    (hs : x.belowTwo ≤ x.a) :
    x.Gain ↔ signedSeries x.a x.b x.l ≤ signedSeries x.b x.a x.l := by
  have hl := had.2.2.1
  have hl' : IsShape x.b x.a x.l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [Sample.Gain,← compare_iff_increment had.2.1.le x.l]
  unfold Compare
  rw [scalar_formula hl hs,scalar_formula hl' (hs.trans had.2.1.le)]
  rfl

theorem thin_scalar {x : ℕ → Sample d} (had : ∀ n, (x n).Admissible)
    (hs : ∀ k n : ℕ, k * (d+1) ≤ n → k * (x n).belowTwo < (x n).a) :
    ∀ n, d+1 ≤ n → ((x n).Gain ↔ signedSeries (x n).a (x n).b (x n).l ≤
      signedSeries (x n).b (x n).a (x n).l) := by
  intro n hn
  have h := hs 1 n (by simpa using hn)
  rw [one_mul] at h
  exact Sample.gain_iff_scalar (had n) h.le

end FixedRank
