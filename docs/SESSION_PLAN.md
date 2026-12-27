# Research session plan

Every session is an acceptance gate. A session is complete only when its recorded outputs are inspected and its acceptance criteria pass.

| Session | Focus | Required output | Acceptance |
|---|---|---|---|
| S0 | Foundation | Exact FLT target, source pins, evidence ledger, CI and Lean statement bridge | COMPLETE |
| S1 | Target and exponent reduction | Full theorem type, Mathlib bridge, exponent-four/three/prime reduction map | Exact types and all exponent cases recorded |
| S2 | Frey package | Normalization, curve equation, discriminant, conductor and semistability map | Every arithmetic hypothesis traced to the counterexample |
| S3 | Residual irreducibility | p ≥ 17 argument, small-prime cases and local branch | Every prime range and dependency identified |
| S4 | Modularity | Semistable modularity, residual modularity, modularity lifting and 3–5 switch | Restricted hypotheses and exact statements recorded |
| S5 | Level lowering | Conductor-level representation, odd-prime step, p-step and S₂(Γ₀(2)) vanishing | Full implication chain recorded |
| S6 | Formal audit | Imports, axiom output, source tree and final-check bridge | Reproducible external source audit complete |
| S7 | Classical reconstruction | Self-contained written proof with citations and no hidden theorem-strength upgrades | Every implication and hypothesis checked |
| S8 | Pre-release review | Clean checkout, CI, claims, citations, license, metadata and visual header | No stale status or overstated claim |

## Working rule

Open the source before writing about it. Use exact theorem declarations rather than inference from names. Keep the external source read-only. Local formalization may contain independently authored bridges and auxiliary lemmas, but must never silently inherit the external proof's status.
