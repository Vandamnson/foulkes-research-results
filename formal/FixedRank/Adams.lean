import FixedRank.FirstHit
import FixedRank.Progression

/-!
Multiplication by h_b(X₁^m,…,X_{d+1}^m) kills a sufficiently narrow
coefficient of every alternating array supported above −d. Each slot
traces an arithmetic progression. At the first overlap we switch the
two remaining lengths, exchanging the terminal exponents.
-/
namespace FixedRank
open Finset
variable {d m : ℕ}

private def Switch (p : Exponent d) (m : ℕ) (w z : Shape d) : Prop :=
  ∃ (i j : Fin (d+1)) (k : ℕ),
    i < j ∧ p i = p j + (m : ℤ)*k ∧ k ≤ w i ∧
    (∀ (a b : Fin (d+1)) (c : ℕ), a < b → p a = p b + (m : ℤ)*c → c ≤ w a → i ≤ a) ∧
    (∀ (b : Fin (d+1)) (c : ℕ), i < b → p i = p b + (m : ℤ)*c → k ≤ c) ∧
    z i = w j + k ∧ z j + k = w i ∧ ∀ a, a ≠ i → a ≠ j → z a = w a

private theorem switch_exists (p : Exponent d) (w : Shape d) (hp : StrictAnti p)
    (hm : 0 < m) (hl : ∀ i, -(d : ℤ) ≤ p i - (m : ℤ) * w i)
    (hj : p 0 < (mass w : ℤ)) : ∃ z, Switch p m w z := by
  obtain ⟨i,j,k,hij,hp',hk,hmin,hd⟩ :=
    first_hit p w hp hm (progression_hit p w hp hm hl hj)
  refine ⟨fun a => if a = i then w j + k else if a = j then w i - k else w a,
    i,j,k,hij,hp',hk,hmin,hd,?_,?_,?_⟩
  · simp
  · simp [hij.ne',Nat.sub_add_cancel hk]
  · intro a ai aj
    simp [ai,aj]

variable {p : Exponent d} {w z y : Shape d}

private theorem Switch.symm (h : Switch p m w z) : Switch p m z w := by
  obtain ⟨i,j,k,hij,he,hk,hmin,hd,hi,hj,ho⟩ := h
  refine ⟨i,j,k,hij,he,by omega,?_,hd,hj.symm,hi.symm,fun a ai aj => (ho a ai aj).symm⟩
  intro a b c hab hcb hle
  by_contra! hlt
  rw [ho a hlt.ne (hlt.trans hij).ne] at hle
  exact hlt.not_ge (hmin a b c hab hcb hle)

private theorem Switch.unique (hp : StrictAnti p) (h : Switch p m w z) (h' : Switch p m w y) :
    z = y := by
  obtain ⟨i,j,k,hij,he,hk,hmin,hd,hi,hj,ho⟩ := h
  obtain ⟨i',j',k',hij',he',hk',hmin',hd',hi',hj',ho'⟩ := h'
  have hi0 := le_antisymm (hmin i' j' k' hij' he' hk') (hmin' i j k hij he hk)
  subst i'
  have hk0 := le_antisymm (hd j' k' hij' he') (hd' j k hij he)
  subst k'
  have hj0 := hp.injective (add_right_cancel (he.symm.trans he'))
  subst j'
  funext a
  by_cases ai : a = i
  · rw [ai,hi,hi']
  by_cases aj : a = j
  · rw [aj]; omega
  rw [ho a ai aj, ho' a ai aj]

private theorem Switch.mass_eq (h : Switch p m w z) : mass z = mass w := by
  obtain ⟨i,j,k,hij,_,_,_,_,hi,hj,ho⟩ := h
  have he (a : Fin (d+1)) : z a + (if a = j then k else 0) =
      w (Equiv.swap i j a) + (if a = i then k else 0) := by
    by_cases ai : a = i
    · subst a; simp [hij.ne,hi]
    by_cases aj : a = j
    · subst a; simp [hij.ne',hj]
    simp [ai,aj,ho a ai aj,Equiv.swap_apply_of_ne_of_ne ai aj]
  have hs := sum_congr (s₁ := univ) rfl (fun a _ => he a)
  rw [sum_add_distrib,sum_add_distrib,Equiv.sum_comp (Equiv.swap i j) w] at hs
  simpa [mass] using hs

private theorem Switch.sign (h : Switch p m w z) {F : Exponent d → ℤ} (hF : Alternating F) :
    F (fun i => p i - (m : ℤ)*z i) = -F (fun i => p i - (m : ℤ)*w i) := by
  obtain ⟨i,j,k,hij,he,_,_,_,hi,hj,ho⟩ := h
  have hh : (fun a => p a - (m : ℤ)*z a) =
      (fun a => p a - (m : ℤ)*w a) ∘ Equiv.swap i j := by
    funext a
    simp only [Function.comp_apply]
    by_cases ai : a = i
    · subst a
      rw [Equiv.swap_apply_left,hi,he,Nat.cast_add]
      rw [mul_add]; omega
    by_cases aj : a = j
    · subst a
      rw [Equiv.swap_apply_right,← hj,he,Nat.cast_add]
      rw [mul_add]; omega
    rw [ho a ai aj,Equiv.swap_apply_of_ne_of_ne ai aj]
  rw [hh,hF,Equiv.Perm.sign_swap hij.ne]
  simp

theorem adams_width_zero (p : Exponent d) (hp : StrictAnti p) {b m : ℕ}
    (hb : p 0 < (b : ℤ)) (hm : 0 < m) (F : Exponent d → ℤ) (hF : Alternating F)
    (hl : ∀ x, F x ≠ 0 → ∀ i, -(d : ℤ) ≤ x i) :
    ∑ w ∈ monomials d b, F (fun i => p i - (m : ℤ) * w i) = 0 := by
  classical
  let f := fun w : Shape d => F (fun i => p i - (m : ℤ) * w i)
  let S := (monomials d b).filter (fun w => f w ≠ 0)
  have hex (w : Shape d) (hw : w ∈ S) : ∃ z, Switch p m w z := by
    obtain ⟨hmw,hn⟩ := mem_filter.mp hw
    exact switch_exists p w hp hm (hl _ hn) (by rw [(mem_monomials w).mp hmw]; exact hb)
  choose g hg using hex
  have hneg (w) (hw : w ∈ S) : f (g w hw) = - f w := (hg w hw).sign hF
  have hmem (w) (hw : w ∈ S) : g w hw ∈ S := by
    obtain ⟨hmw,hn⟩ := mem_filter.mp hw
    refine mem_filter.mpr ⟨(mem_monomials _).mpr
      ((hg w hw).mass_eq.trans ((mem_monomials w).mp hmw)),?_⟩
    rw [hneg]
    exact neg_ne_zero.mpr hn
  change ∑ w ∈ monomials d b, f w = 0
  rw [← sum_filter_ne_zero]
  refine sum_involution g (fun w hw => by rw [hneg,add_neg_cancel]) ?_ hmem ?_
  · intro w hw hn hf
    have h := hneg w hw
    rw [hf] at h
    omega
  · intro w hw
    exact (hg _ (hmem w hw)).unique hp (hg w hw).symm

end FixedRank
