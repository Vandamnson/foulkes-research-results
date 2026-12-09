import Square.Split
import Square.Rows
import Square.Fibers
import Square.Triangle

/-! Specialization to one fewer variable groups each quadratic row
according to whether zero, one or two letters survive. -/
namespace FixedRank.Square
noncomputable section
open FixedRank.Series Finset

abbrev Piece {k : ℕ} (d : ℕ) (z : Tri k) := Letter d z.val.2 × Rows z.val.1 d

def pieces (k d : ℕ) : SplitRows k d ≃ Σ z : Tri k, Piece d z where
  toFun x := ⟨⟨(x.val.1.card,mass x.val.2),x.property.2⟩,
    ⟨x.val.2,(mem_monomials _).mpr rfl⟩,⟨x.val.1,rfl,x.property.1⟩⟩
  invFun y := ⟨(y.2.2.val,y.2.1.val),y.2.2.property.2,by
    rw [y.2.2.property.1,(mem_monomials _).mp y.2.1.property]
    exact y.1.property⟩
  left_inv _ := rfl
  right_inv y := by
    rcases y with ⟨⟨⟨l,j⟩,hz⟩,⟨v,hv⟩,⟨s,hs,hm⟩⟩
    change s.card = l at hs
    have h : mass v = j := (mem_monomials _).mp hv
    subst l
    subst j
    rfl

theorem slice_weights (k d : ℕ) :
    slice (k*2) (d := d) (weights k 2) =
      fun p => ∑ z : Tri k, timesH z.val.2 (weights z.val.1 2) p := by
  let _ : ∀ l, Finite (Rows l d) := fun l => finite_rows l d
  let w : ∀ z : Tri k, Piece d z → Shape d := fun z =>
    plusLetter z.val.2 (rowWeight z.val.1 d)
  let e := (splitEquiv k d).trans (pieces k d)
  have hw (x : Rows k (d+1)) : (tail (rowWeight k (d+1) x) : Shape d) = w (e x).1 (e x).2 := by
    exact (splitEquiv_weight x).trans (add_comm _ _)
  rw [slice_rows, counts_sigma_equiv _ w e hw]
  funext p
  refine sum_congr rfl fun z _ => ?_
  simp only [w,letter_counts,row_counts]

theorem slice_cleared (k d : ℕ) (t : Shape d) :
    clear (slice (k*2) (weights k 2)) (shifted t) =
      ∑ z : Tri k, timesH z.val.2 (clear (weights z.val.1 2)) (shifted t) := by
  rw [slice_weights k d,clear_sum (fun z : Tri k => timesH z.val.2 (weights z.val.1 2))]
  exact sum_congr rfl fun z _ => congrFun (clear_timesH _ _) _

end
end FixedRank.Square
