/- Pointwise guarded label accounting. This model does not encode ports or edges. -/
import BookProofs.Conservation

namespace BookProofs

/-- A successful guard consumes at most the target label. The remainder and
    inserted labels replace that target; `outside` accounts for all other labels. -/
def guardedTotal {α : Type} (outside target guard inserted : Multiset α) : Multiset α :=
  Multiset.add outside (Multiset.add (fun a => target a - guard a) inserted)

/-- Exact guard allocation preserves total labels even with a nonempty remainder. -/
theorem guarded_preserves_total {α : Type} (outside target guard inserted : Multiset α)
    (eligible : Multiset.le guard target) (allocation : inserted = guard) :
    guardedTotal outside target guard inserted = Multiset.add outside target := by
  funext a
  have h := eligible a
  have e := congrFun allocation a
  simp only [guardedTotal, Multiset.add]
  omega

/-- An allocation below the consumed guard gives a pointwise upper bound. -/
theorem guarded_contractive {α : Type} (outside target guard inserted : Multiset α)
    (eligible : Multiset.le guard target) (allocation : Multiset.le inserted guard) :
    Multiset.le (guardedTotal outside target guard inserted) (Multiset.add outside target) := by
  intro a
  have h := eligible a
  have e := allocation a
  simp only [guardedTotal, Multiset.add]
  omega

/-- An allocation above the consumed guard gives a pointwise lower bound. -/
theorem guarded_expansive {α : Type} (outside target guard inserted : Multiset α)
    (eligible : Multiset.le guard target) (allocation : Multiset.le guard inserted) :
    Multiset.le (Multiset.add outside target) (guardedTotal outside target guard inserted) := by
  intro a
  have h := eligible a
  have e := allocation a
  simp only [guardedTotal, Multiset.add]
  omega

end BookProofs
