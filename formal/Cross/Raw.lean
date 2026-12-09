import Cross.Vander
import Cross.Monomial

/-! The first coordinate of a permutation in the Weyl sum can be
replaced by the size of a subset of the remaining coordinates. -/
namespace FixedRank.Cross
open Finset
variable {n : ℕ}

theorem raw (f : (Fin (n+1) → ℕ) → ℤ) :
    (∑ σ : Equiv.Perm (Fin (n+1)), (Equiv.Perm.sign σ : ℤ) *
      f (fun i => (σ i).val)) =
    ∑ s : Finset (Fin n), (-1:ℤ)^s.card *
      ∑ τ : Equiv.Perm (Fin n), (Equiv.Perm.sign τ : ℤ) *
        f (Fin.cons s.card (fun i => (τ i).val + if i ∈ s then 0 else 1)) := by
  have h := congrArg (readExp f)
    (peel_det (letter (0 : Fin (n+1))) (fun i : Fin n => letter i.succ))
  rw [map_sum,map_sum] at h
  refine Eq.trans ?_ (h.trans ?_)
  · refine sum_congr rfl fun σ _ => ?_
    rw [read_mul,read_cons f (σ 0).val (fun i => (σ i.succ).val)]
    congr 2
    exact (Fin.cons_self_tail (fun i => (σ i).val)).symm
  · refine sum_congr rfl fun s _ => ?_
    rw [mul_sum,map_sum,mul_sum]
    refine sum_congr rfl fun τ _ => ?_
    let p := fun i : Fin n => (τ i).val + if i ∈ s then 0 else 1
    rw [mul_assoc, mul_left_comm (letter (0 : Fin (n+1)) ^ s.card),
      show (-1:Poly (n+1))^s.card = (((-1:ℤ)^s.card : ℤ) : Poly (n+1)) by
        rw [Int.cast_pow,Int.cast_neg,Int.cast_one],
      read_mul,read_mul,read_cons f s.card p]

end FixedRank.Cross
