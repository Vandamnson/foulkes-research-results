import Thin.Ideal
import Mathlib.RingTheory.PowerSeries.Basic

/-! Multiply by a common power X^(d+1) to implement the negative
shifts of the second vertical strip in ordinary power series. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section
variable {d : ℕ}

theorem vertical_size {u v : Shape d} (h : Vertical u v) :
    mass u - mass v ≤ d+1 := by
  have hb := sum_le_sum (s:=univ) fun i _ => (h i).2
  rw [sum_add_distrib,sum_const,card_univ,Fintype.card_fin,smul_eq_mul,mul_one] at hb
  unfold mass
  omega

def inner (G : Shape d → PowerSeries ℤ) (u : Shape d) : PowerSeries ℤ :=
  ∑ v ∈ below u, if Vertical u v then
    ((-1:ℤ)^(mass u - mass v)) •
      (PowerSeries.X^(d+1 - (mass u - mass v)) * G v) else 0

def both (G : Shape d → PowerSeries ℤ) (t : Shape d) : PowerSeries ℤ :=
  ∑ u ∈ below t, if Vertical t u then
    ((-1:ℤ)^(mass t - mass u)) • inner G u else 0

theorem inner_coeff (r : ℕ) (G : Shape d → PowerSeries ℤ) (u : Shape d) :
    PowerSeries.coeff (r+(d+1)) (inner G u) =
      ∑ v ∈ below u, if Vertical u v then
        (-1:ℤ)^(mass u - mass v) * PowerSeries.coeff (r+(mass u - mass v)) (G v) else 0 := by
  rw [inner,map_sum]
  refine sum_congr rfl fun v _ => ?_
  split_ifs with hv
  · have := vertical_size hv
    rw [map_smul,smul_eq_mul,PowerSeries.coeff_X_pow_mul',ite_eq_left (by omega),
      show r+(d+1)-(d+1-(mass u - mass v)) = r+(mass u - mass v) by omega]
  · exact map_zero _

theorem both_coeff (r : ℕ) (G : Shape d → PowerSeries ℤ) (t : Shape d) :
    PowerSeries.coeff r (both G t) =
      ∑ u ∈ below t, if Vertical t u then
        (-1:ℤ)^(mass t - mass u) * PowerSeries.coeff r (inner G u) else 0 := by
  rw [both,map_sum]
  refine sum_congr rfl fun u _ => ?_
  split
  · rw [map_smul,smul_eq_mul]
  · exact map_zero _

theorem both_difference (r : ℕ) (hr : 1 ≤ r) (G : Shape d → PowerSeries ℤ) (t : Shape d) :
    PowerSeries.coeff (r+(d+1)) ((1-PowerSeries.X)*both G t) =
      ∑ u ∈ below t, if Vertical t u then
        (-1:ℤ)^(mass t - mass u) * (PowerSeries.coeff (r+(d+1)) (inner G u) -
          PowerSeries.coeff (r-1+(d+1)) (inner G u)) else 0 := by
  rw [sub_mul,one_mul,map_sub,show r+(d+1) = (r-1+(d+1))+1 by omega,
    PowerSeries.coeff_succ_X_mul,← show r+(d+1) = (r-1+(d+1))+1 by omega,
    both_coeff,both_coeff,← sum_sub_distrib]
  refine sum_congr rfl fun u _ => ?_
  split
  · rw [mul_sub]
  · rw [sub_zero]

end
end FixedRank.Cross
