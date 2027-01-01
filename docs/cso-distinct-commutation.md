# CSO review — distinct-vertex commutation

## Scoped statement

Two successful rewrites at distinct host vertices commute when their rules,
attachments and allocated vertex labels are fixed, each rewrite leaves the
other target untouched, and their fresh allocations are disjoint. The host
and inserted graphs must have valid endpoints and total attachment maps on
the incident ports. No connectivity or conservation assumption is needed.

Compare vertex labels by ID and edges as a multiset of port-labelled
incidences. Edge-list order may differ. Fresh IDs must be fixed across the
two runs or compared under an agreed consistent renaming. This is a
one-step independence claim, not general confluence or same-vertex
commutation.

## Proof and limits

An old endpoint at the first target is redirected only by its rule; an
endpoint at the second target is redirected only by the other rule. All
other endpoints remain unchanged. Fresh destinations cannot equal the
other target, so routing the same incidence in either order agrees.
Inserted edges are untouched by the other rewrite. Disjoint vertex
patches commute as well. The guard at the other target remains satisfied
because its label is unchanged.

Lean's `BookProofs.distinct_expansion_edges_commute` proves equality of
indexed edges after swapping insertion origins on a common carrier.
`vertex_patches_commute` proves the corresponding fixed-patch result.
The model represents absence with `none`; it does not verify Python
execution or dynamically allocate IDs. Its hypotheses describe sufficient
conditions. They need not be necessary for every individual graph.

If a destination can equal the other target, routing can differ by order.
The Lean `crossing_target_counterexample` exhibits this on a two-target
carrier. If allocations collide, the Python implementation rejects the
second rewrite; the two partial results differ. No claim is made for
same-vertex rewrites or arbitrary dynamic rule selection.

## Evidence and replay

`tests/unit/test_distinct_commutation.py` checks 11,248 finite host/port
combinations, including adjacent targets, loops and parallel edges. It
compares full node labels and port-labelled edge multisets, and includes
the allocation-collision counterexample. These tests are bounded.

Run `just check-with-trace` and inspect the independently replayed
[edge](../trace/receipts/distinct-edge-commutation.json) and
[vertex-patch](../trace/receipts/distinct-vertex-patches.json) receipts. After changing registered sources, run `just trace-sync`.
