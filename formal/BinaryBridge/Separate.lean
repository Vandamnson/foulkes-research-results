import BinaryBridge.Leading
import BinaryBridge.Ratio
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.Eval.SMul

/-! Independence of the path products after applying all cleared tests.
The factor common to the tests may depend on the permutation and the
evaluation point. It only has to survive at the identity. -/
namespace FixedRank.BinaryBridge
open Polynomial Finset Equiv
noncomputable section
variable {K : Type*} [Field K] {d n r : ℕ}

def bracketEval (z : ℕ → K) (E : List (ℕ × ℕ)) : K :=
  (E.map (fun e => z (e.2+3) - z (e.1+3))).prod

def points (K : Type*) [Field K] (B t i : ℕ) : K := ((t+2:ℕ):K)^(B^i)

theorem points_inj [CharZero K] {B : ℕ} (hB : 1 < B) (t : ℕ) :
    Function.Injective (points K B t) := by
  have hm : StrictMono (fun i : ℕ => (t+2)^(B^i)) :=
    fun _ _ hij => Nat.pow_lt_pow_right (by omega) (Nat.pow_lt_pow_right hB hij)
  intro i j he
  unfold points at he
  rw [← Nat.cast_pow,← Nat.cast_pow] at he
  exact hm.injective (Nat.cast_injective he)

theorem eval_edges (B t : ℕ) (E : List (ℕ × ℕ)) :
    (edgePoly K B E).eval (points K B t 3) = bracketEval (points K B t) E := by
  rw [edgePoly,bracketEval,eval_list_prod,List.map_map]
  apply congrArg List.prod
  refine List.map_congr_left fun e _ => ?_
  simp only [Function.comp_apply,eval_sub,eval_pow,eval_X,points,← pow_mul]
  rw [pow_add,pow_add,Nat.mul_comm (B^3) (B^e.2),Nat.mul_comm (B^3) (B^e.1)]

theorem point_range [CharZero K] {B : ℕ} (hB : 1 < B) :
    (Set.range (fun t => points K B t 3)).Infinite := by
  have h : StrictMono (fun t : ℕ => (t+2)^(B^3)) := by
    intro i j hij
    exact Nat.pow_lt_pow_left (by omega : i+2 < j+2) (by positivity)
  apply Set.infinite_range_of_injective
  intro i j he
  unfold points at he
  change ((i+2:ℕ):K)^(B^3) = ((j+2:ℕ):K)^(B^3) at he
  rw [← Nat.cast_pow,← Nat.cast_pow] at he
  exact h.injective (Nat.cast_injective he)

theorem tested_paths [CharZero K] (hd : 0 < d) [Fintype (Path d n r)] :
    ∃ (E : Path d n r → List (ℕ × ℕ)) (U : Path d n r → List ℕ),
      (∀ p, Edges d 0 p.val.val [] (E p) (U p)) ∧
      ∀ c : Path d n r → K, (∀ z : ℕ → K, Function.Injective z →
        ∃ f : Perm (Fin n) → K, f 1 = ∑ p, c p * bracketEval z (E p) ∧
          ∀ e : Fin n → ℕ, (∀ i, e i ≤ n-1-i.val) →
          ∑ w, f w * ∏ i, upper z w i ^ e i * lower z w i ^ (n-1-i.val-e i) = 0) →
      ∀ p, c p = 0 := by
  obtain ⟨E,U,hE,hlin⟩ := path_polynomials (K:=K) (n:=n) (j:=r) hd
  refine ⟨E,U,hE,?_⟩
  intro c hc
  apply hlin c
  apply Polynomial.eq_zero_of_infinite_isRoot
  refine (point_range (K:=K) (B:=d+1) (by omega)).mono ?_
  rintro _ ⟨t,rfl⟩
  have hz := points_inj (K:=K) (B:=d+1) (by omega) t
  obtain ⟨f,hf,ht⟩ := hc _ hz
  have h := cleared hz ht 1
  rw [hf] at h
  simpa only [Set.mem_ofPred_eq,IsRoot,eval_finsetSum,eval_smul,smul_eq_mul,eval_edges] using h

end
end FixedRank.BinaryBridge
