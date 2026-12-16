# Uniform decoupling, resonant exceptions and a conditional energy bound in power-law inflation

Research note for [OpenRSI Physics Commons PC-116](https://openrsi.foundation/openrsi-physics/#commons/p/PC-116) · 16 December 2026 · Research draft, revision 2

**Scope.** We study linear scalar perturbations with an unmodified pump field and a positive dispersion relation that returns to the standard law outside a finite interval of physical momenta. The initial state is the incoming vacuum unless explicitly changed. The moving-slice extension in Section 8 strengthens the fourth statement.

1. For a **fixed** profile the power ratio approaches one at high scale separation. A family of increasingly structured profiles can evade this pointwise limit even with a vanishing first local WKB diagnostic.
2. With uniform bounds on the first logarithmic derivative in optical time, the signed mean power shift in a band of width $D$ in the scattering parameter, beginning at $L>0$, is at most $K/D+O(1/L)$ in magnitude. The order is attained even for a fixed nonzero logarithmic interval in wavenumber.
3. An explicit family has center ratios tending to $e^{\pm0.1}$. Each sign has the same **positive** limiting integrated excess. At bounded resolution in the scattering variable the worst-case bias need not vanish.
4. If a specified positive subhorizon occupation-energy budget is imposed across a fixed interval, the center shift is uniformly $O(N^{-1/2})$. The asymptotic coefficient is optimal for the stated optical support and this single-band condition. The budget is a hypothesis about excitations. A renormalized stress tensor and its gravitational response require further physics.

## 1. Modes and scales

Take constant $0<\epsilon=-\dot H/H^2<1$, $\ell=(1-\epsilon)^{-1}$, $a_{\rm bg}\propto(-\eta)^{-\ell}$ and the standard scalar pump $z=a_{\rm bg}\sqrt{2\epsilon}\,M_{\rm Pl}$, where $M_{\rm Pl}$ is reduced. Thus $z''/z=g/\eta^2$ with $g=\ell(\ell+1)$. Set
$$
 p=k/a_{\rm bg},\quad p(\eta_\Lambda)=\Lambda,\quad x=\frac{-\eta}{|\eta_\Lambda|},\quad
 \lambda=k|\eta_\Lambda|=\frac{\ell\Lambda}{H_\Lambda(k)}\propto k^\epsilon.
$$
Here $H_\Lambda$ is evaluated at $p=\Lambda$. Since $p/\Lambda=x^\ell$, the law $\omega_{\rm phys}=p\,c((p/\Lambda)^{1/\ell})$ defines a single function of physical momentum shared by **all** modes in each model. Up to the common canonical normalization $1/\sqrt{2k}$,
$$
 v_{xx}+\left[\lambda^2c(x)^2-\frac{g}{x^2}\right]v=0,\qquad
 h(y)=e^{i\pi(\ell+1)/2}\sqrt{\frac{\pi y}{2}}H^{(1)}_{\ell+1/2}(y).
$$
At large $x$ impose $v=h(\lambda x)\sim e^{i\lambda x}$. This is a mathematical incoming boundary condition. It can equivalently be set at the upper edge by Hankel matching. At small $x$ write $v=\alpha h+\beta h^*$. The Wronskian and the growing part of $h$ give
$$
 |\alpha|^2-|\beta|^2=1,\quad h(y)\sim e^{i\pi\ell/2}C_\ell y^{-\ell},\quad
 C_\ell=\frac{2^\ell\Gamma(\ell+1/2)}{\sqrt\pi},\quad
 T=\frac{\mathcal P_{\mathcal R}}{\mathcal P_0}=|\alpha+\zeta\beta|^2,\quad \zeta=e^{-i\pi\ell}.
$$
The reference power is $\mathcal P_0=C_\ell^2(\Lambda/M_{\rm Pl})^2/(8\pi^2\epsilon\lambda^{2\ell})$. This follows by taking $k^3 |v|^2/(4\pi^2 k z^2)$ at late time. At Hubble exit $H_*=\Lambda(\ell/\lambda)^\ell$. Exact de Sitter makes $\lambda$ independent of $k$ and the scalar clock degenerates. None of the finite-band conclusions uses $\epsilon=0$.

Assume $c$ is absolutely continuous, $c\ge m>0$ with $m\le1$, and $c=1$ outside $[a,b]$, $a>0$. Define optical time $t=a+\int_a^x c(u)\,du$, $d=t(b)$, and
$$
 q=\tfrac12\partial_t\ln c=\frac{c_x}{2c^2},\quad Q=\|q\|_{L^1(dt)},\quad W_2=\|q\|_{L^2(dt)}.
$$
Use common upper bounds on $Q,W_2$ and common lower bounds on $a,m$ when considering families. Section 5 also fixes a common optical interval $[a,d]$ containing the supports. These assumptions allow rapid oscillations in $q$.

## 2. Explicit uniform bounds

Define $A,B$ at each point by
$$
 v=c^{-1/2}(Ae^{i\lambda t}+Be^{-i\lambda t}),\qquad
 v_x=i\lambda c^{1/2}(Ae^{i\lambda t}-Be^{-i\lambda t}).
$$
Differentiation gives $Y_t=(M+P)Y$ for $Y=(A,B)^t$, with
$$
 M=\begin{pmatrix}0&q e^{-2i\lambda t}\\q e^{2i\lambda t}&0\end{pmatrix},\quad
 P=\frac{g}{2i\lambda c^2x^2}
 \begin{pmatrix}1&e^{-2i\lambda t}\\-e^{2i\lambda t}&-1\end{pmatrix}.
$$
Propagate from $+\infty$ down to $a$, then apply the inverse of the unmodified propagation from $+\infty$ to $a$. The coordinate origins agree on the left. On the right $t-x$ is constant and we absorb a unit phase into the incoming column. This comparison returns the exact Hankel coefficients up to that common phase. Write $(A_0,B_0)$ for the first column when $P$ is deleted on both branches and $T_0=|A_0+\zeta B_0|^2$.

In the induced 1-norm the integrated sizes of $M,P$ along this concatenated path are at most $Q,E/\lambda$ respectively, where $E=g(1+1/m)/a$. For the first branch use $dt=c\,dx$ and on the second use $c=1$. Expanding the ordered series and discarding terms with no pump insertion gives
$$
 \|(\alpha,\beta)-(A_0,B_0)\|_1\le e^Q(e^{E/\lambda}-1),\qquad
 |T-T_0|\le R(\lambda)=e^{2Q}(e^{2E/\lambda}-1).
$$
The second inequality uses the difference of squares and the two column norms. In the first inequality the phase convention is the one just specified.

The pump-free series has ordered integration variables $a<t_1<\cdots<t_j<d$ and weights $(-1)^j\prod_i q(t_i)$. For odd $j$ the entry $B_0$ has phase $2i\lambda S$, $S=t_1-t_2+\cdots+t_j\in[a,d]$. For even positive $j$ the entry $A_0-1$ has $S=-t_1+t_2-\cdots+t_j\in[0,d-a]$. In particular each is a Fourier transform of a finite absolutely continuous measure, by integrating first over $t_1$. Riemann–Lebesgue and the majorant $Q^j/j!$ prove fixed-profile convergence. A uniform bound on the variation of the zero-extended $q$ would also give a pointwise $O(1/\lambda)$ rate by integrating this first variable by parts.

Plancherel on the first variable with the others fixed gives an $L^2(0,\infty;d\lambda)$ norm at most $\sqrt{\pi/2}W_2$. The half-line factor uses real $q$ and frequency $2\lambda$. Minkowski and the remaining ordered simplex give
$$
 \|B_0\|_2\le B_*=\sqrt{\pi/2}W_2\cosh Q,\qquad
 \|A_0-1\|_2\le A_*=\sqrt{\pi/2}W_2\sinh Q.
$$
For any interval $I=[L,L+D]$, $|\int_I B_0\,d\lambda|\le\sinh Q/a$, since the odd orders have $S\ge a$. Flux conservation implies
$$
 T_0-1=2|B_0|^2+2\,\mathrm{Re}\{\zeta[B_0+(A_0-1)^*B_0]\}.
$$
Consequently, with $K=2B_*^2+2A_*B_*+2\sinh Q/a$,
$$
 \left|\frac1D\int_I(T-1)\,d\lambda\right|\le\frac K D+R(L),\quad
 \left[\frac1D\int_I(T-1)^2d\lambda\right]^{1/2}\le\frac{2 e^Q B_*}{\sqrt D}+R(L).
$$
For the RMS use $|T_0-1|\le 2|B_0|(|A_0|+|B_0|)$. The signed bound does not control the mean absolute deviation at the same rate.

For a nonnegative normalized density $w$ of bounded variation on $I$, integrate the bounded primitive of $T_0-1$ by parts. The first upper bound becomes $K(|w(L+D)|+\mathrm{Var}_I w)+R(L)$. A top hat of width $U=\Delta\ln k$ has $w=1/(\epsilon U\lambda)$, giving $K/(\epsilon U L)+R(L)$. This is a resolution statement about ratios. Instrumental transfer functions, likelihoods and a baseline refit are separate steps.

## 3. A sequence with small local WKB parameter and a finite peak

Take $a=1,d=2$, $N=n\pi$ with integer $n\ge2$, $w(t)=\sin^2(\pi(t-1))$ on $[1,2]$, zero elsewhere, and
$$
 q_N(t)=A\,w(t)\cos(2Nt+\phi),\quad \phi=\pi(1-\ell),\quad
 c(t)=\exp\left(2\int_1^t q_N\right),\quad x(t)=1+\int_1^t c^{-1}.
$$
Here the symbol $A$ denotes the signed real modulation amplitude. The trigonometric polynomial has zero overlap with the carrier, so $c=1$ on both sides. The physical upper endpoint is $x(2)$. For $|A|\le0.2$ the support is contained in $[1,3]$. Integration by parts yields $\sup|c-1|=O(|A|/N)$. Also $Q\le |A|/2$ and $W_2^2=3A^2/16$. For $\Omega=(\lambda^2c^2-g/x^2)^{1/2}$, $\lambda\asymp N$, on $x\ge1$,
$$
 \frac{|\Omega_x|}{\Omega^2}=\frac{|2\lambda^2 c^3q_N+g/x^3|}{(\lambda^2c^2-g/x^2)^{3/2}}
 =O(|A|/N+N^{-3}).
$$
No assumption of slow variation of this diagnostic is made. Group speeds $c+xc_x/\ell$ may exceed one. This construction tests a mathematical class of dispersion relations and supplies no causal ultraviolet completion.

Set $s=\lambda-N$. In the lower off-diagonal entry of $M$ the two frequencies are $2s$ and $2(\lambda+N)$. Keep only
$$
 \mathcal M_s=\begin{pmatrix}0&f^*e^{-2ist}\\ f e^{2ist}&0\end{pmatrix},
 \qquad f(t)=\tfrac A2 e^{-i\phi} w(t).
$$
Denote the column propagated from 2 down to 1 by $(a_s,b_s)$. The Duhamel difference is an integral of the discarded oscillation between the exact and reduced propagators. The propagators have uniformly bounded norms and total variations, since the coefficients have bounded integrals in absolute value. One integration by parts bounds the difference by $O(|A|/(\lambda+N))$ uniformly on each fixed relative band $0<c_1\le\lambda/N\le c_2<\infty$. The full pump adds $O(1/N)$. At $s=0$ the retained matrices commute. With $r=A/4$ one gets
$$
 a_0=\cosh r,\quad b_0=-e^{-i\phi}\sinh r,\qquad T(N)\longrightarrow e^{A/2}.
$$
For a fixed detuning interval of nonzero finite width containing zero, the two signs of $A$ have the same $a_s$ and opposite $b_s$. The mean of their limiting excesses is the positive bin mean of $2|b_s|^2$. This precludes a uniform zero limit for bounded centered bandwidths, including a shrinking one by continuity. A fixed profile with $N$ held constant as $\lambda\to\infty$ still satisfies Section 2.

## 4. The signed area of a single resonance

We show convergence of the **individual** signed areas, so cancellation between the two experiments is unnecessary. Fix intervals $I_N$ within the relative band above whose left and right distances from $N$ both diverge.

**Tail control.** For the pump-free problem an incomplete propagation from 2 to any interior point has second component bounded by $C|A|/(1+|s|)$. For $|s|\ge1$ integrate the two oscillations in $B'_0$ by parts once, using bounded variation of the first component. For the complete interval the endpoint terms vanish because $w(1)=w(2)=0$. Integrate the term containing $w'$ by parts once more, using bounded variation of $w'$ and of the first component. In the term containing the derivative of the first component, that derivative is bounded by $|A|\|w\|_\infty$ times the incomplete second component. Thus $|B_0|\le C|A|/(1+s^2)$, uniformly for bounded $A$.

For clarity, the crude pump bound of Section 2 alone could leave order-one integrated error. On the two branches of the concatenated path first omit the **off-diagonal** pump terms while retaining the diagonal ones. The error in doing so is $O(N^{-2})$. Indeed, in the exact Duhamel formula each insertion carries $1/\lambda$, the phase $e^{\pm2i\lambda t}$, and the integrable weight $g/(2c^2 x^2)$ of uniformly bounded variation. Its variation is bounded using monotonicity of $x$, $c\ge m$ and $\mathrm{Var}\ln c=2Q$. The remaining factors are propagators of bounded variation as before. Integration by parts on each branch gives the extra inverse power with finite boundary terms. Infinite endpoints are taken by integrable tails.

The retained diagonal is purely imaginary. Remove it by a diagonal unitary rotation starting at the incoming end. The rotated lower entry is the previous one times a phase factor of modulus one with derivative $O(1/N)$ and, on $[1,2]$, derivative of total variation $O(1/N)$ by the same weight bound. The preceding two integrations by parts apply to the resulting complex envelope, with the same zero endpoints and uniform derivative bounds. The final diagonal rotation leaves magnitudes unchanged. Hence
$$
 |\beta_N(N+s)|\le C\left(\frac{|A|}{1+s^2}+\frac1{N^2}\right).
$$
All constants here may depend on the chosen relative band and envelope. On that band $|s|\le C' N$, so $|T-1|$ has an integrable majorant in detuning independent of $N$.

**Interference.** By the ordered expansion of Section 2 the Fourier densities of $a_s-1$ and $b_s$ are supported on $[0,1]$ and $[1,2]$ respectively. They belong to $L^2$ by the same full-line Plancherel argument, now allowing complex $f$. Hence $\int_{\mathbb R}(a_s-1)^*b_s\,ds=0$, since the supports intersect on a null set. Also $b_s\in L^1$ by the tail bound for the reduced problem. Fourier inversion at zero gives $\int b_s\,ds=0$. Dominated convergence then yields
$$
 \lim_{N\to\infty}\int_{I_N}(T-1)d\lambda
 =\mathcal S=2\int_{\mathbb R}|b_s|^2ds>0.
$$
For centered fixed $U=\Delta\ln k>0$, multiplication by $N/\lambda$ gives $N\epsilon U(\overline T-1)\to\mathcal S$. Thus the order for fixed logarithmic bandwidth is sharp. The coefficient uses the separation of the two Fourier supports for this optical interval. Longer intervals can have nonzero integrated interference.

**Independent identity for the limiting integral.** The defocusing scattering trace identity gives $\int_{\mathbb R}\ln(1+|b_s|^2)\,ds=\pi\|f\|_2^2$. Here is a proof in these conventions. The even ordered series makes $a_z$ analytic for $\mathrm{Im}\,z>0$ and continuous on its closure, tending uniformly to one at infinity by the compact integrable Fourier density on $[0,1]$ (approximate by step functions). It has no zero there. For an upper-half-plane zero the fields $R=e^{izt}a(t),\,L=e^{-izt}b(t)$ of the right incoming column would decay at both infinities, contradicting
$$
 (|R|^2-|L|^2)'=-2\,\mathrm{Im}(z)(|R|^2+|L|^2).
$$
On the real axis use flux conservation. The second-order simplex at $z=iY$ is $\|f\|_2^2/(2Y)+o(Y^{-1})$ by the one-sided exponential approximate identity. Higher pairs are $O(Y^{-2})$ in total by bounding each pair independently by $\|f\|_\infty^2/(2Y)$ on the unit interval for large $Y$. Apply the half-plane Poisson formula to bounded harmonic $\log|a_z|$ at $iY$, multiply by $Y$ and let $Y\to\infty$. The real boundary value is $\tfrac12\log(1+|b_s|^2)$ and is integrable. This proves the identity. With $u=\sinh^2(|A|/4)$ we obtain
$$
 \frac{3\pi A^2}{16}\ \le\ \mathcal S\ \le\ \frac{3\pi A^2}{16}\frac{u}{\log(1+u)}.
$$
The upper bound uses $|b_s|^2\le u$ from the odd series. For $|A|=0.2$, numerical integration gives $\mathcal S\simeq0.02358321$.

## 5. Energy budget and sharp pointwise rate

All statements in this section use **one** positive diagnostic on **one** common time slice. They do not impose semiclassical Einstein equations. Fix $U>0$, $\epsilon$ and $\xi=\Lambda/M_{\rm Pl}>0$. Take $k=k_0 e^v$ for $-U/2\le v\le U/2$ and $\lambda=N e^{\epsilon v}$. Here $N=\lambda(k_0)$ may be any large number. Require the modification to have ended by $p=\Lambda$, so $a\ge1$. Evaluate when the highest wavenumber reaches that momentum. Then $p=\Lambda e^{v-U/2}$, $H=\ell\Lambda/(N e^{\epsilon U/2})$. All these modes are subhorizon at large $N$. For one scalar degree of freedom, set
$$
 \rho_{\rm occ}=\frac1{2\pi^2}\int_{-U/2}^{U/2}p^4|\beta|^2\,dv,\qquad
 \mathcal B=\frac{\rho_{\rm occ}}{\epsilon M_{\rm Pl}^2H^2}.
$$
This is the positive massless particle contribution in the post-window subhorizon approximation. Contributions during the modification, interference in a stress tensor, other modes, subtraction terms and changes to the clock sector need separate modeling. The denominator is a chosen kinetic scale. For a budget $\mathcal B\le\delta$,
$$
 N\int_{I_N} u_N(\lambda)|\beta(\lambda)|^2\,d\lambda\le C,\quad
 u_N=(\lambda/N)^{4/\epsilon-1},\qquad
 C=2\pi^2\epsilon^2\ell^2\delta\,e^{(2-\epsilon)U}/\xi^2,
$$
where $I_N=[N e^{-\epsilon U/2},N e^{\epsilon U/2}]$. This follows by $dv=d\lambda/(\epsilon\lambda)$.

**Claim.** For all incoming-vacuum families of Section 1 with a common optical support $[a,d]$ and this budget,
$$
 \limsup_{N\to\infty}\sqrt N\,|T(N)-1|
 \le 2\sqrt{(d-a)C/\pi}.
$$
To prove it, select a smooth compactly supported function $\chi$ equal to one on $[a,d]$ and let $J(y)=\pi^{-1}\int\chi(t)e^{2iyt}\,dt$. The support of the odd series gives the exact reproducing formula $B_0=J*B_0$ on the full real line. The complement of $I_N$ contributes $o(N^{-1/2})$ at the center by rapid decay of $J$, since $|B_0|\le\sinh Q$. Inside, $|B_0|\le|\beta|+O(1/N)$ by Section 2. The cost of the replacement in the absolute integral is at most $O(\|J\|_1/N)$. By weighted Cauchy–Schwarz,
$$
 \sqrt N\,|B_0(N)|\le \sqrt C
 \left(\int_{I_N}|J(N-\lambda)|^2/u_N(\lambda)\,d\lambda\right)^{1/2}+o(1).
$$
The factor tends to $\|J\|_2=\|\chi\|_2/\sqrt\pi$ since $1/u_N$ is uniformly bounded on the band and tends to one at fixed detuning. First take the limsup, then approximate the interval indicator with such smooth cutoffs. Section 2 at the center and $|T-1|\le 2|\beta|(\sqrt{1+|\beta|^2}+|\beta|)$ finish the proof. No hypothesis that the center is a global extremum enters.

**Optimality on optical support $[1,2]$.** In Section 3 put $A=a_0/\sqrt N$. Allow any fixed real nonnegative trigonometric polynomial envelope on this unit interval that vanishes at both endpoints, taking $n$ larger than its degree. By the same averaging estimate, the pump bound and the odd series,
$$
 \sqrt N\,\beta_N(N+s)\ \longrightarrow\
 -\tfrac12a_0 e^{-i\phi}\int_1^2 w(t)e^{2ist}\,dt,\qquad
 \sqrt N\,[T(N)-1]\ \longrightarrow\ a_0\int_1^2 w(t)\,dt
$$
in the column convention of Section 2. The tail bound of Section 4 implies an integrable majorant for $N|\beta|^2$ on the relative band, because $N^{-3}\le C'/(1+|s|^3)$ there. By Plancherel the left side of the energy inequality tends to $\pi a_0^2\int w^2/4$. Choose $|a_0|$ just below $2\sqrt{C/(\pi\int w^2)}$. The budget holds for all sufficiently large $n$. Taking $w_j(t)=1-\cos^{2j}(\pi(t-1))$, first sending $n\to\infty$ at each fixed $j$ and then $j\to\infty$, makes $\int w_j/\sqrt{\int w_j^2}\to1$. Hence the displayed coefficient cannot be reduced uniformly on this class. The construction fits any fixed positive upper bounds on $Q,W_2$ and any fixed $m<1$ eventually. It establishes no optimum under constraints at all times.

**A finite bound requiring no support hypothesis.** For any normalized outgoing pure mode, writing $n_k=|\beta|^2$,
$$
 n_k\ge\sinh^2(\tfrac12\ln T)=\frac{T+1/T-2}{4},\qquad
 \rho_{\rm occ}\ge\frac{U\Lambda^4 e^{-4U}}{8\pi^2}
 \frac{(\overline T-1)^2}{\overline T}.
$$
Use the extreme phases of $\alpha+\zeta\beta$, then convexity and the minimum momentum. Here $\overline T$ is the uniform log-wavenumber average. This lower bound can be weak when the interference averages out.

## 6. Initial states, tests and boundaries

For input $a_i h+b_i h^*$ with $|a_i|^2-|b_i|^2=1$, let $r_i=\mathrm{arsinh}|b_i|$. The late growing coefficient from the conjugate incoming solution is the conjugate of the original growing coefficient. The triangle and reverse triangle inequalities give the exact range
$$
 e^{-2r_i}\le T_i/T_{\rm vac}\le e^{2r_i}.
$$
Uniformly vanishing squeezing suffices for uniform recovery wherever the vacuum result converges uniformly. At nonvanishing squeezing a suitable phase can preserve or cancel a feature. Arbitrary wavenumber-dependent input squeezings have no common Fourier support of the kind used above. Even a smooth squeeze localized in an arbitrarily narrow band can evade a pointwise inference from integrated energy alone. The finite Jensen inequality still applies to its outgoing occupation.

See [numerical protocol](NUMERICS.md), [literature notes](LITERATURE.md) and [local test outcomes](results/checks.json). The results address a restricted class of the official question. They do not settle other pump fields, dissipative dynamics, nonlinear interactions, a complete ultraviolet theory, or whether data favor this spectrum.

## 7. Numerical and literature checks

All values below use $\epsilon=0.01$. At $N=326\pi$ the two signs give $T(N)=1.105170926,0.904837428$, while the maximum relative phase speed change is about $1.95\times 10^{-4}$. Keeping the same positive-sign model at this $N$ and averaging in $\ln k$ gives shifts of $+10.131\%$, $-0.951\%$ and $+0.280\%$ for full widths $0.03125,0.25,1$. The signed areas over $[0.75N,1.25N]$ are $0.023583282$ and $0.023583194$. A separate integration of the reduced system gives $0.023583207$ for twice the integrated occupation and recovers the logarithmic identity within $6\times10^{-12}$ on the truncated range.

We used fixed-step propagation of the Hankel column in optical coordinates and an independent adaptive integration from the other side of the physical interval. Across nine selected modes the maximum discrepancy in power was $4.55\times10^{-12}$ or less. The area and energy calculations have separate bandwidth and quadrature checks. These consistency tests do not provide rigorous floating-point enclosures.

For a central reference amplitude of $2.1\times10^{-9}$ and $N=326\pi$, $\xi=0.04440$. Even the band $U=0.03125$ costs $\mathcal B\simeq0.754$ in the positive-sign example. For a distinct asymptotic test with $\xi=U=1$ and $A=0.06326115/\sqrt N$, at $N=2608\pi$ the cost is $0.08031$ against the limit $0.08$. The rescaled peak shift is $0.031636$ against $0.031631$. Intermediate values at $160\pi$ and $326\pi$ exceed $0.10$. Asymptotic control does not certify a given finite hierarchy.

[Martin & Brandenberger](https://arxiv.org/abs/hep-th/0005209) and [Macher & Parentani](https://arxiv.org/abs/0804.1920) analyze dispersion sensitivity. [Niemeyer & Parentani](https://arxiv.org/abs/astro-ph/0101451) explicitly discuss slow variation, which the resonant sequence need not obey. [Cai et al.](https://arxiv.org/abs/1805.03639) demonstrate a related time-dependent sound-speed resonance. The [2024 hybrid loop analysis](https://doi.org/10.1103/PhysRevD.109.123534) uses a different background. [Aravind et al.](https://arxiv.org/abs/1303.1440) illustrate the quartic occupation cost and [López Nacir & Mazzitelli](https://arxiv.org/abs/0706.2179) address renormalization. The specific observational templates in [Ballardini et al.](https://arxiv.org/abs/2611.34672) require data analysis beyond bin averages. No priority claim is made.

## 8. A uniform bound over moving time slices

**What changes.** A cost at the end of a chosen wavenumber band can miss an earlier maximum because excitations have redshifted by then. Keep the assumptions of Section 5, in particular $a\ge1$, the incoming vacuum, a common optical support $[a,d]$, fixed $\epsilon,\xi>0$ and uniform profile bounds. Assume the power-law background covers the slices used below. We count the positive occupation term only for modes that have completed the modification and are still well inside the Hubble radius. This yields a conditional mathematical result. Energy transfer during the modification and renormalized backreaction are outside its scope.

Write $Y=\ell\Lambda/H$ at the observation time. The largest completed mode has $\lambda=Y$ and $p=\Lambda$. For a fixed $\kappa>1$ and $Y\ge\kappa\ell$ count $\kappa H\le p\le\Lambda$. On each slice $p/\Lambda=(\lambda/Y)^{1/\epsilon}$ and $d\ln k=d\lambda/(\epsilon\lambda)$. Thus
$$
 \mathcal B(Y)=\frac{Y}{F}\int_{b(Y)}^Y(\lambda/Y)^\nu|\beta(\lambda)|^2\,d\lambda,\quad
 F=\frac{2\pi^2\epsilon^2\ell^2}{\xi^2},\quad \nu=\frac4\epsilon-1,\quad
 b(Y)=Y\left(\frac{\kappa\ell}{Y}\right)^\epsilon .
$$
An alternative is a rolling interval of fixed width $U>0$ in $\ln p$. Use $b(Y)=\max(\kappa\ell/Y,e^{-U})^\epsilon Y$. At sufficiently large $Y$ the second term determines the edge. The conclusion below holds separately under either budget.

**Proposition.** If $\sup_Y\mathcal B(Y)\le\delta$ for each member of the family then
$$
 \limsup_{N\to\infty}\sqrt N\, |T(N)-1|
 \le 2\sqrt{\frac{(d-a)F\delta}{\pi}} .
$$
For $[a,d]=[1,2]$ the coefficient is optimal within this model. Relative to Section 5 the allowed leading peak coefficient is multiplied by $e^{-(2-\epsilon)U/2}$. This comparison keeps the cutoff and kinetic fraction fixed. It is not a finite-$N$ exclusion curve.

**Upper bound.** For the center $N$ take $Y_N=N+\sqrt N$. Its distance to the upper edge grows while the relative distance tends to zero. For either choice of lower edge, the slice contains $J_N=[N-\sqrt N,N+\sqrt N]$ eventually. On $J_N$ the weight $(\lambda/Y_N)^\nu$ is uniformly $1+o(1)$ for fixed $\epsilon$. Positivity gives
$$
 N\int_{J_N}|\beta|^2d\lambda\le F\delta(1+o(1)).
$$
Use the reproducing kernel of Section 5 on this smaller interval. Its missing tail is $O_M((\sqrt N)^{-M})$ for any $M$ since the kernel is Schwartz and $|B_0|\le\sinh Q$. The pump replacement still costs $O(\|J\|_1/N)$ in the convolution. Cauchy–Schwarz and approximation of the support indicator give the result. In fact the upper bound needs only slices near this choice of $Y_N$. The limit may be slow for small $\epsilon$.

**Attainment of the leading coefficient.** For the Section 5 construction $A=a_0/\sqrt N$ we prove
$$
 \lim_{n\to\infty}\sup_{Y\ge\kappa\ell}\mathcal B_N(Y)
 =\frac{\pi a_0^2}{4F}\int_1^2 w^2(t)\,dt,\qquad N=n\pi .
$$
Since $\nu>1$, $Y(\lambda/Y)^\nu\le\lambda$ throughout either integration interval. The supremum times $F$ is therefore at most $\int_{\kappa\ell}^\infty\lambda|\beta_N|^2\,d\lambda$. On $[N/2,2N]$ the Section 5 limit and detuning majorant show that this integral restricted to the central band tends to $\pi a_0^2\int w^2/4$.

To check the remaining tails, retain the frequency dependence in Section 4. On the whole half-line $\lambda\ge\kappa\ell$ the diagonal rotation has bounded derivative and bounded variation of that derivative, uniformly in $N$. Dropping the off-diagonal pump costs at most $C/\lambda^2$ by the same one integration by parts. The two oscillatory frequencies obey $\lambda+N\ge|\lambda-N|$, so the endpoint and incomplete-column estimates still apply. In particular
$$
 |\beta_N(\lambda)|\le C\left(\frac{|a_0|}{\sqrt N(1+|\lambda-N|^2)}+\lambda^{-2}\right).
$$
Outside $[N/2,2N]$ the weighted square is bounded by $C'\lambda^{-3}$ for large $N$. At each fixed positive $\lambda$ the exact mode equation on the common physical interval converges to the standard one because $\|c_N-1\|_\infty\to0$. Continuity of the finite-interval propagator with fixed Hankel endpoints gives $\beta_N\to0$ there. Dominated convergence proves that the remaining integral tends to zero. For the matching lower bound take $Y_N=N+\sqrt N$ and restrict to any fixed detuning interval $[-R,R]$. The multiplier divided by $N$ tends to one. Pass first to the limit in $N$, then let $R\to\infty$. These arguments handle both edges above.

Taking $|a_0|$ strictly below $2\sqrt{F\delta/(\pi\int w^2)}$ gives the required budget for all sufficiently large $n$. Letting the envelopes $w_j$ of Section 5 approach the unit box proves sharpness as a supremum. For the sine-squared envelope alone the attained fraction of the optimal coefficient is $\sqrt{2/3}$.

### A controlled counterexample at finite hierarchy

For $\epsilon=0.01,\ \xi=1,\ \kappa=10,\ N=652\pi$, the single-slice tuning in Section 7 costs $0.085114$ at $Y=N e^{0.005}$ over the log-width-one interval. Moving that same width to $Y=N+2.23903$ gives $0.325183$. Only the upper edge and hence the sampled time and comoving modes change. The wider completed subhorizon integral at this second time is also $0.325183$ to the shown precision. Thus the threshold $0.10$ can pass at the chosen final time and fail earlier. The moving-slice tuning with target $0.08$ reduces $a_0$ from $0.06326115$ to about $0.02339$. The largest cost found for it in the same time scan is $0.044451$. This scan is a numerical lower estimate of the supremum. The asymptotic proof supplies no guarantee for an individual finite scan.

### A restriction on interpreting the dispersion

For the specified compact modification the frequency $\omega(p)=p\,c((p/\Lambda)^{1/\ell})$ equals $p$ at both ends of the modified interval. If one additionally imposes $v_g=d\omega/dp\le1$ almost everywhere there, absolute continuity implies that $\omega-p$ is nonincreasing between two equal endpoints. It must vanish throughout. Thus this entire class becomes trivial under a strict subluminal group-velocity constraint. This argument does not replace a test of signal causality. A causal interpretation needs a specified completion or different ultraviolet asymptotics.

