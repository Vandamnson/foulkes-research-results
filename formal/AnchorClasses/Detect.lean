import AnchorClasses.Fibres

namespace FixedRank.AnchorClasses
open Finset Equiv BinaryBridge
noncomputable section
variable {n : ℕ} {K : Type*} [Field K]

def rep (n k : ℕ) : Slot n :=
  if k = 0 then .inl 0 else if k = 1 then .inr (.inl 0)
  else if k = 2 then .inr (.inr (.inl 0))
  else if h : k-3 < n then free ⟨k-3,h⟩ else .inl 0

theorem rep_ok {k : ℕ} (hk : k < n+3) : color (rep n k) = k := by
  unfold rep
  split_ifs <;> simp only [free,color] <;> omega

def delta (x : Slot n → K) : K :=
  ∏ i, ∏ j, if color i = color j then 1 else x i - x j

def evalAt (z : ℕ → K) (σ : Perm (Slot n)) : Slot n → K :=
  fun i => z (color (σ i))

theorem delta_ne {z : ℕ → K} (hz : Function.Injective z) :
    delta (evalAt z (1 : Perm (Slot n))) ≠ 0 := by
  refine prod_ne_zero_iff.mpr fun i _ => prod_ne_zero_iff.mpr fun j _ => ?_
  split
  · exact one_ne_zero
  · exact sub_ne_zero.mpr (hz.ne (by assumption))

theorem delta_zero (z : ℕ → K) {σ : Perm (Slot n)} (h : ¬Survives σ) :
    delta (evalAt z σ) = 0 := by
  unfold Survives at h
  push Not at h
  obtain ⟨i,j,he,hn⟩ := h
  exact prod_eq_zero (mem_univ i) (prod_eq_zero (mem_univ j) (by simp [evalAt,hn,he]))

def probe (x : Slot n → K) (e : Fin n → ℕ) : K :=
  let y := x ∘ rep n
  ∏ i : Fin n, ((y i.val - y (i.val+2)) * (y (i.val+1) - y (i.val+3))) ^ e i *
    ((y i.val - y (i.val+3)) * (y (i.val+1) - y (i.val+2))) ^ (n-1-i.val-e i)

theorem probe_live (z : ℕ → K) (e : Fin n → ℕ) {σ : Perm (Slot n)} {ρ : Perm (Fin n)}
    (h : Acts σ ρ) :
    probe (evalAt z σ) e =
    ∏ i, upper z ρ i ^ e i * lower z ρ i ^ (n-1-i.val-e i) := by
  apply prod_congr rfl
  intro i _
  have hx (k : ℕ) (hk : k < n+3) : evalAt z σ (rep n k) = z (index ρ k) := by
    rw [evalAt,h,rep_ok hk]
  simp only [Function.comp_apply,upper,lower,hx i.val (by omega),hx (i.val+1) (by omega),
    hx (i.val+2) (by omega),hx (i.val+3) (by omega)]

theorem detect [CharZero K] {z : ℕ → K} (hz : Function.Injective z)
    (F : (Slot n → K) → K)
    (h : ∀ e : Fin n → ℕ, (∀ i, e i ≤ n-1-i.val) →
      ∑ σ : Perm (Slot n), delta (evalAt z σ) * F (evalAt z σ) * probe (evalAt z σ) e = 0) :
    F (evalAt z 1) = 0 := by
  let y := fun (ρ : Perm (Fin n)) (i : Slot n) => z (index ρ (color i))
  let f := fun ρ : Perm (Fin n) => ((fibre ρ).card:K) * (delta (y ρ) * F (y ρ))
  have hm : ∀ e : Fin n → ℕ, (∀ i, e i ≤ n-1-i.val) →
      ∑ ρ, f ρ * ∏ i, upper z ρ i ^ e i * lower z ρ i ^ (n-1-i.val-e i) = 0 := by
    intro e he
    let G := fun ρ : Perm (Fin n) => (delta (y ρ) * F (y ρ)) *
      ∏ i, upper z ρ i ^ e i * lower z ρ i ^ (n-1-i.val-e i)
    have H := h e he
    rw [collect _ G (by intro σ hs; rw [delta_zero z hs,zero_mul,zero_mul])
      (by
        intro σ ρ hσ
        have hx : evalAt z σ = y ρ := funext fun i => congrArg z (hσ i)
        rw [probe_live z e hσ,hx])] at H
    simpa only [G,f,mul_assoc] using H
  have H := cleared hz hm 1
  have h1 : y 1 = evalAt z 1 := funext fun i => congrArg z (identity_index (color i))
  unfold f at H
  rw [h1] at H
  exact (mul_eq_zero.mp ((mul_eq_zero.mp H).resolve_left
    (Nat.cast_ne_zero.mpr (fibre_pos n).ne'))).resolve_left (delta_ne hz)

end
end FixedRank.AnchorClasses
