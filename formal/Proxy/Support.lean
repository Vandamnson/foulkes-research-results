import Proxy.Frequency
import Mathlib.Data.Int.Interval
import Mathlib.Data.Fintype.Pi

/-! The same truncation of the integer hyperplane works for every
partition of the prescribed weight. Negative frequencies are retained. -/
namespace FixedRank.Proxy
open Finset
noncomputable section
variable {n : ℕ}

def window (n w R : ℕ) : Finset (Fin n → ℤ) :=
  (Fintype.piFinset (fun _ : Fin n => Icc (-(R : ℤ)) (R : ℤ))).filter
    (fun k => (∑ i, k i) = (w : ℤ))

theorem window_total {w R : ℕ} (k : Fin n → ℤ) (hk : k ∈ window n w R) :
    (∑ i, k i) = (w : ℤ) := (mem_filter.mp hk).2

theorem atom_mem_window (l : Fin n → ℕ) {R : ℕ} (hR : (∑ i, l i) + n ≤ R)
    (π σ : Equiv.Perm (Fin n)) : atom l π σ ∈ window n (∑ i, l i) R := by
  refine mem_filter.mpr ⟨Fintype.mem_piFinset.mpr ?_, atom_sum l π σ⟩
  intro i
  have hi : l (π i) ≤ ∑ j, l j :=
    single_le_sum (fun j _ => Nat.zero_le (l j)) (mem_univ (π i))
  apply mem_Icc.mpr
  unfold atom
  have hπ := (π i).isLt
  have hσ := (σ i).isLt
  omega

end
end FixedRank.Proxy
