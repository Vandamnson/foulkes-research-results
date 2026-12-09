import Saddle.MonomialCalibration
import Extraction.Weights
import RareCells.Deletion

/-! The homogeneous alphabet of the saddle and the bounded alphabet of
plethysm letters differ by the omitted first exponent. Restoring it also
identifies the two geometric parameters at a normalized first radius. -/

namespace FixedRank.Conditioned
open Concentration (Letters)
open Extraction RareCells Saddle
noncomputable section
variable {d g : ℕ}

private def toCell (v : Letters d g) : Cell (d+2) g :=
  ⟨fun i => ⟨expandLetter v i, Nat.lt_succ_of_le
      ((slot_le_mass (expandLetter v) i).trans_eq (expandLetter_mass v))⟩,
    expandLetter_mass v⟩

private def ofCell (k : Cell (d+2) g) : Letters d g :=
  ⟨fun j => k.val j.succ, by
    have hs : mass (power k) = g := k.property
    rw [mass_tail] at hs
    change mass (tail (power k)) ≤ g
    omega⟩

def cellEquiv (d g : ℕ) : Letters d g ≃ Cell (d+2) g where
  toFun := toCell
  invFun := ofCell
  left_inv v := by
    apply Subtype.ext
    funext j
    exact Fin.ext (expandLetter_succ v j)
  right_inv k := by
    have he : expandLetter (ofCell k) = power k :=
      completeSlot_tail (v := power k) (b := g) k.property
    apply Subtype.ext
    funext i
    exact Fin.ext (congrFun he i)

@[simp] theorem power_cellEquiv (v : Letters d g) :
    power (cellEquiv d g v) = expandLetter v := rfl

theorem param_cellEquiv (z : ℝ) (x : Fin (d+2) → ℝ) (hx : x 0 = 1) (v : Letters d g) :
    monomialParam z x (cellEquiv d g v) = param z (fun j => x j.succ) v := by
  unfold monomialParam param
  rw [power_cellEquiv, Fin.prod_univ_succ]
  simp only [hx, one_pow, one_mul, expandLetter_succ, occ]

theorem mean_cellEquiv (z : ℝ) (x : Fin (d+2) → ℝ) (hx : x 0 = 1) (v : Letters d g) :
    monomialMean z x (cellEquiv d g v) = geomMean z (fun j => x j.succ) v := by
  unfold monomialMean geomMean
  rw [param_cellEquiv z x hx v]

theorem param_eq_basisWeight (z : ℝ) (x : Fin (d+1) → ℝ) (v : Letters d g) :
    param z x v = z * basisWeight (Fin.cons (1 : ℝ) x : Fin (d+2) → ℝ) v := by
  unfold basisWeight mon param
  rw [Fin.prod_univ_succ (fun i : Fin (d+2) =>
    (Fin.cons (1 : ℝ) x : Fin (d+2) → ℝ) i ^ expandLetter v i)]
  simp only [Fin.cons_zero, Fin.cons_succ, one_pow, one_mul, expandLetter_succ, occ]

end
end FixedRank.Conditioned
