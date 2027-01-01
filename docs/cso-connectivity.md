# CSO review — undirected connectivity

## Claim

For the indexed port-edge model, let the host and insertion be connected
under undirected walks. Choose an anchor in the insertion, and give a total
port-to-insertion-vertex attachment map. Replacing one host vertex and
rerouting each endpoint as in `rewire` yields a connected result.

The anchor witnesses nonemptiness. The model retains indexed old edges and
adds indexed insertion edges, so loops and parallel edges are permitted.
No directed reachability, type compatibility, label conservation or Python
implementation equivalence follows from this theorem.

## Evidence

- Lean: `BookProofs.rewire_connected` in
  `lean/BookProofs/Connectivity.lean`. The proof lifts host walks through
  the insertion and connects the remaining vertices to the anchor.
- Python: `tests/unit/test_connectivity.py` covers a longer connected
  insertion and an outside-path counterexample to necessity. The existing
  `tests/unit/test_tentacle_structure.py` also demonstrates that conserving
  labels alone can disconnect the host.
- The theorem is about the specified model. The Python checks are finite
  witnesses and do not establish implementation equivalence.

## Replay

Run `just lean-check` and `uv run --frozen pytest tests/unit/test_connectivity.py
tests/unit/test_tentacle_structure.py`. The [proof receipt](../trace/receipts/undirected-connectivity.json)
pins the source revision and axiom inspection. After changing chapter or
referenced source files, run `just trace-sync` and `just trace-check`.
