import Boundary.Compare
import Quadratic.Frontier

namespace FixedRank
open Sample
variable {d : ℕ}

def Sample.Beyond (P : Sample d → Prop) (x : Sample d) : Prop :=
  P x ∧ 2*x.a + 4 ≤ mass (tail x.l) + x.s

theorem failing_beyond {P : Sample d → Prop}
    (hp : ∀ x, P x → x.Frontier ∧ 2*x.a + 3 ≤ mass (tail x.l) + x.s ∧ 2 ≤ x.s) :
    Failing P = Failing (Beyond P) := by
  funext x
  apply propext
  constructor
  · rintro ⟨hx,hne⟩
    obtain ⟨⟨had,hw⟩,ht,hu⟩ := hp x hx
    refine ⟨⟨hx,?_⟩,hne⟩
    by_contra hn
    have he : mass (tail x.l) + x.s = 2*x.a + 3 := by omega
    exact hne ((compare_iff_increment had.2.1.le x.l).mp
      (Boundary.boundary_compare had.1 had.2.1 hw had.2.2.1.1 he hu))
  · exact fun h => ⟨h.1.1,h.2⟩

end FixedRank
