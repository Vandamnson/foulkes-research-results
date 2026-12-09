import Series.RelabelPair
import Series.PairWeight

/-! Replacing two distinct linear slots by a symmetric pair.
Taking all ordered pairs costs at most the square of the number
of slots and avoids a separate use of the Specht-module rule. -/
namespace FixedRank.Radial.Words
noncomputable section
variable {α : Type} [Fintype α] [DecidableEq α] {β : Type} {d : ℕ}
variable {u v : α} {q : Word α d → β}

def pairLin (u v i j : α) : Module.End ℂ (Space α d) where
  toFun := pairSum u v i j
  map_add' f g := by funext w; simp only [pairSum, Pi.add_apply]; exact add_add_add_comm _ _ _ _
  map_smul' c f := by funext w; simp [pairSum,mul_add]

theorem pairLin_E (u v i j : α) (k l : Ix d) (f : Space α d) :
    E k l (pairLin u v i j f) = pairLin u v i j (E k l f) := by
  let π := pairPerm u v i j
  let ρ := π.trans (Equiv.swap u v)
  change E k l ((fun w : Word α d => f (w ∘ π)) + (fun w => f (w ∘ ρ))) = _
  rw [map_add,E_relabel,E_relabel]
  rfl

def pairInvariant (u v : α) (q : Word α d → β) : Prop :=
  ∀ w z, q w = q z → w = z ∨ w ∘ Equiv.swap u v = z

omit [Fintype α] in
theorem pairLin_mem (hq : pairInvariant u v q) (i j : α) (f : Space α d) :
    pairLin u v i j f ∈ fiberInvariant q := by
  intro w z hw
  rcases hq w z hw with rfl | rfl
  · rfl
  · exact (pairSum_swap u v i j f w).symm

variable (hr : ∀ w z, q w = q z →
    ∃ π : Equiv.Perm α, w ∘ π = z ∧ ∀ x, q (x ∘ π) = q x)

def pairTo (hq : pairInvariant u v q) (i j : α) :
    Space α d →ₗ[ℂ] fiberInvariant q :=
  (pairLin u v i j).codRestrict _ (pairLin_mem hq i j)

theorem pairTo_E (hq : pairInvariant u v q) (i j : α) (k l : Ix d) (f : Space α d) :
    (fiberAction q hr).E k l (pairTo hq i j f) =
      pairTo hq i j ((action α d).E k l f) :=
  Subtype.ext (pairLin_E u v i j k l f)

def pairWeight (hq : pairInvariant u v q) (i j : α) (p : Exponent d) :
    (action α d).weight p →ₗ[ℂ] (fiberAction q hr).weight p :=
  (pairTo hq i j).restrict (by
    intro f hf k
    rw [pairTo_E hr hq, hf k, map_smul])

def pairHighest (hq : pairInvariant u v q) (i j : α) (p : Exponent d) :
    (action α d).highest p →ₗ[ℂ] (fiberAction q hr).highest p :=
  (pairWeight hr hq i j p).restrict (by
    intro f hf k l hkl
    change (fiberAction q hr).E k l (pairTo hq i j f.val) = 0
    rw [pairTo_E hr hq,hf k l hkl,map_zero])

def pairAll (hq : pairInvariant u v q) (p : Exponent d) :
    (action α d).highest p →ₗ[ℂ] (α × α → (fiberAction q hr).highest p) :=
  LinearMap.pi fun ij => pairHighest hr hq ij.1 ij.2 p

theorem pairAll_injective (hq : pairInvariant u v q) (huv : u ≠ v)
    (p : Exponent d) (k : Ix d) (hk : 2 ≤ p k) :
    Function.Injective (pairAll hr hq p) := by
  intro f g he
  let F : (action α d).weight p := ⟨f.val.val - g.val.val,
    ((action α d).weight p).sub_mem f.val.property g.val.property⟩
  have h : ∀ i j w, pairSum u v i j F.val w = 0 := by
    intro i j w
    have ht := congrArg (fun t : (fiberAction q hr).highest p => t.val.val.val w)
      (congrFun he (i,j))
    change pairLin u v i j f.val.val w = pairLin u v i j g.val.val w at ht
    change pairLin u v i j (f.val.val - g.val.val) w = 0
    rw [map_sub,Pi.sub_apply,ht,sub_self]
  apply Subtype.ext
  apply Subtype.ext
  apply sub_eq_zero.mp
  funext w
  change F.val w = 0
  by_contra hw
  obtain ⟨i,j,hij,heq⟩ := repeated_letter p k hk F w hw
  exact hw (pair_detect huv F.val h w i j hij heq)

theorem pair_loss (hq : pairInvariant u v q) (huv : u ≠ v)
    (p : Exponent d) (k : Ix d) (hk : 2 ≤ p k) :
    Module.finrank ℂ ((action α d).highest p) ≤ Fintype.card α ^ 2 *
      Module.finrank ℂ ((fiberAction q hr).highest p) := by
  have h := LinearMap.finrank_le_finrank_of_injective (pairAll_injective hr hq huv p k hk)
  rw [Module.finrank_pi_fintype] at h
  simpa [pow_two] using h

end
end FixedRank.Radial.Words
