# Same-target composition under anchor-coherent routing

## Sufficient conditions

The [same-target counterexample](cso-same-target.md) shows why disjoint
guards alone do not imply commutation. Here the second rewrite explicitly
follows the first rule's residual anchor. This policy is additional to the
single-step operation.

For fixed productions p and q on a target with label M, require:

- M contains the multiset sum of the guards of p and q.
- Both anchors exist. Every port on the host target and every port incident
  to either inserted anchor is defined in both routing maps, and maps to
  the respective anchor. The maps need only cover these ports.
- Inserted edges have valid endpoints. All allocated IDs are fresh and
  mutually disjoint, with allocations fixed across orders. Other host
  vertices and rules are unchanged.

Compare final graphs after identifying the final residual anchors, keeping
other inserted IDs fixed and comparing port-labelled edge multisets. Both
orders succeed and agree under these sufficient conditions.

## Argument and evidence

After p then q, the final anchor label is
`M - guard(p) - guard(q) + label(p.anchor) + label(q.anchor)`.
The guard-sum condition justifies both subtractions in either order.
Non-anchor inserted vertices retain their labels. Host incidences at the
target and inserted incidences at either anchor all end at the final anchor,
with their original ports. Other incidences are unchanged. Thus the same
labelled vertices and edge multiset result after identifying anchors.

The bounded [Python test](../tests/unit/test_anchor_coherent_composition.py)
checks both orders on 153 small host edge multisets, including loops,
parallel edges and anchor self-incidences. It exercises the implementation;
it is not a Lean proof of Python equivalence. Lean now proves the indexed-edge equality after identifying anchors
(`BookProofs.same_target_edges_coherent`) and the pointwise guard-budget
and count equality (`BookProofs.residual_steps_coherent`). The common
carrier and fixed routing are assumptions of the model. Fresh canonical names
and disjoint allocation are needed to interpret the comparison as an
isomorphism. The proof does not verify Python mutation or construct a
bijection of concrete Python objects. The conditions are
sufficient and deliberately restrictive. More general routing requires an
explicit composition law and remains open.

## Bounded Python–Lean correspondence

`just check-anchor-correspondence` builds Lean and compares the actual
Python rewrite's guard success and final residual count against the Lean
`residualStep` model in both orders. It enumerates counts from 0 through
3 with a joint guard budget, one label and a single inserted anchor per
rule. This check does not establish general implementation equivalence,
port routing correspondence or unrestricted confluence. The separate
153-case Python test exercises bounded edge routing.
