import Conditioned.Cells
import Saddle.Alphabet
import Extraction.Full

/-! Permute the full homogeneous exponent vector before omitting its
first coordinate again. In particular, the permutation may move the
omitted coordinate. -/
namespace FixedRank.Conditioned
open Finset Extraction Saddle
open Concentration (Letters)
noncomputable section
variable {d g a : ℕ}

def relabelLetter (π : Equiv.Perm (Fin (d+2))) : Letters d g ≃ Letters d g :=
  ((cellEquiv d g).trans (permCell π)).trans (cellEquiv d g).symm

theorem expandLetter_relabel (π : Equiv.Perm (Fin (d+2))) (v : Letters d g) (i : Fin (d+2)) :
    expandLetter (relabelLetter π v) i = expandLetter v (π i) := by
  change expandLetter ((cellEquiv d g).symm (permCell π (cellEquiv d g v))) i = _
  rw [← power_cellEquiv, Equiv.apply_symm_apply, power_permCell, power_cellEquiv]

def relabel (π : Equiv.Perm (Fin (d+2))) : Sym (Letters d g) a ≃ Sym (Letters d g) a :=
  Sym.equivCongr (relabelLetter π)

private theorem relabel_sum (π : Equiv.Perm (Fin (d+2))) (s : Multiset (Letters d g))
    (i : Fin (d+2)) :
    ((s.map (relabelLetter π)).map expandLetter).sum i = (s.map expandLetter).sum (π i) := by
  refine Multiset.induction_on s ?_ ?_
  · simp
  · intro v t ih
    simp only [Multiset.map_cons, Multiset.sum_cons, Pi.add_apply, expandLetter_relabel, ih]

theorem fullSum_relabel (π : Equiv.Perm (Fin (d+2))) (s : Sym (Letters d g) a)
    (i : Fin (d+2)) : fullSum (relabel π s) i = fullSum s (π i) :=
  relabel_sum π s.val i

theorem mass_relabel (π : Equiv.Perm (Fin (d+2))) (s : Sym (Letters d g) a)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, x (π i) = x i) :
    Concentration.mass (basisWeight x) (relabel π s).val =
      Concentration.mass (basisWeight x) s.val := by
  rw [mass_fullSum, mass_fullSum]
  unfold mon
  refine Eq.trans ?_ (Equiv.prod_comp π (fun i => x i ^ fullSum s i))
  exact prod_congr rfl fun i _ => by rw [fullSum_relabel, hx]

end
end FixedRank.Conditioned
