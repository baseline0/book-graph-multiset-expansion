/- Commutation on a common carrier with fresh, disjoint insertion namespaces. -/
import BookProofs.TentacleRewiring

namespace BookProofs

/-- Reroute a single incidence; the port is unchanged. The common carrier
    contains both fresh namespaces and the original vertices. -/
def redirect {V P : Type} [DecidableEq V] (target : V) (attach : P → V)
    (u : V) (p : P) : V :=
  if u = target then attach p else u

theorem redirect_commute {V P : Type} [DecidableEq V] (a b : V) (fa fb : P → V)
    (distinct : a ≠ b) (freshA : ∀ p, fa p ≠ b) (freshB : ∀ p, fb p ≠ a)
    (u : V) (p q : P) :
    redirect b fb (redirect a fa u p) q = redirect a fa (redirect b fb u q) p := by
  by_cases ha : u = a
  · subst u
    simp [redirect, distinct, freshA p]
  · by_cases hb : u = b
    · subst u
      simp [redirect, ha, freshB q]
    · simp [redirect, ha, hb]

/-- Reroute both endpoints independently, including both incidences of a loop. -/
def redirectEdge {V P : Type} [DecidableEq V] (target : V) (attach : P → V)
    (e : PortEdge V P) : PortEdge V P :=
  ⟨redirect target attach e.source e.sourcePort, e.sourcePort,
   redirect target attach e.target e.targetPort, e.targetPort⟩

theorem redirectEdge_commute {V P : Type} [DecidableEq V] (a b : V) (fa fb : P → V)
    (distinct : a ≠ b) (freshA : ∀ p, fa p ≠ b) (freshB : ∀ p, fb p ≠ a)
    (e : PortEdge V P) :
    redirectEdge b fb (redirectEdge a fa e) = redirectEdge a fa (redirectEdge b fb e) := by
  cases e with
  | mk src sp dst dp =>
    simp only [redirectEdge]
    rw [redirect_commute a b fa fb distinct freshA freshB src sp sp,
        redirect_commute a b fa fb distinct freshA freshB dst dp dp]

theorem redirectEdge_unchanged {V P : Type} [DecidableEq V] (a : V) (fa : P → V)
    (e : PortEdge V P) (hs : e.source ≠ a) (ht : e.target ≠ a) :
    redirectEdge a fa e = e := by
  cases e with
  | mk s sp t tp =>
    simp_all [redirectEdge, redirect]

/-- Edge origins stay indexed, so multiplicity and port labels are retained. -/
def expandEdges {V E F P : Type} [DecidableEq V] (a : V) (fa : P → V)
    (old : E → PortEdge V P) (inserted : F → PortEdge V P) : E ⊕ F → PortEdge V P
  | .inl e => redirectEdge a fa (old e)
  | .inr f => inserted f

/-- Exchange insertion origins between the two evaluation orders. -/
def swapOrigins {E F G : Type} : (E ⊕ F) ⊕ G → (E ⊕ G) ⊕ F
  | .inl (.inl e) => .inl (.inl e)
  | .inl (.inr f) => .inr f
  | .inr g => .inl (.inr g)

/-- With fixed attachments and untouched opposite insertion edges, each
    indexed edge has the same ports and endpoints in either order. -/
theorem distinct_expansion_edges_commute {V E F G P : Type} [DecidableEq V]
    (a b : V) (fa fb : P → V) (old : E → PortEdge V P)
    (insA : F → PortEdge V P) (insB : G → PortEdge V P)
    (distinct : a ≠ b) (freshA : ∀ p, fa p ≠ b) (freshB : ∀ p, fb p ≠ a)
    (untouchedA : ∀ f, (insA f).source ≠ b ∧ (insA f).target ≠ b)
    (untouchedB : ∀ g, (insB g).source ≠ a ∧ (insB g).target ≠ a)
    (i : (E ⊕ F) ⊕ G) :
    expandEdges b fb (expandEdges a fa old insA) insB i =
      expandEdges a fa (expandEdges b fb old insB) insA (swapOrigins i) := by
  rcases i with ((e | f) | g)
  · exact redirectEdge_commute a b fa fb distinct freshA freshB (old e)
  · exact redirectEdge_unchanged b fb (insA f) (untouchedA f).1 (untouchedA f).2
  · exact (redirectEdge_unchanged a fa (insB g) (untouchedB g).1 (untouchedB g).2).symm

/-- Replace one vertex record and add a fixed, independently allocated patch.
    None denotes an absent vertex. -/
def writeVertices {V L : Type} [DecidableEq V] (target : V) (added : V → Option L)
    (labels : V → Option L) (v : V) : Option L :=
  match added v with
  | some l => some l
  | none => if v = target then none else labels v

/-- Disjoint patches that do not overwrite the other target commute. -/
theorem vertex_patches_commute {V L : Type} [DecidableEq V] (a b : V)
    (addA addB labels : V → Option L)
    (distinct : a ≠ b) (aAway : addA b = none) (bAway : addB a = none)
    (disjoint : ∀ v, addA v = none ∨ addB v = none) :
    writeVertices b addB (writeVertices a addA labels) =
      writeVertices a addA (writeVertices b addB labels) := by
  funext v
  by_cases ha : v = a
  · subst v
    cases h : addA a <;> simp_all [writeVertices]
  · by_cases hb : v = b
    · subst v
      cases h : addB b <;> simp_all [writeVertices]
    · rcases disjoint v with h | h
      · cases h' : addB v <;> simp_all [writeVertices]
      · cases h' : addA v <;> simp_all [writeVertices]

/-- A destination at the other target invalidates commutation. -/
theorem crossing_target_counterexample :
    redirect (1 : Nat) (fun _ : Unit => 2) (redirect 0 (fun _ : Unit => 1) 0 ()) () ≠
    redirect 0 (fun _ : Unit => 1) (redirect 1 (fun _ : Unit => 2) 0 ()) () := by
  decide

end BookProofs
