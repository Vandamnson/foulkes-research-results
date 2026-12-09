import FixedRank.GridInvariant

/-! A highest vector vanishing on every grid containing a row of ones
also vanishes whenever one row omits the first letter. Maximize the
number of ones in such a row and use one raising equation. -/
namespace FixedRank.CapSlice
open Finset Radial Radial.Words
noncomputable section
variable {a b d : ℕ}

private theorem row_eq_card (w : Grid a b d) (i : Fin a) (j : Ix d) :
    row w i j = (univ.filter (fun c : Fin b => w (i,c) = j)).card := by
  simp only [row,hist,Multiset.count_map,eq_comm (a := j),Finset.card,Finset.filter_val]

private theorem repair (u : Grid a b (d+1)) (i : Fin a) (k c : Fin b)
    (hc : Function.update u (i,k) 1 (i,c) = 1) :
    pack (Function.update (Function.update u (i,k) 1) (i,c) (u (i,k))) = pack u := by
  let τ : Fin a → Equiv.Perm (Fin b) :=
    fun r => if r = i then Equiv.swap k c else 1
  have he : Function.update (Function.update u (i,k) 1) (i,c) (u (i,k)) =
      u ∘ permGrid (Equiv.refl _) τ := by
    funext z
    obtain ⟨r,t⟩ := z
    change _ = u (r,τ r t)
    by_cases hr : r = i
    · subst r
      rw [show τ i = Equiv.swap k c by simp [τ]]
      by_cases ht : t = c
      · subst t
        rw [Function.update_self,Equiv.swap_apply_right]
      · rw [Function.update_of_ne (by simp [ht] : (i,t) ≠ (i,c))]
        by_cases hk : t = k
        · subst t
          rw [Function.update_self,Equiv.swap_apply_left]
          rw [Function.update_of_ne (by simp [Ne.symm ht] : (i,c) ≠ (i,k))] at hc
          exact hc.symm
        · rw [Function.update_of_ne (by simp [hk] : (i,t) ≠ (i,k)),
            Equiv.swap_apply_of_ne_of_ne hk ht]
    · rw [Function.update_of_ne (by simp [hr] : (r,t) ≠ (i,c)),
        Function.update_of_ne (by simp [hr] : (r,t) ≠ (i,k))]
      simp [τ,hr]
  rw [he,pack_perm]

theorem detect (f : GridFun a b (d+1)) (hf : f ∈ invariant a b (d+1))
    (hh : ∀ i j : Ix (d+1), i < j → E i j f = 0)
    (hp : ∀ (w : Grid a b (d+1)) (i : Fin a), row w i 1 = b → f w = 0)
    (w : Grid a b (d+1)) (i : Fin a) (hi : row w i 0 = 0) : f w = 0 := by
  classical
  by_contra hw
  let ones := fun u : Grid a b (d+1) => univ.filter (fun c : Fin b => u (i,c) = 1)
  let S := univ.filter (fun u : Grid a b (d+1) => (∀ c, u (i,c) ≠ 0) ∧ f u ≠ 0)
  have hwS : w ∈ S := by
    refine mem_filter.mpr ⟨mem_univ _,?_,hw⟩
    intro c hc
    rw [row_eq_card] at hi
    exact (card_pos.mpr ⟨c,mem_filter.mpr ⟨mem_univ _,hc⟩⟩).ne' hi
  obtain ⟨u,hu,hmax⟩ := exists_max_image S (fun x => (ones x).card) ⟨w,hwS⟩
  obtain ⟨hzero,hfu⟩ := (mem_filter.mp hu).2
  obtain ⟨k,hk⟩ : ∃ k : Fin b, u (i,k) ≠ 1 := by
    by_contra! h
    exact hfu (hp u i (by rw [row_eq_card]; simp [h]))
  have hj : (1 : Ix (d+1)) < u (i,k) := by
    have h0 : (u (i,k)).val ≠ 0 := fun h => hzero k (Fin.ext h)
    have h1 : (u (i,k)).val ≠ 1 := fun h => hk (Fin.ext (by simpa using h))
    change (1 : Fin (d+1+1)).val < (u (i,k)).val
    rw [Fin.val_one]
    omega
  let v := Function.update u (i,k) 1
  have hv : v (i,k) = 1 := Function.update_self _ _ _
  have hv0 (c : Fin b) : v (i,c) ≠ 0 := by
    by_cases he : c = k
    · subst c; rw [hv]; exact one_ne_zero
    · rw [show v (i,c) = u (i,c) from Function.update_of_ne (by simp [he]) _ _]
      exact hzero c
  have hlt : (ones u).card < (ones v).card := by
    apply card_lt_card
    have sub : ones u ⊆ ones v := by
      intro c hc
      have h := (mem_filter.mp hc).2
      have hne : c ≠ k := by intro he; subst c; exact hk h
      refine mem_filter.mpr ⟨mem_univ _,?_⟩
      rw [show v (i,c) = u (i,c) from Function.update_of_ne (by simp [hne]) _ _]
      exact h
    exact (ssubset_iff_of_subset sub).mpr
      ⟨k,mem_filter.mpr ⟨mem_univ _,hv⟩,fun h => hk (mem_filter.mp h).2⟩
  have hout (r : Fin a) (hr : r ≠ i) (c : Fin b) :
      f (Function.update v (r,c) (u (i,k))) = 0 := by
    by_contra hn
    let y := Function.update v (r,c) (u (i,k))
    have hy (t : Fin b) : y (i,t) = v (i,t) :=
      Function.update_of_ne (by simp [Ne.symm hr]) _ _
    have hS : y ∈ S := mem_filter.mpr ⟨mem_univ _,fun t => by rw [hy]; exact hv0 t,hn⟩
    have he : ones y = ones v := by simp only [ones,hy]
    exact (not_le_of_gt hlt) (he ▸ hmax y hS)
  have he := congrFun (hh 1 (u (i,k)) hj) v
  rw [E_apply,Fintype.sum_prod_type,Pi.zero_apply,sum_eq_single_of_mem i (mem_univ _)] at he
  · have hsum : (∑ c : Fin b, if v (i,c) = 1 then
        f (Function.update v (i,c) (u (i,k))) else 0) = (ones v).card * f u := by
      calc
        _ = ∑ c : Fin b, if v (i,c) = 1 then f u else 0 := by
          refine sum_congr rfl fun c _ => ?_
          split
          · next hc => exact invariant_iff.mp hf _ _ (repair u i k c hc)
          · rfl
        _ = _ := by
          rw [← sum_filter (fun c => v (i,c) = 1) (fun _ => f u),sum_const,nsmul_eq_mul]
    exact (mul_ne_zero (Nat.cast_ne_zero.mpr (by omega : (ones v).card ≠ 0)) hfu)
      (hsum.symm.trans he)
  · intro r _ hr
    exact sum_eq_zero fun c _ => by simp [hout r hr c]

end
end FixedRank.CapSlice
