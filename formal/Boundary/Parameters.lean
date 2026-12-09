import Series.Branch
import Layers.Gap

namespace FixedRank.Boundary

open Layers Finset

theorem parameters {d a b : ℕ} {l : Shape (d+2)} (ha : 3 ≤ a) (hab : a < b) (hw : b ≤ l 1)
    (hl : Antitone l) (ht : mass (tail l) + l 2 = 2*a+3) (hu : 2 ≤ l 2)
    (ho : Even (l 1 + 1)) (he : ∀ i : Fin d, Even (l i.succ.succ.succ)) :
    ∃ c j m : ℕ, active a b (l 1) c m ∧ 2 ≤ c+j ∧ c+j ≤ mass (tail l) ∧
      m*2 ≤ mass (tail l) ∧
      ∃ μ : Shape d, Antitone μ ∧ mass μ = 2*m ∧ (∀ i, Even (μ i)) ∧
        Interlaces (tail (tail l)) μ ∧ mass (tail (tail l)) = mass μ + j := by
  -- index bookkeeping
  have e1 : tail l 0 = l 1 := rfl
  have e2 : tail (tail l) 0 = l 2 := rfl
  have hmt : mass (tail l) = tail l 0 + mass (tail (tail l)) :=
    Fin.sum_univ_succ (tail l)
  have hmτ : mass (tail (tail l)) = tail (tail l) 0 + mass (tail (tail (tail l))) :=
    Fin.sum_univ_succ (tail (tail l))
  have ho' : (l 1 + 1) % 2 = 0 := Nat.even_iff.mp ho
  -- the part of τ below its first entry has even mass
  obtain ⟨r, hr⟩ : ∃ r, mass (tail (tail (tail l))) = 2 * r := by
    have he' : ∀ i : Fin d, ∃ r, l i.succ.succ.succ = 2 * r := fun i =>
      ⟨l i.succ.succ.succ / 2, by have := Nat.even_iff.mp (he i); omega⟩
    choose f hf using he'
    refine ⟨∑ i, f i, ?_⟩
    unfold mass
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => hf i
  -- τ is antitone
  have hτ : Antitone (tail (tail l)) := fun i j h =>
    hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h))
  -- μ : round every entry of τ down to an even number (only the first one moves)
  obtain ⟨μ, hμdef⟩ : ∃ μ : Shape d, ∀ k, μ k = tail (tail l) k - tail (tail l) k % 2 :=
    ⟨fun k => tail (tail l) k - tail (tail l) k % 2, fun _ => rfl⟩
  have hμa : Antitone μ := by
    intro i j h
    have := hτ h
    simp only [hμdef]
    omega
  have hμe : ∀ i, Even (μ i) := fun i => by
    rw [Nat.even_iff, hμdef]
    omega
  have hμ : mass μ = (tail (tail l) 0 - tail (tail l) 0 % 2) + mass (tail (tail (tail l))) := by
    have h0 : mass μ = μ 0 + mass (tail μ) := Fin.sum_univ_succ μ
    have h1 : mass (tail μ) = mass (tail (tail (tail l))) := by
      unfold mass
      refine Finset.sum_congr rfl fun i _ => ?_
      have h : tail (tail l) i.succ % 2 = 0 := Nat.even_iff.mp (he i)
      show μ i.succ = tail (tail l) i.succ
      rw [hμdef]
      omega
    rw [h0, h1, hμdef]
  have hint : Interlaces (tail (tail l)) μ := by
    unfold Interlaces
    refine ⟨fun i => ?_, fun i => ?_⟩
    · rw [hμdef]
      omega
    · have hle : i.castSucc ≤ i.succ := Fin.le_def.mpr (by simp)
      have h1 := hτ hle
      have h2 : tail (tail l) i.succ % 2 = 0 := Nat.even_iff.mp (he i)
      rw [hμdef]
      omega
  have hact : active a b (l 1) (l 1 + mass μ / 2 - (a+1)) (mass μ / 2) := by
    unfold active inBand
    refine ⟨?_, ?_, ?_⟩ <;> omega
  refine ⟨l 1 + mass μ / 2 - (a+1), l 2 % 2, mass μ / 2, hact, ?_, ?_, ?_,
    μ, hμa, ?_, hμe, hint, ?_⟩
  · omega
  · omega
  · omega
  · omega
  · omega

end FixedRank.Boundary

