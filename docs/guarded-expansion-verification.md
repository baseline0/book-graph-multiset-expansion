# Guarded expansion verification

## Claim and assumptions

Let `O` be the sum of labels on all vertices other than the target,
`M` its label, `G` the guard and `A` the sum of inserted labels.
For finite multisets with nonnegative integer multiplicities, require
`G ≤ M` pointwise. The new total is `O + (M − G) + A`, where subtraction
is truncated at zero. If `A = G`, the total equals `O + M`.
If `A ≤ G` the total is at most `O + M`. If `G ≤ A` it is at least
`O + M`. These comparisons are pointwise, not cardinality comparisons.

## Evidence and limits

- `BookProofs.guarded_preserves_total`, `guarded_contractive` and
  `guarded_expansive` in `lean/BookProofs/GuardedConservation.lean` prove
  the pointwise arithmetic statements for arbitrary alphabets.
- The [replay receipt](../trace/receipts/guarded-conservation.json) records a
  clean build, fresh replay and axiom inspection for `guarded_preserves_total`.
- The Lean model represents multiplicities as natural-number functions.
  It does not formalize the graph mutation, port map, freshness or Python
  execution. The earlier CH4-E02 theorem covers exact-label replacement.
- `tests/unit/test_guarded_correspondence.py` enumerates 324 eligible
  two-symbol target/guard/allocation combinations with multiplicities 0–2.
  It checks the accounting equation and applicable directional bounds.
  A self-loop fixture checks both endpoint rewrites. These are finite tests,
  not a proof of Python/Lean equivalence.
- The Python operation requires a fresh ID for every inserted vertex, a
  valid anchor, valid inserted edges and a mapping for every incident port.
  A collision could previously overwrite an unrelated vertex. A missing
  anchor could discard the residual. The operation now rejects these
  malformed rewrites before mutation. Invalid port maps are rejected too.
- Label conservation alone says nothing about connectivity, graph isomorphism
  or preservation of arbitrary graph properties. Tentacle rewiring needs
  its own specification and proof if the book makes stronger claims.

Run the unit tests with `just test` and compile the proofs with
`just lean-check`. The theorem hypotheses are part of the claim.
