import Series.Expansion

/-! At a fixed total degree, multiplication by a complete symmetric
function selects the weights of the other factor lying below the target
coordinatewise. The two indexing monomials are complementary. -/

namespace FixedRank.Series
open Finset

theorem timesH_select {d n j : ℕ} {F : Exponent d → ℤ} (hn : Homogeneous n F)
    (p : Exponent d) (hp : ∑ i, p i = (n : ℤ) + j) :
    timesH j F p = ∑ y ∈ monomials d n,
      if ∀ i, (y i : ℤ) ≤ p i then F (fun i => y i) else 0 := by
  let S (a : ℕ) := (monomials d a).filter fun v => ∀ i, (v i : ℤ) ≤ p i
  let c (v : Shape d) : Shape d := fun i => (p i - v i).toNat
  have hc {a b : ℕ} (hab : a + b = n + j) (v : Shape d) (hv : v ∈ S a) :
      c v ∈ S b := by
    obtain ⟨hm, hle⟩ := mem_filter.mp hv
    have hmv : mass v = a := (mem_monomials v).mp hm
    have hmc : (mass (c v) : ℤ) = (∑ i, p i) - (mass v : ℤ) := by
      unfold mass
      rw [Nat.cast_sum, Nat.cast_sum, ← sum_sub_distrib]
      exact sum_congr rfl fun i _ => Int.toNat_of_nonneg (sub_nonneg.mpr (hle i))
    refine mem_filter.mpr ⟨(mem_monomials _).mpr (by omega), ?_⟩
    intro i
    have := hle i
    dsimp only [c]
    omega
  have hinv {a : ℕ} (v : Shape d) (hv : v ∈ S a) : c (c v) = v := by
    funext i
    have := (mem_filter.mp hv).2 i
    dsimp only [c]
    omega
  rw [← sum_filter]
  calc
    timesH j F p = ∑ v ∈ S j, F (fun i => p i - v i) := by
      unfold timesH
      symm
      apply sum_subset (filter_subset _ _)
      intro v hv ho
      by_contra h
      apply ho
      exact mem_filter.mpr ⟨hv, fun i => sub_nonneg.mp ((hn _ h).1 i)⟩
    _ = ∑ y ∈ S n, F (fun i => y i) := by
      refine sum_nbij' c c (hc (Nat.add_comm j n)) (hc rfl) hinv hinv ?_
      intro v hv
      apply congrArg F
      funext i
      exact (Int.toNat_of_nonneg (sub_nonneg.mpr ((mem_filter.mp hv).2 i))).symm

end FixedRank.Series
