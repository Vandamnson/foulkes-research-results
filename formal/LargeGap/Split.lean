import Packets.Transfer
import Mathlib.Data.Finset.Max

/-! Extract a positive-row core of prescribed size in the large-ratio
regime. The reserved tall columns occur in a multiple of J, so the fill
height divides the remaining area even if it is itself tall. -/
namespace FixedRank.Universal
open Finset Packets

variable {n a b J K : ℕ}

private theorem reserve (hn : 3 ≤ n) (hJ : 0 < J) (hK : 0 < K)
    (ha : 4*n*K*J ≤ a^2) :
    ∃ Q : ℕ, J ∣ Q ∧ a^2 ≤ 4*n*K*Q ∧ 2*n*K*Q ≤ a^2 := by
  let L := 4*n*K*J
  have hL : 0 < L := by
    unfold L
    exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) (by omega)) hK) hJ
  let t := a^2 / L + 1
  refine ⟨J*t, ⟨t, rfl⟩, ?_⟩
  have ht : L*t = L*(a^2 / L) + L := by unfold t; ring
  have hm := Nat.mod_add_div (a^2) L
  have hr := Nat.mod_lt (a^2) hL
  change L ≤ a^2 at ha
  have hlo : a^2 ≤ L*t := by omega
  have hhi : L*t ≤ 2*a^2 := by omega
  constructor
  · rw [← Nat.mul_assoc]
    exact hlo
  · have he : L*t = 2*(2*n*K*(J*t)) := by unfold L; ring
    omega

private theorem one_height (p : Fin n) (z : ℕ) :
    (∑ i : Fin n, (i.val+1) * (if i = p then z else 0)) = (p.val+1)*z := by
  rw [sum_eq_single_of_mem p (mem_univ p)]
  · simp
  · intro i _ hi
    simp [hi]

private theorem row_ge {D : Fin n → ℕ} {i m : Fin n} (hi : i ≤ m) :
    D m ≤ ofColumns D i :=
  single_le_sum (f := D) (fun _ _ => Nat.zero_le _) (mem_Ici.mpr hi)

