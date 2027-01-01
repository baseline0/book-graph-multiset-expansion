/- Undirected connectivity of a single port-routed replacement. -/
import BookProofs.TentacleRewiring

namespace BookProofs

/-- A finite walk in the undirected closure of a relation. -/
inductive UWalk {V : Type} (r : V → V → Prop) : V → V → Prop where
  | refl (u : V) : UWalk r u u
  | edge {u v : V} : r u v → UWalk r u v
  | symm {u v : V} : UWalk r u v → UWalk r v u
  | trans {u v w : V} : UWalk r u v → UWalk r v w → UWalk r u w

def adjacent {V E P : Type} (edges : E → PortEdge V P) (u v : V) : Prop :=
  ∃ e, u = (edges e).source ∧ v = (edges e).target

def uConnected {V E P : Type} (edges : E → PortEdge V P) : Prop :=
  ∀ u v, UWalk (adjacent edges) u v

/-- Map walks along a function that maps each edge to a walk. -/
theorem UWalk.mapWalk {A B : Type} {r : A → A → Prop} {s : B → B → Prop}
    (f : A → B) (edgeMap : ∀ a b, r a b → UWalk s (f a) (f b))
    {a b : A} (walk : UWalk r a b) : UWalk s (f a) (f b) := by
  induction walk with
  | refl u => exact .refl _
  | edge h => exact edgeMap _ _ h
  | symm _ ih => exact .symm ih
  | trans _ _ ih₁ ih₂ => exact .trans ih₁ ih₂

/-- Choose the inserted anchor as representative of the removed vertex. -/
def representative {V W : Type} [DecidableEq V] (v : V) (anchor : W)
    (u : V) : Remaining V v ⊕ W :=
  if h : u = v then .inr anchor else .inl ⟨u, h⟩

/-- A routed endpoint is reachable from the representative through the insertion. -/
theorem representative_to_route {V W E F P : Type} [DecidableEq V] (v : V) (anchor : W)
    (attach : P → W) (old : E → PortEdge V P) (inserted : F → PortEdge W P)
    (connected : uConnected inserted) (u : V) (p : P) :
    UWalk (adjacent (rewire v attach old inserted))
      (representative v anchor u) (route v attach u p) := by
  by_cases h : u = v
  · subst u
    have lift : ∀ a b, adjacent inserted a b →
        UWalk (adjacent (rewire v attach old inserted)) (Sum.inr a) (Sum.inr b) := by
      intro a b hab
      rcases hab with ⟨e, rfl, rfl⟩
      exact .edge ⟨Sum.inr e, rfl, rfl⟩
    simpa [representative, route] using (UWalk.mapWalk Sum.inr lift (connected anchor (attach p)))
  · simpa [representative, route, h] using
      (UWalk.refl (r := adjacent (rewire v attach old inserted)) (Sum.inl ⟨u, h⟩))

/-- Connected host and connected insertion suffice for undirected connectivity.
    The anchor witnesses that the inserted vertex type is inhabited. -/
theorem rewire_connected {V W E F P : Type} [DecidableEq V] (v : V) (anchor : W)
    (attach : P → W) (old : E → PortEdge V P) (inserted : F → PortEdge W P)
    (hostOK : uConnected old) (insertOK : uConnected inserted) :
    uConnected (rewire v attach old inserted) := by
  let f := representative v anchor
  have liftOld : ∀ a b, adjacent old a b →
      UWalk (adjacent (rewire v attach old inserted)) (f a) (f b) := by
    intro a b hab
    rcases hab with ⟨e, rfl, rfl⟩
    exact .trans
      (representative_to_route v anchor attach old inserted insertOK (old e).source (old e).sourcePort)
      (.trans (.edge ⟨Sum.inl e, rfl, rfl⟩)
        (.symm (representative_to_route v anchor attach old inserted insertOK
          (old e).target (old e).targetPort)))
  have liftNew : ∀ a b, adjacent inserted a b →
      UWalk (adjacent (rewire v attach old inserted)) (Sum.inr a) (Sum.inr b) := by
    intro a b hab
    rcases hab with ⟨e, rfl, rfl⟩
    exact .edge ⟨Sum.inr e, rfl, rfl⟩
  have fromAnchor : ∀ x : Remaining V v ⊕ W,
      UWalk (adjacent (rewire v attach old inserted)) (Sum.inr anchor) x := by
    intro x
    cases x with
    | inl u =>
      have h := UWalk.mapWalk f liftOld (hostOK v u.val)
      simpa [f, representative, u.property] using h
    | inr w =>
      exact UWalk.mapWalk Sum.inr liftNew (insertOK anchor w)
  intro x y
  exact .trans (.symm (fromAnchor x)) (fromAnchor y)

end BookProofs
