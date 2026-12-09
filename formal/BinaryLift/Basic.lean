import Support.Operations
import Support.Bracket
import DegreePad.Fill

/-! A lift is a realized tensor whose evaluation on the affine chart
(1,x) is a prescribed function of the labelled points. -/
namespace FixedRank.BinaryLift
open Finset Radial.Words DegreePad
noncomputable section

abbrev Position := AnchorClasses.Slot
variable {n a : ℕ} {u : Position n ≃ Fin a}
  {l p : Shape 1} {m q : Position n → ℕ} {F G : (Position n → ℂ) → ℂ}

def chart (u : Position n ≃ Fin a) (x : Position n → ℂ) (i : Fin a) : Fin 2 → ℂ :=
  ![1,x (u.symm i)]

def Lift (u : Position n ≃ Fin a) (l : Shape 1) (m : Position n → ℕ)
    (F : (Position n → ℂ) → ℂ) : Prop :=
  ∃ G, Realized l (m ∘ u.symm) G ∧ ∀ x, G (chart u x) = F x

theorem unit (u : Position n ≃ Fin a) : Lift u 0 0 (fun _ => 1) :=
  ⟨_,realized_one a 1,fun _ => rfl⟩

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

theorem product {ι : Type*} (s : Finset ι) (L : ι → Shape 1) (M : ι → Position n → ℕ)
    (P : ι → (Position n → ℂ) → ℂ) (h : ∀ i ∈ s, Lift u (L i) (M i) (P i)) :
    Lift u (∑ i ∈ s, L i) (∑ i ∈ s, M i) (fun x => ∏ i ∈ s, P i x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa only [sum_empty,prod_empty] using unit u
  | @insert i s hi ih =>
    simp only [sum_insert hi,prod_insert hi]
    exact (h i (mem_insert_self _ _)).mul (ih fun j hj => h j (mem_insert_of_mem hj))

theorem single (u : Position n ≃ Fin a) (i : Position n) :
    Lift u (colShape 1 1) (hit i) (fun _ => 1) := by
  let s : Fin 1 → Fin a := fun _ => u i
  have he : degreeAt s = hit i ∘ u.symm := by
    funext r
    rw [degreeAt,Fin.sum_univ_one]; simp [s,hit,Equiv.eq_symm_apply]
  refine ⟨bracket (d:=1) (by decide : 1 ≤ 1+1) s,he ▸ realized_bracket (by decide) s,?_⟩
  intro x
  simp [bracket,s,chart,Fin.castLE]

theorem difference (u : Position n ≃ Fin a) (i j : Position n) :
    Lift u (colShape 1 2) (hit i + hit j) (fun x => x i - x j) := by
  let s : Fin 2 → Fin a := ![u j,u i]
  have he : degreeAt s = (hit i + hit j) ∘ u.symm := by
    funext r
    rw [degreeAt,Fin.sum_univ_two]; simp [s,hit,Equiv.eq_symm_apply,add_comm]
    split <;> simp_all
  refine ⟨bracket (d:=1) (by decide : 2 ≤ 1+1) s,he ▸ realized_bracket (by decide) s,?_⟩
  intro x
  simp [bracket,Matrix.det_fin_two,s,chart]

end
end FixedRank.BinaryLift
