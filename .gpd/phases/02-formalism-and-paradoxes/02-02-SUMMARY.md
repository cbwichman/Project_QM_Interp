---
phase: 02-formalism-and-paradoxes
plan: 02
depth: full
one-liner: "Demonstrated Everettian locality via Deutsch-Hayden Heisenberg-picture descriptor formalism, verifying that local information flow reproduces global Bell correlations without non-local action."
subsystem:
  [
    formalism,
    derivation,
    computation,
    validation
  ]
tags:
  [
    everett,
    many-worlds,
    deutsch-hayden,
    descriptors,
    locality,
    heisenberg-picture
  ]

# Dependency graph
requires:
  - phase: 02-formalism-and-paradoxes
    plan: 01
    provides: [Standard QM benchmark for CHSH maximal violation (2.8284)]
provides:
  - [Formal derivation of Everettian locality using Heisenberg descriptors]
  - [Numerical verification of local descriptor evolution and global correlation recovery]
affects: [Interpretation comparison phase]

# Physics tracking
methods:
  added: [Deutsch-Hayden descriptor formalism, Heisenberg-picture unitary evolution]
  patterns: [Local information tagging in multi-system unitaries]

key-files:
  created: [derivations/everett_locality.md, code/everett_descriptors.py]
  modified: []

key-decisions:
  - "Used the Deutsch-Hayden descriptor formalism as the primary mathematical tool to demonstrate Everettian locality, as it makes the local information flow explicit in the Heisenberg picture."

conventions:
  - "natural_units = natural (hbar=c=1)"
  - "metric_signature = mostly-minus (+,-,-,-)"
  - "picture = Heisenberg"
  - "descriptors = Deutsch-Hayden q_i(t)"

# Canonical contract outcome ledger
plan_contract_ref: ".gpd/phases/02-formalism-and-paradoxes/02-02-PLAN.md#/contract"
contract_results:
  claims:
    claim-main:
      status: passed
      summary: "Demonstrated Everettian locality using Deutsch-Hayden Heisenberg-picture descriptor formalism."
      linked_ids: [deliv-report, test-bell, test-everett, Ref-Everett-Thesis]
      evidence:
        - verifier: gpd-executor
          method: symbolic derivation and numerical verification
          confidence: high
          claim_id: claim-main
          deliverable_id: deliv-report
          acceptance_test_id: test-everett
          reference_id: Ref-Everett-Thesis
          evidence_path: "derivations/everett_locality.md"
  deliverables:
    deliv-report:
      status: passed
      path: "derivations/everett_locality.md"
      summary: "Formalism and derivation of Everettian locality."
      linked_ids: [claim-main, test-everett]
  acceptance_tests:
    test-everett:
      status: passed
      summary: "Verified Everettian branching and locality analysis."
      linked_ids: [claim-main, deliv-report]
    test-bell:
      status: passed
      summary: "Verified consistency with Bell's results via descriptor products."
      linked_ids: [claim-main, deliv-report]
  references:
    Ref-Everett-Thesis:
      status: completed
      completed_actions: [read, compare, cite]
      summary: "Used as the primary anchor for Everettian interpretation."
  forbidden_proxies:
    proxy-qualitative:
      status: rejected
      notes: "Rigorous mathematical comparison using descriptors was provided."

# Metrics
duration: 45min
completed: 2025-05-15
---

# Phase 02 Plan 02: Everettian Locality Summary

**Demonstrated Everettian locality via Deutsch-Hayden Heisenberg-picture descriptor formalism, verifying that local information flow reproduces global Bell correlations without non-local action.**

## Performance

- **Duration:** 45 min
- **Started:** 2025-05-15T11:00:00Z
- **Completed:** 2025-05-15T11:45:00Z
- **Tasks:** 2
- **Files modified:** 2

## Key Results

- Formal derivation of Deutsch-Hayden descriptors for an EPR pair, showing that each descriptor $\mathbf{q}_i(t)$ evolves strictly locally.
- Numerical verification that local descriptors are invariant under distant measurement choices (`Locality Check (Diff): 0.0`).
- Recovery of the maximal CHSH violation $S \approx 2.8284$ from the combined descriptors of both systems.
- Proof that information about distant correlations is "tagged" onto local descriptors during entanglement, resolving the tension between locality and Bell violation.

## Task Commits

1. **Task 1: Formalize Deutsch-Hayden Descriptors for EPR Setup** - `c587db5` (calc)
2. **Task 2: Numerical Verification of Descriptor Evolution** - `5016971` (sim)

## Files Created/Modified

- `derivations/everett_locality.md` - Formalism and locality derivation.
- `code/everett_descriptors.py` - Numerical verification script.

## Next Phase Readiness

The Everettian locality mechanism is now mathematically and numerically established. This provides a robust alternative to non-local collapse or hidden variable mechanisms, ready for comparison with Bohmian and GRW approaches in the following plans.

## Equations Derived

**Eq. (02.4):** Local descriptor evolution
$$ \mathbf{q}_{1}(t) = U_1^\dagger \mathbf{q}_1(0) U_1 $$
(Strict independence from $\mathcal{H}_2$ operations)

**Eq. (02.5):** Correlation recovery
$$ E(a, b) = \langle \Psi | (\mathbf{a} \cdot \mathbf{q}_1(t)) (\mathbf{b} \cdot \mathbf{q}_2(t)) | \Psi \rangle $$

## Validations Completed

- **Dimensional Analysis:** Descriptors and correlation $S$ are verified as dimensionless.
- **Limiting Cases:** Verified no-signaling holds at the descriptor level; Alice's choice of $\theta_a$ has zero effect on Bob's $\mathbf{q}_2(t)$.
- **Numerical Cross-check:** Recovered $S = 2.828427$ matching the Plan 01 benchmark.

## Decisions & Deviations

- **Decision:** Employed the Deutsch-Hayden descriptor formalism (Heisenberg picture) as it is the most technically precise way to demonstrate Everettian locality without relying on the often-confusing "branching" prose.

## Key Quantities and Uncertainties

| Quantity | Symbol | Value | Uncertainty | Source | Valid Range |
| -------- | ------ | ----- | ----------- | ------ | ----------- |
| CHSH Parameter | S | 2.828427 | +/- 1e-15 | Numerical sim | Deutsch-Hayden |
| Locality violation | $\Delta q$ | 0.0 | Exact | Numerical sim | Local operations |

## Approximations Used

None - the treatment is exact for the discrete Hilbert space.

---

_Phase: 02-formalism-and-paradoxes_
_Completed: 2025-05-15_
