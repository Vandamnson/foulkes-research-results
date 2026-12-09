import Std

/-! The sequential exhaustion in fixed-comparable.tex §11.

Only natural numbers are needed. A diagonal rate n*x < y implies x/y → 0.
A non-small ratio is witnessed by one positive integer k with y ≤ k*x.
We retain the previously chosen rates in each later extraction.
-/

namespace FixedRank

variable {X : Type}

/-- The index n records the size lower bound and all required rates. -/
def CofinalFamily (P : Nat → X → Prop) : Prop := ∀ n, ∃ x, P n x

theorem splitRate (P : Nat → X → Prop) (h : CofinalFamily P)
    (down : ∀ {n m x}, n ≤ m → P m x → P n x) (f g : X → Nat) :
    CofinalFamily (fun n x => P n x ∧ n * f x < g x) ∨
    ∃ k : Nat, 0 < k ∧ CofinalFamily (fun n x => P n x ∧ g x ≤ k * f x) := by
  classical
  apply Classical.or_iff_not_imp_left.mpr
  intro hn
  unfold CofinalFamily at hn
  obtain ⟨m, hm⟩ := Classical.not_forall.mp hn
  refine ⟨m+1, Nat.succ_pos _, ?_⟩
  intro n
  obtain ⟨x, hx⟩ := h (max m n)
  refine ⟨x, down (Nat.le_max_right _ _) hx, ?_⟩
  have hle : g x ≤ m * f x := Nat.le_of_not_gt (fun hlt =>
    hm ⟨x, down (Nat.le_max_left _ _) hx, hlt⟩)
  exact Nat.le_trans hle (Nat.mul_le_mul_right _ (Nat.le_succ _))

/-- Diagonal sequences of possible failures, in the four analytic regimes. -/
inductive Escape (P : X → Prop) (a r s : X → Nat) : Prop where
  | thin (x : Nat → X)
      (h : ∀ n, P (x n) ∧ n ≤ a (x n) ∧ n * s (x n) < a (x n))
  | bulk (k l : Nat) (hk : 0 < k) (hl : 0 < l) (x : Nat → X)
      (h : ∀ n, P (x n) ∧ n ≤ a (x n) ∧ a (x n) ≤ k * s (x n) ∧
        a (x n) ^ 2 ≤ l * r (x n))
  | unequal (k : Nat) (hk : 0 < k) (x : Nat → X)
      (h : ∀ n, P (x n) ∧ n ≤ a (x n) ∧ a (x n) ≤ k * s (x n) ∧
        n * r (x n) < a (x n) ^ 2 ∧ n * s (x n) < r (x n))
  | comparable (k l : Nat) (hk : 0 < k) (hl : 0 < l) (x : Nat → X)
      (h : ∀ n, P (x n) ∧ n ≤ a (x n) ∧ a (x n) ≤ k * s (x n) ∧
        n * r (x n) < a (x n) ^ 2 ∧ r (x n) ≤ l * s (x n))

theorem escape_of_unbounded (P : X → Prop) (a r s : X → Nat)
    (h : ∀ n, ∃ x, P x ∧ n ≤ a x) : Escape P a r s := by
  let P₀ := fun n x => P x ∧ n ≤ a x
  have d₀ : ∀ {n m x}, n ≤ m → P₀ m x → P₀ n x :=
    fun hnm hx => ⟨hx.1, Nat.le_trans hnm hx.2⟩
  rcases splitRate P₀ h d₀ s a with hs | ⟨k,hk,hk'⟩
  · obtain ⟨x,hx⟩ := Classical.axiomOfChoice hs
    exact .thin x fun n => ⟨(hx n).1.1, (hx n).1.2, (hx n).2⟩
  let P₁ := fun n x => P₀ n x ∧ a x ≤ k * s x
  have d₁ : ∀ {n m x}, n ≤ m → P₁ m x → P₁ n x :=
    fun hnm hx => ⟨d₀ hnm hx.1, hx.2⟩
  rcases splitRate P₁ hk' d₁ r (fun x => a x ^ 2) with hr | ⟨l,hl,hl'⟩
  · let P₂ := fun n x => P₁ n x ∧ n * r x < a x ^ 2
    have d₂ : ∀ {n m x}, n ≤ m → P₂ m x → P₂ n x :=
      fun hnm hx => ⟨d₁ hnm hx.1, Nat.lt_of_le_of_lt (Nat.mul_le_mul_right _ hnm) hx.2⟩
    rcases splitRate P₂ hr d₂ s r with he | ⟨l,hl,hl'⟩
    · obtain ⟨x,hx⟩ := Classical.axiomOfChoice he
      exact .unequal k hk x fun n =>
        ⟨(hx n).1.1.1.1, (hx n).1.1.1.2, (hx n).1.1.2, (hx n).1.2, (hx n).2⟩
    · obtain ⟨x,hx⟩ := Classical.axiomOfChoice hl'
      exact .comparable k l hk hl x fun n =>
        ⟨(hx n).1.1.1.1, (hx n).1.1.1.2, (hx n).1.1.2, (hx n).1.2, (hx n).2⟩
  · obtain ⟨x,hx⟩ := Classical.axiomOfChoice hl'
    exact .bulk k l hk hl x fun n =>
      ⟨(hx n).1.1.1, (hx n).1.1.2, (hx n).1.2, (hx n).2⟩

theorem bounded_iff_no_escape (P : X → Prop) (a r s : X → Nat) :
    (∃ N : Nat, ∀ x, N ≤ a x → ¬ P x) ↔ ¬ Escape P a r s := by
  constructor
  · rintro ⟨N,hN⟩ he
    cases he with
    | thin x hx | bulk _ _ _ _ x hx | unequal _ _ x hx | comparable _ _ _ _ x hx =>
      exact hN (x N) (hx N).2.1 (hx N).1
  · intro h
    apply Classical.byContradiction
    intro hn
    apply h
    apply escape_of_unbounded
    intro n
    apply Classical.byContradiction
    intro hbad
    exact hn ⟨n, fun x hnx hp => hbad ⟨x, hp, hnx⟩⟩

end FixedRank
