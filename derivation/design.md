# Protocol for the second independent PC-338 study

13 December 2026. Internal timestamp and checksum record only. No external registration.

## Development

The 64 pairs from the first pilot are now development data. We have seen their outcomes and the earlier 24-launch results. An exploratory comparison included analytic and empirical directions and split-sample checks using the earlier pilots. The main new forecast uses only the 64 pilot pairs. We first subtract the known-mean launch control from the average of the two grids. In the metric of the loss, remove two directions from the estimated improvement over Bessel. These are the mean difference between grids and the leading principal component of initial-condition controls. The latter captures about 93.5% of weighted control variance. Use half the remaining correction. This gives the minimax regret for the modeling assumption that anywhere from none to all of the projected departure transfers. This assumption is a design choice, not a theorem about the PDE. Represent it with a nonnegative four-exponential law matching the five probabilities and the Bessel first two intensity moments before rationalization.

## Frozen forecast and fresh data

The forecast has SHA-256 47bdd3e1a0947c3cf294d1307197be337790322cd25a47d3729eca85e57bd6e5 and probabilities in parts per billion 11045437, 3433516, 1255273, 500202, 212781. No post-test changes or additional forecasts. Neither the organizers' benchmark outcomes nor the previous entrant's parameters enter our calculation. The public discussion on issue 747 was seen previously. No official run in this investigation.

Use PCG64 with SeedSequence([71259583,30,i]) for i=0 through 79. The first two grids are 24,576 points with 256 steps per unit and 32,768 points with 384. Increase step counts only for failures of the pre-existing mass and Hamiltonian drift checks. The main test is the unadjusted, rounded worst score over the two grids and the 81 full or deleted-launch samples for each grid. Report all passes or failures. Give launch-level uncertainty for means and paired bootstrap sensitivity of the worst score. Pair by seed, never by individual pixels. Control-adjusted summaries, if any, are supplementary.

For a planned resolution check use the first 16 fresh launches again at 40,960 points with 512 steps per unit. Separately, an extension of the original pilot on its first 16 launches at this higher resolution started before locking the forecast. Only drift and runtime were monitored during design. The additional grid is for sensitivity analysis. Neither set of 16 replaces the full 80 for the main test. The grid and propagation step change together. A third grid cannot prove continuum convergence.

On the new runs also record higher-invariant drift, discarded cubic energy, and the exceedance counts of the same spatial interpolant at double density. These are diagnostic only. Do not discard launches on the basis of these measures or the outcome. Report stability of the correction alongside stability of the actual estimated rates.
