import Concentration.Compare
import Concentration.Transport

/-! Finite comparison at positive real weights. The two discarded source
events are charged explicitly. A lower bound for a Schur coefficient
requires a further argument involving signed extraction. -/
namespace FixedRank.Concentration
open Finset
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def origin (g : ℕ) (t : ι → ℕ) : Cells g t := ⟨none, 0⟩

omit [Fintype ι] [DecidableEq ι] in
theorem weight_origin (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ) :
    cellWeight g q x t (origin g t) = 1 := by simp [cellWeight,origin,deg,amp,Option.elim']

omit [Fintype ι] [DecidableEq ι] in
theorem cellWeight_le_one {q : ℝ} (hq : 0 ≤ q) (hu : q ≤ 1) {x : ι → ℝ}
    (hx : ∀ i, x i ≤ 1) (g : ℕ) (t : ι → ℕ) (z : Cells g t) :
    cellWeight g q x t z ≤ 1 := by
  have hA (j : Option ι) : amp x j ≤ 1 := by
    cases j with
    | none => exact le_rfl
    | some i => exact hx i
  unfold cellWeight
  calc
    _ ≤ 1 * q^z.2.val := by
      apply mul_le_mul_of_nonneg_right _ (pow_nonneg hq _)
      split
      · exact hA _
      · exact zero_le_one
    _ ≤ 1 := by rw [one_mul]; exact pow_le_one₀ hq hu

def retainedFraction (g a h : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ) (u : ι) : ℝ :=
  let w := cellWeight g q x t
  let z := tiltAt (origin g t) w a
  1 - lowError z (∑ i ∈ unitSet g t u, w i) (Fintype.card (Cells g t)) a h -
    (∑ i ∈ highSet g t (h+1), w i) * z

theorem character_transfer {a D h : ℕ} {q δ : ℝ} (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a)
    (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (t : ι → ℕ) (u : ι) (hone : t u = 1)
    (hδ : δ * (a : ℝ)^2 ≤ (h : ℝ) * ((h : ℝ) + 1)) :
    Real.exp (δ * q^(4*a) * (min D a : ℕ) / 6) *
      (retainedFraction (a+D) a h q x t u * charSum (cellWeight (a+D) q x t) a) ≤
      charSum (cellWeight a q x t) (a+D) := by
  let g := a+D
  let w := cellWeight g q x t
  have hw i : 0 ≤ w i ∧ w i ≤ 1 :=
    ⟨cellWeight_nonneg hq.le (fun j => (hx j).1) g t i,
     cellWeight_le_one hq.le hu (fun j => (hx j).2) g t i⟩
  have ho : origin g t ∉ unitSet g t u := by simp [origin]
  have hb := retained_any (origin g t) (unitSet g t u) (highSet g t (h+1)) w hw
    (weight_origin g q x t) ho ha h
  change retainedFraction g a h q x t u * charSum w a ≤ _ at hb
  have hp := hb.trans_eq (retained_profile_sum g q x t u a h)
  exact (mul_le_mul_of_nonneg_left hp (Real.exp_pos _).le).trans
    (compare_good hq hu ha x (fun i => (hx i).1) t u hone hδ)

end
end FixedRank.Concentration
