# Appendix A. Evaluating the launch control

Adapted from the first independent pilot. This appendix computes the expectation of the control for the projected forecast. The launch-only prediction was the original pilot’s first candidate. The new forecast uses it only for centering.

## 1. What is assumed about propagation

Write $R$ for the initial intensity at any fixed position. Let $I$ denote the evolved intensity. Congy and El (2026, v2), Eq. (22), obtain an exponential scale mixture from the input intensity distribution under a semiclassical soliton-gas conjecture. In terms of a unit-mean exponential variable $X$ independent of $R$, this distribution is the law of $RX$. Consequently the model predicts

$$
T(s)=\mathbb{E}\exp(-s/R),\qquad
\mathbb{E}[I^k]=k!\,\mathbb{E}[R^k].
$$

These are distributional statements. They do not assert that the wave intensity at each position literally equals its starting value times an independent random variable. Extending the closure to the finite propagation window is a hypothesis. An exponential $R$ gives the Bessel survival function $B(s)=2\sqrt{s}K_1(2\sqrt{s})$. Agafontsev, Randoux and Suret (2021), Sec. V, reported close agreement with the Bessel density for similar random waves. Neither study guarantees the sign of the small corrections tested here.

## 2. Exact law of this launch ensemble

At one point the deterministic phase shifts can be absorbed into independent uniform phases. With the normalized Fourier powers $p_m$ and their power sums $S_k$, write

$$
R=\left|\sum_{m=-256}^{256}\sqrt{p_m}\,e^{i\phi_m}\right|^2,\qquad
p_m=\frac{e^{-m^2/2048}}{\sum_j e^{-j^2/2048}},\qquad
S_k=\sum_m p_m^k.
$$

Only equal phase multiplicities in the two factors of $R^n$ survive averaging. The multinomial expansion gives an exact coefficient formula

$$
\mathbb{E}R^n=(n!)^2 [z^n]\prod_m I_0(2\sqrt{p_mz}).
$$

Here $I_0$ is the modified Bessel function. In particular, $\mathbb{E}R=1$, $\mathbb{E}R^2=2-S_2$ and $\mathbb{E}R^3=6-9S_2+4S_3$. The fixed amplitudes decrease the second moment relative to the exponential approximation. For this spectrum $S_2=0.008815462242933711$ and $S_3=0.00008973452073922426$. The closure therefore predicts $\mathbb{E}I^2=3.98236907551413$.

### A controlled series for the five tails

The circular random walk has characteristic function $\Phi(u)=\prod_m J_0(2\sqrt{p_mu})$ at radial frequency $2\sqrt{u}$. Two-dimensional radial Fourier inversion and the change of variable from radius to squared radius give

$$
f_R(r)=\int_0^\infty \Phi(u)J_0(2\sqrt{ur})\,du .
$$

Define $F(z)=e^{-z}\prod_m I_0(2\sqrt{p_mz})=\sum_n A_nz^n$. Then $\Phi(u)=e^{-u}F(-u)$. With $g(t)=t\partial_t\log I_0(2\sqrt t)$ the Bessel equation gives $tg'=t-g^2$. Thus $g_1=1$ and

$$
g_n=-\frac1n\sum_{j=1}^{n-1}g_jg_{n-j},\qquad
A_n=\frac1n\sum_{j=2}^n g_j S_j A_{n-j},
\qquad A_0=1,\quad A_1=0 .
$$

Replace $F(-u)$ by its polynomial of degree $N$. Termwise radial inversion of this finite sum yields

$$
f_N(r)=e^{-r}\sum_{n=0}^N c_n L_n(r),
\qquad c_n=(-1)^n n! A_n .
$$

Indeed, differentiating $\int_0^\infty e^{-tu}J_0(2\sqrt{ur})du=t^{-1}e^{-r/t}$ at $t=1$ gives the ordinary Laguerre polynomial identity. In particular $c_2=-S_2/2$ and $L_2(r)=1-2r+r^2/2$. A finite expansion can be signed, so we use it for integration and construct a separate positive forecast.

For $J_k^*(s)=\int_0^\infty r^k e^{-r-s/r}\,dr$ one has $J_0^*=B$, $J_1^*=B+2sK_0(2\sqrt s)$ and $J_k^*=kJ_{k-1}^*+sJ_{k-2}^*$ by integration by parts for $k\ge2$. Substitution gives

$$
T_N(s)=\sum_{n=0}^N c_n \sum_{k=0}^n \frac{(-1)^k}{k!}\binom nk J_k^*(s),\qquad
T_2(s)=B(s)-\frac{S_2}{2}D(s),
$$

