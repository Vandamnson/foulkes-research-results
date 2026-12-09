import Cross.Formula
import Cross.Weak

/-! The formula extends to a tie between the second and third rows.
The extra term has equal adjacent shifted exponents and vanishes
by alternation. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section
variable {d n g : ℕ} {l : Shape (d+2)}

theorem two_heads_pos (F : Exponent (d+2) → ℤ) (hs : Series.Symmetric F)
    (hn : ∀ p, F p ≠ 0 → ∀ i, 0 ≤ p i) (l : Shape (d+2))
    (hl : Antitone l) (hgap : 1 ≤ l 1) :
    Series.clear F (shifted l) =
      ∑ u ∈ below (tail (tail l)), if Vertical (tail (tail l)) u then
        (-1:ℤ)^(mass (tail (tail l)) - mass u) *
          (branch F (l 0 + (mass (tail (tail l)) - mass u)) (l 1) u -
           branch F (l 0 + (mass (tail (tail l)) - mass u) + 1) (l 1 - 1) u) else 0 := by
  have ht : Antitone (tail l) := fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)
  have hz (t : Shape (d+1)) (he : t 0 + 1 = t 1) :
      Series.clear (fun p => F (Fin.cons ((l 0:ℤ) + ↑(mass (tail l) - mass t)) p))
        (shifted t) = 0 := by
    apply (Series.alt_clear (restrict_symm hs _)).off_regular
    intro hi
    have heq : shifted t 0 = shifted t 1 := by
      simp only [shifted,Fin.val_zero,Fin.val_one]
      omega
    exact (show (0 : Fin (d+2)) ≠ 1 by simp) (hi heq)
  rw [head l ht F hs hn, split_weak (tail l) ht hgap (fun t =>
    Series.clear (fun p => F (Fin.cons ((l 0:ℤ) + ↑(mass (tail l) - mass t)) p))
      (shifted t)) hz]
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
theorem coefficient_pos (hl : IsShape n g l) (hgap : 1 ≤ l 1) :
    coeff n g l = PowerSeries.coeff (l 1+(d+1))
      ((1-PowerSeries.X) * corrected n g (tail (tail l))) := by
  rw [coeff_eq_alternant hl, ← cleared_dominant]
  change Series.clear (Series.weights n g) (shifted l) = _
  rw [two_heads_pos _ (Series.weights_symmetric _ _ _)
    (fun p hp => (Series.weights_homogeneous _ _ _ p hp).1) l hl.1 hgap,
    corrected, both_difference _ (by omega)]
  refine sum_congr rfl fun u _ => ?_
  split_ifs with hu
  · have hm : mass l = n*g := hl.2
    have ht : mass (tail l) = l 1 + mass (tail (tail l)) := mass_tail (tail l)
    rw [mass_tail,ht] at hm
    have := mass_le_of_vertical_kernel hu
    rw [branch_eq u (by omega),branch_eq u (by omega)]
  · rfl

theorem gap_pos_row {a b : ℕ} (hl : IsShape a b l) (hgap : 1 ≤ l 1) :
    coeff b a l - coeff a b l = PowerSeries.coeff (l 1+(d+1))
      (gapSeries a b (tail (tail l))) := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [coefficient_pos hl' hgap,coefficient_pos hl hgap,gapSeries,mul_sub,map_sub]

theorem schur_gap_pos_row {a b : ℕ} {S T : Finset (Shape (d+2))} {c e : Shape (d+2) → ℤ}
    (hc : SchurExpansion a b S c) (he : SchurExpansion b a T e)
    (hl : IsShape a b l) (hgap : 1 ≤ l 1) :
    e l - c l = PowerSeries.coeff (l 1+(d+1)) (gapSeries a b (tail (tail l))) := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [← schur_extraction hc hl,← schur_extraction he hl']
  exact gap_pos_row hl hgap

end
end FixedRank.Cross
