import Layers.Positive
import FixedRank.WideReduction

/-! A consequence for the fixed-rank quantifiers. For every thin
sequence of failures the second part is at least (2-o(1))a. -/
namespace FixedRank
open Sample
variable {d : ℕ}

def Sample.Deep (x : Sample d) := 2*x.a+3 ≤ mass (tail x.l) + x.s

theorem Sample.deep_of_bad {x : Sample d} (h : x.Bad) : x.Deep := by
  obtain ⟨⟨ha,hab,hl,_,hs⟩,hne⟩ := h
  by_contra hh
  unfold Deep s at hh
  unfold s at hs
  apply hne
  apply (compare_iff_increment hab.le x.l).mp
  exact Layers.interior_compare (by omega) hab hl.1 (by omega) (by omega)

theorem restrict_deep {P : Sample d → Prop} (hp : ∀ x, P x → x.Admissible) :
    Failing P = Failing (fun x => P x ∧ x.Deep) := by
  funext x
  apply propext
  exact ⟨fun h => ⟨⟨h.1,Sample.deep_of_bad ⟨hp _ h.1,h.2⟩⟩,h.2⟩,
    fun h => ⟨h.1.1,h.2⟩⟩

theorem Sample.deep_thin {x : Sample d} (h : x.Deep) (k : ℕ)
    (hs : (2*k)*x.belowTwo < x.a) : k * (2*x.a+3) < k*x.r + x.a := by
  have hs' : x.s ≤ x.belowTwo := slot_le_mass (tail (tail x.l)) 0
  unfold Deep at h
  rw [mass_tail (tail x.l)] at h
  change 2*x.a+3 ≤ x.r + x.belowTwo + x.s at h
  have hm := Nat.mul_le_mul_left k (show 2*x.a+3 ≤ x.r + 2*x.belowTwo by omega)
  rw [Nat.mul_add k x.r,← Nat.mul_assoc k 2,Nat.mul_comm k 2] at hm
  omega

end FixedRank
