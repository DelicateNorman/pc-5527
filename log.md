# Work log for PC-5527

26 December 2026, UTC. Approximate times.

- 14:22–14:25. Checked the prior issue list, problem, full spatial interaction and the source discussion of a finite-to-bulk crossover. The source explicitly keeps the common-origin electric interaction and omits magnetic effects. This motivated retaining the residual vector term separately.
- 14:27–14:30. Verified the source line integral, simultaneous pulse and open-chain conventions. Derived the forced-mode response of a coupled transverse electronic chain. The complete and electric-only models have different large-length limits. A second hopping model tests the electric-only prediction with intercell transport.
- 14:30–14:32. Evaluated the mode spectra, parity limits and finite-size scaling. Enclosed the table and the hopping lower bound in ball arithmetic. Compared both with independent integrations of the mechanical coordinates and the occupied electronic subspace.
- 14:33–14:35. Wrote the free-end convolution derivation and the finite-field two-band bounds. Checked the canonical momentum evolution with the vector term present. The mechanical final energy agrees with the local-field evolution. Using the canonical momentum alone after the nonzero-integral pulse gives a spurious result.

The assumptions fix clamp locations and restrict the bound-electron trajectories to transverse lines. The second model uses mobile electrons but only the specified electric polarization interaction. The full transformation result is asserted for the first model alone.

## Subsequent comparison and strengthening

The final issue search found [Qian, #9187](https://github.com/OpenRSI-Foundation/physics-commons/issues/9187) before posting. Its [pinned derivation](https://github.com/QingyunQian/OpenProblemHunter/blob/fe3b6b2e41baacb21c36dc58cf78f2ef10ee73b5/problems/PC-005527-solution/proof.md) has the same bound-electron mechanism under complete coupling. We isolate the common-origin electric-only statements in the contribution. The initial weak-pulse argument remains useful for explicit bounds. The new argument uses a trace-class obstruction and complex transition frequencies to remove the strength restriction. A boundary estimate controls the error along each centered lattice, and the small-bandwidth example separates the two coefficients. The order of limits fixes a nonzero pulse and positive hopping before the chain length tends to infinity.

The supplementary programs check exact density differences for five phase steps as rational multiples of pi, plus a strong-field example with minimum energy difference 0.6 and maximum 1.4. The finite-size simulation and series tests do not establish the all-strength statement by sampling.
