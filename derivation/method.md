# A tail forecast insensitive to two estimated sources of error

## Scope and context

This work studies the finite-distance, one-point prediction milestone of [Physics Commons PC-338](https://openrsi.foundation/openrsi-physics/#commons/p/PC-338). The full problem asks about stationary turbulence and experiments. Our law is a decision rule for a specified loss on a finite set of intensities. Physical convergence, stationarity and experimental validation are separate questions.

The first pilot found an appreciable change in the second intensity moment under spatial refinement. Its model based on that moment won 125 of 130 local comparisons but lost the worst one. We therefore changed the question for this study. Is there a component of the departure from Bessel that improves the prediction even if the grid bias and the dominant fluctuation between launches are unknown?

We treat the earlier 64 paired launches as development observations. All choices, including the two nuisance directions and the half-strength rule, preceded access to the new 80-launch outcomes. We examined other directions in development. No official replay counts, official calibration values, previous entrant's fitted coefficients or fitted predictions enter this calculation. Our own per-threshold development data do enter it. This is an empirically estimated correction with an analytical robustness argument.

## 1. A control from the starting wave

Let $q_{ij}$ be the five-dimensional vector of observed exceedance frequencies for launch $i$ and numerical grid $j$. The two grids use the same phases. All spatial and propagation samples of one launch are grouped together. Let $b_s=2\sqrt{s}K_1(2\sqrt{s})$ be the Bessel survival law at $s=8,12,16,20,24$.

For the initial intensity $R_i(x)$, define

$$
C_i(s)=\frac1M\sum_{k=0}^{M-1}\exp[-s/R_i(x_k)],\qquad
T_s=\mathbb E C_i(s),\qquad M=4096 .
$$

The exponential kernel is motivated by the semiclassical statistics of [Congy and El, Eq. (22)](https://arxiv.org/pdf/2605.06306). The phases at each fixed point remain independent and uniform because we add only deterministic phase shifts. Therefore $T_s$ equals the single-point integral over the known random walk of complex amplitudes for any fixed set of sample points. This holds even when the evolved intensity has a different distribution from the one predicted by that theory. The first pilot derived $T$ by a finite-phasor calculation. The companion launch appendix gives its numerical error bound. **prediction.py** independently computes the corresponding integrals with Arb, and **checks.py** compares them to radial Fourier quadrature.

Our estimate of the tail departure, averaged over the development grids, is

$$
m=\frac1{64}\sum_i\left(\frac{q_{i1}+q_{i2}}2-C_i\right)+T-b .
$$

For a fixed numerical method the centered control has expectation zero. Removing it is a variance reduction device. It does not grant independence to points along the wave, remove systematic solver bias, or require the semiclassical conjecture to be true.

## 2. Geometry of the score

Write $V=\mathrm{diag}(1,2,4,8,16)$, $\langle x,y\rangle_V=x^\top Vy$, and $S=V^{1/2}$. The difference in mean weighted binary Brier loss between a candidate $b+d$ and $b$ is

$$
L(d,q)=\|d\|_V^2-2\langle d,q-b\rangle_V.
$$

The term in $q^2$ cancels. For a reference frequency vector $q$ and perturbation $a$, the exact change in loss difference is $-2\langle d,a\rangle_V$. This identity motivates two directions.

1. Let $g$ be the mean of $q_{i1}-q_{i2}$ over the original 64 pairs. This estimates the leading change when the numerical resolution is altered. Both the step and the grid change between these two settings.
2. Find the leading unit eigenvector $e$ of the empirical covariance of $SC_i$. Let $u=S^{-1}e$. This direction describes the largest variation of the launch predictions. It accounts for 93.48% of the weighted variance of the development controls. Its sign has no significance.

Let $A=[Sg, Su]$ and let $P$ be orthogonal projection onto the complement of the column space of $A$. We compute the projection by singular value decomposition. Set

$$
w=S^{-1}PSm,\qquad d=\tfrac12 w .
$$

The constraints are imposed on the changes in prediction. They do not assert that individual threshold probabilities have converged. The two development directions have a weighted cosine of about 0.948, so the component distinguishing them is subject to estimation uncertainty.

**Invariance.** For any real numbers $a,c$ and any admissible frequency vector $q+ag+cu$,

$$
L(d,q+ag+cu)=L(d,q).
$$

This follows immediately from orthogonality. The statement applies to the two estimated directions. It makes no guarantee about a new grid shift outside their span. With probability rounding, the residual sensitivity is exactly computable by substituting the rounded $d$. On the development data the difference between the two rounded mean scores has magnitude about 0.132 in units of one trillionth. Agreement there is built into the design.

**Choice of one half.** We consider uncertainty about how much of the projected signal transfers. Specifically, assume the true departure is $ag+cu+t w$, for unknown $0\le t\le1$. Among corrections orthogonal to $g,u$, the oracle that knows $t$ would use $tw$ in the unconstrained vector space. The regret of $\alpha w$ relative to that oracle is $(\alpha-t)^2\|w\|_V^2$. Its worst value over this interval is minimized at $\alpha=1/2$. The assumption about $t$ is a modeling choice. It is not implied by the nonlinear Schrödinger equation. The argument establishes a minimax regret statement in the projected quadratic problem. It does not prove that the resulting distribution is an optimal solution to PC-338.

**When improvement can fail.** If an extra residual $e_*$ accompanies the departure, then

$$
L(w/2,q)=(1/4-t)\|w\|_V^2-\langle w,e_*\rangle_V .
$$

Without the residual, more than one quarter of the projected signal must transfer for strict improvement. With an unknown residual of norm at most $\rho$, a sufficient unrounded condition is $t>1/4+\rho/\|w\|_V$. This is a conditional bound, not a confidence interval. Our primary test treats the frozen forecast exactly as stored.

## 3. A single admissible distribution

We solve eight numerical matching equations. For four exponential components with weights $a_j$ and means $\mu_j$, the desired constraints are

$$
\sum_j a_j=1,\qquad \sum_j a_j\mu_j=1,\qquad
\sum_j a_j\mu_j^2=2,\qquad
\sum_j a_j e^{-s/\mu_j}=b_s+d_s
$$

at the five thresholds. The third condition fixes the intensity second moment at four before rationalization. This prevents a forecast that gains by changing only the second moment. A Bessel weight of zero is permitted. The search uses positive means and nonnegative masses with Gauss–Laguerre initialization. A numerical solution exists for this target. We make no general existence or uniqueness claim.

With common denominator $10^{14}$, we round masses and first-moment contributions, correcting the first component to enforce both sums exactly. Their ratios define the component means. The positive rational mixture is a globally valid survival law. **fit.py** verifies exact mass and mean and checks the five rounded probabilities by interval arithmetic. The largest compression error at the five thresholds is below $6\times10^{-16}$. The encoded second moment differs from four by less than $2\times10^{-13}$. Behavior between or beyond the five thresholds has no independent guarantee.

## 4. Prospective check

For rates computed from the 80 fresh launches on each main grid, form the 81 paired samples given by the full set and each possible single omission. The loss difference is affine in the vector of rates, so the worst point on each segment joining the two grid vectors is at an endpoint. There are 162 endpoint comparisons using the same 80 independent launches. These are not 162 independent experiments.

The probabilities used for scoring are rounded to parts per billion. We multiply the weighted loss difference by $10^{12}$ and round the largest result upward to the nearest integer. For a true decrease at this precision the maximum must be at most $-1$ in the scaled units. The primary scores use the raw observed counts. Exact integer sums and rational division are used in **evaluate.py**. **audit.py** separately reconstructs success and failure contributions to each binary Brier score before subtracting, and checks every endpoint. It does not import the analysis routine.

The mean-loss intervals use the standard deviation across launch-level differences and a two-sided Student t critical value. A paired bootstrap draws 80 launch IDs with replacement, keeping both resolutions for every draw. We use 50,000 repetitions. Removing the smallest launch loss maximizes the remaining average, so we can recompute the worst deletion in each resample without enumerating all omissions. The resampling fraction is a sensitivity measure conditional on the observed sample. It is not a pass probability for the official evaluation. No fitting or forecast selection took place on the fresh 80. No pixel-level independence assumptions enter the intervals.

## 5. Why conservation of power and energy may be insufficient

For the normalized focusing equation $i\psi_z+\psi_{xx}+|\psi|^2\psi=0$, let $I=|\psi|^2$ and use spatial averaging brackets. In addition to power and ordinary Hamiltonian, consider

$$
H_4=\left\langle|\psi_{xx}|^2-3I|\psi_x|^2-\tfrac12 I_x^2+\tfrac12 I^3\right\rangle .
$$

This follows from the periodic invariant in [Alejo, Fanelli and Muñoz, Eq. (3.4)](https://arxiv.org/pdf/2008.11590) by subtracting a linear combination of the lower invariants and a constant. Indeed their normalized functional is $H_4+3H_2+\frac32\langle I\rangle-\frac12$, with $H_2=\langle|\psi_x|^2-I^2/2\rangle$. The continuum flow preserves all three for smooth periodic data. The exact Fourier–Galerkin ODE preserves the first two because it is itself a phase-invariant Hamiltonian system. The higher integral need not be conserved after projection. Numerical time stepping can also contribute to its drift. The diagnostic alone cannot identify which error dominates.

Let $P_K$ project onto the retained Fourier modes $|m|<N/4$. For the same computed field, the discarded part of the cubic forcing is $(1-P_K)(I\psi)$. We record the fraction

$$
\eta=\frac{\|(1-P_K)(I\psi)\|_2^2}{\langle I^3\rangle},
$$

where the squared norm includes division by the period. The numerator is the sum of squared normalized Fourier coefficients outside the retained band. This quantity is a direct diagnostic of unresolved nonlinear forcing for the computed field. It is not a bound on errors in the solution or the tail probability. We compute $H_4$ and $\eta$ at twice the sampling density. This is sufficient because the maximum Fourier index of a degree-six product is less than $6N/4<2N$, and the entire cubic is representable on that grid. We also sample threshold crossings on this dense interpolant. That changes only the counting rule. Increasing the retained Fourier band in a new evolution changes the dynamics.

The additional spatial resolution uses 16 matched phases. Both the integration step and the band change. The two smaller subsets of 16, one from the earlier pilot and one from validation, are reported separately. Neither replaces the primary validation sample. See **reports/refinement.json** and **reports/development.json**.

## Sources and provenance

- [Physics Commons PC-338](https://openrsi.foundation/openrsi-physics/#commons/p/PC-338), [gated task and checker](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/main/tasks/PC-000338), [review discussion](https://github.com/OpenRSI-Foundation/physics-commons/issues/747#issuecomment-7675960359). The review discussion was seen before the first pilot. The project and original sources should be credited in any public work.
- [Agafontsev, Randoux and Suret, Phys. Rev. E 103, 032209 (2021)](https://arxiv.org/pdf/2003.03218), Secs. III and V, Fig. 4 and Eq. (24). These authors studied initial random waves, the Bessel approximation and numerical control of invariants.
- [Congy and El, arXiv:2605.06306v2](https://arxiv.org/pdf/2605.06306), Eqs. (16), (22) and (23). The soliton-gas assumption motivates the launch control but is unnecessary to show that centering it leaves the expected frequency unchanged.
- [Alejo, Fanelli and Muñoz, arXiv:2008.11590](https://arxiv.org/pdf/2008.11590), Eqs. (3.3) and (3.4). The extra invariant supplies a sensitive numerical check.
