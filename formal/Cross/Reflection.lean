import Cross.Signed
import Cross.Formula
import Cross.Commute

/-! The two finite differences can be taken in either order. Thus the
full corrected series reflects around the binary midpoint, even at
the outermost coefficients where a binary exponent can be negative. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section
variable {d n g i j : ℕ}

def joint (n g : ℕ) (x y : ℤ) (t : Shape d) : ℤ :=
  twice (fun e f v => face n g (x+e) (y+f) (shifted v)) t

theorem joint_swap (n g : ℕ) (x y : ℤ) (t : Shape d) (ht : Antitone t) :
    joint n g x y t = joint n g y x t := by
  let F := fun e f : ℕ => face (d:=d) n g (x+e) (y+f)
  have h := twice_comm F (fun _ _ => face_alt _ _ _ _ _)
    (fun _ _ => face_bound _ _ _ _ _) t ht
  refine h.trans ?_
  apply congrArg (fun H => twice H t)
  funext e f v
  exact face_swap n g (x+f) (y+e) v

theorem joint_coeff (t : Shape d) (x y : ℤ)
    (h : x + y + mass t = (n:ℤ)*g) (hy : y = (i:ℤ) - (d+1:ℕ)) :
    joint n g x y t = PowerSeries.coeff i (corrected n g t) := by
  rw [joint,twice,corrected,both_coeff]
  refine sum_congr rfl fun u _ => ?_
  split_ifs with hu
  · have hm := mass_le_of_vertical_kernel hu
    rw [inner, map_sum]
    apply congrArg (_ * ·)
    refine sum_congr rfl fun v _ => ?_
    split_ifs with hv
    · have hm' := mass_le_of_vertical_kernel hv
      rw [map_smul,smul_eq_mul,face_shift v i _ (vertical_size hv) (by omega) (by omega)]
    · exact (map_zero _).symm
  · rfl

theorem corrected_reverse (t : Shape d) (ht : Antitone t)
    (h : i + j + mass t = n*g + 2*(d+1)) :
    PowerSeries.coeff i (corrected n g t) = PowerSeries.coeff j (corrected n g t) := by
  let x := (j:ℤ) - (d+1:ℕ)
  let y := (i:ℤ) - (d+1:ℕ)
  have hh : ((n*g:ℕ):ℤ) = (n:ℤ)*g := by simp
  have he : x+y+mass t = (n:ℤ)*g := by unfold x y; omega
  rw [← joint_coeff t x y he rfl,joint_swap n g x y t ht]
  exact joint_coeff t y x (by rw [add_comm y x,he]) rfl

theorem corrected_zero (t : Shape d) (h : n*g + 2*(d+1) < i + mass t) :
    PowerSeries.coeff i (corrected n g t) = 0 := by
  rw [corrected,both_coeff]
  refine sum_eq_zero fun u _ => ?_
  split_ifs with hu
  · have hm := vertical_size hu
    rw [inner,map_sum]
    apply mul_eq_zero_of_right
    refine sum_eq_zero fun v _ => ?_
    split_ifs with hv
    · have hm' := vertical_size hv
      rw [map_smul,smul_eq_mul,PowerSeries.coeff_X_pow_mul']
      split
      · rw [raw_zero n g _ v (by omega),mul_zero]
      · rw [mul_zero]
    · exact map_zero _
  · rfl

end
end FixedRank.Cross
