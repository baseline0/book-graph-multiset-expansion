# CSO review — same-target counterexample

## Scope

The Python operation removes the target. For this experiment only, the next
rewrite follows the first rule's designated anchor. This residual-target
policy is an additional choice. The result does not refute the separate
distinct-vertex theorem or claims with stronger attachment assumptions.

Start with a single vertex labelled `{a,b}`. Rule p consumes `{a}` and
inserts x labelled `{a}` and y labelled empty, with edge x:r → y:l.
Rule q consumes `{b}` and inserts the corresponding x labelled `{b}`
and y labelled empty, with the same edge. Both use x as residual anchor.
For p, ports r and l attach to x. For q, r attaches to y and l to x.
Both guards are initially satisfied and the two orders succeed.

After p then q the uniquely labelled `{a,b}` vertex has outgoing degree 1.
After q then p it has outgoing degree 2. Thus the results cannot be
isomorphic under a label- and port-preserving renaming. Both conserve the
total label multiset.

## Evidence

Run `uv run pytest tests/unit/test_same_target_counterexample.py`. The test
uses the actual Python mutation and checks both orders and their degrees.
This is a finite counterexample, not a general theorem about every possible
same-target policy. Any proposed sufficient condition must specify how
residual anchors and port maps compose.