theorem split_shape (hn : 3 ≤ n) (hJ : 0 < J) (hK : 0 < K)
    (hdiv : ∀ i : Fin n, i.val + 1 ∣ J)
    (ha : 4*n*K*J ≤ a^2) (hb : 2*n*n*J*a ≤ b)
    (l : Fin n → ℕ) (hl : Antitone l) (ht : (∑ i, l i) = b*a)
    (h3 : a^2 ≤ K*l ⟨2, by omega⟩) :
    ∃ (m : Fin n) (μ ν : Fin n → ℕ), 2 ≤ m.val ∧ Antitone μ ∧ Antitone ν ∧
      μ + ν = l ∧ (∑ i, μ i) = J*a*a ∧ (∑ i, ν i) = (b-J*a)*a ∧
      (∀ i, m < i → μ i = 0) ∧ (∀ i, i ≤ m → a^2 ≤ 4*n*K*μ i) ∧
      a^2 ≤ 4*n*K*ν ⟨1, by omega⟩ := by
  let j : Fin n := ⟨2, by omega⟩
  let D := columns l
  have hn' : 0 < n := by omega
  have hD : ofColumns D = l := ofColumns_columns hl
  obtain ⟨p, _, hp⟩ := exists_max_image univ D ⟨j, mem_univ _⟩
  have hpbig : 2*(J*a*a) ≤ D p := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos hn' hn')
    calc
      (n*n) * (2*(J*a*a)) = (2*n*n*J*a)*a := by ring
      _ ≤ b*a := Nat.mul_le_mul_right a hb
      _ = ∑ i : Fin n, (i.val+1)*D i := ((columns_mass hl).trans ht).symm
      _ ≤ ∑ _ : Fin n, n*D p := sum_le_sum fun i _ =>
        Nat.mul_le_mul (show i.val+1 ≤ n from i.isLt) (hp i (mem_univ _))
      _ = (n*n)*D p := by
        rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul, Nat.mul_assoc]
  obtain ⟨r, hr, hmax⟩ := exists_max_image (Ici j) D ⟨j, mem_Ici.mpr le_rfl⟩
  have hrbig : a^2 ≤ K*(n*D r) := by
    apply h3.trans
    apply Nat.mul_le_mul_left
    change l j ≤ n*D r
    calc
      l j = ∑ i ∈ Ici j, D i := (congrFun hD j).symm
      _ ≤ ∑ _ ∈ Ici j, D r := sum_le_sum hmax
      _ ≤ n*D r := by
        rw [sum_const, smul_eq_mul]
        apply Nat.mul_le_mul_right
        simpa only [Fintype.card_fin] using card_le_univ (Ici j)
  obtain ⟨Q, hQdiv, hQlo, hQhi⟩ := reserve hn hJ hK ha
  have hJarea : a^2 ≤ J*a*a := by
    rw [Nat.mul_assoc, ← sq]
    exact Nat.le_mul_of_pos_left _ hJ
  have htwo : 2*Q ≤ J*a*a := by
    apply le_trans _ (hQhi.trans hJarea)
    exact Nat.mul_le_mul_right Q ((Nat.le_mul_of_pos_right 2 hn').trans
      (Nat.le_mul_of_pos_right _ hK))
  have htwoR : 2*Q ≤ D r := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos hK hn')
    calc
      K*n*(2*Q) = 2*n*K*Q := by ring
      _ ≤ K*(n*D r) := hQhi.trans hrbig
      _ = K*n*D r := (Nat.mul_assoc K n (D r)).symm
  let m := max p r
  have hpm : p ≤ m := le_max_left _ _
  have hm : 2 ≤ m.val := by
    have h : j ≤ m := (mem_Ici.mp hr).trans (le_max_right _ _)
    exact h
  have htwoM : 2*Q ≤ D m := by
    rcases le_total p r with h | h
    · simpa only [m, max_eq_right h] using htwoR
    · rw [show m = p from max_eq_left h]
      omega
  have hfit : (m.val+1)*Q ≤ J*a*a := by
    have hle : n ≤ 2*n*K :=
      (Nat.le_mul_of_pos_left n (by decide : 0 < 2)).trans (Nat.le_mul_of_pos_right _ hK)
    exact (Nat.mul_le_mul_right Q (le_trans (show m.val+1 ≤ n from m.isLt) hle)).trans (hQhi.trans hJarea)
  obtain ⟨R, hR⟩ : p.val+1 ∣ J*a*a - (m.val+1)*Q :=
    Nat.dvd_sub (((hdiv p).mul_right a).mul_right a)
      (((hdiv p).trans hQdiv).mul_left (m.val+1))
  have harea : (m.val+1)*Q + (p.val+1)*R = J*a*a := by
    rw [← hR, Nat.add_sub_of_le hfit]
  have hRle : R ≤ J*a*a := by
    have h : R ≤ (p.val+1)*R := Nat.le_mul_of_pos_left R (Nat.succ_pos p.val)
    exact h.trans ((Nat.le_add_left _ _).trans_eq harea)
  let C := fun i : Fin n => (if i = m then Q else 0) + (if i = p then R else 0)
  have hbound (i : Fin n) : C i + (if i = m then Q else 0) ≤ D i := by
    by_cases hip : i = p
    · subst i
      by_cases he : p = m
      · simp only [C, ite_eq_left he, ite_true]
        omega
      · simp only [C, ite_eq_right he, ite_true]
        omega
    · by_cases him : i = m
      · subst i
        simp only [C, ite_true, ite_eq_right hip]
        omega
      · simp [C, hip, him]
  let E := fun i => D i - C i
  have hsum (i : Fin n) : C i + E i = D i :=
    Nat.add_sub_of_le ((Nat.le_add_right _ _).trans (hbound i))
  have hrow : ofColumns C + ofColumns E = l := by
    refine Eq.trans ?_ hD
    funext i
    simp only [Pi.add_apply, ofColumns, ← sum_add_distrib, hsum]
  have hmass : (∑ i, ofColumns C i) = J*a*a := by
    rw [ofColumns_mass]
    simp only [C, Nat.mul_add, sum_add_distrib, one_height, harea]
  refine ⟨m, ofColumns C, ofColumns E, hm, ofColumns_anti _, ofColumns_anti _,
    hrow, hmass, ?_, ?_, ?_, ?_⟩
  · have he := congrArg (fun f : Fin n → ℕ => ∑ i, f i) hrow
    simp only [Pi.add_apply, sum_add_distrib, hmass, ht] at he
    rw [Nat.sub_mul]
    omega
  · intro i hi
    apply sum_eq_zero
    intro z hz
    have hmz := hi.trans_le (mem_Ici.mp hz)
    have hpz := hpm.trans_lt hmz
    simp [C, hmz.ne', hpz.ne']
  · intro i hi
    have hc : Q ≤ C m := by
      unfold C
      rw [ite_eq_left rfl]
      exact Nat.le_add_right _ _
    exact hQlo.trans (Nat.mul_le_mul_left _ (hc.trans (row_ge hi)))
  · have hb' := hbound m
    rw [ite_eq_left rfl] at hb'
    have he : Q ≤ E m := by unfold E; omega
    have hi : (⟨1, by omega⟩ : Fin n) ≤ m := by
      change 1 ≤ m.val
      omega
    exact hQlo.trans (Nat.mul_le_mul_left _ (he.trans (row_ge hi)))

end FixedRank.Universal
