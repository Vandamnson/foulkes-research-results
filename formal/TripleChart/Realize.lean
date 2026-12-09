import Support.Operations
import Support.Bracket

/-! Highest-vector lifts of individual first coordinates and of
three-column determinants, with a general finite labelling. -/
namespace FixedRank.TripleChart
open Finset Radial.Words
noncomputable section

abbrev Pos (ι : Type) := Fin 3 ⊕ ι
abbrev Vector3 := Fin 3 → ℂ

def tri (x y z : Vector3) : ℂ :=
  x 0 * (y 1*z 2-y 2*z 1) + x 1 * (y 2*z 0-y 0*z 2) + x 2 * (y 0*z 1-y 1*z 0)

variable {ι : Type} {a : ℕ} {u : Pos ι ≃ Fin a}
  {l p : Shape 2} {m q : Pos ι → ℕ} {F G : (Pos ι → Vector3) → ℂ}

def Lift (u : Pos ι ≃ Fin a) (l : Shape 2) (m : Pos ι → ℕ)
    (F : (Pos ι → Vector3) → ℂ) : Prop :=
  ∃ G, Realized l (m ∘ u.symm) G ∧ ∀ x, G (x ∘ u.symm) = F x

theorem unit (u : Pos ι ≃ Fin a) : Lift u 0 0 (fun _ => 1) :=
  ⟨_,realized_one a 2,fun _ => rfl⟩

theorem Lift.mul (h : Lift u l m F) (k : Lift u p q G) :
    Lift u (l+p) (m+q) (fun x => F x * G x) := by
  obtain ⟨Y,hY,eY⟩ := h
  obtain ⟨Z,hZ,eZ⟩ := k
  exact ⟨_,hY.mul hZ,fun x => congrArg₂ (· * ·) (eY x) (eZ x)⟩

theorem Lift.pow (h : Lift u l m F) (b : ℕ) :
    Lift u (b • l) (b • m) (fun x => F x ^ b) := by
  induction b with
  | zero => simpa only [zero_smul,pow_zero] using unit u
  | succ b ih =>
    simp only [succ_nsmul,pow_succ]
    exact ih.mul h

theorem product {κ : Type*} (s : Finset κ) (L : κ → Shape 2) (M : κ → Pos ι → ℕ)
    (P : κ → (Pos ι → Vector3) → ℂ) (h : ∀ i ∈ s, Lift u (L i) (M i) (P i)) :
    Lift u (∑ i ∈ s, L i) (∑ i ∈ s, M i) (fun x => ∏ i ∈ s, P i x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa only [sum_empty,prod_empty] using unit u
  | @insert i s hi ih =>
    simp only [sum_insert hi,prod_insert hi]
    exact (h i (mem_insert_self _ _)).mul (ih fun j hj => h j (mem_insert_of_mem hj))

variable [DecidableEq ι]

def hit (i r : Pos ι) : ℕ := if i = r then 1 else 0

private theorem hit_at (u : Pos ι ≃ Fin a) (i : Pos ι) (r : Fin a) :
    (if u i = r then (1:ℕ) else 0) = hit i (u.symm r) := by
  by_cases h : u i = r
  · simp [hit,Equiv.eq_symm_apply,h]
  · simp [hit,Equiv.eq_symm_apply,h]

theorem single (u : Pos ι ≃ Fin a) (i : Pos ι) :
    Lift u (colShape 2 1) (hit i) (fun x => x i 0) := by
  let s : Fin 1 → Fin a := fun _ => u i
  have he : degreeAt s = hit i ∘ u.symm := by
    funext r
    rw [degreeAt,Fin.sum_univ_one]
    exact hit_at u i r
  refine ⟨bracket (d:=2) (by decide : 1 ≤ 2+1) s,he ▸ realized_bracket (by decide) s,?_⟩
  intro x
  simp [bracket,s,Fin.castLE]

theorem triple (u : Pos ι ≃ Fin a) (i j k : Pos ι) :
    Lift u (colShape 2 3) (hit i + hit j + hit k) (fun x => tri (x i) (x j) (x k)) := by
  let s : Fin 3 → Fin a := ![u i,u j,u k]
  have he : degreeAt s = (hit i + hit j + hit k) ∘ u.symm := by
    funext r
    rw [degreeAt,Fin.sum_univ_three]
    exact congrArg₂ Nat.add (congrArg₂ Nat.add (hit_at u i r) (hit_at u j r)) (hit_at u k r)
  refine ⟨bracket (d:=2) (by decide : 3 ≤ 2+1) s,he ▸ realized_bracket (by decide) s,?_⟩
  intro x
  simp [bracket,Matrix.det_fin_three,s,tri]
  ring

end
end FixedRank.TripleChart
