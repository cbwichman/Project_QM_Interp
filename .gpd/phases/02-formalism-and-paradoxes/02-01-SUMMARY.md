---
phase: 02-formalism-and-paradoxes
plan: 01
depth: full
one-liner: "Established standard QM baseline for CHSH violation (2.828) and GHZ paradox contradiction (-1) via symbolic derivation and numerical benchmark"
subsystem:
  [
    formalism,
    derivation,
    computation,
    validation
  ]
tags:
  [
    bell-inequality,
    chsh,
    ghz,
    entanglement,
    standard-qm
  ]

# Dependency graph
requires:
  - phase: 01-axiomatic-foundation
    provides: [Axiomatic basis for quantum states and measurements]
provides:
  - [Standard QM benchmark for CHSH maximal violation (2.8284)]
  - [Algebraic GHZ contradiction (+1 = -1)]
  - [Verified no-communication theorem for Bell singlet]
affects: [Everett, Bohm, and GRW comparison phases]

# Physics tracking
methods:
  added: [Symbolic CHSH/GHZ derivation (SymPy), Numerical CHSH benchmark (NumPy)]
  patterns: [Expectation value calculation for entangled states]

key-files:
  created: [derivations/bell_ghz_standard.md, code/chsh_standard_qutip.py]
  modified: []

key-decisions:
  - "Used NumPy instead of QuTiP for numerical benchmark due to environment constraints; 2-qubit Hilbert space is small enough for direct matrix representation."

conventions:
  - "natural_units = natural (hbar=c=1)"
  - "metric_signature = mostly-minus (+,-,-,-)"
  - "state_normalization = normalized_to_unity"
  - "bell_state = |psi_-> = 1/sqrt(2)(|01> - |10>)"

# Canonical contract outcome ledger
plan_contract_ref: ".gpd/phases/02-formalism-and-paradoxes/02-01-PLAN.md#/contract"
contract_results:
  claims:
    claim-main:
      status: passed
      summary: "Established standard QM benchmarks for non-locality and contradiction with local realism."
      linked_ids: [deliv-report, test-bell, Ref-Bell-1964]
      evidence:
        - verifier: gpd-executor
          method: symbolic derivation and numerical simulation
          confidence: high
          claim_id: claim-main
          deliverable_id: deliv-report
          acceptance_test_id: test-bell
          reference_id: Ref-Bell-1964
          evidence_path: "derivations/bell_ghz_standard.md"
  deliverables:
    deliv-report:
      status: passed
      path: "derivations/bell_ghz_standard.md"
      summary: "Symbolic derivation of CHSH and GHZ results."
      linked_ids: [claim-main, test-bell]
  acceptance_tests:
    test-bell:
      status: passed
      summary: "Verified QM consistency with Bell's results symbolically and numerically."
      linked_ids: [claim-main, deliv-report, Ref-Bell-1964]
  references:
    Ref-Bell-1964:
      status: completed
      completed_actions: [read, compare, cite]
      summary: "Used as benchmark for non-locality derivation."
  forbidden_proxies:
    proxy-qualitative:
      status: rejected
      notes: "Rigorous mathematical derivation was provided."

# Metrics
duration: 45min
completed: 2025-05-15
---

# Phase 02 Plan 01: Standard QM Baseline Summary

**Established standard QM baseline for CHSH violation (2.828) and GHZ paradox contradiction (-1) via symbolic derivation and numerical benchmark**

## Performance

- **Duration:** 45 min
- **Started:** 2025-05-15T10:00:00Z
- **Completed:** 2025-05-15T10:45:00Z
- **Tasks:** 2
- **Files modified:** 2

## Key Results

- Symbolic derivation of CHSH violation $|S| = 2\sqrt{2} \approx 2.8284$ for Bell singlet.
- Algebraic demonstration of GHZ paradox contradiction $+1 = -1$ for 3-qubit GHZ state.
- Numerical verification of maximal CHSH violation using NumPy.
- Confirmation of no-communication theorem (reduced density matrix is local identity).

## Task Commits

1. **Task 1: Symbolic Derivation of CHSH Violation and GHZ Contradiction** - `635cced` (calc)
2. **Task 2: Numerical Benchmark of CHSH Violation** - `377b9af` (sim)

## Files Created/Modified

- `derivations/bell_ghz_standard.md` - Symbolic derivations of Bell and GHZ benchmarks.
- `code/chsh_standard_qutip.py` - Numerical simulation of CHSH violation (NumPy implementation).

## Next Phase Readiness

The standard QM benchmarks are now established. These will serve as the reference points for subsequent phases where Everett (many-worlds), Bohm (pilot-wave), and GRW (collapse) mechanisms will be analyzed for their handling of these paradoxes.

## Equations Derived

**Eq. (02.1):** CHSH correlation for singlet state
$$ E(\theta_a, \theta_b) = -\cos(\theta_a - \theta_b) $$

**Eq. (02.2):** Maximal CHSH violation
$$ |S_{max}| = 2\sqrt{2} \approx 2.8284 $$

**Eq. (02.3):** GHZ Contradiction
$$ \langle \sigma_x \otimes \sigma_y \otimes \sigma_y \rangle_{GHZ} \langle \sigma_y \otimes \sigma_x \otimes \sigma_y \rangle_{GHZ} \langle \sigma_y \otimes \sigma_y \otimes \sigma_x \rangle_{GHZ} = -1 \neq \langle \sigma_x \otimes \sigma_x \otimes \sigma_x \rangle_{GHZ} = 1 $$

## Validations Completed

- **Dimensional Analysis:** Verified $S$ is dimensionless ([S] = 1).
- **Limiting Cases:** Verified no-signaling holds (reduced density matrix is independent of distant measurement angle).
- **Numerical Cross-check:** NumPy simulation matches theory $|S| = 2\sqrt{2}$ within machine precision ($10^{-16}$).

## Decisions & Deviations

- **Decision:** Used NumPy instead of QuTiP for numerical benchmark.
  - **Rationale:** QuTiP was not available in the environment, and for a 2-qubit system, NumPy's `kron` and `vdot` are sufficient for exact representation.
  - **Impact:** No impact on result accuracy; improved portability for the current environment.

## Key Quantities and Uncertainties

| Quantity | Symbol | Value | Uncertainty | Source | Valid Range |
| -------- | ------ | ----- | ----------- | ------ | ----------- |
| CHSH Parameter | S | 2.828427 | +/- 1e-15 | Numerical sim | Standard QM |
| GHZ Ratio | QM/LR | -1 | Exact | Symbolic | Standard QM |

## Approximations Used

| Approximation | Valid When | Error Estimate | Breaks Down At |
| ------------- | ---------- | -------------- | -------------- |
| Ideal measurement | Impulsive regime | N/A | Finite time coupling |

---

_Phase: 02-formalism-and-paradoxes_
_Completed: 2025-05-15_
