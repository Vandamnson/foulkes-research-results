import Series.PairWeight

/-! When letter i occurs once in every supported word, raising j to i
tests the sum of two coefficients. The vanishing criterion imposes no
restriction on how often the other letters occur. -/
namespace FixedRank.Radial.Words
open Finset
variable {d : ℕ}

section
variable {α : Type*} [Fintype α] [DecidableEq α]

private theorem E_at_double (f : Space α d) (i j : Ix d) (hij : i ≠ j)
    (w : Word α d) (p q : α) (hp : w p = i) (hq : w q = j)
    (hu : ∀ r, w r = i → r = p) :
    E i j f (Function.update w q i) = f (w ∘ Equiv.swap p q) + f w := by
  have hpq : p ≠ q := by
    intro he
    exact hij (hp.symm.trans ((congrArg w he).trans hq))
  have hset : (univ.filter fun r => Function.update w q i r = i) = {p, q} := by
    ext r
    simp only [mem_filter, mem_univ, true_and, mem_insert, mem_singleton]
    by_cases hr : r = q
    · subst r
      simp
    · rw [Function.update_of_ne hr]
      refine ⟨fun h => Or.inl (hu r h), ?_⟩
      intro h
      rw [h.resolve_right hr, hp]
  rw [E_apply, ← sum_filter, hset, sum_pair hpq, Function.update_idem,
    show Function.update w q j = w from Function.update_eq_self_iff.mpr hq.symm, Equiv.comp_swap_eq_update, hp, hq]

/-- Swaps are tested on all words, including those outside the support.
Only the multiplicity of the receiving letter i must be one. -/
theorem E_zero_iff_swap (f : Space α d) (i j : Ix d) (hij : i ≠ j)
    (hi : ∀ w, f w ≠ 0 → ∃! p, w p = i) :
    E i j f = 0 ↔ ∀ (w : Word α d) (p q : α), w p = i → w q = j →
      f (w ∘ Equiv.swap p q) = -f w := by
  constructor
  · intro he w p q hp hq
    by_cases hu : ∀ r, w r = i → r = p
    · have h := congrFun he (Function.update w q i)
      rw [E_at_double f i j hij w p q hp hq hu] at h
      exact eq_neg_iff_add_eq_zero.mpr h
    · have hz : f w = 0 := by
        by_contra hn
        obtain ⟨t, _, ht⟩ := hi w hn
        exact hu (fun r hr => (ht r hr).trans (ht p hp).symm)
      have hs : f (w ∘ Equiv.swap p q) = 0 := by
        by_contra hn
        obtain ⟨t, _, ht⟩ := hi _ hn
        have hpos (r : α) (hr : w r = i) : Equiv.swap p q r = t :=
          ht _ (by change w (Equiv.swap p q (Equiv.swap p q r)) = i; rw [Equiv.swap_apply_self, hr])
        exact hu (fun r hr => (Equiv.swap p q).injective
          ((hpos r hr).trans (hpos p hp).symm))
      rw [hz, hs, neg_zero]
  · intro h
    funext u
    change E i j f u = 0
    by_cases hex : ∃ q, u q = i ∧ f (Function.update u q j) ≠ 0
    · obtain ⟨q, hq, hn⟩ := hex
      let w := Function.update u q j
      obtain ⟨p, hp, hu⟩ := hi w hn
      have hw : w q = j := Function.update_self q j u
      have he : Function.update w q i = u := by
        unfold w
        rw [Function.update_idem, Function.update_eq_self_iff]
        exact hq.symm
      have hd := E_at_double f i j hij w p q hp hw hu
      rw [he, h w p q hp hw, neg_add_cancel] at hd
      exact hd
    · rw [E_apply]
      refine sum_eq_zero fun q _ => ?_
      split
      next hq =>
        by_contra hn
        exact hex ⟨q, hq, hn⟩
      next => rfl

end

section
variable {α : Type} [Fintype α] [DecidableEq α]

theorem weight_E_zero_iff_swap (p : Exponent d) (f : (action α d).weight p)
    (i j : Ix d) (hij : i ≠ j) (hi : p i = 1) :
    E i j f.val = 0 ↔ ∀ (w : Word α d) (r s : α), w r = i → w s = j →
      f.val (w ∘ Equiv.swap r s) = -f.val w := by
  apply E_zero_iff_swap f.val i j hij
  intro w hw
  have hc : (univ.filter fun r => w r = i).card = 1 := by
    have he := word_weight_count p f w hw i
    omega
  simpa only [mem_filter, mem_univ, true_and] using card_eq_one_iff_existsUnique.mp hc

theorem column_highest_iff (f : (action α d).weight (fun _ => 1)) :
    f ∈ (action α d).highest (fun _ => 1) ↔
      ∀ i j : Ix d, i < j → ∀ (w : Word α d) (r s : α), w r = i → w s = j →
        f.val (w ∘ Equiv.swap r s) = -f.val w := by
  constructor
  · intro h i j hij
    exact (weight_E_zero_iff_swap _ f i j hij.ne rfl).mp (h i j hij)
  · intro h i j hij
    exact (weight_E_zero_iff_swap _ f i j hij.ne rfl).mpr (h i j hij)

end

variable {a b : ℕ}

theorem pack_swap_row (w : Grid a b d) (r : Fin a) (x y : Fin b) :
    pack (w ∘ Equiv.swap (r,x) (r,y)) = pack w := by
  let τ : Fin a → Equiv.Perm (Fin b) := fun t => if t = r then Equiv.swap x y else 1
  have he : Equiv.swap (r,x) (r,y) = permGrid 1 τ := by
    apply Equiv.ext
    rintro ⟨t,z⟩
    change Equiv.swap (r,x) (r,y) (t,z) =
      (t, (if t = r then Equiv.swap x y else (1 : Equiv.Perm (Fin b))) z)
    by_cases ht : t = r
    · subst t
      rw [ite_eq_left rfl]
      by_cases hx : z = x
      · subst z
        rw [Equiv.swap_apply_left, Equiv.swap_apply_left]
      by_cases hy : z = y
      · subst z
        rw [Equiv.swap_apply_right, Equiv.swap_apply_right]
      rw [Equiv.swap_apply_of_ne_of_ne (by simp [hx]) (by simp [hy]),
        Equiv.swap_apply_of_ne_of_ne hx hy]
    · rw [ite_eq_right ht]
      exact Equiv.swap_apply_of_ne_of_ne (by simp [ht]) (by simp [ht])
  rw [he]
  exact pack_perm 1 τ w

/-- Two distinct distinguished letters in one symmetric row force
the coefficient of that word to vanish. -/
theorem highest_same_row_zero (p : Exponent d) (f : (gridAction a b d).highest p)
    (w : Grid a b d) (r : Fin a) (x y : Fin b)
    (hi : p (w (r,x)) = 1) (hlt : w (r,x) < w (r,y)) :
    f.val.val.val w = 0 := by
  let g : (action (Fin a × Fin b) d).weight p :=
    ⟨f.val.val.val, fun k => congrArg Subtype.val (f.val.property k)⟩
  have hg : E (w (r,x)) (w (r,y)) g.val = 0 :=
    congrArg Subtype.val (f.property _ _ hlt)
  have hs := (weight_E_zero_iff_swap p g _ _ hlt.ne hi).mp hg w (r,x) (r,y) rfl rfl
  have he : g.val (w ∘ Equiv.swap (r,x) (r,y)) = g.val w :=
    invariant_iff.mp f.val.val.property _ _ (pack_swap_row w r x y)
  exact CharZero.neg_eq_self_iff.mp (hs.symm.trans he)

end FixedRank.Radial.Words
