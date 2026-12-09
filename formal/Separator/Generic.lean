import Support.Bracket
import Mathlib.Algebra.MvPolynomial.Funext

/-! Slot polynomials and simultaneous nonvanishing over ℂ. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {k d h : ℕ} {F G : (Fin k → Ix d → ℂ) → ℂ}

def SlotPoly (F : (Fin k → Ix d → ℂ) → ℂ) : Prop :=
  ∃ p : MvPolynomial (Fin k × Ix d) ℂ, ∀ x, MvPolynomial.eval (Function.uncurry x) p = F x

theorem SlotPoly.const (c : ℂ) : SlotPoly (k := k) (d := d) (fun _ => c) :=
  ⟨MvPolynomial.C c, fun _ => MvPolynomial.eval_C _⟩

theorem SlotPoly.coord (s : Fin k) (i : Ix d) : SlotPoly (fun x => x s i) :=
  ⟨MvPolynomial.X (s,i), fun _ => MvPolynomial.eval_X _⟩

theorem SlotPoly.mul (hf : SlotPoly F) (hg : SlotPoly G) :
    SlotPoly (fun x => F x * G x) := by
  obtain ⟨p,hp⟩ := hf
  obtain ⟨q,hq⟩ := hg
  exact ⟨p*q, fun x => by rw [map_mul, hp x, hq x]⟩

theorem SlotPoly.add (hf : SlotPoly F) (hg : SlotPoly G) :
    SlotPoly (fun x => F x + G x) := by
  obtain ⟨p,hp⟩ := hf
  obtain ⟨q,hq⟩ := hg
  exact ⟨p+q, fun x => by rw [map_add, hp x, hq x]⟩

theorem SlotPoly.sub (hf : SlotPoly F) (hg : SlotPoly G) :
    SlotPoly (fun x => F x - G x) := by
  obtain ⟨p,hp⟩ := hf
  obtain ⟨q,hq⟩ := hg
  exact ⟨p-q, fun x => by rw [map_sub, hp x, hq x]⟩

theorem SlotPoly.smul (hf : SlotPoly F) (c : ℂ) :
    SlotPoly (fun x => c * F x) := (SlotPoly.const c).mul hf

theorem SlotPoly.mul_const (hf : SlotPoly F) (c : ℂ) :
    SlotPoly (fun x => F x * c) := hf.mul (SlotPoly.const c)

theorem SlotPoly.comp (hf : SlotPoly F) (s : Fin k → Fin k) :
    SlotPoly (fun x => F (x ∘ s)) := by
  obtain ⟨p,hp⟩ := hf
  refine ⟨MvPolynomial.rename (fun z : Fin k × Ix d => (s z.1,z.2)) p, fun x => ?_⟩
  rw [MvPolynomial.eval_rename]
  exact hp (x ∘ s)

theorem SlotPoly.perm (hf : SlotPoly F) (σ : Equiv.Perm (Fin k)) :
    SlotPoly (fun x => F (x ∘ σ)) := hf.comp σ

theorem SlotPoly.prod {ι : Type*} (S : Finset ι) (f : ι → (Fin k → Ix d → ℂ) → ℂ)
    (hp : ∀ i ∈ S, SlotPoly (f i)) : SlotPoly (fun x => ∏ i ∈ S, f i x) := by
  classical
  induction S using Finset.induction_on with
  | empty => simpa only [prod_empty] using (SlotPoly.const (k := k) (d := d) 1)
  | @insert i S hi ih =>
    have h := (hp i (mem_insert_self _ _)).mul (ih (fun j hj => hp j (mem_insert_of_mem hj)))
    simpa only [prod_insert hi] using h

theorem Realized.slotPoly {l : Shape d} {m : Fin k → ℕ} (hf : Realized l m F) :
    SlotPoly F := by
  obtain ⟨α,ia,da,s,f,_,_,he⟩ := hf
  refine ⟨∑ w : Word α d, MvPolynomial.C (f w) *
    ∏ i : α, MvPolynomial.X (s i,w i), fun x => ?_⟩
  simpa only [map_sum, map_mul, map_prod, MvPolynomial.eval_C, MvPolynomial.eval_X,
    contract, Function.comp_apply, Function.uncurry_apply_pair] using he x

theorem bracket_poly (hh : h ≤ d+1) (s : Fin h → Fin k) :
    SlotPoly (bracket hh s) := by
  refine ⟨(Matrix.of fun i j : Fin h =>
    (MvPolynomial.X (s j,Fin.castLE hh i) : MvPolynomial (Fin k × Ix d) ℂ)).det, fun x => ?_⟩
  rw [RingHom.map_det, bracket]
  apply congrArg Matrix.det
  apply Matrix.ext
  intro i j
  change MvPolynomial.eval (Function.uncurry x) (MvPolynomial.X (s j,Fin.castLE hh i)) =
    x (s j) (Fin.castLE hh i)
  exact MvPolynomial.eval_X _

theorem bracket_nonzero (hh : h ≤ d+1) {s : Fin h → Fin k} (hs : Function.Injective s) :
    ∃ x, bracket hh s x ≠ 0 := by
  let v (j : Fin h) (i : Ix d) : ℂ := if i = Fin.castLE hh j then 1 else 0
  let x : Fin k → Ix d → ℂ := Function.extend s v (fun _ => 0)
  have hcol (j : Fin h) : x (s j) = v j := hs.extend_apply _ _ _
  have hmat : (Matrix.of fun i j : Fin h => x (s j) (Fin.castLE hh i)) = 1 := by
    apply Matrix.ext
    intro i j
    rw [Matrix.of_apply, hcol, Matrix.one_apply]
    simp only [v, (Fin.castLE_injective hh).eq_iff]
  exact ⟨x, by rw [bracket, hmat, Matrix.det_one]; exact one_ne_zero⟩

/-- Every member of the family may have a different nonzero witness. -/
theorem exists_generic {ι : Type*} (S : Finset ι)
    (f : ι → (Fin k → Ix d → ℂ) → ℂ)
    (hp : ∀ i ∈ S, SlotPoly (f i)) (hn : ∀ i ∈ S, ∃ x, f i x ≠ 0) :
    ∃ x, ∀ i ∈ S, f i x ≠ 0 := by
  classical
  let p (i : ↥S) := Classical.choose (hp i.val i.property)
  have he (i : ↥S) (x : Fin k → Ix d → ℂ) :
      MvPolynomial.eval (Function.uncurry x) (p i) = f i.val x :=
    Classical.choose_spec (hp i.val i.property) x
  have hprod : (∏ i : ↥S, p i) ≠ 0 := by
    apply prod_ne_zero_iff.mpr
    intro i _
    obtain ⟨x,hx⟩ := hn i.val i.property
    intro hzero
    apply hx
    rw [← he i x, hzero, map_zero]
  obtain ⟨y,hy⟩ : ∃ y, MvPolynomial.eval y (∏ i : ↥S, p i) ≠ 0 := by
    by_contra h
    apply hprod
    have : Infinite ℂ := Infinite.of_injective (fun n : ℕ => (n : ℂ)) Nat.cast_injective
    apply MvPolynomial.funext
    intro y
    rw [map_zero]
    exact not_ne_iff.mp (fun hy => h ⟨y,hy⟩)
  rw [map_prod] at hy
  refine ⟨Function.curry y, fun i hi => ?_⟩
  rw [← he ⟨i,hi⟩ (Function.curry y), Function.uncurry_curry]
  exact prod_ne_zero_iff.mp hy ⟨i,hi⟩ (mem_univ _)

end
end FixedRank.Radial.Words
