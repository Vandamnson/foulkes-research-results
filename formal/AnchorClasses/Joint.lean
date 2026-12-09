import AnchorClasses.Detect
import BinaryBridge.Separate

namespace FixedRank.AnchorClasses
open Finset Equiv BinaryBridge
noncomputable section
variable {n d r : ℕ} {K : Type*} [Field K]

def pathValue (x : Slot n → K) (E : List (ℕ × ℕ)) : K :=
  bracketEval (x ∘ rep n) E

theorem path_id (z : ℕ → K) {E : List (ℕ × ℕ)} (h : ∀ e ∈ E, e.1 < e.2 ∧ e.2 < n) :
    pathValue (evalAt z (1 : Perm (Slot n))) E = bracketEval z E := by
  unfold pathValue bracketEval
  apply congrArg List.prod
  refine List.map_congr_left fun e he => ?_
  obtain ⟨hi,hj⟩ := h e he
  simp only [Function.comp_apply,evalAt,Perm.one_apply,rep_ok (show e.2+3 < n+3 by omega),
    rep_ok (show e.1+3 < n+3 by omega)]

def joint (pad : (Slot n → K) → K) (E : List (ℕ × ℕ))
    (e : Fin n → ℕ) (x : Slot n → K) : K :=
  ∑ σ : Perm (Slot n), delta (x ∘ σ) * (pad (x ∘ σ) * pathValue (x ∘ σ) E) * probe (x ∘ σ) e

theorem joint_paths [CharZero K] (hd : 0 < d) [Fintype (Path d n r)] :
    ∃ (E : Path d n r → List (ℕ × ℕ)) (U : Path d n r → List ℕ),
      (∀ p, Edges d 0 p.val.val [] (E p) (U p)) ∧
      ∀ pad : (Slot n → K) → K,
      (∀ z : ℕ → K, Function.Injective z → pad (evalAt z 1) ≠ 0) →
      ∀ c : Path d n r → K, (∀ e : Fin n → ℕ, (∀ i, e i ≤ n-1-i.val) →
        ∀ x : Slot n → K, ∑ p, c p * joint pad (E p) e x = 0) →
      ∀ p, c p = 0 := by
  obtain ⟨E,U,hE,hlin⟩ := tested_paths (K:=K) (n:=n) (r:=r) hd
  refine ⟨E,U,hE,?_⟩
  intro pad hpad c hc
  apply hlin c
  intro z hz
  let F := fun x : Slot n → K => pad x * ∑ p, c p * pathValue x (E p)
  have hF : F (evalAt z 1) = 0 := by
    apply detect hz
    intro e he
    have h := hc e he (evalAt z 1)
    unfold joint at h
    simp only [mul_sum] at h
    rw [sum_comm] at h
    rw [← h]
    refine sum_congr rfl fun σ _ => ?_
    simp only [F,mul_sum,sum_mul]
    refine sum_congr rfl fun p _ => ?_
    change delta (evalAt z σ) * (pad (evalAt z σ) *
      (c p * pathValue (evalAt z σ) (E p))) * probe (evalAt z σ) e =
      c p * (delta (evalAt z σ) * (pad (evalAt z σ) *
        pathValue (evalAt z σ) (E p)) * probe (evalAt z σ) e)
    ring
  refine ⟨fun _ => 0,?_,by simp⟩
  have hsum := (mul_eq_zero.mp hF).resolve_left (hpad z hz)
  symm
  rw [← hsum]
  refine sum_congr rfl fun p _ => ?_
  rw [path_id z (E:=E p) (by simpa only [zero_add,p.val.property.1] using (hE p).valid)]

end
end FixedRank.AnchorClasses
