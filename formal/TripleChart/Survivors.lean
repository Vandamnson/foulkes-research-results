import TripleChart.Coordinates

/-! The surviving permutations yield the labelled products in the
coefficient test, with no change of sign. -/
namespace FixedRank.TripleChart
open TripleCode Finset
noncomputable section
variable {L : ℕ} {ι : Type} [Fintype ι]

theorem reindex {σ : Equiv.Perm (Pos ι)} (hc : σ C = C)
    {π : Equiv.Perm ι} (hw : ∀ z, σ (W z) = W (π z)) (p q : ι → ℕ) (x y : ι → ℂ) (t : ℂ) :
    differences σ p q x y t =
      ∏ z, x z ^ (p ∘ π.symm) z * (y z - t) ^ (q ∘ π.symm) z := by
  rw [differences,← Equiv.prod_comp π (fun z => x z ^ (p ∘ π.symm) z * (y z - t) ^ (q ∘ π.symm) z)]
  refine prod_congr rfl fun z _ => ?_
  simp [hc,hw,coord,C,W]

theorem survivor (e : Code L) {σ : Equiv.Perm (Pos (Cells L))} (hs : Good σ) :
    ∃ p q, Matches e p q ∧ (σ = 1 → p = left ∧ q = right e) ∧
      ∀ x y t, form e (chart x y t ∘ σ) = ∏ z, x z ^ p z * (y z-t)^q z := by
  obtain ⟨π,hw⟩ := hs.free
  obtain ⟨p,q,hpq,hi,he⟩ := pair_form e hs.1
  refine ⟨p ∘ π.symm,q ∘ π.symm,⟨π.symm,?_⟩,?_,fun x y t => ?_⟩
  · rcases hpq with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
    · exact .inl ⟨rfl,rfl⟩
    · exact .inr ⟨rfl,rfl⟩
  · intro h
    have hπ : π = 1 := by
      apply Equiv.ext
      intro z
      exact Sum.inr.inj ((hw z).symm.trans (by rw [h]; rfl))
    rw [hπ,(hi h).1,(hi h).2]
    exact ⟨rfl,rfl⟩
  · rw [he,reindex hs.2 hw]

end
end FixedRank.TripleChart
