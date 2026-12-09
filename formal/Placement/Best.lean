import Placement.Estimate
import Placement.StripLists
import Mathlib.Data.Finset.Max

/-! A finite menu of complete products for each profile, with one
possible slack factor. Its cardinality depends only on the rank. -/
namespace FixedRank.Placement
open Finset Errors Layers
noncomputable section
variable {d T : ℕ}

def menu (d : ℕ) := (univ : Finset Bool) ×ˢ shortLists (2*(d+1))

def testValue (p : CoreSet T d) (l : Shape (d+2)) (z : Bool × List ℕ) : ℤ :=
  if z.1 then
    evaluate p l (timesH (mass (tail (tail l)) - z.2.sum - mass (tail p.val.sum))
      (strips d z.2))
  else evaluate p l (strips d z.2)

theorem best_exists (p : CoreSet T d) (l : Shape (d+2)) :
    ∃ z ∈ menu d, ∀ w ∈ menu d, |testValue p l w| ≤ |testValue p l z| := by
  have h : (menu d).Nonempty := by
    refine ⟨(false,[]),mem_product.mpr ⟨mem_univ _,?_⟩⟩
    rw [mem_shortLists]
    simp
  exact exists_max_image _ (fun z => |testValue p l z|) h

def best (p : CoreSet T d) (l : Shape (d+2)) := Classical.choose (best_exists p l)

def peak (p : CoreSet T d) (l : Shape (d+2)) := |testValue p l (best p l)|

theorem best_mem (p : CoreSet T d) (l : Shape (d+2)) : best p l ∈ menu d :=
  (Classical.choose_spec (best_exists p l)).1

theorem tests_peak (p : CoreSet T d) (l : Shape (d+2)) : tests p l (peak p l) := by
  have h (b : Bool) (L : List ℕ) (hL : L.sum ≤ 2*(d+1)) :
      |testValue p l (b,L)| ≤ peak p l := by
    let M := L.filter (fun j => decide (0 < j))
    have hm : M.sum = L.sum := sum_filter_pos L
    have hs : strips d M = strips d L := strips_filter d L
    have hz : (b,M) ∈ menu d := by
      refine mem_product.mpr ⟨mem_univ _,?_⟩
      rw [mem_shortLists]
      refine ⟨hm.trans_le hL,?_⟩
      intro j hj
      exact of_decide_eq_true (List.mem_filter.mp hj).2
    have he : testValue p l (b,M) = testValue p l (b,L) := by
      simp only [testValue,hm,hs]
    rw [← he]
    exact (Classical.choose_spec (best_exists p l)).2 _ hz
  exact ⟨h false,h true⟩

theorem peak_bound (d : ℕ) :
    ∃ K : ℤ, 0 ≤ K ∧ ∀ (n g : ℕ) (l : Shape (d+2)), 1 ≤ g → Antitone l → l 2 ≤ g →
      |errorSum n g l| ≤ K * ∑ p ∈ relevant (2*mass (tail l)) n g l, peak p l := by
  obtain ⟨K,hK,h⟩ := uniform_error_bound d
  exact ⟨K,hK,fun n g l hg hl hu => h n g l hg hl hu (fun p => peak p l)
    (fun p _ => ⟨abs_nonneg _,tests_peak p l⟩)⟩

end
end FixedRank.Placement
