import RareCells.Restore

/-! For each rare coordinate j, the parameter sum of singleton cells is
x_j times the same sum over cells free of rare coordinates. The latter
uses the strict total degree cutoff because restoring j consumes one unit. -/
namespace FixedRank.RareCells
open Finset
open Concentration (Letters)
noncomputable section
variable {d : ℕ}

def singleIndex (g : ℕ) (R : Finset (Fin (d+1))) (j : Fin (d+1)) : Finset (Letters d g) :=
  univ.filter fun v => rareDegree R v = 1 ∧ 0 < occ v j

def baseIndex (g : ℕ) (R : Finset (Fin (d+1))) : Finset (Letters d g) :=
  univ.filter fun v => rareDegree R v = 0 ∧ (∑ i, occ v i) < g

def baseMass (g : ℕ) (z : ℝ) (x : Fin (d+1) → ℝ) (R : Finset (Fin (d+1))) : ℝ :=
  ∑ v ∈ baseIndex g R, param z x v

theorem single_mass (g : ℕ) (z : ℝ) (x : Fin (d+1) → ℝ) (R : Finset (Fin (d+1)))
    {j : Fin (d+1)} (hj : j ∈ R) :
    (∑ v : Letters d g with rareDegree R v = 1 ∧ 0 < occ v j, param z x v) =
    x j * ∑ b : Letters d g with rareDegree R b = 0 ∧ (∑ i, occ b i) < g, param z x b := by
  rw [mul_sum]
  refine sum_bij (fun v _ => drop j v) ?_ ?_ ?_ ?_
  · intro v hv
    obtain ⟨hdeg, hpos⟩ := (mem_filter.mp hv).2
    have hd := rareDegree_drop hj hpos
    exact mem_filter.mpr ⟨mem_univ _, by omega, total_drop_lt hpos⟩
  · intro v hv w hw he
    exact drop_inj (mem_filter.mp hv).2.2 (mem_filter.mp hw).2.2 he
  · intro b hb
    obtain ⟨hdeg, ht⟩ := (mem_filter.mp hb).2
    have hd := rareDegree_restore hj (v := b) ht
    rw [hdeg] at hd
    exact ⟨restore j b, mem_filter.mpr ⟨mem_univ _, hd, occ_restore_pos j b ht⟩, drop_restore j ht⟩
  · intro v hv
    exact param_drop z x (mem_filter.mp hv).2.2

theorem single_mass_eq_base (g : ℕ) (z : ℝ) (x : Fin (d+1) → ℝ)
    (R : Finset (Fin (d+1))) {j : Fin (d+1)} (hj : j ∈ R) :
    (∑ v ∈ singleIndex g R j, param z x v) = x j * baseMass g z x R :=
  single_mass g z x R hj

end
end FixedRank.RareCells
