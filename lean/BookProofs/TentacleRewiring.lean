/- Structural model of port rewiring. Edges are indexed so parallel edges
   and loops remain distinct. Connectivity is a separate property. -/
namespace BookProofs

structure PortEdge (V P : Type) where
  source : V
  sourcePort : P
  target : V
  targetPort : P

abbrev Remaining (V : Type) (v : V) := { u : V // u ≠ v }

/-- Route an old endpoint through the attachment map exactly when it is
    the removed vertex. All other endpoints retain their identity. -/
def route {V W P : Type} [DecidableEq V] (v : V) (attach : P → W)
    (u : V) (p : P) : Remaining V v ⊕ W :=
  if h : u = v then Sum.inr (attach p) else Sum.inl ⟨u, h⟩

theorem route_target {V W P : Type} [DecidableEq V] (v : V) (attach : P → W) (p : P) :
    route v attach v p = Sum.inr (attach p) := by simp [route]

theorem route_other {V W P : Type} [DecidableEq V] (v u : V) (attach : P → W)
    (p : P) (h : u ≠ v) : route v attach u p = Sum.inl ⟨u, h⟩ := by
  simp [route, h]

/-- Keep every old edge, routing both endpoints independently, and add
    a disjoint copy of every inserted edge. Port names remain unchanged. -/
def rewire {V W E F P : Type} [DecidableEq V] (v : V) (attach : P → W)
    (old : E → PortEdge V P) (inserted : F → PortEdge W P) :
    E ⊕ F → PortEdge (Remaining V v ⊕ W) P
  | Sum.inl e => ⟨route v attach (old e).source (old e).sourcePort,
      (old e).sourcePort, route v attach (old e).target (old e).targetPort,
      (old e).targetPort⟩
  | Sum.inr f => ⟨Sum.inr (inserted f).source, (inserted f).sourcePort,
      Sum.inr (inserted f).target, (inserted f).targetPort⟩

def vertexType {V W T : Type} {v : V} (oldType : V → T) (newType : W → T) :
    Remaining V v ⊕ W → T
  | Sum.inl u => oldType u.val
  | Sum.inr w => newType w

/-- Type preservation of old incidences requires each attachment to have
    the type of the removed vertex. -/
theorem route_preserves_type {V W P T : Type} [DecidableEq V] (v : V)
    (attach : P → W) (oldType : V → T) (newType : W → T)
    (compatible : ∀ p, newType (attach p) = oldType v) (u : V) (p : P) :
    vertexType oldType newType (route v attach u p) = oldType u := by
  by_cases h : u = v
  · subst u
    simpa [route, vertexType] using compatible p
  · simp [route, h, vertexType]

theorem rewire_old_source_type {V W E F P T : Type} [DecidableEq V] (v : V)
    (attach : P → W) (old : E → PortEdge V P) (inserted : F → PortEdge W P)
    (oldType : V → T) (newType : W → T)
    (compatible : ∀ p, newType (attach p) = oldType v) (e : E) :
    vertexType oldType newType ((rewire v attach old inserted (Sum.inl e)).source) =
      oldType (old e).source :=
  route_preserves_type v attach oldType newType compatible _ _

theorem rewire_old_target_type {V W E F P T : Type} [DecidableEq V] (v : V)
    (attach : P → W) (old : E → PortEdge V P) (inserted : F → PortEdge W P)
    (oldType : V → T) (newType : W → T)
    (compatible : ∀ p, newType (attach p) = oldType v) (e : E) :
    vertexType oldType newType ((rewire v attach old inserted (Sum.inl e)).target) =
      oldType (old e).target :=
  route_preserves_type v attach oldType newType compatible _ _

/-- Ports are inherited unchanged, even for self-loops and parallel edges. -/
theorem rewire_old_ports {V W E F P : Type} [DecidableEq V] (v : V)
    (attach : P → W) (old : E → PortEdge V P) (inserted : F → PortEdge W P) (e : E) :
    (rewire v attach old inserted (Sum.inl e)).sourcePort = (old e).sourcePort ∧
    (rewire v attach old inserted (Sum.inl e)).targetPort = (old e).targetPort :=
  ⟨rfl, rfl⟩

/-- Port typing is checked on both incidences of every indexed edge. -/
def portWellTyped {V E P T : Type} (edges : E → PortEdge V P)
    (ty : V → T) (allows : P → T → Prop) : Prop :=
  ∀ e, allows (edges e).sourcePort (ty (edges e).source) ∧
       allows (edges e).targetPort (ty (edges e).target)

/-- Well-typed inputs and type-compatible attachments yield a well-typed
    result. Endpoints inhabit the result vertex type by construction. -/
theorem rewire_wellTyped {V W E F P T : Type} [DecidableEq V] (v : V)
    (attach : P → W) (old : E → PortEdge V P) (inserted : F → PortEdge W P)
    (oldType : V → T) (newType : W → T) (allows : P → T → Prop)
    (compatible : ∀ p, newType (attach p) = oldType v)
    (oldOK : portWellTyped old oldType allows)
    (newOK : portWellTyped inserted newType allows) :
    portWellTyped (rewire v attach old inserted) (vertexType oldType newType) allows := by
  intro e
  cases e with
  | inl e =>
    simpa only [rewire, route_preserves_type v attach oldType newType compatible] using oldOK e
  | inr f =>
    simpa only [rewire, vertexType] using newOK f

end BookProofs
