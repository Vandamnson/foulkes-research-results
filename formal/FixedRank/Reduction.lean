import FixedRank.FirstBoundary
import FixedRank.TwoRows
import FixedRank.Exhaustion

/-! The exact quantifiers of the fixed-rank problem. No limit assumptions are
built into the definition of a coefficient. The rank is d+3 in this file,
so all three leading coordinates exist, possibly with value zero. -/
namespace FixedRank

structure Sample (d : ℕ) where
  a : ℕ
  b : ℕ
  l : Shape (d+2)

namespace Sample
variable {d : ℕ}

def r (x : Sample d) := x.l 1
def s (x : Sample d) := x.l 2
def belowTwo (x : Sample d) := mass (tail (tail x.l))

/-- The comparison of the two signed increments, after cancellation. -/
def Gain (x : Sample d) : Prop :=
  increment x.a x.b x.a x.l ≤ increment x.b x.a x.a x.l

def Admissible (x : Sample d) : Prop :=
  3 ≤ x.a ∧ x.a < x.b ∧ IsShape x.a x.b x.l ∧ x.b < mass (tail x.l) ∧ 0 < x.s

def Bad (x : Sample d) := x.Admissible ∧ ¬ x.Gain

theorem belowTwo_bound (x : Sample d) (h : IsShape x.a x.b x.l) :
    x.belowTwo ≤ (d+1) * x.s := by
  unfold belowTwo mass
  calc
    _ ≤ ∑ _i : Fin (d+1), x.s := by
      refine Finset.sum_le_sum fun i _ => ?_
      exact h.1 (show (2 : Fin (d+3)) ≤ i.succ.succ by
        change (2 : Fin (d+3)).val ≤ i.succ.succ.val
        simp [Fin.val_succ, Nat.mod_eq_of_lt (show 2 < d+3 by omega)])
    _ = _ := by simp

theorem thin_belowTwo (x : ℕ → Sample d)
    (hx : ∀ n, (x n).Admissible ∧ n * (x n).s < (x n).a) :
    ∀ k n : ℕ, k * (d+1) ≤ n → k * (x n).belowTwo < (x n).a := by
  intro k n hkn
  apply Nat.lt_of_le_of_lt _ (hx n).2
  calc
    _ ≤ k * ((d+1) * (x n).s) := Nat.mul_le_mul_left k
      ((x n).belowTwo_bound (hx n).1.2.2.1)
    _ ≤ _ := by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ hkn

theorem good_of_not_bad (x : Sample d) (ha : 3 ≤ x.a) (hab : x.a < x.b)
    (hl : IsShape x.a x.b x.l) (ht : x.b < mass (tail x.l)) (h : ¬ x.Bad) :
    Compare x.a x.b x.l := by
  by_cases hs : 0 < x.s
  · apply (compare_iff_increment hab.le x.l).mpr
    exact Classical.byContradiction fun ng => h ⟨⟨ha,hab,hl,ht,hs⟩, ng⟩
  apply le_of_eq
  apply two_rows_coeff
  intro i hi
  have hle : (2 : Fin (d+3)) ≤ i := by
    change (2 : Fin (d+3)).val ≤ i.val
    simpa [Nat.mod_eq_of_lt (show 2 < d+3 by omega)] using hi
  exact Nat.eq_zero_of_le_zero ((hl.1 hle).trans (Nat.le_of_not_gt hs))

end Sample

open Sample

theorem rank_iff_no_escape (d : ℕ) :
    Asymptotic (d+3) ↔ ¬ Escape (@Bad d) Sample.a r s := by
  rw [← bounded_iff_no_escape]
  constructor
  · rintro ⟨N,hN⟩
    refine ⟨N, fun x hn hx => hx.2 ?_⟩
    exact (compare_iff_increment hx.1.2.1.le x.l).mp
      (hN x.a x.b hn hx.1.2.1.le x.l hx.1.2.2.1)
  · rintro ⟨N,hN⟩
    refine ⟨max 3 N, fun a b ha hab l hl => ?_⟩
    have ha₃ : 3 ≤ a := (le_max_left _ _).trans ha
    apply compare_of_truncated ha₃ hab hl
    intro k hk m hm ht
    let x : Sample d := ⟨a,k,m⟩
    exact x.good_of_not_bad ha₃ hk hm ht (hN x ((le_max_right _ _).trans ha))

/-- This equivalence is unconditional. The right hand side is still open. -/
theorem fixedRank_iff_no_escape :
    FixedRankFoulkes ↔ ∀ d : ℕ, ¬ Escape (@Bad d) Sample.a r s := by
  constructor
  · exact fun h d => (rank_iff_no_escape d).mp (h (d+3) (by omega))
  · intro h rank hr
    match rank with
    | 0 => omega
    | 1 => exact rank_one
    | 2 => exact rank_two
    | d+3 => exact (rank_iff_no_escape d).mpr (h d)

/-- Remaining estimates in a usable sequential form. These are *inputs*.
For the first estimate the full mass below row two is sublinear. -/
structure Estimates (d : ℕ) : Prop where
  thin : ∀ x : ℕ → Sample d, (∀ n, (x n).Admissible ∧ n ≤ (x n).a) →
    (∀ k n : ℕ, k * (d+1) ≤ n → k * (x n).belowTwo < (x n).a) →
    ∃ n, (x n).Gain
  bulk : ∀ k l : ℕ, 0 < k → 0 < l → ∀ x : ℕ → Sample d,
    (∀ n, (x n).Admissible ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      (x n).a ^ 2 ≤ l * (x n).r) → ∃ n, (x n).Gain
  unequal : ∀ k : ℕ, 0 < k → ∀ x : ℕ → Sample d,
    (∀ n, (x n).Admissible ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      n * (x n).r < (x n).a ^ 2 ∧ n * (x n).s < (x n).r) → ∃ n, (x n).Gain
  comparable : ∀ k l : ℕ, 0 < k → 0 < l → ∀ x : ℕ → Sample d,
    (∀ n, (x n).Admissible ∧ n ≤ (x n).a ∧ (x n).a ≤ k * (x n).s ∧
      n * (x n).r < (x n).a ^ 2 ∧ (x n).r ≤ l * (x n).s) → ∃ n, (x n).Gain

theorem fixedRank_of_estimates (H : ∀ d, Estimates d) : FixedRankFoulkes := by
  apply fixedRank_iff_no_escape.mpr
  intro d he
  cases he with
  | thin x h =>
    obtain ⟨n,hn⟩ := (H d).thin x (fun n => ⟨(h n).1.1, (h n).2.1⟩)
      (thin_belowTwo x fun n => ⟨(h n).1.1, (h n).2.2⟩)
    exact (h n).1.2 hn
  | bulk k l hk hl x h =>
    obtain ⟨n,hn⟩ := (H d).bulk k l hk hl x (fun n => ⟨(h n).1.1, (h n).2⟩)
    exact (h n).1.2 hn
  | unequal k hk x h =>
    obtain ⟨n,hn⟩ := (H d).unequal k hk x (fun n => ⟨(h n).1.1, (h n).2⟩)
    exact (h n).1.2 hn
  | comparable k l hk hl x h =>
    obtain ⟨n,hn⟩ := (H d).comparable k l hk hl x (fun n => ⟨(h n).1.1, (h n).2⟩)
    exact (h n).1.2 hn

end FixedRank
