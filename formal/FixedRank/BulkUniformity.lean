import FixedRank.Cap
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.Order.Archimedean.Real.Basic

/-!
A uniformity test for fixed-bulk.tex, §§13–14. The second and third
parts are a² and a. For integer B < a, the reduced degree is n = Ba,
and K = y = 1, L = B. We disprove the simultaneous uniform reading
of (L), not the comparison theorem. No saddle existence is assumed.
-/
namespace FixedRank.BulkCheck
open Real Finset
noncomputable section

/-- One cell of inner degree a, indexed by its second and third exponents. -/
def occ (u v w : ℝ) (i k : ℕ) : ℝ := 1 / (exp (u + i*v + k*w) - 1)

/-- Points off the two-letter line, indexed with third exponent k+1. -/
def off (a : ℕ) (f : ℕ → ℕ → ℝ) : ℝ :=
  ∑ k ∈ range a, ∑ i ∈ range (a-k), f i (k+1)

def line (a : ℕ) (f : ℕ → ℕ → ℝ) : ℝ := ∑ i ∈ range (a+1), f i 0

structure Saddle (a B : ℕ) (u v w : ℝ) : Prop where
  hu : 0 < u
  hv : 0 ≤ v
  hw : 0 ≤ w
  count : line a (occ u v w) + off a (occ u v w) = (B : ℝ) * a
  second : line a (fun i k => i * occ u v w i k) +
    off a (fun i k => i * occ u v w i k) = (a : ℝ)^2
  third : off a (fun i k => k * occ u v w i k) = (a : ℝ)

variable {a B : ℕ} {u v w : ℝ}

theorem Saddle.pos (s : Saddle a B u v w) (i k : ℕ) : 0 < occ u v w i k := by
  have hu := s.hu
  have hv := s.hv
  have hw := s.hw
  apply one_div_pos.mpr
  apply sub_pos.mpr
  apply Real.one_lt_exp_iff.mpr
  positivity

theorem Saddle.line_count (s : Saddle a B u v w) :
    ((B : ℝ) - 1) * a ≤ line a (occ u v w) := by
  have h : off a (occ u v w) ≤ (a : ℝ) := by
    rw [← s.third]
    unfold off
    refine sum_le_sum fun k _ => sum_le_sum fun i _ => ?_
    exact le_mul_of_one_le_left (s.pos i (k+1)).le (by simp)
  linarith [s.count]

theorem Saddle.small_u (s : Saddle a B u v w) (ha : 1 ≤ a) (hB : 18 ≤ B) :
    u < 1/8 := by
  have hu := s.hu
  have hv := s.hv
  have hline : u * line a (occ u v w) ≤ (a : ℝ)+1 := by
    unfold line
    rw [mul_sum]
    have hs : (∑ i ∈ range (a+1), u * occ u v w i 0) ≤ ∑ _i ∈ range (a+1), (1 : ℝ) := by
      apply sum_le_sum
      intro i _
      simp only [occ,Nat.cast_zero,zero_mul,add_zero,mul_one_div]
      have he := Real.add_one_le_exp (u + i*v)
      have hi : 0 ≤ (i : ℝ)*v := by positivity
      exact (div_le_one (by linarith : 0 < exp (u + i*v) - 1)).mpr (by linarith)
    simpa using hs
  have ha' : (1 : ℝ) ≤ a := by exact_mod_cast ha
  have hB' : (18 : ℝ) ≤ B := by exact_mod_cast hB
  have h17 : 17*(a : ℝ) ≤ line a (occ u v w) :=
    le_trans (mul_le_mul_of_nonneg_right (by linarith : (17:ℝ) ≤ B - 1) (Nat.cast_nonneg a))
      s.line_count
  by_contra! h
  have hbad := mul_le_mul h h17 (by positivity) hu.le
  linarith

theorem Saddle.line_cost (s : Saddle a B u v w) (ha : 1 ≤ a) :
    1/4 ≤ u + (a : ℝ)*v := by
  by_contra! h
  have hu := s.hu
  have hv := s.hv
  have hm (i : ℕ) (hi : i ∈ range (a+1)) : 3 ≤ occ u v w i 0 := by
    have hi' : (i : ℝ) ≤ a := by exact_mod_cast Nat.le_of_lt_succ (mem_range.mp hi)
    have hx : u + (i : ℝ)*v < 1/4 := by
      linarith [mul_le_mul_of_nonneg_right hi' hv]
    have hx' : 0 < u + (i : ℝ)*v := by positivity
    have he := Real.exp_bound_div_one_sub_of_interval hx'.le (by linarith)
    have he' : exp (u + (i : ℝ)*v) ≤ 4/3 :=
      he.trans ((div_le_iff₀ (by linarith)).mpr (by linarith))
    simp only [occ,Nat.cast_zero,zero_mul,add_zero]
    apply (le_div_iff₀ (sub_pos.mpr (Real.one_lt_exp_iff.mpr hx'))).mpr
    linarith
  have hsum : (∑ i ∈ range (a+1), (i : ℝ)) * 3 ≤
      line a (fun i k => i * occ u v w i k) := by
    rw [sum_mul]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hm i hi) (Nat.cast_nonneg _)
  have hid : (∑ i ∈ range (a+1), (i : ℝ)) * 2 = ((a : ℝ)+1) * a := by
    have ht := congrArg (Nat.cast : ℕ → ℝ) (Finset.sum_range_id_mul_two (a+1))
    simpa [Nat.cast_sum] using ht
  have hoff : 0 ≤ off a (fun i k => i * occ u v w i k) :=
    sum_nonneg fun k _ => sum_nonneg fun i _ => mul_nonneg (Nat.cast_nonneg _) (s.pos i (k+1)).le
  have ha' : (1 : ℝ) ≤ a := by exact_mod_cast ha
  nlinarith [s.second,sq_nonneg (a : ℝ)]

theorem Saddle.cost_lower (s : Saddle a B u v w) (ha : 1 ≤ a) (hB : 18 ≤ B) :
    1/8 < (a : ℝ)*v := by
  linarith [s.small_u ha hB,s.line_cost ha]

/-- Even allowing a separate threshold a₀(B), no constant works for
all sufficiently large B when L = B. -/
theorem no_uniform_L :
    ¬ ∃ (C : ℝ) (B₀ : ℕ), ∀ B : ℕ, B₀ ≤ B → ∃ a₀ : ℕ,
      ∀ a : ℕ, a₀ ≤ a → B < a → ∃ u v w : ℝ,
        Saddle a B u v w ∧ (a : ℝ)*v ≤ C / B := by
  rintro ⟨C,B₀,H⟩
  obtain ⟨b,hb⟩ := exists_nat_gt (8*C)
  let B := max 18 (max B₀ b)
  have hB : 18 ≤ B := le_max_left _ _
  obtain ⟨a₀,ha₀⟩ := H B ((le_max_left _ _).trans (le_max_right _ _))
  obtain ⟨u,v,w,s,hv⟩ := ha₀ (a₀+B+1) (by omega) (by omega)
  have hbig : 8*C < (B : ℝ) := hb.trans_le (Nat.cast_le.mpr
    ((le_max_right _ _).trans (le_max_right _ _)))
  have hp : 0 < (B : ℝ) := by exact_mod_cast (show 0 < B by omega)
  have hbad := (lt_div_iff₀ hp).mp ((s.cost_lower (by omega) hB).trans_le hv)
  linarith

end
end FixedRank.BulkCheck
