import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Topology.Order.LocalExtr
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith

/-! An interior minimum of the geometric saddle energy on a finite simplex
alphabet. The upper faces of a compact box are controlled by its positive
linear term. Its lower faces are controlled by the pure-coordinate cells. -/
namespace FixedRank.Saddle
open Finset
open scoped Topology
noncomputable section
variable {K : Type*} [Fintype K] {n : ℕ}

def cost (c : K → Fin n → ℝ) (t : Fin n → ℝ) (k : K) : ℝ := ∑ i, c k i * t i

def barrier (y : ℝ) : ℝ := -Real.log (1 - Real.exp (-y))

def energy (c : K → Fin n → ℝ) (w t : Fin n → ℝ) : ℝ :=
  (∑ i, w i * t i) + ∑ k, barrier (cost c t k)

omit [Fintype K] in
theorem cost_lower (c : K → Fin n → ℝ) (hc : ∀ k i, 0 ≤ c k i)
    (hn : ∀ k, ∑ i, c k i = 1) {L : ℝ} {t : Fin n → ℝ} (ht : ∀ i, L ≤ t i) (k : K) :
    L ≤ cost c t k := by
  calc
    L = (∑ i, c k i) * L := by rw [hn, one_mul]
    _ = ∑ i, c k i * L := sum_mul _ _ _
    _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (ht i) (hc k i)

omit [Fintype K] in
theorem cost_pure (c : K → Fin n → ℝ) (t : Fin n → ℝ) (i : Fin n) (k : K)
    (hk : ∀ j, c k j = if j = i then 1 else 0) : cost c t k = t i := by
  simp [cost, hk, ite_mul]

theorem barrier_nonneg {y : ℝ} (hy : 0 < y) : 0 ≤ barrier y :=
  neg_nonneg.mpr (Real.log_nonpos (sub_nonneg.mpr (Real.exp_le_one_iff.mpr (neg_nonpos.mpr hy.le)))
    (sub_le_self _ (Real.exp_pos _).le))

omit [Fintype K] in
private theorem parts (c : K → Fin n → ℝ) (w : Fin n → ℝ) (hc : ∀ k i, 0 ≤ c k i)
    (hn : ∀ k, ∑ i, c k i = 1) (hw : ∀ i, 0 < w i)
    {L : ℝ} (hL : 0 < L) {t : Fin n → ℝ} (ht : ∀ i, L ≤ t i) :
    (∀ i, 0 ≤ w i * t i) ∧ (∀ k, 0 ≤ barrier (cost c t k)) :=
  ⟨fun i => mul_nonneg (hw i).le (hL.le.trans (ht i)),
    fun k => barrier_nonneg (hL.trans_le (cost_lower c hc hn ht k))⟩

private theorem energy_box_cont (c : K → Fin n → ℝ) (w H : Fin n → ℝ)
    (hc : ∀ k i, 0 ≤ c k i) (hn : ∀ k, ∑ i, c k i = 1) {L : ℝ} (hL : 0 < L) :
    ContinuousOn (energy c w) (Set.Icc (fun _ : Fin n => L) H) := by
  have hlin : Continuous (fun t : Fin n → ℝ => ∑ i, w i * t i) := by fun_prop
  refine hlin.continuousOn.add (continuousOn_finsetSum univ fun k _ => ?_)
  change ContinuousOn (fun t : Fin n → ℝ => -Real.log (1 - Real.exp (-(cost c t k)))) _
  refine (ContinuousOn.log ?_ ?_).neg
  · exact (show Continuous (fun t : Fin n → ℝ => 1 - Real.exp (-(cost c t k))) by
      unfold cost
      fun_prop).continuousOn
  · intro t ht
    exact (sub_pos.mpr (Real.exp_lt_one_iff.mpr (neg_neg_of_pos
      (hL.trans_le (cost_lower c hc hn ht.1 k))))).ne'

