import Thin.Ideal
import Mathlib.RingTheory.PowerSeries.Basic

/-! Principal specialization at the infinite geometric alphabet,
defined by stabilization in each degree. -/
namespace FixedRank.Thin
open Finset PowerSeries
noncomputable section
variable {d : ℕ} {S : Finset (Shape d)}

def geometric (S : Finset (Shape d)) (n : ℕ) (l : Shape d) : PowerSeries ℤ :=
  tableau S (powers X n) l

theorem geometric_step (S : Finset (Shape d)) (n : ℕ) (l : Shape d) :
    geometric S (n+1) l =
      ∑ m ∈ S, if Interlaces l m then X^mass m * geometric S n m else 0 := by
  simp only [geometric,powers,tableau,addLetter,tableau_map_mul,one_pow,one_mul]

theorem geometric_trivial (n : ℕ) {l : Shape d} (hl : l ∈ S) (hm : mass l = 0) :
    geometric S n l = 1 := by
  have hz (i) : l i = 0 := Nat.eq_zero_of_le_zero ((slot_le_mass l i).trans_eq hm)
  have hi : Interlaces l l := ⟨fun _ => le_rfl,fun i => by rw [hz,hz]⟩
  induction n with
  | zero => simp [geometric,powers,tableau,hm]
  | succ n ih =>
    rw [geometric_step,sum_eq_single_of_mem l hl,ite_eq_left hi,ih,hm,pow_zero,mul_one]
    intro m _ h
    apply ite_eq_right
    intro hI
    apply h
    funext i
    exact le_antisymm (hI.1 i) (by rw [hz]; exact Nat.zero_le _)

theorem geometric_stable (r n k : ℕ) (hn : r < n) (hk : r < k)
    {l : Shape d} (hl : l ∈ S) :
    PowerSeries.coeff r (geometric S n l) = PowerSeries.coeff r (geometric S k l) := by
  induction r using Nat.strong_induction_on generalizing n k l with
  | h r ih =>
    cases n with
    | zero => omega
    | succ n =>
      cases k with
      | zero => omega
      | succ k =>
        rw [geometric_step,geometric_step S k,map_sum,map_sum]
        refine sum_congr rfl fun m hm => ?_
        by_cases h : Interlaces l m
        · rw [ite_eq_left h,ite_eq_left h]
          by_cases h0 : mass m = 0
          · rw [geometric_trivial n hm h0,geometric_trivial k hm h0]
          rw [coeff_X_pow_mul',coeff_X_pow_mul']
          split
          next => exact ih _ (by omega) n k (by omega) (by omega) hm
          next => rfl
        · rw [ite_eq_right h,ite_eq_right h]

def infinitePrincipal (S : Finset (Shape d)) (l : Shape d) : PowerSeries ℤ :=
  PowerSeries.mk fun r => PowerSeries.coeff r (geometric S (r+1) l)

theorem infinite_coeff {r n : ℕ} (hr : r < n) {l : Shape d} (hl : l ∈ S) :
    PowerSeries.coeff r (infinitePrincipal S l) = PowerSeries.coeff r (geometric S n l) := by
  rw [infinitePrincipal,coeff_mk]
  exact geometric_stable r _ n (Nat.lt_succ_self _) hr hl

end
end FixedRank.Thin
