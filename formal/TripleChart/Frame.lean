import TripleChart.Realize
import TripleCode.Labels

/-! Three distinguished columns and a free column for each cell. -/
namespace FixedRank.TripleChart
open Finset TripleCode
noncomputable section
variable {ι : Type} {L : ℕ}

abbrev A : Pos ι := .inl 0
abbrev B : Pos ι := .inl 1
abbrev C : Pos ι := .inl 2
abbrev W (z : ι) : Pos ι := .inr z

def chart (x y : ι → ℂ) (t : ℂ) : Pos ι → Vector3 :=
  Sum.elim ![![0,1,0],![0,0,1],![1,0,t]] (fun z => ![1,x z,y z])

def mass (L : ℕ) := 2*L^2*(4*L+1)
def height (L : ℕ) := 2*(4*L+1)
def pad (e : Code L) (z : Cells L) := 3*mass L - (left z + right e z + height L)

def piece (e : Code L) (z : Cells L) (v : Pos (Cells L) → Vector3) : ℂ :=
  v (W z) 0 ^ pad e z *
    tri (v (W z)) (v B) (v C) ^ left z *
    tri (v (W z)) (v C) (v A) ^ right e z *
    tri (v (W z)) (v A) (v B) ^ height L

def form (e : Code L) (v : Pos (Cells L) → Vector3) : ℂ :=
  v C 0 ^ mass L * ∏ z, piece e z v

theorem labels_small (h : 10 ≤ L) : 8*L < Fintype.card (Cells L) := by
  rw [cells_card]
  nlinarith

theorem pad_pos (h : 10 ≤ L) (e : Code L) (z : Cells L) : 0 < pad e z := by
  have hl := left_le z
  have hr := right_le e z
  have hh := labels_small h
  rw [cells_card] at hh
  unfold pad mass height
  have := Nat.mul_le_mul_right (4*L+1) hh.le
  apply Nat.sub_pos_of_lt
  nlinarith

end
end FixedRank.TripleChart
