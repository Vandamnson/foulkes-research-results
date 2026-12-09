import FixedRank.RankTwo

/-! Two nonzero parts in an arbitrary ambient rank. For each Weyl summand
either both fibers are empty or every slot lives on the first tail axis. -/
namespace FixedRank
open Multiset
variable {d a b : ℕ}


theorem fixes_high {n : ℕ} (σ : Equiv.Perm (Fin n))
    (h : ∀ i : Fin n, 2 ≤ i.val → i.val ≤ (σ i).val) :
    ∀ i : Fin n, 2 ≤ i.val → σ i = i := by
  suffices H : ∀ k : ℕ, ∀ i : Fin n, n - i.val = k → 2 ≤ i.val → σ i = i by
    intro i hi
    exact H _ i rfl hi
  intro k
  refine Nat.strong_induction_on k ?_
  intro k ih i hk hi
  have hle : i.val ≤ (σ i).val := h i hi
  by_contra hne
  have hlt : i.val < (σ i).val := by
    rcases Nat.lt_or_ge i.val (σ i).val with h1 | h1
    · exact h1
    · exact absurd (Fin.ext (le_antisymm h1 hle)) hne
  have hbound : (σ i).val < n := (σ i).isLt
  have hm : n - (σ i).val < k := by omega
  have h2 : 2 ≤ (σ i).val := by omega
  have hfix : σ (σ i) = σ i := ih (n - (σ i).val) hm (σ i) rfl h2
  exact hne (σ.injective hfix)

def TwoRows (l : Shape (d+1)) : Prop := ∀ i : Fin (d+2), 2 ≤ i.val → l i = 0

variable {l : Shape (d+1)} {σ : Equiv.Perm (Fin (d+2))}

def FixesTail (σ : Equiv.Perm (Fin (d+2))) : Prop :=
  ∀ i : Fin (d+2), 2 ≤ i.val → σ i = i

theorem tail_forced (hl : TwoRows l) {s : Multiset (Slot (d+1))} (hs : Shift l σ s) :
    FixesTail σ := by
  apply fixes_high
  intro i hi
  cases i using Fin.cases with
  | zero => simp at hi
  | succ i =>
    have h := hs i
    rw [hl i.succ hi] at h
    omega

private def project (v : Slot (d+1)) : Slot 1 := fun _ => v 0
private def extend (v : Slot 1) : Slot (d+1) := Fin.cons (v 0) 0

private theorem proj_ext (v : Slot 1) : project (extend (d:=d) v) = v := by
  funext i
  obtain rfl : i = 0 := Subsingleton.elim _ _
  rfl

private theorem ext_proj (v : Slot (d+1)) (h : ∀ i : Fin d, v i.succ = 0) :
    extend (project v) = v := by
  funext i
  cases i using Fin.cases with
  | zero => rfl
  | succ i => exact (h i).symm

private theorem ext_mass (v : Slot 1) : mass (extend (d:=d) v) = mass v := by
  simp [mass,extend,Fin.sum_univ_succ]

private theorem sum_eval_at {n : ℕ} (s : Multiset (Slot n)) (i : Fin n) :
    s.sum i = (s.map (fun v => v i)).sum := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons v s ih => simp [ih]

private theorem support_axis (hl : TwoRows l) {s : Multiset (Slot (d+1))}
    (hs : Shift l σ s) {v : Slot (d+1)} (hv : v ∈ s) (i : Fin d) : v i.succ = 0 := by
  have hi : 2 ≤ i.succ.succ.val := by simp [Fin.val_succ]
  have h := hs i.succ
  rw [hl _ hi, tail_forced hl hs _ hi] at h
  obtain ⟨t,rfl⟩ := exists_cons_of_mem hv
  rw [sum_cons,Pi.add_apply] at h
  omega

private def binaryShape (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2))) : Shape 1 :=
  fun _ => l (Fin.succ 0) + (σ (Fin.succ 0)).val

private def flipTwo : Equiv.Perm (Fin 2) := Equiv.swap 1 0

private theorem flip_val : (flipTwo (Fin.succ 0)).val = 0 := by decide

private def projectEquiv (a b : ℕ) (hl : TwoRows l) (hf : FixesTail σ) :
    Padded a b l σ ≃ Padded a b (binaryShape l σ) flipTwo where
  toFun x := ⟨x.val.map project, by
    refine ⟨(card_map _ _).trans x.property.1, ?_, ?_⟩
    · intro v hv
      obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
      rw [← ext_mass (d:=d), ext_proj w (support_axis hl x.property.2.2 hw)]
      exact x.property.2.1 w hw
    · intro i
      obtain rfl : i = 0 := Subsingleton.elim _ _
      rw [flip_val, sum_eval_at, map_map]
      have h := x.property.2.2 0
      rw [sum_eval_at] at h
      exact h⟩
  invFun y := ⟨y.val.map extend, by
    refine ⟨(card_map _ _).trans y.property.1, ?_, ?_⟩
    · intro v hv
      obtain ⟨w,hw,rfl⟩ := mem_map.mp hv
      rw [ext_mass]
      exact y.property.2.1 w hw
    · intro i
      cases i using Fin.cases with
      | zero =>
        have h := y.property.2.2 0
        rw [flip_val,sum_eval_at] at h
        rw [sum_eval_at,map_map]
        exact h
      | succ i =>
        have hi : 2 ≤ i.succ.succ.val := by simp [Fin.val_succ]
        rw [hl _ hi,hf _ hi,sum_eval_at,map_map]
        simp [Function.comp_def,extend]⟩
  left_inv x := by
    apply Subtype.ext
    change (x.val.map project).map extend = x.val
    rw [map_map]
    exact (map_congr rfl fun v hv => ext_proj v (support_axis hl x.property.2.2 hv)).trans
      (map_id' _)
  right_inv y := by
    apply Subtype.ext
    change (y.val.map (extend (d:=d))).map project = y.val
    rw [map_map]
    exact (map_congr rfl fun v _ => proj_ext (d:=d) v).trans (map_id' _)

theorem two_rows_config (a b : ℕ) (hl : TwoRows l) (σ : Equiv.Perm (Fin (d+2))) :
    Nat.card (Config a b l σ) = Nat.card (Config b a l σ) := by
  by_cases hf : FixesTail σ
  · have he (m n : ℕ) := (paddedEquiv m n l σ).trans
      ((projectEquiv m n hl hf).trans (paddedEquiv m n (binaryShape l σ) flipTwo).symm)
    rw [Nat.card_congr (he a b), Nat.card_congr (he b a)]
    exact binary_config_swap _ _ _ _
  · have hz (m n : ℕ) : Nat.card (Config m n l σ) = 0 := by
      by_contra hn
      obtain ⟨x⟩ := (Nat.card_pos_iff.mp (Nat.pos_of_ne_zero hn)).1
      exact hf (tail_forced hl x.property.2)
    rw [hz a b,hz b a]

theorem two_rows_coeff (a b : ℕ) (hl : TwoRows l) : coeff a b l = coeff b a l := by
  unfold coeff
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [two_rows_config a b hl σ]

end FixedRank
