import Support.Evaluate

/-! Tensor sites can be grouped by any label function. Its fiber
sizes are the multidegrees, and a uniform multidegree allows the
orbit criterion to be applied after relabeling the sites as a grid. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {a b d : ℕ} {α β : Type} [Fintype α] [Fintype β]

def degreeAt (s : α → Fin a) (r : Fin a) : ℕ :=
  ∑ i, if s i = r then 1 else 0

theorem degreeAt_eq (s : α → Fin a) (r : Fin a) :
    degreeAt s r = Fintype.card {i // s i = r} := by
  rw [degreeAt, sum_boole, Nat.cast_id, Fintype.card_subtype]

theorem match_sites {s : α → Fin a} {t : β → Fin a} (h : degreeAt s = degreeAt t) :
    ∃ e : α ≃ β, ∀ i, t (e i) = s i := by
  let p (r : Fin a) : {i // s i = r} ≃ {j // t j = r} :=
    Fintype.equivOfCardEq (by rw [← degreeAt_eq, ← degreeAt_eq, h])
  exact ⟨Equiv.ofFiberEquiv p, Equiv.ofFiberEquiv_map p⟩

variable [DecidableEq α] [DecidableEq β]

def relabel (e : α ≃ β) (f : Space α d) : Space β d := fun w => f (w ∘ e)

theorem E_relabel_sites (e : α ≃ β) (f : Space α d) (i j : Ix d) :
    E i j (relabel e f) = relabel e (E i j f) := by
  funext w
  simp only [relabel, E_apply]
  symm
  refine Fintype.sum_equiv e _ _ fun z => ?_
  have hu : Function.update w (e z) j ∘ e = Function.update (w ∘ e) z j := by
    funext x
    by_cases h : x = z
    · subst x; simp
    · rw [Function.comp_apply,Function.update_of_ne (e.injective.ne h),Function.update_of_ne h]
      rfl
  rw [hu]
  rfl

theorem RawHighest.relabel_sites {l : Shape d} {f : Space α d} (hf : RawHighest l f)
    (e : α ≃ β) : RawHighest l (relabel e f) := by
  constructor
  · intro i
    rw [E_relabel_sites,hf.1 i]
    rfl
  · intro i j hij
    rw [E_relabel_sites,hf.2 i j hij]
    rfl

theorem contract_relabel (e : α ≃ β) (f : Space α d) (y : β → Ix d → ℂ) :
    contract (relabel e f) y = contract f (y ∘ e) := by
  unfold contract
  let u : Word β d ≃ Word α d :=
    ⟨fun w => w ∘ e, fun w => w ∘ e.symm, by intro w; funext z; simp,
      by intro w; funext z; simp⟩
  apply Fintype.sum_equiv u
  intro w
  apply congrArg (fun z => f (w ∘ e) * z)
  symm
  apply Fintype.prod_equiv e
  intro z
  rfl

def Realized (l : Shape d) (m : Fin a → ℕ) (F : (Fin a → Ix d → ℂ) → ℂ) : Prop :=
  ∃ (α : Type) (_ : Fintype α) (_ : DecidableEq α) (s : α → Fin a) (f : Space α d),
    degreeAt s = m ∧ RawHighest l f ∧ ∀ x, contract f (x ∘ s) = F x

theorem Realized.positive {l : Shape d} (hl : IsShape a b l) {F : (Fin a → Ix d → ℂ) → ℂ}
    (hF : Realized l (fun _ => b) F) (x : Fin a → Ix d → ℂ)
    (hn : (∑ ρ : Equiv.Perm (Fin a), F (x ∘ ρ)) ≠ 0) : 0 < coeff a b l := by
  obtain ⟨α,inst,dec,s,f,hs,hf,hval⟩ := hF
  let t : Fin a × Fin b → Fin a := Prod.fst
  have ht : degreeAt s = degreeAt t := by
    rw [hs]
    funext r
    unfold degreeAt
    rw [Fintype.sum_prod_type,sum_eq_single_of_mem r (mem_univ r)]
    · simp [t]
    · intro i _ hi
      simp [t,hi]
  obtain ⟨e,he⟩ := match_sites ht
  apply positive_of_orbit hl (hf.relabel_sites e) x
  have heval (y : Fin a → Ix d → ℂ) : rowEval (relabel e f) y = F y := by
    change contract (relabel e f) (y ∘ t) = F y
    rw [contract_relabel, show (y ∘ t) ∘ e = y ∘ s by funext i; simp [he]]
    exact hval y
  simpa only [heval] using hn

end
end FixedRank.Radial.Words
