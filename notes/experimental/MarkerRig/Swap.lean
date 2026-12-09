import ColumnGrid.Support

/-! In a nonzero marked column the exceptional letter at position
zero forces a single transposition of the reference permutation. -/
namespace FixedRank.MarkerRig

open Radial.Words ColumnGrid Finset

variable {h d : ℕ} {hh : h+1 ≤ d+1} {p : Equiv.Perm (Fin (h+1))}
  {j : Fin (h+1)} {w : Word (Fin (h+1)) d}

theorem swap_word (hp : p 0 = 0) (hj : 0 ≠ j)
    (hw : wedge (Fin.castLE hh) w ≠ 0) (h0 : w 0 = Fin.castLE hh j)
    (hr : ∀ i, i ≠ 0 → w i = 0 ∨ w i = Fin.castLE hh (p i)) :
    w = Fin.castLE hh ∘ (Equiv.swap 0 j * p : Equiv.Perm (Fin (h+1))) := by
  funext i
  change w i = Fin.castLE hh (Equiv.swap 0 j (p i))
  by_cases hi : i = 0
  · rw [hi, hp, Equiv.swap_apply_left, h0]
  have hpi : p i ≠ 0 := fun he => hi (p.injective (he.trans hp.symm))
  by_cases hij : p i = j
  · rw [hij, Equiv.swap_apply_right]
    rcases hr i hi with he | he
    · exact he
    · rw [hij, ← h0] at he
      exact (hi (wedge_injective hw he)).elim
  rw [Equiv.swap_apply_of_ne_of_ne hpi hij]
  apply wedge_forced hw (p i) i
  intro k hki he
  by_cases hk : k = 0
  · rw [hk, h0] at he
    exact hij (Fin.castLE_injective hh he.symm)
  rcases hr k hk with hz | hz
  · have hc : Fin.castLE hh 0 = 0 := rfl
    exact hpi (Fin.castLE_injective hh (he.symm.trans (hz.trans hc.symm)))
  · exact hki (p.injective (Fin.castLE_injective hh (hz.symm.trans he)))

theorem swap_wedge (hp : p 0 = 0) (hj : 0 ≠ j)
    (hw : wedge (Fin.castLE hh) w ≠ 0) (h0 : w 0 = Fin.castLE hh j)
    (hr : ∀ i, i ≠ 0 → w i = 0 ∨ w i = Fin.castLE hh (p i)) :
    wedge (Fin.castLE hh) w = -((Equiv.Perm.sign p : ℤ) : ℂ) := by
  rw [swap_word hp hj hw h0 hr, wedge_perm, Equiv.Perm.sign_mul,
    Equiv.Perm.sign_swap hj, Units.val_mul]
  simp

theorem swap_product {M : ℕ} (hM : Even M) (hp : p 0 = 0)
    (j : Fin M → Fin (h+1)) (w : Fin M → Word (Fin (h+1)) d)
    (hj : ∀ m, 0 ≠ j m) (hw : ∀ m, wedge (Fin.castLE hh) (w m) ≠ 0)
    (h0 : ∀ m, w m 0 = Fin.castLE hh (j m))
    (hr : ∀ m i, i ≠ 0 → w m i = 0 ∨ w m i = Fin.castLE hh (p i)) :
    ∏ m, wedge (Fin.castLE hh) (w m) = 1 := by
  calc
    _ = ∏ _m : Fin M, -((Equiv.Perm.sign p : ℤ) : ℂ) :=
      prod_congr rfl fun m _ => swap_wedge hp (hj m) (hw m) (h0 m) (hr m)
    _ = 1 := by
      rw [prod_const, card_univ, Fintype.card_fin, hM.neg_pow, ← wedge_perm hh p]
      exact wedge_even ((wedge_iff hh _).mpr ⟨p, rfl⟩) hM

end FixedRank.MarkerRig
