import Allocation.ProdBlock
import Mathlib.Data.Fintype.Option

/-! Express a product by a multiset of rectangle dimensions. This
forgets the labels used to index factors while retaining repetitions. -/
namespace FixedRank.Allocation
open Radial.Words Series Finset
noncomputable section
variable {ι : Type} [Fintype ι] {d : ℕ}

def rectangles (a b : ι → ℕ) : Multiset (ℕ × ℕ) :=
  ∑ i, ({(a i,b i)} : Multiset (ℕ × ℕ))

def unitChar (d : ℕ) : Exponent d → ℤ :=
  counts (prodWt (d:=d) (fun _ : PEmpty.{1} => 0) (fun _ => 0))

def character (d : ℕ) (u : Multiset (ℕ × ℕ)) := blocks u (unitChar d)

theorem rectangles_option (m j : ℕ) (a b : ι → ℕ) :
    rectangles (addFactor m a) (addFactor j b) = (m,j) ::ₘ rectangles a b := by
  unfold rectangles
  rw [Fintype.sum_option]
  exact Multiset.singleton_add _ _

theorem counts_character (d : ℕ) (a b : ι → ℕ) :
    counts (prodWt (d:=d) a b) = character d (rectangles a b) := by
  classical
  revert a b
  refine Fintype.induction_empty_option
    (P:=fun α _ => ∀ a b : α → ℕ,
      counts (prodWt (d:=d) a b) = character d (rectangles a b)) ?_ ?_ ?_ ι
  · intro α β _ e ih a b
    let _ := Fintype.ofEquiv β e.symm
    have he : rectangles (a ∘ e) (b ∘ e) = rectangles a b :=
      Equiv.sum_comp e (fun i => ({(a i,b i)} : Multiset (ℕ × ℕ)))
    rw [← counts_reindex e a b,ih,he]
  · intro a b
    have ha : a = fun _ => 0 := funext fun i => nomatch i
    have hb : b = fun _ => 0 := funext fun i => nomatch i
    have hz : rectangles a b = 0 := by simp [rectangles]
    rw [hz,ha,hb,character,blocks_zero]
    rfl
  · intro α _ ih a b
    have ho (f : Option α → ℕ) : f = addFactor (f none) (f ∘ some) := by
      funext i
      cases i <;> rfl
    rw [ho a,ho b,counts_addFactor,rectangles_option,ih,character,character,blocks_cons]

end
end FixedRank.Allocation
