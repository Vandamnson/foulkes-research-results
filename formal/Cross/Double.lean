import Cross.Head
import Cross.First

/-! Separate the two binary coordinates of a symmetric weight system.
The sign on the neighboring coefficient is the choice to remove a
box from the second row in the first vertical strip. -/
namespace FixedRank.Cross
open Series Thin Finset
noncomputable section
variable {d : ℕ}

def minor (F : Exponent (d+2) → ℤ) (x y : ℕ) (v : Shape d) : ℤ :=
  Series.clear (fun p => F (Fin.cons (x:ℤ) (Fin.cons (y:ℤ) p))) (shifted v)

def branch (F : Exponent (d+2) → ℤ) (x r : ℕ) (u : Shape d) : ℤ :=
  ∑ v ∈ below u, if Vertical u v then
    (-1:ℤ)^(mass u - mass v) * minor F x (r + (mass u - mass v)) v else 0

theorem head_again (F : Exponent (d+2) → ℤ) (hs : Series.Symmetric F)
    (hn : ∀ p, F p ≠ 0 → ∀ i, 0 ≤ p i) (x r : ℕ) (u : Shape d) (hu : Antitone u) :
    Series.clear (fun p => F (Fin.cons (x:ℤ) p))
      (shifted (Fin.cons r u : Shape (d+1))) = branch F x r u := by
  have he : tail (Fin.cons r u : Shape (d+1)) = u := by funext i; simp [tail]
  rw [head _ (he.symm ▸ hu) _ (restrict_symm hs _) (fun p hp i => by
    simpa using hn _ hp i.succ)]
  simp only [he,Fin.cons_zero,branch,minor,Nat.cast_add]

theorem two_heads (F : Exponent (d+2) → ℤ) (hs : Series.Symmetric F)
    (hn : ∀ p, F p ≠ 0 → ∀ i, 0 ≤ p i) (l : Shape (d+2))
    (hl : Antitone l) (hgap : l 2 < l 1) :
    Series.clear F (shifted l) =
      ∑ u ∈ below (tail (tail l)), if Vertical (tail (tail l)) u then
        (-1:ℤ)^(mass (tail (tail l)) - mass u) *
          (branch F (l 0 + (mass (tail (tail l)) - mass u)) (l 1) u -
           branch F (l 0 + (mass (tail (tail l)) - mass u) + 1) (l 1 - 1) u) else 0 := by
  have ht : Antitone (tail l) := fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)
  rw [head l ht F hs hn, split_first (tail l) ht hgap (fun t =>
    Series.clear (fun p => F (Fin.cons ((l 0:ℤ) + ↑(mass (tail l) - mass t)) p))
      (shifted t))]
  refine sum_congr rfl fun u hu => ?_
  have ha := ((mem_below _ _).mp hu).1
  have hm := Finset.sum_le_sum (s:=univ) fun i _ => ((mem_below _ _).mp hu).2 i
  change mass u ≤ mass (tail (tail l)) at hm
  have hpos : 1 ≤ tail l 0 := show 1 ≤ l 1 by omega
  have hi := mass_tail (tail l)
  have hcons (r : ℕ) : mass (Fin.cons r u : Shape (d+1)) = r + mass u := by
    rw [mass_tail,Fin.cons_zero,show tail (Fin.cons r u : Shape (d+1)) = u by
      funext i; simp [tail]]
  split
  · have he : mass (tail l) - mass (Fin.cons (tail l 0) u : Shape (d+1)) =
        mass (tail (tail l)) - mass u := by rw [hcons]; omega
    have he' : mass (tail l) - mass (Fin.cons (tail l 0 - 1) u : Shape (d+1)) =
        (mass (tail (tail l)) - mass u) + 1 := by rw [hcons]; omega
    rw [he,he',← Nat.cast_add,← Nat.cast_add,← Nat.add_assoc,
      head_again F hs hn _ _ u ha,head_again F hs hn _ _ u ha]
    rfl
  · rfl

end
end FixedRank.Cross