$$
D(s)=s\left[\frac{B(s)}2-2K_0(2\sqrt{s})\right].
$$

The finite-mode candidate uses $N=54$. It is smaller than $B$ at all five thresholds. The following bound controls this numerical evaluation under the assumed transform. It says nothing about the accuracy of the propagation model.

### Uniform truncation bound

Let $h=60$, $V=80$, $N=54$. For these powers $V\max p_m<1$. The recurrence implies $g_n=(-1)^{n-1}b_n$ with $0<b_n\le1$ by induction. Within $|z|<1/\max p_m$ the logarithmic series for $F(-z)$ has only nonpositive coefficients, since the linear term cancels. Convergence follows from the bound on $b_n$. Exponentiating gives the analytic product because their Taylor coefficients agree at zero. In particular $0<\Phi(u)\le e^{-u}$ for $0\le u\le V$, and the triangle inequality for the exponential series yields

$$
\sum_n |A_n|h^n \le \frac{1}{F(-h)}
=\frac{e^{-h}}{\Phi(h)}
\le M=\frac{e^{-h}}{\prod_m(1-x_m+x_m^2/4-x_m^3/36)},\quad x_m=hp_m .
$$

The last step uses the alternating series with $0\le x_m<1$. All lower bounds are positive. On $[0,h]$ the Fourier remainder is bounded by $M e^{-u}(u/h)^{N+1}$. Above $h$ bound the truncated transform by $M e^{-u}(u/h)^N$. On $[h,V]$ the exact transform integrates to at most $e^{-h}$.

For $t>0$ use $|J_0(t)|\le\sqrt{2/(\pi t)}$. To see this, put $y=\sqrt t J_0(t)$ and $Q=1+1/(4t^2)$. Then $y''+Qy=0$ and the derivative of $y^2+(y')^2/Q$ is $-Q'(y')^2/Q^2\ge0$. Its limit is $2/\pi$ by the standard large-argument asymptotics of $J_0$ and $J_1$. Apply this estimate to the central 121 modes and use $|J_0|\le1$ elsewhere. Direct integration bounds the absolute Fourier tail beyond $V$ by

$$
U=\frac{4V}{117}\prod_{m=-60}^{60}(\pi^2p_m V)^{-1/4}<2\times10^{-22}.
$$

Since the inversion kernel has modulus at most one, the global density error is bounded by

$$
E=M\left(\frac{(N+1)!}{h^{N+1}}+\frac{N!}{h^N}\right)+e^{-h}+U .
$$

The true launch has support below $(\sum_m\sqrt{p_m})^2<161$. On $[161,\infty)$ Cauchy–Schwarz and Laguerre orthogonality bound the absolute mass of $f_N$ by $e^{-161/2}(\sum c_n^2)^{1/2}\le M e^{-161/2}$, since $n!\le h^n$ for $n\le N$. The kernel in $T$ is bounded by one. Consequently

$$
\sup_{s\ge0}|T(s)-T_{54}(s)|\le 161E+Me^{-161/2}<6\times10^{-18}.
$$

The script in **prediction.py** checks the inequalities using 384-bit Arb ball arithmetic, including the rounding of all five probabilities. An independent Gauss–Legendre integration of the characteristic function in **checks.py** gives a numerical cross-check. The calculation is conditional on the stated weights and closure. Changing either requires revisiting the bounds.

## Sources

1. [Physics Commons PC-338](https://openrsi.foundation/openrsi-physics/#commons/p/PC-338) and [the official task](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/main/tasks/PC-000338). The [review on issue 747](https://github.com/OpenRSI-Foundation/physics-commons/issues/747#issuecomment-7675960359) motivated independent evaluation.
2. [Congy and El (2026), v2](https://arxiv.org/pdf/2605.06306), especially Eqs. (16), (22) and (23). The soliton-gas resolution is conjectural.
3. [Agafontsev, Randoux and Suret (2021)](https://arxiv.org/pdf/2003.03218), Fig. 4 and Eq. (24). [Congy et al. (2024)](https://arxiv.org/html/2307.08884v2) on kurtosis.
4. [Helstrom (1999)](https://carmamaths.org/resources/jon/Preprints/Papers/Walks/Densities%20of%20walks/Papers/helstrom.pdf) and [Abdi, Hashemi and Nader-Esfahani](https://web.njit.edu/~abdi/srv.pdf) on random phasors and Laguerre methods. We claim no priority for these methods.
5. NIST Digital Library of Mathematical Functions, [Bessel asymptotics](https://dlmf.nist.gov/10.17), [modified Bessel integrals](https://dlmf.nist.gov/10.32) and [Laguerre generating functions](https://dlmf.nist.gov/18.12).

