# Research session plan

Every session is acceptance-gated. A stage is complete only when the corresponding source, proof dependencies and output type have been inspected.

| Stage | Focus | Current status | Remaining acceptance gate |
|---|---|---|---|
| S0 | Research foundation and local target | COMPLETE | None. |
| S1 | Target and exponent reduction | SOURCE_AUDITED | Reopen only if source pins change. |
| S2 | Frey package | SOURCE_AUDITED | Do not extend this status to conductor/lifting claims. |
| S3 | Residual irreducibility | PARTIALLY_SOURCE_AUDITED | Finish p≥17 imports, local inertia branch and exceptional-prime Kummer/cyclotomic dependencies. |
| S4 | Semistable modularity | PARTIALLY_SOURCE_AUDITED | Finish transitive restricted lifting dependencies and primary-paper comparison. |
| S5 | Level lowering | PARTIALLY_SOURCE_AUDITED | Finish AtPNewLowering/newform dependency chain and Ribet comparison. |
| S6 | Level-two contradiction | SOURCE_AUDITED | Preserve exact level/weight match with S5. |
| S7 | Primary-literature comparison | NOT_STARTED | Compare all restricted formal statements with corresponding papers. |
| S8 | Classical reconstruction | NOT_STARTED | Write the complete proof with every hypothesis and citation. |
| S9 | Pre-release review | NOT_STARTED | Clean checkout, CI, claims, license, metadata and citations. |

## Working rule

Open the source before writing about it. Use exact theorem declarations rather than inference from names. Keep the external source read-only. Local formalization must never silently inherit the external proof's status.
