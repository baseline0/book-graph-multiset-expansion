# Appendix A. Reading and checking this book

## Begin with the objects

A multiset on a finite alphabet \(\Sigma\) is a function
\(M:\Sigma\to\mathbb N\). Here \(M(a)\) counts occurrences of \(a\).
Thus the multisets \(\{a,a,b\}\) and \(\{a,b\}\) differ at \(a\), even
though their underlying sets agree. Addition is pointwise.

A labelled graph assigns a multiset to each vertex. Its total label is
\[
L(G)=\sum_{v\in V(G)}\mu(v).
\]
The sum counts labels, not edges. Two graphs can have the same total label
and different shapes. Conservation therefore says nothing by itself about
connectivity, isomorphism or the arrangement of tentacles.

## Read a rewrite

Suppose a vertex carries \(\{a,a,b\}\). A guard consumes \(\{a,b\}\).
The remainder is \(\{a\}\). If the inserted graph carries \(\{a\}\) and
\(\{b\}\) on two vertices, the remainder must be accounted for separately.
The Python example places it at the anchor. The Lean conservation theorem
currently treats exact replacement, where the target label equals the rule's
left-hand side. Do not infer the residual case from that theorem alone.

For exact replacement, split the old sum into the target and untouched
vertices. Split the new sum into the inserted and untouched vertices.
The inserted sum equals the old target label by hypothesis. Substitution
then gives equality of the two totals. This argument concerns the vertex
labels. A proof of rewiring requires a separate statement about edges.

## Follow a claim

1. Find the equation identifier in the chapter and in the
   [trace report](../trace/REPORT.md).
2. Read the scope beside the Python and test links. A test demonstrates
   behavior on its inputs; it does not quantify over every graph.
3. For a Lean binding, read the theorem's hypotheses before its conclusion.
   The [pilot receipt](../trace/receipts/CH4-E02.json) records the checked
   declaration, source digest, revision, toolchain and axiom dependencies.
4. Check the [literature links](../trace/literature-links.json). A contextual
   connection records lineage. It does not assert equivalence.

Run `just trace-check` to check the recorded links and digests. Run
`just test` for the Python examples and `just lean-check` for the book's
Lean build. The external replay command is documented in
[the trace workflow](../trace/README.md). Each answers a different question.

## Exercises

1. Compute the total label after exact replacement of \(\{a,a,b\}\) by
   \(\{a,b\}\) and \(\{a\}\). What changes if the second label is empty?
2. Draw two nonisomorphic graphs with the same total label. Explain why
   conservation cannot distinguish them.
3. Read `expansion_preserves_total_label`. Identify the hypothesis that
   makes the proof work. Describe the extra statement needed for a guard
   with a nonempty remainder.

For the first exercise the totals are respectively \(\{a,a,b\}\) and
\(\{a,b\}\). For the third, the missing statement must account for the
remainder and its allocation to the anchor.
