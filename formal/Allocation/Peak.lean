import Allocation.Evaluate
import Placement.Best
import Series.ProdChar

/-! Every term in the finite maximum is the Schur coefficient of a
complete product. In particular its absolute value can be dropped. -/
namespace FixedRank.Allocation
open Placement Errors Series Radial.Words
noncomputable section
variable {d T : ℕ}

theorem good_product {ι : Type} [Fintype ι] [DecidableEq ι] (a b : ι → ℕ) (d : ℕ) :
    Good (counts (prodWt (d:=d) a b)) :=
  ⟨prodChar_symmetric a b, ⟨_,prodChar_homogeneous a b⟩, prod_schur_nonneg a b⟩

def packetChar (p : CoreSet T d) : Exponent d → ℤ :=
  counts (prodWt (d:=d) (tagMult (tags p.val)) (tagDegree (tags p.val)))

def extras (p : CoreSet T d) (l : Shape (d+2)) (z : Bool × List ℕ) : List ℕ :=
  if z.1 then (mass (tail (tail l)) - z.2.sum - mass (tail p.val.sum)) :: z.2 else z.2

theorem test_char (p : CoreSet T d) (l : Shape (d+2)) (z : Bool × List ℕ) :
    testValue p l z = clear (applyStrips (extras p l z) (packetChar p))
      (shifted (tail (tail l))) := by
  unfold packetChar
  rw [← evaluate_strips p (tail (tail l)) (extras p l z)]
  unfold testValue extras
  split <;> rfl

theorem test_nonneg (p : CoreSet T d) (l : Shape (d+2)) (z : Bool × List ℕ)
    (hl : Antitone l) : 0 ≤ testValue p l z := by
  rw [test_char]
  have h : Good (packetChar p) := good_product _ _ _
  exact (good_strips _ h).2.2 _ fun _ _ h' =>
    hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h'))

theorem peak_char (p : CoreSet T d) (l : Shape (d+2)) (hl : Antitone l) :
    peak p l = clear (applyStrips (extras p l (best p l)) (packetChar p))
      (shifted (tail (tail l))) := by
  rw [peak,abs_of_nonneg (test_nonneg p l _ hl),test_char]

end
end FixedRank.Allocation
