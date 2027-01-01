# Graph book handoff

## Next scientific question: distinct-vertex commutation

Chapter 4 leaves local confluence open. Start with two rewrites at distinct
host vertices. Require valid inputs, fresh and mutually disjoint insertion
IDs, fixed rules and attachment maps, and successful guards at both targets.
Compare results up to edge ordering and the agreed renaming of fresh IDs.
Include adjacent targets, loops, parallel edges and shared port names.

1. Specify the equality/isomorphism being checked and the scope of each
   rewrite's effects. Compare edge multisets with ports, not just endpoints.
2. Add deterministic Python witnesses in `tests/unit/` and search for
   counterexamples. Keep same-vertex rewrites outside this claim.
3. If the conditions suffice, consider a Lean statement over indexed edges
   and disjoint vertex types. Check the statement against Python separately.
4. Update the Chapter 4 claim and CSO packet with the result, limitations and
   replay receipt. Run `just trace-sync` after changing registered sources
   and `just check-with-trace` before the commit.

Estimated effort: ½–1 day for specification and finite tests; 1–2 days for
a scoped Lean proof if the statement survives. Risk is moderate because
identity, edge multiplicity and port behavior must agree across both orders.

## Completed foundations

- Guarded label accounting and directional bounds: `docs/guarded-expansion-verification.md`.
- Port typing and endpoint routing: `docs/cso-tentacle-structure.md`.
- Undirected connectivity under a connected insertion: `docs/cso-connectivity.md`.
  Directed reachability and Python–Lean equivalence remain open.

## Deferred work

- Same-vertex confluence needs a separate rule for residual labels, anchors
  and attachment-map composition. Disjoint guard counts alone do not specify it.
- Expand the Chapter 4 stepper widget after the scientific statement settles.
- Evaluate Typst publishing and Pages integration with relative-link tests.
- Extend licensed literature coverage and regenerate the bibliography.
- Formalize the Chapter 3 operator inclusion lemma when its precise
  hypotheses and implementation correspondence are ready.
- Expand the outline chapters and revisit forbidden-subgraph questions.
