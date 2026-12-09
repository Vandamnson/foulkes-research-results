import Support.Realize
import Mathlib.Tactic.Ring

/-! Products concatenate sites. Linear combinations at matching
multidegrees first identify the sites over every label. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {a d : ℕ} {α β : Type} [Fintype α] [Fintype β] [DecidableEq α] [DecidableEq β]
variable {l p : Shape d} {m n : Fin a → ℕ} {F G : (Fin a → Ix d → ℂ) → ℂ}

theorem Realized.linear (hf : Realized l m F) (hg : Realized l m G) (u v : ℂ) :
    Realized l m (fun x => u * F x + v * G x) := by
  obtain ⟨A,ia,da,s,f,hs,hf,he⟩ := hf
  obtain ⟨B,ib,db,t,g,ht,hg,he'⟩ := hg
  obtain ⟨e,h⟩ := match_sites (hs.trans ht.symm)
  have hr := hf.relabel_sites e
  refine ⟨B,ib,db,t,u • relabel e f + v • g,ht,⟨?_,?_⟩,?_⟩
  · intro i
    rw [map_add,map_smul,map_smul,hr.1 i,hg.1 i,smul_add,smul_comm u,smul_comm v]
  · intro i j hij
    rw [map_add,map_smul,map_smul,hr.2 i j hij,hg.2 i j hij,smul_zero,smul_zero,add_zero]
  · intro x
    have hh : contract (relabel e f) (x ∘ t) = F x := by
      rw [contract_relabel,show (x ∘ t) ∘ e = x ∘ s by funext i; simp [h]]
      exact he x
    change _ = u * F x + v * G x
    rw [← hh,← he' x]
    simp only [contract,Pi.add_apply,Pi.smul_apply,smul_eq_mul,add_mul,sum_add_distrib,
      mul_assoc,mul_sum]

def joinSites (f : Space α d) (g : Space β d) : Space (α ⊕ β) d :=
  fun w => f (w ∘ Sum.inl) * g (w ∘ Sum.inr)

theorem E_joinSites (i j : Ix d) (f : Space α d) (g : Space β d) :
    E i j (joinSites f g) = joinSites (E i j f) g + joinSites f (E i j g) := by
  funext w
  simp only [Pi.add_apply,E_apply,joinSites,Fintype.sum_sum_type,sum_mul,mul_sum]
  apply congrArg₂ (· + ·)
  · refine sum_congr rfl fun z _ => ?_
    have h₁ : Function.update w (Sum.inl z) j ∘ Sum.inl =
        Function.update (w ∘ Sum.inl) z j := by
      funext t
      by_cases h : t = z <;> simp [h]
    have h₂ : Function.update w (Sum.inl z) j ∘ Sum.inr = w ∘ Sum.inr := by
      funext t
      simp
    rw [h₁,h₂]
    by_cases h : w (.inl z) = i <;> simp [h]
  · refine sum_congr rfl fun z _ => ?_
    have h₁ : Function.update w (Sum.inr z) j ∘ Sum.inr =
        Function.update (w ∘ Sum.inr) z j := by
      funext t
      by_cases h : t = z <;> simp [h]
    have h₂ : Function.update w (Sum.inr z) j ∘ Sum.inl = w ∘ Sum.inl := by
      funext t
      simp
    rw [h₁,h₂]
    by_cases h : w (.inr z) = i <;> simp [h]

theorem contract_joinSites (f : Space α d) (g : Space β d) (y : α ⊕ β → Ix d → ℂ) :
    contract (joinSites f g) y = contract f (y ∘ Sum.inl) * contract g (y ∘ Sum.inr) := by
  let e : Word (α ⊕ β) d ≃ Word α d × Word β d :=
    ⟨fun w => (w ∘ Sum.inl,w ∘ Sum.inr),fun p => Sum.elim p.1 p.2,
      by intro w; funext z; cases z <;> rfl,by intro p; rfl⟩
  unfold contract
  rw [sum_mul]
  simp_rw [mul_sum]
  rw [← Fintype.sum_prod_type']
  apply Fintype.sum_equiv e
  intro w
  change (f (w ∘ Sum.inl) * g (w ∘ Sum.inr)) * (∏ i, y i (w i)) =
    (f (w ∘ Sum.inl) * ∏ i : α, y (.inl i) (w (.inl i))) *
    (g (w ∘ Sum.inr) * ∏ i : β, y (.inr i) (w (.inr i)))
  rw [Fintype.prod_sum_type]
  ring

theorem Realized.mul (hf : Realized l m F) (hg : Realized p n G) :
    Realized (l+p) (m+n) (fun x => F x * G x) := by
  obtain ⟨A,ia,da,s,f,hs,hf,he⟩ := hf
  obtain ⟨B,ib,db,t,g,ht,hg,he'⟩ := hg
  refine ⟨A ⊕ B,inferInstance,inferInstance,Sum.elim s t,joinSites f g,?_,⟨?_,?_⟩,?_⟩
  · rw [← hs,← ht]
    funext r
    unfold degreeAt
    rw [Fintype.sum_sum_type]
    rfl
  · intro i
    rw [E_joinSites,hf.1 i,hg.1 i]
    funext w
    simp only [joinSites,Pi.add_apply,Pi.smul_apply,smul_eq_mul,Nat.cast_add]
    ring
  · intro i j hij
    rw [E_joinSites,hf.2 i j hij,hg.2 i j hij]
    funext w
    simp [joinSites]
  · intro x
    change _ = F x * G x
    rw [contract_joinSites,← he x,← he' x]
    rfl

theorem realized_one (a d : ℕ) :
    Realized (0 : Shape d) (0 : Fin a → ℕ) (fun _ => 1) := by
  refine ⟨Fin 0,inferInstance,inferInstance,Fin.elim0,fun _ => 1,?_,⟨?_,?_⟩,?_⟩
  · funext r; simp [degreeAt]
  · intro i; funext w; simp [E_apply]
  · intro i j _; funext w; simp [E_apply]
  · intro x; simp [contract]

end
end FixedRank.Radial.Words

namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {a d : ℕ} {ι : Type*}

theorem realized_product (S : Finset ι) (l : ι → Shape d) (m : ι → Fin a → ℕ)
    (F : ι → (Fin a → Ix d → ℂ) → ℂ)
    (h : ∀ i ∈ S, Realized (l i) (m i) (F i)) :
    Realized (∑ i ∈ S, l i) (∑ i ∈ S, m i) (fun x => ∏ i ∈ S, F i x) := by
  classical
  induction S using Finset.induction_on with
  | empty => simpa only [sum_empty,prod_empty] using realized_one a d
  | @insert i S hi ih =>
    have hi' := h i (mem_insert_self _ _)
    have hs := ih fun j hj => h j (mem_insert_of_mem hj)
    simp only [sum_insert hi,prod_insert hi]
    exact hi'.mul hs

end
end FixedRank.Radial.Words
