import FixedRank.Horizontal

namespace FixedRank

/-- Choose the earliest row admitting a hit within its budget, then the
least step to any later row. The second minimization is independent of w. -/
theorem first_hit {d m : ℕ} (p : Exponent d) (w : Shape d)
    (_hp : StrictAnti p) (_hm : 0 < m)
    (hex : ∃ (i j : Fin (d+1)) (k : ℕ),
      i < j ∧ p i = p j + (m : ℤ)*k ∧ k ≤ w i) :
    ∃ (i j : Fin (d+1)) (k : ℕ),
      i < j ∧ p i = p j + (m : ℤ)*k ∧ k ≤ w i ∧
      (∀ (a b : Fin (d+1)) (c : ℕ), a < b → p a = p b + (m : ℤ)*c → c ≤ w a → i ≤ a) ∧
      (∀ (b : Fin (d+1)) (c : ℕ), i < b → p i = p b + (m : ℤ)*c → k ≤ c) := by
  classical
  let rows := Finset.univ.filter fun i : Fin (d+1) =>
    ∃ (j : Fin (d+1)) (k : ℕ), i < j ∧ p i = p j + (m : ℤ)*k ∧ k ≤ w i
  have hrows : rows.Nonempty := by
    obtain ⟨i,hi⟩ := hex
    exact ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hi⟩⟩
  let i := rows.min' hrows
  have hi : i ∈ rows := Finset.min'_mem _ _
  obtain ⟨j₀,k₀,hij₀,he₀,hk₀⟩ := (Finset.mem_filter.mp hi).2
  have hstep : ∃ k : ℕ, ∃ j : Fin (d+1), i < j ∧ p i = p j + (m : ℤ)*k :=
    ⟨k₀,j₀,hij₀,he₀⟩
  obtain ⟨j,hij,he⟩ := Nat.find_spec hstep
  refine ⟨i,j,Nat.find hstep,hij,he,?_,?_,?_⟩
  · exact (Nat.find_min' hstep ⟨j₀,hij₀,he₀⟩).trans hk₀
  · intro a b c hab heq hc
    exact Finset.min'_le rows a (Finset.mem_filter.mpr ⟨Finset.mem_univ _,b,c,hab,heq,hc⟩)
  · intro b c hib heq
    exact Nat.find_min' hstep ⟨b,hib,heq⟩

end FixedRank
