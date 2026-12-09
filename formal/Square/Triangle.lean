import Series.Adjoin

namespace FixedRank.Square
noncomputable section

abbrev Tri (k : ℕ) := {z : ℕ × ℕ // z.1 + z.2 ≤ k}

instance triFintype (k : ℕ) : Fintype (Tri k) := by
  let f : Tri k → Fin (k+1) × Fin (k+1) := fun z =>
    (⟨z.val.1,by have := z.property; omega⟩,⟨z.val.2,by have := z.property; omega⟩)
  have h : Function.Injective f := by
    intro x y he
    exact Subtype.ext (Prod.ext (congrArg (fun p => p.1.val) he)
      (congrArg (fun p => p.2.val) he))
  letI := Finite.of_injective f h
  exact Fintype.ofFinite _

end
end FixedRank.Square
