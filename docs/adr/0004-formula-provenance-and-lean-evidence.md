# ADR-0004: Formula provenance and Lean evidence

- **Status:** Accepted
- **Date:** 2027-01-01

## Context

The book draws on graph grammar and transformation literature. A citation,
a transcription, a Python test and a Lean theorem answer different questions.
A successful lookup can otherwise be mistaken for a proof of the prose.

## Decision

Keep Courcelle (1990) and Ehrig et al. (2006) as `attribution_only`
references. Extract candidate formulas only from `extractable_licensed`
sources with an explicit license, source URL, DOI, exact artifact digest and
a per-formula locator. Pshenitsyn (2025) is the first such source.

Record each reviewed relationship as `equivalent_definition`, `adaptation`
or `contextual_connection`. State the difference or scope. A candidate link
remains a candidate until reviewed. A contextual link carries no proof
obligation from the cited work into the book.

The book owns its equations and proofs. Python tests check executable
examples. Lean checks formal statements under their stated assumptions.
`math-trace` supplies formula records, `equations-history` supplies historical
provenance and verification vocabulary, and `lean-hardness-probe` can inspect
and replay a trusted local project. Its receipt does not establish that a
formal statement is equivalent to manuscript prose.

## Consequences

The book can proceed without redistributing closed sources. Source digests and
proof receipts must be refreshed when their inputs change. A missing Lean
binding stays `pending_lean`. Neither a resolved name nor a passing test
promotes a claim to formal verification. The owner reviews the correspondence.

## Review trigger

Revisit this decision if the source license policy, proof ownership or
cross-repository receipt contract changes. The probe's ADR-0003 and ADR-0004
continue to govern its retrieval and proof-existence boundaries.
