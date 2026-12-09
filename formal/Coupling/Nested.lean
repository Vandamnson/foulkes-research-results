import RareCells.Deletion
import Extraction.MixedSign
import Extraction.Factor

/-! The simplex of monomial letters of cap a is the part of the simplex
of cap b with total displayed degree at most a. The normalized cell factors
on this common alphabet agree when their parameters and phases agree. -/
namespace FixedRank.Coupling
open Finset Extraction RareCells
open Concentration (Letters)
noncomputable section
variable {a b d g n : ℕ}

/-- Degree in the displayed coordinates. The omitted first coordinate fills
the rest of the homogeneous degree. -/
def total (v : Letters d g) : ℕ := ∑ i, occ v i

def capEmbedding (hab : a ≤ b) : Letters d a ↪ Letters d b where
  toFun v := ⟨fun j => ⟨(v.val j).val, lt_of_lt_of_le (v.val j).isLt (Nat.succ_le_succ hab)⟩,
    v.property.trans hab⟩
  inj' := by
    intro v w h
    apply Subtype.ext
    funext j
    apply Fin.ext
    exact congrArg (fun t : Letters d b => (t.val j).val) h

@[simp] theorem occ_embed (hab : a ≤ b) (v : Letters d a) (j : Fin (d+1)) :
    occ (capEmbedding hab v) j = occ v j := rfl

@[simp] theorem total_embed (hab : a ≤ b) (v : Letters d a) :
    total (capEmbedding hab v) = total v := rfl

theorem mem_range_capEmbedding (hab : a ≤ b) (v : Letters d b) :
    v ∈ Set.range (capEmbedding (d := d) hab) ↔ total v ≤ a := by
  constructor
  · rintro ⟨u, rfl⟩
    exact u.property
  · intro hv
    have hj (j : Fin (d+1)) : occ v j ≤ a :=
      (single_le_sum (fun k _ => Nat.zero_le (occ v k)) (mem_univ j)).trans hv
    let u : Letters d a := ⟨fun j => ⟨occ v j, Nat.lt_succ_of_le (hj j)⟩, hv⟩
    exact ⟨u, Subtype.ext (funext fun j => Fin.ext (rfl : occ v j = occ v j))⟩

theorem old_finset (hab : a ≤ b) :
    (univ.filter fun v : Letters d b => total v ≤ a) = univ.map (capEmbedding (d := d) hab) := by
  classical
  ext v
  simp only [mem_filter, mem_univ, true_and, mem_map]
  simpa only [Set.mem_range] using (mem_range_capEmbedding hab v).symm

@[simp] theorem param_embed (hab : a ≤ b) (z : ℝ) (x : Fin (d+1) → ℝ)
    (v : Letters d a) : param z x (capEmbedding hab v) = param z x v := rfl

@[simp] theorem geomMean_embed (hab : a ≤ b) (z : ℝ) (x : Fin (d+1) → ℝ)
    (v : Letters d a) : geomMean z x (capEmbedding hab v) = geomMean z x v := rfl

theorem phase_embed (hab : a ≤ b) (θ : Fin (d+1) → ℝ) (v : Letters d a) :
    phase θ (occ (capEmbedding hab v)) = phase θ (occ v) := rfl

/-- The omitted exponent gains exactly b-a in full homogeneous coordinates. -/
theorem head_embed (hab : a ≤ b) (v : Letters d a) :
    expandLetter (capEmbedding hab v) 0 = (b-a) + expandLetter v 0 := by
  change b - total v = (b-a) + (a - total v)
  have hv : total v ≤ a := v.property
  omega

theorem phase_full_embed (hab : a ≤ b) (θ : Fin (d+2) → ℝ) (v : Letters d a) :
    phase θ (expandLetter (capEmbedding hab v)) =
      Complex.exp (Complex.I * (θ 0 : ℂ)) ^ (b-a) * phase θ (expandLetter v) := by
  unfold phase
  rw [Fin.prod_univ_succ (fun i => Complex.exp (Complex.I * (θ i : ℂ)) ^
        expandLetter (capEmbedding hab v) i),
    Fin.prod_univ_succ (fun i => Complex.exp (Complex.I * (θ i : ℂ)) ^ expandLetter v i)]
  simp only [head_embed, pow_add, mul_assoc, expandLetter_succ]
  rfl

/-- The factorization is purely a partition of the letters and is valid for
arbitrary weights in a commutative monoid. -/
theorem product_split {M : Type*} [CommMonoid M] (hab : a ≤ b) (F : Letters d b → M) :
    (∏ v, F v) = (∏ u : Letters d a, F (capEmbedding hab u)) *
      ∏ v : Letters d b with a < total v, F v := by
  classical
  simpa only [old_finset hab, prod_map, not_le] using
    (prod_filter_mul_prod_filter_not univ (fun v : Letters d b => total v ≤ a) F).symm

theorem mixedGeom_split (hab : a ≤ b) (z : ℝ) (x : Fin (d+1) → ℝ)
    (f : Letters d b → (Fin n → ℝ) → ℂ) (θ : Fin n → ℝ) :
    mixedGeom univ (geomMean z x) f θ =
      mixedGeom univ (geomMean z x) (fun u : Letters d a => f (capEmbedding hab u)) θ *
      mixedGeom (univ.filter fun v : Letters d b => a < total v) (geomMean z x) f θ :=
  product_split hab (fun v => rarePhi (geomMean z x v) (f v θ))

end
end FixedRank.Coupling
