# Research State

## Project Reference

See: .gpd/PROJECT.md

**Core research question:** [Not set]
**Current focus:** [Not set]

## Current Position

**Current Phase:** 4
**Current Phase Name:** synthesis-and-validation
**Total Phases:** 4
**Current Plan:** -
**Total Plans in Phase:** 2
**Status:** Milestone complete
**Last Activity:** 2026-03-16

**Progress:** [██████████] 100%

## Active Calculations

- **Decoherence:** Numerical dephasing simulation in `code/qutip_decoherence_check.py` exactly matches analytic dephasing benchmarks (error < 1e-6).

## Intermediate Results

- **Bell Consistency:** All 4 interpretations shown to recover CHSH violations $|S| \approx 2.8$.
- **No-Communication:** Verified analytically and numerically for all models.
- **Preferred Basis:** Resolved via decoherence/einselection; mapped fundamental vs emergent bases.
- **Trilemma Mapping:** Mapped interpretations to Maudlin's Trilemma axiom violations.
- **Everett Branching:** Formally derived and numerically validated against Zurek (2003).
- **Born Recovery:** Demonstrated via equivariance (Bohm), spontaneous localization (GRW), and envariance (Everett).

## Open Questions

- Does the choice of "branching" timescale $\tau_d$ meaningfully impact the coarse-grained classical dynamics in Everett?
- Can GRW parameters be constrained further by state-of-the-art matter-wave interferometry?

## Performance Metrics

| Label | Duration | Tasks | Files |
| ----- | -------- | ----- | ----- |
| Phase 01 P01-01 | 15 | 2 tasks | - files |
| Phase 01 P01-02 | 25 | 3 tasks | - files |
| Phase 02 P01 | 45 min | 2 tasks | 2 files |
| Phase 02 P02 | 45 min | 2 tasks | 2 files |
| Phase 02 P03 | 45 min | 2 tasks | 3 files |
| Phase 02 P04 | 45 min | 2 tasks | 4 files |
| Phase 03 P01 | 45 min | 2 tasks | 3 files |
| Phase 03 P02 | 45 min | 2 tasks | 3 files |
| Phase 03 P03 | 35 min | 2 tasks | 1 files |
| Phase 04 P04-01 | 45 min | 3 tasks | 2 files |
| Phase 04 P04-02 | 25 min | 4 tasks | 4 files |

## Accumulated Context

### Decisions

- **Phase 04:** Prioritized mathematical parsimony (Everett) over dynamical modification (GRW) in the robustness ranking. Rationale: Everettian mechanics preserves the linear Schrödinger equation and wavefunction completeness, deriving perceived collapse from decoherence.
- **Phase 04:** Used Ohmic spectral density for decoherence rate calculation as it is a standard benchmark. Rationale: Ohmic spectral density is the most studied and representative case for environmental interactions.

### Active Approximations

None yet.

**Convention Lock:**

- Metric signature: mostly-minus
- Fourier convention: 2pi_in_dk
- Natural units: hbar=c=1
- Gauge choice: Lorenz
- Regularization scheme: dimensional_regularization
- Renormalization scheme: MS-bar
- Coordinate system: Cartesian
- Spin basis: z-axis
- State normalization: normalized_to_unity
- Coupling convention: e_positive
- Index positioning: Greek: 0..3, Latin: 1..3
- Time ordering: Dyson
- Commutation convention: canonical
- Levi-Civita sign: epsilon_0123 = +1
- Generator normalization: trace_half
- Covariant derivative sign: plus_ieA
- Gamma matrix convention: Dirac
- Creation/annihilation order: normal_ordered

### Propagated Uncertainties

None yet.

### Pending Todos

None yet.

### Blockers/Concerns

None

## Session Continuity

**Last session:** —
**Stopped at:** —
**Resume file:** —
