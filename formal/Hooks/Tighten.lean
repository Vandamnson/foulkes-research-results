import Hooks.Finish
import Layers.Restriction

/-! Both exclusions apply to any subdomain of admissible comparisons. -/
namespace FixedRank
open Sample
variable {d : ℕ}

def Sample.InteriorRemoved (P : Sample d → Prop) (x : Sample d) :=
  P x ∧ x.Deep ∧ 2 ≤ x.s

theorem failing_restriction {P : Sample d → Prop} (hp : ∀ x, P x → x.Admissible) :
    Failing P = Failing (InteriorRemoved P) := by
  funext x
  apply propext
  constructor
  · rintro ⟨hx,hne⟩
    have had := hp x hx
    refine ⟨⟨hx,deep_of_bad ⟨had,hne⟩,?_⟩,hne⟩
    by_contra hs
    have hh : x.s ≤ 1 := by omega
    exact hne ((compare_iff_increment had.2.1.le x.l).mp
      (third_le_one had.2.2.1 hh).le)
  · exact fun h => ⟨h.1.1,h.2⟩

end FixedRank
