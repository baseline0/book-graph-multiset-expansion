# CSO review — tentacle structure

## Claim and model

Keep edge identities, including parallel edges, and treat each endpoint
independently. Remove the target vertex, insert a disjoint copy of the
replacement, and route each old endpoint at the target through the attachment
map for its port. Other endpoints and all old port names remain unchanged.
Add the inserted edges with their own endpoints and ports.

The Python host must already have valid endpoints. The insertion must have
fresh IDs, a valid residual anchor, valid internal edges and a total map on
the ports actually incident to the target. Its implementation rejects invalid
anchors, collisions and missing incident mappings before mutation.

The Lean model indexes edges by a type and represents remaining vertices by
a subtype. Result endpoints therefore inhabit the new vertex type. The
separate typing theorem assumes every attachment has the removed vertex's
type, with well-typed old and inserted incidences. This sufficient condition
is stronger than necessary and the Python example has port names, not this
type system.

## Evidence

- Lean: `route_target`, `route_other`, `rewire_old_ports`,
  `rewire_old_source_type`, `rewire_old_target_type`, and
  `rewire_wellTyped` in `lean/BookProofs/TentacleRewiring.lean`.
  The indexed model covers directed incidences and the same underlying
  endpoint statements apply when edges are viewed as undirected.
- Python: `tests/unit/test_tentacle_structure.py` enumerates 2,812 small
  host/attachment combinations, including loops, parallel edges and shared
  ports. It checks exact endpoint routing and connectedness for a connected
  inserted bridge within this finite domain.
- Counterexample: replace the middle vertex of a three-vertex path by two
  disconnected vertices, attaching the two boundary edges to different
  vertices. The labels can still be conserved. The test records this witness.
- Limits: the Lean model does not prove correspondence with Python mutation,
  general connectivity, confluence or directed reachability. The type
  assumption is explicit. A connected nonempty insertion is a candidate
  sufficient condition for undirected connectivity under the stated rewrite
  and connected-host assumptions; no general Lean proof is claimed here.

## Loop gaps and decisions

| ID | Observation | Decision |
|---|---|---|
| LOOP-GAP-01 | The academic Lean audit passes the type theorem by source inspection and skips the claim without a proof reference. A skip does not establish connectivity. | Keep connectivity unverified; use the kernel replay receipt for proof evidence. |
| LOOP-GAP-02 | A counterexample is a successful test of the negative claim. The experiment spec maps a claim to a test output, but its schema has no dedicated counterexample outcome. | Record the witness and its test explicitly. Do not infer a positive connectivity theorem from a green run. |
| LOOP-GAP-04 | The experiment-driver MCP refused the worktree path outside its allowed roots. Its local schema validator accepted the spec with no missing inputs. The driver was not run. | Run the pytest witness directly and retain the path restriction; revisit allowed-root configuration only if needed. |
| LOOP-GAP-03 | The book has no typed-port runtime model. | Restrict the Lean typing result to its assumptions. Add a runtime type model only if a book claim requires it. |

## Replay

From the book root run `just lean-check` and
`python -m pytest tests/unit/test_tentacle_structure.py -q` in the pinned
Python environment. The [proof receipt](../trace/receipts/tentacle-typing.json) records the source revision, source
digest, declaration and axioms. Use the current sibling
`lean-hardness-probe` to replay `BookProofs.rewire_wellTyped` in
`BookProofs.TentacleRewiring`. Keep generated logs under ignored `working/`.
The receipt verifies the Lean declaration, not its correspondence to prose.
