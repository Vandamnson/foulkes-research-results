import Thin.Bounds
import FixedRank.Weights

/-! Split every weight fiber using the same pool of positive rows.
The remaining rows form a binary rectangle with prescribed weight. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section
variable {n g d : ℕ}

abbrev Pool (n g d : ℕ) := {s : Multiset (Pos d g) // s.card ≤ n}

instance poolFintype (n g d : ℕ) : Fintype (Pool n g d) := Fintype.ofFinite _

abbrev rest (p : Pool n g d) (r : ℕ) :=
  {q : Sym (Fin (g+1)) (n-p.val.card) // posSum p.val 0 + binaryWeight q = r}

abbrev group (p : Pool n g d) (r : ℕ) (v : Exponent d) :=
  {_q : rest p r // ∀ i : Fin (d+1), (posSum p.val i.succ : ℤ) = v i}

private theorem complete_weight {s : Rows d g} {r : ℕ} {v : Exponent d} {x : ℤ}
    (hx : x + r + ∑ i, v i = (n : ℤ)*g) (hc : s.val.card = n)
    (h1 : s.val.sum 1 = r)
    (hl : ∀ i : Fin (d+1), (s.val.sum i.succ.succ : ℤ) = v i) :
    ∀ i, (s.val.sum i : ℤ) = (Fin.cons x (Fin.cons (r : ℤ) v) : Exponent (d+2)) i := by
  intro i
  cases i using Fin.cases with
  | zero =>
    rw [Fin.cons_zero]
    have hm := total_mass s.property
    rw [hc, mass, Fin.sum_univ_succ,
      Fin.sum_univ_succ (fun i : Fin (d+2) => s.val.sum i.succ),
      Fin.succ_zero_eq_one, h1] at hm
    have hz := congrArg (fun k : ℕ => (k : ℤ)) hm
    simp only [Nat.cast_add, Nat.cast_sum, Nat.cast_mul] at hz
    have he := sum_congr (s₁ := univ) rfl (fun i _ => hl i)
    rw [he,← add_assoc] at hz
    exact add_right_cancel (add_right_cancel (hz.trans hx.symm))
  | succ i =>
    rw [Fin.cons_succ]
    cases i using Fin.cases with
    | zero => rw [Fin.cons_zero, Fin.succ_zero_eq_one, h1]
    | succ i => rw [Fin.cons_succ]; exact hl i

def sliceEquiv (r : ℕ) (v : Exponent d) (x : ℤ)
    (hx : x + r + ∑ i, v i = (n : ℤ)*g) :
    {s : Multiset (Shape (d+2)) // s.card = n ∧ (∀ w ∈ s, mass w = g) ∧
      ∀ i, (s.sum i : ℤ) = (Fin.cons x (Fin.cons (r : ℤ) v) : Exponent (d+2)) i} ≃
      Σ p : Pool n g d, group p r v where
  toFun z := by
    let s : Rows d g := ⟨z.val, z.property.2.1⟩
    have hc := (split_card s).symm.trans z.property.1
    let p : Pool n g d := ⟨(splitEquiv d g s).1, by omega⟩
    let q : Sym (Fin (g+1)) (n-p.val.card) :=
      ⟨(splitEquiv d g s).2, by dsimp only [p]; omega⟩
    refine ⟨p, ⟨q, ?_⟩, ?_⟩
    · have h := z.property.2.2 (Fin.succ (0 : Fin (d+2)))
      rw [Fin.cons_succ, Fin.cons_zero, Fin.succ_zero_eq_one] at h
      exact (split_second s).symm.trans (Int.ofNat_inj.mp h)
    · intro i
      have h := z.property.2.2 i.succ.succ
      rw [Fin.cons_succ, Fin.cons_succ] at h
      exact (congrArg (fun k : ℕ => (k : ℤ)) (split_later s i).symm).trans h
  invFun y := by
    let s := joinRows y.1.val y.2.val.val.val
    have hc : s.val.card = n := by
      rw [show s.val.card = _ from joinRows_card _ _, y.2.val.val.property]
      exact Nat.add_sub_of_le y.1.property
    refine ⟨s.val, hc, s.property, complete_weight (s := s) hx hc ?_ ?_⟩
    · exact (joinRows_second y.1.val y.2.val.val.val).trans y.2.val.property
    · intro i
      rw [show s.val.sum i.succ.succ = _ from joinRows_later _ _ i]
      exact y.2.property i
  left_inv z := Subtype.ext (congrArg (fun s : Rows d g => s.val)
    (joinRows_split (⟨z.val, z.property.2.1⟩ : Rows d g)))
  right_inv y := by
    have ext {p p' : Pool n g d} {q : group p r v} {q' : group p' r v}
        (hp : p.val = p'.val) (hq : q.val.val.val = q'.val.val.val) :
        (⟨p,q⟩ : Σ z : Pool n g d, group z r v) = ⟨p',q'⟩ := by
      have h : p = p' := Subtype.ext hp
      subst p'
      exact congrArg (Sigma.mk p) (Subtype.ext (Subtype.ext (Sym.ext hq)))
    exact ext (congrArg Prod.fst (split_joinRows y.1.val y.2.val.val.val))
      (congrArg Prod.snd (split_joinRows y.1.val y.2.val.val.val))

theorem slice_weight (r : ℕ) (v : Exponent d) (x : ℤ)
    (hx : x + r + ∑ i, v i = (n : ℤ)*g) :
    weightCount n g (Fin.cons x (Fin.cons (r : ℤ) v) : Exponent (d+2)) =
      ∑ p : Pool n g d, Nat.card (group p r v) := by
  rw [weightCount, Nat.card_congr (sliceEquiv r v x hx), Nat.card_sigma]

end
end FixedRank.Cross
