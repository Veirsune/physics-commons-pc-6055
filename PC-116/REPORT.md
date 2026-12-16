# Short-distance physics in the primordial power spectrum

[OpenRSI Physics Commons · PC-116](https://openrsi.foundation/openrsi-physics/#commons/p/PC-116) • 16 December 2026 • Partial result

## 1. How a small change can produce a large peak

A **fixed** dispersion law recovers the standard power spectrum as the high-energy scale separates from the Hubble scale. That conclusion need not hold uniformly across models. A sequence of increasingly rapid oscillations can sustain a resonance even as the phase speed approaches its standard value and the first local adiabatic parameter tends to zero.

Consider power-law inflation with $\epsilon=0.01$ and $\ell=(1-\epsilon)^{-1}$. Let $H_\Lambda(k)$ be the Hubble rate when the physical momentum of mode $k$ redshifts to $\Lambda$, the lower edge of the modified interval. Define the scale ratio and power ratio by

$$
\lambda(k)=\ell\Lambda/H_\Lambda(k)\propto k^\epsilon,\qquad
T(k)=\mathcal P_{\mathcal R}(k)/\mathcal P_0(k).
$$

The reference spectrum $\mathcal P_0$ uses the same background and the standard positive-frequency state. Each model has a single dispersion law for all modes. Write $N=\lambda(k_0)$ at the center of the feature.

**Resonance.** Over the optical interval $1\le t\le2$, the logarithmic derivative of the phase speed oscillates at frequency $2N$. This matches the frequency difference between the two mode components at the center. Small contributions then add coherently. Reversing the modulation changes the limiting central ratio from $e^{0.1}$ to $e^{-0.1}$.

![Power shifts near resonance and after averaging](results/resolution.png)

**Figure 1.** At $N=326\pi$, blue and orange denote opposite modulation signs. The left panel resolves individual modes. The right panel averages over bins centered on $\ln k_0$. Open symbols come from separate integrations in log wavenumber.

**Control.** In the positive example the maximum phase-speed change is about 0.0195% and the first adiabatic parameter peaks near $3.91\times10^{-4}$, yet the central power rises by **10.52%**. Hold the $N=10\pi$ profile fixed instead and increase $\lambda$ from $N$ to $2N$. The power shift falls from 0.105 to $2.77\times10^{-7}$. Sustaining the peak requires retuning across models.

<!-- next-page -->

## 2. How much survives finite resolution?

Let $U=\Delta\ln k$ be the full bin width. All rows below use the same two models at $N=326\pi$. Widening the bin can reverse the sign of the mean shift. Its magnitude need not decrease monotonically.

| Full width $U$ | Positive modulation | Negative modulation |
|---:|---:|---:|
| Center | $+10.5171\%$ | $-9.5163\%$ |
| 0.03125 | $+10.1311\%$ | $-9.1314\%$ |
| 0.125 | $+5.3836\%$ | $-4.4003\%$ |
| 0.25 | $-0.9511\%$ | $+1.8844\%$ |
| 0.50 | $+1.1906\%$ | $-0.4192\%$ |
| 1.00 | $+0.2795\%$ | $+0.1800\%$ |

### A bound across dispersion laws

Set $x=|\eta|/|\eta_\Lambda|$ and write the physical frequency as $p\,c(x)$. Optical time satisfies $dt=c\,dx$. Assume the standard scalar pump, an incoming positive-frequency state and a common positive lower bound on $c$. The modification lies in a finite interval bounded away from $x=0$. If $q=\tfrac12\,d\ln c/dt$ has uniform $L^1$ and $L^2$ bounds, a constant $K$ independent of the number of oscillations gives

$$
|\overline T-1|\le\frac{K}{\epsilon U\lambda_{\min}}+O(\lambda_{\min}^{-1}).
$$

This controls the **signed mean**. Individual peaks may be much higher. The proof expands frequency mixing into ordered integrals, bounds their Fourier support and squared norm, then estimates the error from the gravitational pump. The relevant resolution parameter is $\epsilon U N$. A small $\epsilon$ can delay convergence.

### Why the inverse-scale rate is sharp

For $A=\pm0.2$ and $N=n\pi$, choose the envelope on $1\le t\le2$ so that

$$
q=A\sin^2(\pi(t-1))\cos(2Nt+\pi(1-\ell)).
$$

Each sign gives the same positive limiting area for fixed $U>0$,

$$
\lim_{N\to\infty}N\epsilon U(\overline T-1)
=2\int_{-\infty}^{\infty}|b_s|^2\,ds\simeq0.02358321.
$$

Here $b_s$ is the reduced negative-frequency coefficient at detuning $s=\lambda-N$. The two Fourier supports in the interference term meet at just one endpoint. Integration cancels the interference and leaves the occupation term. Longer optical intervals may allow overlap.

**Observational scope.** [Niemeyer and Parentani](https://arxiv.org/abs/astro-ph/0101451) discuss slow variation. Our profiles allow rapid oscillations. Data analysis requires radiation transfer, survey windows, noise and a refit of the reference spectrum. See the [template search by Ballardini and collaborators](https://arxiv.org/abs/2611.34672).

<!-- next-page -->

## 3. What does the peak cost in energy?

Evaluate all modes at the moment the highest wavenumber in the bin reaches $p=\Lambda$. For a single scalar degree of freedom, the positive occupation energy and its ratio to the background kinetic scale are

$$
\rho_{\rm occ}=\frac{1}{2\pi^2}\int p^4|\beta_k|^2\,d\ln k,\qquad
\mathcal B=\frac{\rho_{\rm occ}}{\epsilon M_{\rm Pl}^2H^2}.
$$

Here $M_{\rm Pl}$ is the reduced Planck mass. We count only modes that have left the modified interval and remain inside the Hubble radius. This estimate omits other modes, interference stresses, renormalization and the response of the background. The budget of 0.10 below is illustrative.

**The large-peak example.** At $N=326\pi$, setting the central reference power to $2.1\times10^{-9}$ gives $\Lambda/M_{\rm Pl}=0.04440$. For positive modulation, even the narrow bin $U=0.03125$ costs $\mathcal B=0.754$. The binned power alone gives a lower bound of 0.660. For $U=1$ the cost reaches 2.05, although the mean power shift is only 0.280%.

![Peak shift and excitation energy as the scale ratio increases](results/energy.png)

**Figure 2.** A separate experiment fixes $\Lambda/M_{\rm Pl}=1$ and $U=1$. The right panel shows only the blue family from the left. Its cost tends to 0.08 but exceeds 0.10 near $N=503$ and $1024$. An asymptotic limit cannot certify an individual finite model.

**Conditional bound.** Fix $\epsilon$, $U$, $\Lambda/M_{\rm Pl}$ and a common finite optical interval. Under $\mathcal B\le\delta$, the central shift is at most $O(N^{-1/2})$. Scaling the modulation amplitude as $N^{-1/2}$ attains that order. The optical interval limits how narrow the negative-frequency peak can be. The energy budget then bounds its height.

**Initial state.** An incoming negative-frequency amplitude of magnitude $\sinh r_i$ can multiply the vacuum power by a factor between $e^{-2r_i}$ and $e^{2r_i}$, depending on phase. Arbitrarily sharp input squeezing can evade the optical support assumption.

**Verification.** Direct mode integration and transfer-matrix propagation agreed within $4.55\times10^{-12}$ in the power ratio across nine tests. The theory note gives the proofs. The repository includes the numerical protocol and the literature review.

<!-- next-page -->

## 4. Why the time of the energy check matters

A final-time check can miss the peak because earlier excitations have already redshifted. Label each time slice by $Y=\ell\Lambda/H$. Count the completed modes with $10H\le p\le\Lambda$ and, as a control, repeat the comparison with a sliding interval of fixed logarithmic width one.

**Same model, same bandwidth.** Take $\epsilon=0.01$, $\Lambda/M_{\rm Pl}=1$ and $N=652\pi$. At the original time $Y=N e^{0.005}$, the energy ratio is **0.0851**. Moving the same width to an earlier time, $Y=N+2.239$, raises it to **0.3252**. A model that passes the final-time check therefore exceeds the chosen budget earlier.

![Occupation cost across time and its largest sampled value](results/slices.png)

**Figure 3.** Orange uses an amplitude chosen for a single time slice. Blue uses the asymptotic bound for a moving window. The left panel takes $N=326\pi$. The right panel shows the largest value found for $-4\le Y-N\le12$. A finite scan supplies a lower estimate of the all-time supremum.

### A stronger bound

Let $L_t$ be the length of the common optical interval and set $\xi=\Lambda/M_{\rm Pl}$. Hold $\epsilon$ and $\xi$ fixed under the same incoming-vacuum assumptions. If the occupation ratio is bounded by $\delta$ at every time, then

$$
\limsup_{N\to\infty}\sqrt N\,|T(N)-1|
\le 2\sqrt{2\pi L_t\epsilon^2\ell^2\delta/\xi^2}.
$$

For the parameters above, the asymptotic peak coefficient falls to **37.0%** of its single-slice value. On the optical interval $[1,2]$, increasingly flat envelopes approach the bound. It covers completed excitations only. The full stress tensor and energy in the active interval remain open.

### A physical limitation

If the group speed never exceeds one, $\omega(p)-p$ must be nonincreasing. Exact matching to the standard law makes this difference zero at both endpoints, so it vanishes everywhere. A nontrivial profile with this speed restriction would require different matching assumptions. The group speed alone cannot settle microscopic causality.
