import TripleChart.Signed
import TripleChart.Survivors
import TripleChart.Motion

/-! A linear combination of fully symmetrized forms whose signed
evaluation is constant in the third anchor has all coefficients zero. -/
namespace FixedRank.TripleChart
open Finset TripleCode
noncomputable section
variable {L : ℕ}

abbrev Reorder (L : ℕ) := Equiv.Perm (Pos (Cells L))

def orbit (e : Code L) (x y : Cells L → ℂ) (t : ℂ) : ℂ :=
  ∑ σ : Reorder L, form e (chart x y t ∘ σ)

theorem orbit_test (h : 10 ≤ L) (c : Code L → ℂ)
    (hz : ∀ x y t,
      oddSum (fun Y T => ∑ e, c e * orbit e x Y T) y t =
      oddSum (fun Y T => ∑ e, c e * orbit e x Y T) y 0) :
    ∀ e, c e = 0 := by
  classical
  let S := univ.filter (Good (ι:=Cells L))
  have hex (e : Code L) (σ : Reorder L) (hs : σ ∈ S) := survivor e (mem_filter.mp hs).2
  choose! p q hpq hi he using hex
  have h1 : (1 : Reorder L) ∈ S :=
    mem_filter.mpr ⟨mem_univ _,Or.inl ⟨rfl,rfl⟩,rfl⟩
  refine separate S p q hpq ⟨1,h1,fun e => hi e 1 h1 rfl⟩ c ?_
  intro x y
  let m := Fintype.card (Cells L)
  let D (e : Code L) (σ : Reorder L) := signature (p e σ) (q e σ) x y
  have hdet (e : Code L) : Detects m (oddSum (orbit e x) y) (∑ σ ∈ S, D e σ) := by
    have hS : ∑ σ ∈ S, D e σ = ∑ σ : Reorder L, if Good σ then D e σ else 0 :=
      sum_filter _ _
    rw [hS]
    unfold orbit
    refine odd_detects (m:=m) (univ : Finset (Reorder L))
      (fun σ Y T => form e (chart x Y T ∘ σ)) y (fun σ => if Good σ then D e σ else 0) ?_
    intro σ hσ
    by_cases hg : Good σ
    · have hmem : σ ∈ S := mem_filter.mpr ⟨hσ,hg⟩
      rw [ite_eq_left hg]
      simp only [he e σ hmem]
      exact detects_signature _ _ _ _ (fun z => ((hpq e σ hmem).even_pos z).1)
        (fun z => ((hpq e σ hmem).even_pos z).2)
    · rw [ite_eq_right hg]
      exact below _ (fun Y => discarded h e hg x Y) y
  let F := fun (Y : Cells L → ℂ) (T : ℂ) => ∑ e, c e * orbit e x Y T
  have hd : Detects m (oddSum F y) (∑ e, c e * ∑ σ ∈ S, D e σ) := by
    unfold F
    refine odd_detects (m:=m) (univ : Finset (Code L)) (fun e Y T => c e * orbit e x Y T)
      y (fun e => c e * ∑ σ ∈ S, D e σ) ?_
    intro e _
    have heq : oddSum (fun Y T => c e * orbit e x Y T) y =
        fun t => c e * oddSum (orbit e x) y t := funext (odd_mul _ _ _)
    rw [heq]
    exact (hdet e).mul_left (c e)
  have hc : oddSum F y = fun _ => oddSum F y 0 := funext (hz x y)
  rw [hc] at hd
  exact hd.unique (detects_const (lt_of_le_of_lt (Nat.zero_le _) (labels_small h)) _)

end
end FixedRank.TripleChart
