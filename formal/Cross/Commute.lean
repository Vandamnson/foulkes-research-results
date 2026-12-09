import Cross.Subsets

/-! Two vertical removals commute when their terminal test extends
to an alternating function with the required lower support bound. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section
variable {d : ℕ}

def twice (F : ℕ → ℕ → Shape d → ℤ) (t : Shape d) : ℤ :=
  ∑ u ∈ below t, if Vertical t u then
    (-1 : ℤ)^(mass t - mass u) *
      ∑ v ∈ below u, if Vertical u v then
        (-1 : ℤ)^(mass u - mass v) * F (mass t - mass u) (mass u - mass v) v
      else 0
  else 0

theorem dec_comm (p : Exponent d) (s z : Finset (Fin (d+1))) :
    dec (dec p s) z = dec (dec p z) s := by
  funext i
  exact sub_right_comm _ _ _

theorem strip_comm (F : ℕ → ℕ → Exponent d → ℤ) (p : Exponent d) :
    strip (fun e => strip (F e)) p = strip (fun g => strip (fun e => F e g)) p := by
  unfold strip
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun s _ => sum_congr rfl fun z _ => ?_
  rw [mul_left_comm, dec_comm]

theorem strip_twice (F : ℕ → ℕ → Exponent d → ℤ)
    (ha : ∀ e g, Alternating (F e g))
    (hb : ∀ e g p, F e g p ≠ 0 → ∀ i, -(d:ℤ) ≤ p i)
    (t : Shape d) (ht : Antitone t) :
    strip (fun e => strip (F e)) (shifted t) =
      twice (fun e g v => F e g (shifted v)) t := by
  refine (vertical_sum t ht (fun e => strip (F e))
    (fun e => strip_alt (ha e)) (fun e => strip_bound (hb e))).trans ?_
  unfold twice
  refine sum_congr rfl fun u hu => ?_
  have hau := ((mem_below t u).mp hu).1
  have he : strip (F (mass t - mass u)) (shifted u) = _ :=
    vertical_sum u hau (F (mass t - mass u)) (ha _) (hb _)
  rw [he]

theorem twice_comm (F : ℕ → ℕ → Exponent d → ℤ)
    (ha : ∀ e g, Alternating (F e g))
    (hb : ∀ e g p, F e g p ≠ 0 → ∀ i, -(d:ℤ) ≤ p i)
    (t : Shape d) (ht : Antitone t) :
    twice (fun e g v => F e g (shifted v)) t =
      twice (fun e g v => F g e (shifted v)) t := by
  exact (strip_twice F ha hb t ht).symm.trans ((strip_comm F (shifted t)).trans
    (strip_twice (fun e g => F g e) (fun e g => ha g e) (fun e g => hb g e) t ht))

end
end FixedRank.Cross
