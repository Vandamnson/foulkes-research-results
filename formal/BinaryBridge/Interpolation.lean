import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Algebra.Field.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

/-! An elementary interpolation criterion for any finite family of point
evaluations. Only separation by products of bounded coordinate degrees
is required. -/
namespace FixedRank.BinaryBridge
open Finset
noncomputable section

variable {I Ω K : Type*} [Fintype I] [DecidableEq I] [Fintype Ω] [Field K]

def test (x : I → K) (e : I → ℕ) : K := ∏ i, x i ^ e i

def select (x : I → K) (L : List (I × K)) : K :=
  (L.map fun u => x u.1-u.2).prod

theorem step_test (x : I → K) (e : I → ℕ) (j : I) :
    test x (fun i => e i + if i=j then 1 else 0) = test x e * x j := by
  unfold test
  simp only [pow_add,prod_mul_distrib]
  congr 1
  rw [prod_eq_single_of_mem j (mem_univ _)]
  · simp
  · intro i _ hi
    simp [hi]

theorem expand {b : I → ℕ} {x : Ω → I → K} {f : Ω → K}
    (h : ∀ e : I → ℕ, (∀ i, e i ≤ b i) → ∑ w, f w * test (x w) e = 0)
    (L : List (I × K)) (e : I → ℕ) (hb : ∀ i, e i + (L.map Prod.fst).count i ≤ b i) :
    ∑ w, (f w * test (x w) e) * select (x w) L = 0 := by
  induction L generalizing e with
  | nil =>
    simp only [select,List.map_nil,List.prod_nil,mul_one]
    exact h e (by simpa using hb)
  | cons u L ih =>
    obtain ⟨j,y⟩ := u
    let E := fun i => e i + if i=j then 1 else 0
    have h1 : ∀ i, E i + (L.map Prod.fst).count i ≤ b i := by
      intro i
      have hi := hb i
      by_cases hij : i=j
      · subst i
        simp [E] at hi ⊢
        omega
      · simpa [E,List.count_cons,hij,Ne.symm hij] using hi
    have h0 : ∀ i, e i + (L.map Prod.fst).count i ≤ b i := by
      intro i
      have hi := h1 i
      unfold E at hi
      omega
    calc
      _ = ∑ w, ((f w * test (x w) E) * select (x w) L -
          y*((f w * test (x w) e) * select (x w) L)) := by
        refine sum_congr rfl fun w _ => ?_
        rw [show select (x w) ((j,y)::L) = (x w j-y)*select (x w) L from rfl]
        unfold E
        rw [step_test]
        ring
      _ = _ := by rw [sum_sub_distrib,← mul_sum,ih E h1,ih e h0,mul_zero,sub_zero]

theorem interpolate {b : I → ℕ} {x : Ω → I → K} {f : Ω → K}
    (h : ∀ e : I → ℕ, (∀ i, e i ≤ b i) → ∑ w, f w * test (x w) e = 0)
    (sep : ∀ w : Ω, ∃ L : List (I × K), (∀ i, (L.map Prod.fst).count i ≤ b i) ∧
      (∀ u ∈ L, x w u.1 ≠ u.2) ∧ ∀ v : Ω, v ≠ w → ∃ u ∈ L, x v u.1 = u.2) :
    ∀ w, f w = 0 := by
  classical
  intro w
  obtain ⟨L,hL,hne,hzero⟩ := sep w
  have he := expand h L (fun _ => 0) (by simpa using hL)
  simp only [test,pow_zero,prod_const_one,mul_one] at he
  rw [sum_eq_single_of_mem w (mem_univ _)] at he
  · refine (mul_eq_zero.mp he).resolve_right ?_
    unfold select
    rw [List.prod_eq_zero_iff]
    intro hm
    obtain ⟨u,hu,hz⟩ := List.mem_map.mp hm
    exact hne u hu (sub_eq_zero.mp hz)
  · intro v _ hv
    obtain ⟨u,hu,heq⟩ := hzero v hv
    have hz : select (x v) L = 0 := by
      rw [select,List.prod_eq_zero_iff]
      exact List.mem_map.mpr ⟨u,hu,sub_eq_zero.mpr heq⟩
    rw [hz,mul_zero]

end
end FixedRank.BinaryBridge