theorem exists_local_min (c : K → Fin n → ℝ) (w : Fin n → ℝ) (hc : ∀ k i, 0 ≤ c k i)
    (hn : ∀ k, ∑ i, c k i = 1)
    (hpure : ∀ i, ∃ k, ∀ j, c k j = if j = i then 1 else 0) (hw : ∀ i, 0 < w i) :
    ∃ t : Fin n → ℝ, (∀ i, 0 < t i) ∧ IsLocalMin (energy c w) t := by
  classical
  let one : Fin n → ℝ := fun _ => 1
  let E := energy c w one
  obtain ⟨honelin, honebar⟩ := parts c w hc hn hw zero_lt_one (t := one) (fun _ => le_rfl)
  have hE : 0 ≤ E := add_nonneg (sum_nonneg fun i _ => honelin i) (sum_nonneg fun k _ => honebar k)
  let L := Real.exp (-(E+1))
  have hL : 0 < L := Real.exp_pos _
  have hL1 : L < 1 := Real.exp_lt_one_iff.mpr (by linarith only [hE])
  have hface : E < barrier L := by
    have hp : 0 < 1-Real.exp (-L) :=
      sub_pos.mpr (Real.exp_lt_one_iff.mpr (neg_neg_of_pos hL))
    have hb : 1-Real.exp (-L) ≤ L := by linarith only [Real.add_one_le_exp (-L)]
    have hlog := Real.log_le_log hp hb
    have hlogL : Real.log L = -(E+1) := Real.log_exp _
    unfold barrier
    linarith only [hlog, hlogL]
  let H : Fin n → ℝ := fun i => 1 + (E+1)/(w i)
  have hH (i : Fin n) : 1 ≤ H i := by
    exact le_add_of_nonneg_right (div_nonneg (by linarith only [hE]) (hw i).le)
  have hupper (i : Fin n) : E < w i * H i := by
    change E < w i * (1 + (E+1)/(w i))
    rw [mul_add, mul_one, mul_comm (w i) ((E+1)/(w i)), div_mul_cancel₀ _ (hw i).ne']
    linarith only [hw i]
  let B := Set.Icc (fun _ : Fin n => L) H
  have hb1 : one ∈ B := ⟨fun _ => hL1.le, hH⟩
  obtain ⟨t, ht, hmin⟩ := (show IsCompact B from isCompact_Icc).exists_isMinOn
    ⟨one, hb1⟩ (energy_box_cont c w H hc hn hL)
  have hcomp : energy c w t ≤ E := isMinOn_iff.mp hmin one hb1
  obtain ⟨hlin, hbar⟩ := parts c w hc hn hw hL ht.1
  have hallbar (k : K) : barrier (cost c t k) ≤ energy c w t :=
    (single_le_sum (fun b _ => hbar b) (mem_univ k)).trans
      (le_add_of_nonneg_left (sum_nonneg fun i _ => hlin i))
  have halllin (i : Fin n) : w i * t i ≤ energy c w t :=
    (single_le_sum (fun j _ => hlin j) (mem_univ i)).trans
      (le_add_of_nonneg_right (sum_nonneg fun k _ => hbar k))
  have hlo (i : Fin n) : L < t i := by
    by_contra! h
    have he : t i = L := le_antisymm h (ht.1 i)
    obtain ⟨k, hk⟩ := hpure i
    have hb := hallbar k
    rw [cost_pure c t i k hk, he] at hb
    linarith only [hb, hcomp, hface]
  have hhi (i : Fin n) : t i < H i := by
    by_contra! h
    have he : t i = H i := le_antisymm (ht.2 i) h
    have hb := halllin i
    rw [he] at hb
    linarith only [hb, hcomp, hupper i]
  refine ⟨t, fun i => hL.trans (hlo i), hmin.isLocalMin ?_⟩
  change Set.Icc (fun _ : Fin n => L) H ∈ 𝓝 t
  rw [← Set.pi_univ_Icc]
  exact set_pi_mem_nhds Set.finite_univ (fun i _ => Icc_mem_nhds (hlo i) (hhi i))

end
end FixedRank.Saddle
