import Separator.Open
import Separator.Labels

/-! A product of balanced pairs isolates the identity permutation.
The chosen matrix is generic for both the minors and the separating
differences. Its values are ordinary complex numbers. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {k d m : ℕ}

def Separates (m : ℕ) (σ : Equiv.Perm (Fin k)) (x : Fin k → Ix d → ℂ) : Prop :=
  ∃ F, Realized ((2*k) • colShape d m) (fun _ => 2*m) F ∧ F x ≠ 0 ∧ F (x ∘ σ) = 0

theorem generic_separates (hm : 2 ≤ m) (hd : m ≤ d+1) (hk : m+3 ≤ k)
    (σ : Equiv.Perm (Fin k)) (hσ : σ ≠ 1) :
    GenericSlots (Separates (d:=d) m σ) := by
  have : NeZero k := ⟨by omega⟩
  obtain ⟨r,s,t,u,i,j,_,hr,hs,_,_,he,hcr,hct,hcu,hpr,hps⟩ :=
    separator_labels hm hk σ hσ
  let A (x : Fin k → Ix d → ℂ) := bracket hd r x * bracket hd s x
  let B (x : Fin k → Ix d → ℂ) := bracket hd t x * bracket hd u x
  let D (x : Fin k → Ix d → ℂ) := A x * B (x ∘ σ) - B x * A (x ∘ σ)
  have hA : Realized (colShape d m + colShape d m) (degreeAt r + degreeAt s) A :=
    (realized_bracket hd r).mul (realized_bracket hd s)
  have hB : Realized (colShape d m + colShape d m) (degreeAt r + degreeAt s) B := by
    rw [he]
    exact (realized_bracket hd t).mul (realized_bracket hd u)
  have hD : SlotPoly D := (hA.slotPoly.mul (hB.slotPoly.perm σ)).sub
    (hB.slotPoly.mul (hA.slotPoly.perm σ))
  have hn : ∃ x, D x ≠ 0 := by
    obtain ⟨y,hy⟩ := (generic_good k d).exists_point
    let z := y ∘ collapse i j
    have h0 : A z = 0 := mul_eq_zero_of_left (bracket_repeat hd hcr y) _
    have h1 : B z ≠ 0 := mul_ne_zero (hy _ hd _ hct) (hy _ hd _ hcu)
    have h2 : A (z ∘ σ) ≠ 0 := mul_ne_zero (hy _ hd _ hpr) (hy _ hd _ hps)
    refine ⟨z,?_⟩
    rw [show D z = A z * B (z ∘ σ) - B z * A (z ∘ σ) from rfl,
      h0,zero_mul,zero_sub,neg_ne_zero]
    exact mul_ne_zero h1 h2
  have hu : GenericSlots (fun x => D x ≠ 0) := ⟨D,hD,hn,fun _ hx => hx⟩
  apply ((generic_good k d).and hu).imp
  rintro x ⟨hx,hDx⟩
  refine rotate_fill hd hx hr hs (hA.linear hB (B (x ∘ σ)) (-A (x ∘ σ))) ?_ ?_
  · convert hDx using 2
    unfold D
    ring
  · ring

def moves (k : ℕ) := (Finset.univ : Finset (Equiv.Perm (Fin k))).erase 1

def buffers (k : ℕ) := (moves k).card * (2*k)
def used (k m : ℕ) := (moves k).card * (2*m)

theorem isolate (hm : 2 ≤ m) (hd : m ≤ d+1) (hk : m+3 ≤ k) :
    ∃ (x : Fin k → Ix d → ℂ) (G : (Fin k → Ix d → ℂ) → ℂ),
      GoodPoint x ∧ Realized (buffers k • colShape d m) (fun _ => used k m) G ∧
      G x ≠ 0 ∧ ∀ σ : Equiv.Perm (Fin k), σ ≠ 1 → G (x ∘ σ) = 0 := by
  classical
  have hh (σ : ↥(moves k)) : GenericSlots (Separates (d:=d) m σ.val) :=
    generic_separates hm hd hk σ.val (mem_erase.mp σ.property).1
  obtain ⟨x,hx,h⟩ := ((generic_good k d).and (GenericSlots.all hh)).exists_point
  choose F hF hn hz using h
  let G (y : Fin k → Ix d → ℂ) := ∏ σ : ↥(moves k), F σ y
  refine ⟨x,G,hx,?_,prod_ne_zero_iff.mpr (fun σ _ => hn σ),?_⟩
  · have he := realized_product univ (fun _ => (2*k) • colShape d m)
      (fun _ _ => 2*m) F (fun σ _ => hF σ)
    have hu : (∑ _σ : ↥(moves k), fun _ : Fin k => 2*m) = fun _ => used k m := by
      funext i
      rw [Finset.sum_apply,sum_const,card_univ,Fintype.card_coe,smul_eq_mul]
      rfl
    rw [hu,sum_const,card_univ,Fintype.card_coe,← mul_smul] at he
    exact he
  · intro σ hσ
    let τ : ↥(moves k) := ⟨σ,mem_erase.mpr ⟨hσ,mem_univ _⟩⟩
    exact prod_eq_zero (mem_univ τ) (hz τ)

end
end FixedRank.Radial.Words
