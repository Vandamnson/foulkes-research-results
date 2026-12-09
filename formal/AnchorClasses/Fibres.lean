import Mathlib.Algebra.BigOperators.Fin
import AnchorClasses.Slots

namespace FixedRank.AnchorClasses
open Finset Equiv BinaryBridge
noncomputable section
variable {n : ℕ} {K : Type*} [Field K]

def Acts (σ : Perm (Slot n)) (ρ : Perm (Fin n)) : Prop :=
  ∀ i, color (σ i) = index ρ (color i)

theorem identity_index (k : ℕ) : index (1 : Perm (Fin n)) k = k := by
  unfold index
  split_ifs
  · rfl
  · rw [Perm.one_apply]
    simp only
    omega
  · rfl

theorem unique {σ : Perm (Slot n)} {ρ τ : Perm (Fin n)}
    (hρ : Acts σ ρ) (hτ : Acts σ τ) : ρ = τ := by
  ext i
  have h := (hρ (free i)).symm.trans (hτ (free i))
  rw [color_free,index_last,index_last] at h
  exact Nat.add_left_cancel h

theorem survives_of_acts {σ : Perm (Slot n)} {ρ : Perm (Fin n)}
    (h : Acts σ ρ) : Survives σ := by
  intro i j hij
  rw [h i,h j] at hij
  exact index_inj ρ hij

open scoped Classical in
def fibre (ρ : Perm (Fin n)) : Finset (Perm (Slot n)) :=
  univ.filter (fun σ => Acts σ ρ)

theorem mem_fibre {σ : Perm (Slot n)} {ρ : Perm (Fin n)} :
    σ ∈ fibre ρ ↔ Acts σ ρ := by simp [fibre]

theorem fibre_pos (n : ℕ) : 0 < (fibre (1 : Perm (Fin n))).card := by
  apply card_pos.mpr
  exact ⟨1,mem_fibre.mpr (fun i => (identity_index (color i)).symm)⟩

theorem collect (F : Perm (Slot n) → K) (G : Perm (Fin n) → K)
    (hdead : ∀ σ, ¬Survives σ → F σ = 0)
    (hlive : ∀ σ ρ, Acts σ ρ → F σ = G ρ) :
    ∑ σ, F σ = ∑ ρ, ((fibre ρ).card:K) * G ρ := by
  classical
  calc
    _ = ∑ σ : Perm (Slot n), ∑ ρ : Perm (Fin n), if σ ∈ fibre ρ then G ρ else 0 := by
      apply sum_congr rfl
      intro σ _
      by_cases hs : Survives σ
      · obtain ⟨ρ,hρ⟩ := induced hs
        rw [sum_eq_single_of_mem ρ (mem_univ _),ite_eq_left (mem_fibre.mpr hρ)]
        · exact hlive σ ρ hρ
        · intro τ _ hne
          exact ite_eq_right (fun h => hne (unique (mem_fibre.mp h) hρ))
      · rw [hdead σ hs]
        exact (sum_eq_zero fun ρ _ => ite_eq_right
          (fun h => hs (survives_of_acts (mem_fibre.mp h)))).symm
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl fun ρ _ => ?_
      calc
        _ = ∑ x ∈ fibre ρ, if x ∈ fibre ρ then G ρ else 0 :=
          (sum_subset (subset_univ _) (fun _ _ hx => ite_eq_right hx)).symm
        _ = ∑ _x ∈ fibre ρ, G ρ := sum_congr rfl fun x hx => ite_eq_left hx
        _ = _ := by simp

end
end FixedRank.AnchorClasses
