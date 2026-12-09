import ColumnGrid.Support

/-! Once position zero is fixed, every prescribed axis is forced.
The single remaining position receives the unused letter, and even
multiplicity removes the common column sign. -/
namespace FixedRank.MarkerRig
open Radial.Words ColumnGrid Finset
variable {q d M : ℕ} {hh : q+1 ≤ d+1} {j : Fin (q+1)}
variable {p : Fin (q+1) → Fin (d+1)} {w v : Word (Fin (q+1)) d}

theorem ordinary_axis (hw : wedge (Fin.castLE hh) w ≠ 0) (hw₀ : w 0 = 0)
    (hp : ∀ i, i ≠ 0 → i ≠ j → w i = 0 ∨ w i = p i)
    (i : Fin (q+1)) (hi : i ≠ 0) (hij : i ≠ j) : w i = p i :=
  (hp i hi hij).resolve_left fun he => hi (wedge_injective hw (he.trans hw₀.symm))

theorem ordinary_unique (hw : wedge (Fin.castLE hh) w ≠ 0)
    (hv : wedge (Fin.castLE hh) v ≠ 0) (hw₀ : w 0 = 0) (hv₀ : v 0 = 0)
    (hpw : ∀ i, i ≠ 0 → i ≠ j → w i = 0 ∨ w i = p i)
    (hpv : ∀ i, i ≠ 0 → i ≠ j → v i = 0 ∨ v i = p i) : w = v := by
  have he (i : Fin (q+1)) (hi : i ≠ j) : w i = v i := by
    by_cases hz : i = 0
    · subst i; exact hw₀.trans hv₀.symm
    exact (ordinary_axis hw hw₀ hpw i hz hi).trans (ordinary_axis hv hv₀ hpv i hz hi).symm
  funext i
  by_cases hi : i = j
  · subst i
    let x : Fin (q+1) := ⟨(v j).val,wedge_lt hv j⟩
    have hx : Fin.castLE hh x = v j := Fin.ext rfl
    rw [← hx]
    apply wedge_forced hw
    intro k hk
    rw [he k hk,hx]
    exact fun h => hk (wedge_injective hv h)
  exact he i hi

theorem ordinary_family (hj : j ≠ 0) (hM : 0 < M) (he : Even M)
    (w : Fin M → Word (Fin (q+1)) d)
    (hw : ∀ m, wedge (Fin.castLE hh) (w m) ≠ 0) (hw₀ : ∀ m, w m 0 = 0)
    (hp : ∀ m i, i ≠ 0 → i ≠ j → w m i = 0 ∨ w m i = p i) :
    ∃ x : Fin (d+1), x ≠ 0 ∧ (∀ m, w m j = x) ∧
      (∏ m, wedge (Fin.castLE hh) (w m)) = 1 := by
  let t : Fin M := ⟨0,hM⟩
  have hu (m : Fin M) : w m = w t :=
    ordinary_unique (hw m) (hw t) (hw₀ m) (hw₀ t) (hp m) (hp t)
  refine ⟨w t j,?_,fun m => congrFun (hu m) j,?_⟩
  · exact fun h => hj (wedge_injective (hw t) (h.trans (hw₀ t).symm))
  calc
    _ = ∏ _m : Fin M, wedge (Fin.castLE hh) (w t) :=
      prod_congr rfl fun m _ => congrArg (wedge (Fin.castLE hh)) (hu m)
    _ = 1 := by rw [prod_const,card_univ,Fintype.card_fin,wedge_even (hw t) he]

end FixedRank.MarkerRig
