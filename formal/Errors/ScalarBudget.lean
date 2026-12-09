import Errors.ScalarDrop

/-! Size bounds for the scalar partitions left by the three error terms. -/
namespace FixedRank.Errors

variable {a n g r v u k t p M N X Y D e : ℕ}

/-- Many slots allow a shift by two on each scalar part. -/
theorem many_budget (hn : a ≤ n) (hk : k = t + p) (hp : p ≤ v)
    (hM : M = N + X + Y) (hu : u ≤ v) (hN : 2*t ≤ N)
    (hc : M + 2*n ≤ r + v + 2*k + 2*u) :
    N - 2*t + X + 2*a ≤ r + 5*v := by
  omega

/-- A charged oversized part removes head mass D and at most one scalar slot. -/
theorem one_budget (hn : a ≤ n) (hg : a ≤ g) (hk : k = t + p) (hp : p ≤ v)
    (hM : M = N + X + Y) (he : e ≤ 1) (hD : D + (t-e) ≤ N + X)
    (hc : M + n + 1 ≤ r + v + k) (ho : g + 1 ≤ D + Y) :
    N + X - D - (t-e) + 2*a ≤ r + 2*v + 1 := by
  omega

/-- Two oversized parts already account for the entire required loss. -/
theorem two_budget (hg : a ≤ g) (hM : M = N + X + Y) (hm : M = r + v)
    (ho : 2*(g+1) ≤ D + Y) (hD : D ≤ N + X) :
    N + X - D + 2*a ≤ r + v := by
  omega

variable {s : Multiset ℕ} {x h : ℕ}

/-- Here s and x are the surviving scalar multiset and nonscalar head mass. -/
theorem residual_account (hs : ∀ i ∈ s, h ≤ i) (hm : s.sum + x + D = N + X) :
    (residual h s).sum + singles h s + x = N + X - D - h*s.card := by
  have := residual_sum hs
  omega

/-- The many-slot bound still includes all the transverse mass. -/
theorem many_residual (hs : ∀ i ∈ s, 2 ≤ i) (hn : a ≤ n)
    (hk : k ≤ s.card + v) (hM : M = s.sum + x + Y) (hu : u ≤ v)
    (hc : M + 2*n ≤ r + v + 2*k + 2*u) :
    (residual 2 s).sum + singles 2 s + x + 2*a + Y ≤ r + 5*v := by
  have := residual_sum hs
  omega

/-- Allow one more slot than the surviving scalar and transverse slots. -/
theorem one_residual (hs : ∀ i ∈ s, 1 ≤ i) (hn : a ≤ n) (hg : a ≤ g)
    (hk : k ≤ s.card + 1 + v) (hM : M = s.sum + x + D + Y)
    (hc : M + n + 1 ≤ r + v + k) (ho : g + 1 ≤ D + Y) :
    (residual 1 s).sum + singles 1 s + x + 2*a + 1 ≤ r + 2*v := by
  have hsum := residual_sum hs
  rw [one_mul] at hsum
  omega

/-- No shift is needed after two oversized parts have been removed. -/
theorem two_residual (hg : a ≤ g) (hm : s.sum + x + D + Y = r + v)
    (ho : 2*(g+1) ≤ D + Y) :
    (residual 0 s).sum + singles 0 s + x + 2*a + 2 ≤ r + v := by
  have hsum := residual_sum (h := 0) (s := s) (fun i _ => Nat.zero_le i)
  rw [zero_mul] at hsum
  omega

end FixedRank.Errors
