import Support.Realize
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-! A column gives the alternating tensor on an initial segment.
Replacing an upper letter by a lower one gives a repeated row, whose
two orders cancel. Evaluating the tensor recovers the minor. -/
namespace FixedRank.Radial.Words
open Finset Equiv
noncomputable section
variable {h d a : ℕ}

def spike (w : Word (Fin h) d) : Space (Fin h) d :=
  fun v => if v = w then 1 else 0

def wedge (w : Word (Fin h) d) : Space (Fin h) d :=
  ∑ σ : Equiv.Perm (Fin h), ((Equiv.Perm.sign σ : ℤ) : ℂ) • spike (w ∘ σ)

theorem E_spike (i j : Ix d) (w : Word (Fin h) d) :
    E i j (spike w) =
      ∑ z, if w z = j then spike (Function.update w z i) else 0 := by
  funext v
  rw [E_apply,Finset.sum_apply]
  refine sum_congr rfl fun z _ => ?_
  have h₁ (hv : v z = i) (he : Function.update v z j = w) :
      w z = j ∧ v = Function.update w z i := by
    rw [← he,Function.update_self,Function.update_idem,← hv,Function.update_eq_self]
    exact ⟨rfl,rfl⟩
  have h₂ (hw : w z = j) (he : v = Function.update w z i) :
      v z = i ∧ Function.update v z j = w := by
    rw [he,Function.update_self,Function.update_idem,← hw,Function.update_eq_self]
    exact ⟨rfl,rfl⟩
  simp only [spike,ite_apply,Pi.zero_apply]
  by_cases hp : v z = i ∧ Function.update v z j = w
  · obtain ⟨hw,he⟩ := h₁ hp.1 hp.2
    rw [ite_eq_left hp.1,ite_eq_left hp.2,ite_eq_left hw,ite_eq_left he]
  · have hn : ¬(w z = j ∧ v = Function.update w z i) := fun h => hp (h₂ h.1 h.2)
    have hz {P Q : Prop} [Decidable P] [Decidable Q] (hh : ¬(P ∧ Q)) :
        (if P then (if Q then (1 : ℂ) else 0) else 0) = 0 := by
      by_cases h : P
      · rw [ite_eq_left h,ite_eq_right (fun hq => hh ⟨h,hq⟩)]
      · rw [ite_eq_right h]
    exact (hz hp).trans (hz hn).symm

theorem E_wedge_hit (i : Ix d) {w : Word (Fin h) d} (hw : Function.Injective w) (t : Fin h) :
    E i (w t) (wedge w) = wedge (Function.update w t i) := by
  rw [wedge,map_sum,wedge]
  refine sum_congr rfl fun σ _ => ?_
  rw [map_smul,E_spike,sum_eq_single_of_mem (σ.symm t) (mem_univ _)]
  · have hu : Function.update (w ∘ σ) (σ.symm t) i = Function.update w t i ∘ σ := by
      funext z
      by_cases hz : z = σ.symm t
      · subst z; simp
      · have hne : σ z ≠ t := fun hh => hz (σ.eq_symm_apply.mpr hh)
        simp [hz,hne]
    simp [hu]
  · intro z _ hz
    have hn : w (σ z) ≠ w t := fun he => hz (σ.eq_symm_apply.mpr (hw he))
    simp [hn]

theorem E_wedge_miss (i j : Ix d) {w : Word (Fin h) d} (hw : ∀ z, w z ≠ j) :
    E i j (wedge w) = 0 := by
  rw [wedge,map_sum]
  apply sum_eq_zero
  intro σ _
  rw [map_smul,E_spike]
  simp [hw]

theorem wedge_repeated {w : Word (Fin h) d} {r t : Fin h} (hrt : r ≠ t) (he : w r = w t) :
    wedge w = 0 := by
  have hw : w ∘ Equiv.swap r t = w := by
    funext z
    by_cases hr : z = r
    · subst z; simp [he]
    by_cases ht : z = t
    · subst z; simp [he]
    simp [Equiv.swap_apply_of_ne_of_ne hr ht]
  funext v
  have hneg : wedge w v = -wedge w v := by
    simp only [wedge,Finset.sum_apply,Pi.smul_apply,smul_eq_mul,← sum_neg_distrib]
    apply Fintype.sum_equiv (Equiv.mulLeft (Equiv.swap r t))
    intro σ
    have heq : w ∘ (Equiv.swap r t * σ : Equiv.Perm (Fin h)) = w ∘ σ :=
      congrArg (fun f : Word (Fin h) d => f ∘ σ) hw
    simp only [Equiv.coe_mulLeft,heq,Equiv.Perm.sign_mul,Equiv.Perm.sign_swap hrt]
    simp
  exact CharZero.neg_eq_self_iff.mp hneg.symm

def colShape (d h : ℕ) : Shape d := fun i => if i.val < h then 1 else 0

theorem wedge_high (hh : h ≤ d+1) :
    RawHighest (colShape d h) (wedge (Fin.castLE hh)) := by
  have hin : Function.Injective (Fin.castLE hh) := Fin.castLE_injective hh
  constructor
  · intro i
    by_cases hi : i.val < h
    · have he := E_wedge_hit i hin ⟨i.val,hi⟩
      have hu : Function.update (Fin.castLE hh) ⟨i.val,hi⟩ i = Fin.castLE hh :=
        Function.update_eq_self _ _
      rw [hu] at he
      simpa [colShape,hi] using he
    · have hn (z : Fin h) : Fin.castLE hh z ≠ i :=
        fun e => hi (e ▸ (show (Fin.castLE hh z).val < h from z.isLt))
      rw [E_wedge_miss i i hn]
      simp [colShape,hi]
  · intro i j hij
    by_cases hj : j.val < h
    · let t : Fin h := ⟨j.val,hj⟩
      let r : Fin h := ⟨i.val,lt_trans hij hj⟩
      have hrt : r ≠ t := fun e => hij.ne (Fin.ext (congrArg (fun z : Fin h => z.val) e))
      change E i (Fin.castLE hh t) _ = 0
      rw [E_wedge_hit i hin t]
      apply wedge_repeated hrt
      rw [Function.update_of_ne hrt, Function.update_self]
      rfl
    · exact E_wedge_miss i j fun z e =>
        hj (e ▸ (show (Fin.castLE hh z).val < h from z.isLt))

def bracket (hh : h ≤ d+1) (s : Fin h → Fin a) (x : Fin a → Ix d → ℂ) : ℂ :=
  Matrix.det (Matrix.of fun i j => x (s j) (Fin.castLE hh i))

theorem realized_bracket (hh : h ≤ d+1) (s : Fin h → Fin a) :
    Realized (colShape d h) (degreeAt s) (bracket hh s) := by
  refine ⟨Fin h,inferInstance,inferInstance,s,_,rfl,wedge_high hh,?_⟩
  intro x
  simp only [contract,wedge,Finset.sum_apply,Pi.smul_apply,smul_eq_mul,sum_mul]
  rw [sum_comm,bracket,Matrix.det_apply']
  refine sum_congr rfl fun σ _ => ?_
  rw [sum_eq_single_of_mem (Fin.castLE hh ∘ σ) (mem_univ _)]
  · simp [spike]
  · intro w _ hw
    simp [spike,hw]

end
end FixedRank.Radial.Words
