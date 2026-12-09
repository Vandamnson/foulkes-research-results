import Support.Bracket
import Support.Operations

/-! A family of alternating columns on disjoint sites. The matrix
unit acts on one column at a time, so the column weights add. -/
namespace FixedRank.ColumnGrid
open Radial Radial.Words Finset
noncomputable section
variable {κ : Type} [Fintype κ] [DecidableEq κ] {h : κ → ℕ} {d : ℕ}

def bundle (f : ∀ c, Space (Fin (h c)) d) : Space (Σ c, Fin (h c)) d :=
  fun w => ∏ c, f c (fun z => w ⟨c,z⟩)

theorem bundle_word_update (f : ∀ c, Space (Fin (h c)) d)
    (w : Word (Σ c, Fin (h c)) d) (c : κ) (z : Fin (h c)) (j : Ix d) :
    bundle f (Function.update w ⟨c,z⟩ j) =
      f c (Function.update (fun t => w ⟨c,t⟩) z j) *
        ∏ k ∈ univ.erase c, f k (fun t => w ⟨k,t⟩) := by
  unfold bundle
  rw [← mul_prod_erase _ _ (mem_univ c)]
  apply congrArg₂ (· * ·)
  · apply congrArg (f c)
    funext t
    by_cases ht : t = z
    · subst t; simp
    · have hne : (⟨c,t⟩ : Σ k, Fin (h k)) ≠ ⟨c,z⟩ :=
        fun he => ht (eq_of_heq (Sigma.mk.inj he).2)
      rw [Function.update_of_ne hne,Function.update_of_ne ht]
  · refine prod_congr rfl fun k hk => ?_
    apply congrArg (f k)
    funext t
    have hne : (⟨k,t⟩ : Σ k, Fin (h k)) ≠ ⟨c,z⟩ :=
      fun he => (mem_erase.mp hk).1 (congrArg Sigma.fst he)
    exact Function.update_of_ne hne _ _

theorem bundle_update (f : ∀ c, Space (Fin (h c)) d) (c : κ)
    (g : Space (Fin (h c)) d) (w : Word (Σ c, Fin (h c)) d) :
    bundle (Function.update f c g) w =
      g (fun z => w ⟨c,z⟩) * ∏ k ∈ univ.erase c, f k (fun z => w ⟨k,z⟩) := by
  unfold bundle
  rw [← mul_prod_erase _ _ (mem_univ c),Function.update_self]
  apply congrArg (fun x => g (fun z => w ⟨c,z⟩) * x)
  refine prod_congr rfl fun k hk => ?_
  rw [Function.update_of_ne (mem_erase.mp hk).1]

theorem E_bundle (i j : Ix d) (f : ∀ c, Space (Fin (h c)) d) :
    E i j (bundle f) = ∑ c, bundle (Function.update f c (E i j (f c))) := by
  funext w
  rw [E_apply,Fintype.sum_sigma,Finset.sum_apply]
  refine sum_congr rfl fun c _ => ?_
  rw [bundle_update,E_apply,sum_mul]
  refine sum_congr rfl fun z _ => ?_
  rw [bundle_word_update]
  by_cases hz : w ⟨c,z⟩ = i <;> simp [hz]

theorem bundle_high {l : κ → Shape d} {f : ∀ c, Space (Fin (h c)) d}
    (hf : ∀ c, RawHighest (l c) (f c)) : RawHighest (∑ c, l c) (bundle f) := by
  constructor
  · intro i
    rw [E_bundle]
    funext w
    rw [Finset.sum_apply,Pi.smul_apply,smul_eq_mul,Finset.sum_apply,Nat.cast_sum,sum_mul]
    refine sum_congr rfl fun c _ => ?_
    rw [(hf c).1 i,bundle_update,Pi.smul_apply,smul_eq_mul,mul_assoc]
    exact congrArg (fun x => (l c i : ℂ) * x)
      (mul_prod_erase _ (fun k => f k (fun z => w ⟨k,z⟩)) (mem_univ c))
  · intro i j hij
    rw [E_bundle]
    apply sum_eq_zero
    intro c _
    rw [(hf c).2 i j hij]
    funext w
    rw [bundle_update,Pi.zero_apply,zero_mul,Pi.zero_apply]

def columns (hh : ∀ c, h c ≤ d+1) : Space (Σ c, Fin (h c)) d :=
  bundle (fun c => wedge (Fin.castLE (hh c)))

theorem columns_high (hh : ∀ c, h c ≤ d+1) :
    RawHighest (∑ c, colShape d (h c)) (columns hh) :=
  bundle_high (fun c => wedge_high (hh c))

end
end FixedRank.ColumnGrid
