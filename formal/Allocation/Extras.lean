import Allocation.Trivial
import Allocation.Character
import Allocation.Peak

/-! Express the peak value of a profile as the Schur coefficient of a
character built from one multiset of rectangles. The slack and strip
factors become single-row rectangles `(1, j)`. -/
namespace FixedRank.Allocation
open Placement Radial.Words Series Errors Finset
noncomputable section
variable {d T : ℕ}

def singlesList (L : List ℕ) : Multiset (ℕ × ℕ) :=
  ((L.map fun j => ((1, j) : ℕ × ℕ)) : List (ℕ × ℕ))

theorem singlesList_nil : singlesList [] = 0 := rfl

theorem singlesList_cons (j : ℕ) (L : List ℕ) :
    singlesList (j :: L) = (1, j) ::ₘ singlesList L := rfl

theorem applyStrips_eq_blocks (L : List ℕ) (F : Exponent d → ℤ) :
    applyStrips L F = blocks (singlesList L) F := by
  induction L with
  | nil => rw [singlesList_nil, blocks_zero, applyStrips_nil]
  | cons j L ih =>
    show timesH j (applyStrips L F) = _
    rw [singlesList_cons, blocks_cons]
    show _ = block 1 j (blocks (singlesList L) F)
    rw [← ih, block_one_left]

theorem peak_rectangles (p : CoreSet T d) (l : Shape (d+2)) (hl : Antitone l) :
    peak p l = clear (character d (singlesList (extras p l (best p l)) +
      rectangles (tagMult (tags p.val)) (tagDegree (tags p.val))))
      (shifted (tail (tail l))) := by
  rw [peak_char p l hl, applyStrips_eq_blocks, packetChar, counts_character]
  unfold character
  rw [blocks_add]

theorem length_le_sum_of_pos : ∀ L : List ℕ, (∀ j ∈ L, 0 < j) → L.length ≤ L.sum
  | [], _ => by simp
  | j :: L, h => by
    have h1 : 0 < j := h j (List.mem_cons.mpr (Or.inl rfl))
    have h2 := length_le_sum_of_pos L fun k hk => h k (List.mem_cons.mpr (Or.inr hk))
    rw [List.length_cons, List.sum_cons]
    omega

theorem extras_length (p : CoreSet T d) (l : Shape (d+2)) :
    (extras p l (best p l)).length ≤ 2*(d+1)+1 := by
  have hm := best_mem p l
  unfold menu at hm
  rw [mem_product, mem_shortLists] at hm
  obtain ⟨_, hsum, hpos⟩ := hm
  have hlen : (best p l).2.length ≤ 2*(d+1) :=
    (length_le_sum_of_pos _ hpos).trans hsum
  unfold extras
  split
  · rw [List.length_cons]
    omega
  · omega

end
end FixedRank.Allocation
