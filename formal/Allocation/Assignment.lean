import Allocation.Size
import Allocation.Reserve
import Allocation.Degree
import Placement.Comparison

/-! Assign a nonzero profile to a product with a distinguished row.
The total charge permits a scalar degree in the leading band. -/
namespace FixedRank.Allocation
open Placement Layers Errors Finset
noncomputable section
variable {T d a b n g C : ℕ} {l : Shape (d+2)} {p : CoreSet T d}

def width (d : ℕ) := 2*(d+1)+4

def overhead (d v : ℕ) := width d * v + width d * width d

def relocated (p : CoreSet T d) (l : Shape (d+2)) (t u : Multiset (Shape (d+1))) :=
  move (width d) (extras p l (best p l)) (tags t) (tags u)

theorem low_enough (p : CoreSet T d) (l : Shape (d+2)) {u : Multiset (Shape (d+1))}
    (hu : u.card ≤ 2) :
    (extras p l (best p l)).length + (tags u).card < width d := by
  have := extras_length p l
  rw [tags,Multiset.card_map,width]
  omega

theorem relocate_spec (p : CoreSet T d) (l : Shape (d+2)) (hl : Antitone l)
    (hp : peak p l ≠ 0) {t u : Multiset (Shape (d+1))} {m : ℕ} (hm : m ≤ 2)
    (he : Erasure g m p.val t u) :
    charge (relocated p l t u) ≤ (positives t).sum 0 + overhead d (mass (tail (tail l))) ∧
    degree (relocated p l t u) = mass (tail (tail l)) ∧
    (∀ e ∈ relocated p l t u, 1 ≤ e.1 ∧ 1 ≤ e.2) ∧
    peak p l ≤ value (tagRects (relocated p l t u)) (tail (tail l)) := by
  have hk := low_enough p l (he.erased_card.trans_le hm)
  obtain ⟨hc,hd,hpos⟩ := move_properties _ _ (tags t) (tags u) hk
  have hd' := extra_degree p l hl hp
  rw [degree_tags,degree_tags] at hd
  have ht := he.tail_add
  refine ⟨?_,?_,hpos,?_⟩
  · rw [charge_tags,degree_tags] at hc
    have hle : mass (tail t.sum) ≤ mass (tail (tail l)) := by omega
    have hmul := Nat.mul_le_mul_left (width d) hle
    unfold relocated overhead
    omega
  · unfold relocated
    omega
  · have ha : Antitone (tail (tail l)) := fun _ _ h =>
      hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h))
    have htags : tags p.val = tags u + tags t := by
      rw [← he.restore, tags,Multiset.map_add,add_comm]
      rfl
    have hval : peak p l = value (singlesList (extras p l (best p l)) + tagRects (tags p.val))
        (tail (tail l)) := peak_rectangles p l hl
    rw [hval,htags]
    exact move_value _ _ _ _ hk ha

structure Assignment (a b g C : ℕ) (p : CoreSet T d) (l : Shape (d+2)) where
  m : ℕ
  t : Multiset (Shape (d+1))
  u : Multiset (Shape (d+1))
  v : Multiset (ℕ × ℕ)
  w : Multiset (ℕ × ℕ)
  j : ℕ
  N : ℕ
  small : m ≤ 2
  removed : Erasure g m p.val t u
  split : relocated p l t u = v + w
  pos : ∀ e ∈ v, 1 ≤ e.1 ∧ 1 ≤ e.2
  large : 2 ≤ j
  record : w.card ≤ 2 ∨ ∃ e, w = Multiset.replicate j e ∧ e.2 = 1
  mass_eq : degree v + j = mass (tail (tail l))
  balance : N + charge v + a = l 1
  band : active a b (l 1) (N + charge v) 1
  loss : peak p l ≤ ((mass (tail (tail l)) + 1 : ℕ) : ℤ)^2 *
    value ((1,j) ::ₘ tagRects v) (tail (tail l))
  saving : (a+2)^C * Nat.card (ScalarFiber (2-m) (scalars t).card (scalars t).sum
    (singles (2-m) (scalars t))) ≤ noOnesCount N

theorem assign (hr : p ∈ relevant T n g l) (hp : peak p l ≠ 0)
    (ha : a ≤ n) (hg : a ≤ g) (hab : a < b) (hl : Antitone l) (h₂ : 2 ≤ l 2)
    (hsep : 5*mass (tail (tail l)) + overhead d (mass (tail (tail l))) +
      buffer a (l 1) C ≤ a) : Nonempty (Assignment a b g C p l) := by
  obtain ⟨m,t,u,hm,he,hs⟩ := relevant_saving hr ha hg hab hl hsep
  obtain ⟨hc,hd,hpos,hval⟩ := relocate_spec p l hl hp hm he
  have ht : Antitone (tail (tail l)) := fun _ _ h =>
    hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h))
  have hdeg : 2 ≤ degree (relocated p l t u) :=
    hd.symm ▸ h₂.trans (show l 2 ≤ mass (tail (tail l)) from slot_le_mass (tail (tail l)) 0)
  have hu := fun e he' => (hpos e he').2
  obtain ⟨v,w,j,hw,hj,hrec,hdw,hscale⟩ :=
    reserve _ hu (reserve_ready hdeg) ht h₂
  have hsize := (card_le_degree hu).trans_eq hd
  have hvc : charge v ≤ (positives t).sum 0 + overhead d (mass (tail (tail l))) := by
    rw [hw,charge_add] at hc
    omega
  obtain ⟨N,hN,hb,hcount⟩ := hs (charge v) hvc
  have hvm : degree v + j = mass (tail (tail l)) := by
    rw [hw,degree_add,show degree w = j from hdw] at hd
    exact hd
  refine ⟨⟨m,t,u,v,w,j,N,hm,he,hw,?_,hj,hrec,hvm,hN,hb,?_,hcount⟩⟩
  · intro e hv
    exact hpos _ (by rw [hw]; exact Multiset.mem_add.mpr (Or.inl hv))
  · refine (hval.trans hscale).trans (mul_le_mul_of_nonneg_right ?_ (value_nonneg _ ht))
    exact pow_le_pow_left₀ (Nat.cast_nonneg _) (by exact_mod_cast Nat.add_le_add_right hsize 1) 2

end
end FixedRank.Allocation
