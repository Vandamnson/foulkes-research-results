import Concentration.Profile
import Concentration.Pad
import Matched.Ratio

/-! The unmarked block uses the full binary interval. A degree exceeding
the ceiling is represented by a single zero-weight slot. Such slots
have no effect when their prescribed multiplicity is zero. -/
namespace FixedRank.Concentration
open Finset
noncomputable section
variable {ι : Type*}

def deg (t : ι → ℕ) : Option ι → ℕ := Option.elim' 0 t

def amp (x : ι → ℝ) : Option ι → ℝ := Option.elim' 1 x

abbrev Cells (g : ℕ) (t : ι → ℕ) := Σ i : Option ι, Fin (g - deg t i + 1)

def cellWeight (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ) : Cells g t → ℝ :=
  fun j => (if deg t j.1 ≤ g then amp x j.1 else 0) * q^j.2.val

variable [Fintype ι] [DecidableEq ι] {a : ℕ}

def profileWeight (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ)
    (m : Counts (Option ι) a) : ℝ :=
  fiberWeight (fun i => Fin (g - deg t i + 1)) (cellWeight g q x t) m

omit [DecidableEq ι] in
theorem profileWeight_eq (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ)
    (m : Counts (Option ι) a) (ht : ∀ i, 0 < (m.val (some i)).val → t i ≤ g) :
    profileWeight g q x t m =
      (∏ i, x i ^ (m.val (some i)).val) *
        Matched.profile q a g (fun i => (m.val (some i)).val) t := by
  let c (i : Option ι) : ℝ := if deg t i ≤ g then amp x i else 0
  have hw : (∏ i, c i^(m.val i).val) = ∏ i, x i ^ (m.val (some i)).val := by
    rw [Fintype.prod_option]
    have h₀ : c none = 1 := by simp [c,deg,amp,Option.elim']
    rw [h₀,one_pow,one_mul]
    refine prod_congr rfl fun i _ => ?_
    by_cases hi : t i ≤ g
    · simp [c, deg, amp, Option.elim', hi]
    · have hz : (m.val (some i)).val = 0 :=
        Nat.eq_zero_of_not_pos (fun h => hi (ht i h))
      rw [hz,pow_zero,pow_zero]
  have hcount : a - (∑ i, (m.val (some i)).val) = (m.val none).val := by
    have h := tail_count m
    omega
  have hg : (∏ i, Tilt.realG q (m.val i).val (g - deg t i)) =
        Matched.profile q a g (fun i => (m.val (some i)).val) t := by
    rw [Fintype.prod_option, Matched.profile, hcount]
    simp [deg, Option.elim']
  exact (geometric_fiber q c (fun i => g - deg t i) m).trans (congrArg₂ (· * ·) hw hg)

end
end FixedRank.Concentration
