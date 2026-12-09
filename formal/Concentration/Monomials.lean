import Concentration.ProfileWeight

/-! Monomials of total degree g with the first exponent omitted. The
head coordinate carries q, and the remaining coordinates label a fiber.
The zero tail is the distinguished fiber. -/
namespace FixedRank.Concentration
open Finset
noncomputable section

abbrev Letters (d g : ℕ) := {v : Fin (d+1) → Fin (g+1) // (∑ i, (v i).val) ≤ g}
abbrev Beta (d g : ℕ) := {v : Fin d → Fin (g+1) //
  0 < (∑ i, (v i).val) ∧ (∑ i, (v i).val) ≤ g}

variable {d g : ℕ}

def betaDegree (β : Beta d g) : ℕ := ∑ i, (β.val i).val

def betaAmp (y : Fin d → ℝ) (β : Beta d g) : ℝ := ∏ i, y i ^ (β.val i).val

def letterWeight (q : ℝ) (y : Fin d → ℝ) (v : Letters d g) : ℝ :=
  q ^ (v.val 0).val * ∏ i, y i ^ (v.val i.succ).val

private def vec : Option (Beta d g) → Fin d → Fin (g+1)
  | none => fun _ => 0
  | some β => β.val

private theorem vec_degree (o : Option (Beta d g)) :
    (∑ i, (vec o i).val) = deg betaDegree o := by
  cases o with
  | none => simp [vec, deg, Option.elim']
  | some β => rfl

private theorem degree_le (o : Option (Beta d g)) : deg betaDegree o ≤ g := by
  cases o with
  | none => exact Nat.zero_le g
  | some β => exact β.property.2

private theorem vec_injective : Function.Injective (@vec d g) := by
  intro o p h
  have he := congrArg (fun v : Fin d → Fin (g+1) => ∑ i, (v i).val) h
  change (∑ i, (vec o i).val) = (∑ i, (vec p i).val) at he
  rw [vec_degree o, vec_degree p] at he
  cases o with
  | none =>
    cases p with
    | none => rfl
    | some β => exact False.elim (β.property.1.ne' he.symm)
  | some β =>
    cases p with
    | none => exact False.elim (β.property.1.ne' he)
    | some γ => exact congrArg some (Subtype.ext h)

private def toLetter (c : Cells g (@betaDegree d g)) : Letters d g := by
  have hj := c.2.isLt
  have ho := degree_le c.1
  let j : Fin (g+1) := ⟨c.2.val, by omega⟩
  refine ⟨Fin.cons j (vec c.1), ?_⟩
  rw [Fin.sum_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, vec_degree]
  change c.2.val + deg betaDegree c.1 ≤ g
  omega

private theorem head_toLetter (c : Cells g (@betaDegree d g)) :
    ((toLetter c).val 0).val = c.2.val := rfl

private theorem tail_toLetter (c : Cells g (@betaDegree d g)) (i : Fin d) :
    (toLetter c).val i.succ = vec c.1 i := by
  simp [toLetter]

private def tailVec (v : Letters d g) (i : Fin d) : Fin (g+1) := v.val i.succ

private theorem head_tail_le (v : Letters d g) :
    (v.val 0).val + (∑ i, (tailVec v i).val) ≤ g :=
  (Fin.sum_univ_succ (fun i => (v.val i).val)).symm.trans_le v.property

private def label (v : Letters d g) : Option (Beta d g) :=
  if h : 0 < ∑ i, (tailVec v i).val then
    some ⟨tailVec v, h, by have := head_tail_le v; omega⟩ else none

private theorem vec_label (v : Letters d g) : vec (label v) = tailVec v := by
  unfold label
  split
  · rfl
  · rename_i h
    funext i
    apply Fin.ext
    have hi := single_le_sum (f := fun j => (tailVec v j).val)
      (fun j _ => Nat.zero_le _) (mem_univ i)
    change 0 = (tailVec v i).val
    omega

private def fromLetter (v : Letters d g) : Cells g (@betaDegree d g) := by
  refine ⟨label v, ⟨(v.val 0).val, ?_⟩⟩
  rw [← vec_degree, vec_label]
  have := head_tail_le v
  omega

private theorem cells_ext {x y : Cells g (@betaDegree d g)}
    (h : x.1 = y.1) (hj : x.2.val = y.2.val) : x = y := by
  obtain ⟨o,k⟩ := x
  obtain ⟨p,l⟩ := y
  change o = p at h
  subst p
  exact congrArg (Sigma.mk o) (Fin.ext hj)

def lettersEquiv (d g : ℕ) : Cells g (@betaDegree d g) ≃ Letters d g where
  toFun := toLetter
  invFun := fromLetter
  left_inv c := by
    apply cells_ext
    · apply vec_injective
      change vec (label (toLetter c)) = vec c.1
      rw [vec_label]
      exact funext (tail_toLetter c)
    · exact head_toLetter c
  right_inv v := by
    apply Subtype.ext
    funext i
    cases i using Fin.cases with
    | zero => exact Fin.ext (head_toLetter (fromLetter v))
    | succ i => exact (tail_toLetter (fromLetter v) i).trans (congrFun (vec_label v) i)

theorem letterWeight_equiv (q : ℝ) (y : Fin d → ℝ) (c : Cells g (@betaDegree d g)) :
    letterWeight q y (lettersEquiv d g c) = cellWeight g q (betaAmp y) betaDegree c := by
  have he (o : Option (Beta d g)) : (∏ i, y i ^ (vec o i).val) = amp (betaAmp y) o := by
    cases o with
    | none => simp [vec, amp, Option.elim']
    | some β => rfl
  change q ^ ((toLetter c).val 0).val * (∏ i, y i ^ ((toLetter c).val i.succ).val) = _
  simp_rw [head_toLetter, tail_toLetter]
  rw [he, cellWeight, ite_eq_left (degree_le c.1), mul_comm]

end
end FixedRank.Concentration
