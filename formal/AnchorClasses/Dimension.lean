import Mathlib.LinearAlgebra.Basis.VectorSpace
import AnchorClasses.Joint
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Nat.Factorial.BigOperators
import Mathlib.Algebra.BigOperators.Intervals

namespace FixedRank.AnchorClasses
open Finset Equiv BinaryBridge
noncomputable section
variable {n d r : ℕ} {K V : Type*} [Field K] [CharZero K]
  [AddCommGroup V] [Module K V] [Module.Finite K V]

abbrev Tests (n : ℕ) := (i : Fin n) → Fin (n-1-i.val+1)

theorem tests_card (n : ℕ) : Fintype.card (Tests n) = n.factorial := by
  rw [Fintype.card_pi]
  simp only [Fintype.card_fin]
  rw [Fin.prod_univ_eq_prod_range (fun i => n-1-i+1),prod_range_reflect (fun j => j+1),
    prod_range_add_one_eq_factorial]

theorem dim_bound (hd : 0 < d) (pad : (Slot n → K) → K)
    (hpad : ∀ z : ℕ → K, Function.Injective z → pad (evalAt z 1) ≠ 0)
    (L : (Slot n → K) → V →ₗ[K] K)
    (hV : ∀ (p : Path d n r) E U, Edges d 0 p.val.val [] E U →
      ∀ e : Tests n, ∃ v : V, ∀ x, L x v = joint pad E (fun i => e i) x) :
    Nat.card (Path d n r) ≤ n.factorial * Module.finrank K V := by
  classical
  let _ := Fintype.ofFinite (Path d n r)
  obtain ⟨E,U,hE,hlin⟩ := joint_paths (K:=K) (n:=n) (r:=r) hd
  choose v hv using fun p => hV p (E p) (U p) (hE p)
  have hi : LinearIndependent K (v : Path d n r → Tests n → V) := by
    apply Fintype.linearIndependent_iff.mpr
    intro c hc
    apply hlin pad hpad c
    intro e he x
    let u : Tests n := fun i => ⟨e i,Nat.lt_succ_of_le (he i)⟩
    have H := congrArg (L x) (congrFun hc u)
    simp only [sum_apply,Pi.smul_apply,Pi.zero_apply,map_sum,map_smul,smul_eq_mul,hv,map_zero] at H
    exact H
  have h := hi.fintype_card_le_finrank
  rw [Module.finrank_pi_fintype,sum_const,card_univ,smul_eq_mul,tests_card] at h
  rwa [Nat.card_eq_fintype_card]

end
end FixedRank.AnchorClasses
