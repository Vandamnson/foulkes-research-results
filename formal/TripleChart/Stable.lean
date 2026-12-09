import TripleChart.Frame
namespace FixedRank.TripleChart
variable {ι : Type}
theorem atA (x y : ι → ℂ) (t : ℂ) : chart x y t A = ![0,1,0] := rfl
theorem atB (x y : ι → ℂ) (t : ℂ) : chart x y t B = ![0,0,1] := rfl
theorem atW (x y : ι → ℂ) (t : ℂ) (z : ι) : chart x y t (W z) = ![1,x z,y z] := rfl
theorem chart_other (x y : ι → ℂ) (t t' : ℂ) (i : Pos ι) (hi : i ≠ C) :
    chart x y t i = chart x y t' i := by
  rcases i with i|i
  · have he : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases he with rfl|rfl|rfl
    · exact (atA x y t).trans (atA x y t').symm
    · exact (atB x y t).trans (atB x y t').symm
    · exact (hi rfl).elim
  · exact (atW x y t i).trans (atW x y t' i).symm
theorem chart_top (x y : ι → ℂ) (t t' : ℂ) :
    chart x y t C 0 = chart x y t' C 0 := rfl
end FixedRank.TripleChart
