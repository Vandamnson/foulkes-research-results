import DegreePad.Degrees
import AnchorClasses.Words

namespace FixedRank.DegreePad
open AnchorClasses BinaryBridge Finset
noncomputable section
variable {n B : ℕ} {K : Type*} [Field K]

def pad (E : List (Slot n × Slot n)) (x : Slot n → K) : K :=
  (E.map fun e => x e.1 - x e.2).prod

theorem pad_ne (E : List (Slot n × Slot n)) (hE : ∀ e ∈ E, color e.1 ≠ color e.2)
    (z : ℕ → K) (hz : Function.Injective z) : pad E (evalAt z 1) ≠ 0 := by
  induction E with
  | nil => simp [pad]
  | cons e E ih =>
    have hn := sub_ne_zero.mpr (hz.ne (hE e List.mem_cons_self))
    exact mul_ne_zero hn (ih fun e' he' => hE e' (List.mem_cons_of_mem _ he'))

structure Fills (B : ℕ) (E : List (Slot n × Slot n)) : Prop where
  total : E.length + (maskSize n + probeSize n) = 6*B + 4*n*(n+12)
  valid : ∀ e ∈ E, color e.1 ≠ color e.2
  degrees : ∀ i, (E.map Prod.fst).count i + (E.map Prod.snd).count i +
    (maskDeg i + probeDeg i) = base B i

theorem fill (hB : 36*(n+12) ≤ B) : ∃ E : List (Slot n × Slot n), Fills B E := by
  obtain ⟨E,hE,hc,hp⟩ := pad_exists (fun i : Slot n => maskDeg i + probeDeg i)
    (T:=maskSize n + probeSize n)
    (by rw [sum_add_distrib,sum_mask,sum_probe,Nat.mul_add])
    (by intro i; have := mask_le i; have := probe_le i; omega) hB
  exact ⟨E,hE,hc,hp⟩

variable {V : Type*} [CharZero K] [AddCommGroup V] [Module K V] [Module.Finite K V]
  {h d r : ℕ}

theorem filled_bound (hd : 0 < d) (hr : 2*r ≤ (h+4)*d) (hB : 36*(h+4+12) ≤ B)
    (L : (Slot (h+4) → K) → V →ₗ[K] K)
    (hV : ∀ A : List (Slot (h+4) × Slot (h+4)), Fills B A →
      ∀ (p : Path d (h+4) r) E U, Edges d 0 p.val.val [] E U →
      ∀ e : Tests (h+4), ∃ v : V, ∀ x, L x v = joint (pad A) E (fun i => e i) x) :
    Nat.card (Word d h (min r (h*d/2))) ≤
      (h+1) * ((h+4).factorial * Module.finrank K V) := by
  obtain ⟨A,hA⟩ := fill hB
  exact ordered_bound hd hr (pad A) (pad_ne A hA.valid) L (hV A hA)

end
end FixedRank.DegreePad
