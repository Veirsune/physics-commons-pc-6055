# PC-6055 · The Hubble cost of improving a distance fit

Partial result for [Physics Commons PC-6055](https://openrsi.foundation/openrsi-physics/#commons/p/PC-6055). This is a computer-assisted calculation for one specified background and likelihood. There is no official checking program for this expert-review problem.

**Question.** How much of the high Hubble constant from an early dark energy (EDE) reference point must be given up to improve the BAO and supernova fit by four units of $\chi^2$? Does a different, commonly used dynamical model predict a held-out local calibration better?

**Conditional result.** For the matched, bounded-slope histories below, the minimum loss in $H_0$ lies in $(0.5748,0.5765]$ km/s/Mpc. Adding an independent relative low-redshift zero-point uncertainty of at least 0.010 mag keeps the gain below 3.409 over all such histories with loss up to 3. Four is a descriptive target. The narrow interval describes optimization accuracy, not observational uncertainty. The zero-point term is a sensitivity experiment and could overlap existing systematics.

**Empirical result.** In separate published EDE chains the predictive density at the held-out local absolute magnitude is about 0.36 times as large for CPL as for a cosmological constant. CPL permits phantom crossing and generally lies outside the bounded-slope class. Neither result settles the general existence question.

## Reproduce the numbers

Use Linux x86-64 with CPython 3.12, Bash, curl and sha256sum. The reference run used CPython 3.12.14, FLINT 3.6.0, IEEE binary64 BLAS and one thread. Use the project root. Do not use Python optimization flags. The following steps retrieve only public data, check input hashes and rewrite local results.

~~~bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash run.sh geometry
bash run.sh calibration
~~~

The two commands are independent. The first uses four files totalling about 6.4 MB. The second downloads 16 byte ranges totalling 524 MB from the cited EDE.zip and requires a sparse-file-capable filesystem or enough free space for a 2 GB ZIP. Allow 4 GB scratch space. The second command verifies the SHA-256 of each range and CRC32 of the chain members it reads. No code from the archive is executed. The full remote ZIP checksum was not checked. Source URLs and pins are in [fetch.py](code/fetch.py), [download.py](code/download.py), [inputs.sha256](inputs.sha256) and [range hashes](sources/range_hashes.txt). The underlying catalogues, chain files and software wheels are not redistributed.

[Local run output](check_output.txt) · [Work log](log.md) · [Numerical tables](results) · [Redacted tool extracts](trace/events.jsonl). Small floating-point differences across systems are possible. Use the interval comparisons in the code for the exclusion test. The independent calculator checks the feasible point. The two upper-bound meshes share an implementation.

## 1. Model and objective

Following the question raised by [Poulin et al.](https://arxiv.org/abs/2505.08051) and [Jhaveri et al.](https://arxiv.org/abs/2604.08530), use a flat, simplified background anchored to the latter paper's CMB + BAO EDE fit without supernovae or local calibration. We hold the drag radius fixed at 142.51 Mpc and use a fixed matter plus radiation approximation. No EDE field, neutrino transition, perturbations, lensing or CMB spectra are recomputed. The anchor already uses BAO. It is not an independent BAO prediction.

Let $x=\log(1+z)$, $X=\log 1091$, $C=2997.92458$, $B(x)=0.150610e^{3x}+0.000036e^{4x}$ and $L=0.7087^2-B(0)$. Define radial and transverse comoving distances in Mpc by

$$
h(x,v)=C(B(x)+Le^v)^{-1/2},\qquad D(x)=\int_0^x e^t h(t,v(t))\,dt.
$$

The reference has $v=0$. Take a separately conserved late component with $1+w=q u$, $q\ge0$, $u(0)=1$, positive absolutely continuous $u$, and $1\le p=-(\log u)'\le6$ almost everywhere on $[0,X]$. These limits define the chosen class. Let $\ell=70.87-H_0$, $\delta=-\log[(((70.87-\ell)/100)^2-B(0))/L]$, $I(x)=\int_0^x u(t)\,dt$ and $\alpha=3q$. Impose

$$
v(x)=-\delta+\alpha I(x),\qquad D(X)=D_{\rm ref}(X).
$$

Use the 13 [DESI DR2](https://arxiv.org/abs/2503.14738) [BAO entries](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2) in file order, predicting $D/r_d$, $h/r_d$ or $(zD^2h)^{1/3}/r_d$. For the 1,820 [Dovekie](https://arxiv.org/abs/2511.07517) [entries](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT), residuals are $5\log_{10}[(1+z_{\rm HEL})D(z_{\rm HD})]+25-\mu$. Treat the two blocks as independent. The precision $P$ is the released symmetric matrix reconstructed from the packed binary32 upper triangle. Use decimal catalogue and BAO inputs as written.

Profile a common additive magnitude, so $P_0=P-P\mathbf1\mathbf1^TP/(\mathbf1^TP\mathbf1)$. Define $G=\chi^2_{\rm ref}-\chi^2$ using the same covariance on both sides. In the sensitivity experiment let $b_i$ indicate $z_{{\rm HD},i}<0.1$ and add a Gaussian relative offset of width $\sigma$. Completing the square gives

$$
P_\sigma=P_0-\frac{(P_0b)(P_0b)^T}{\sigma^{-2}+b^TP_0b}.
$$

For a fixed history the gain is affine in the reciprocal denominator. Thus bounding the two endpoints $\sigma=0.010$ and $\sigma^{-2}=0$ bounds all larger widths. No monotonicity of individual gains with width is assumed.

## 2. Enclosing the histories

[Lewis and Chamberlain](https://arxiv.org/abs/2412.13894v3), sections II.1.1 and II.2, already prove the sign of the Hubble shift and a distance comparison at fixed early geometry. We use this observation. For this model a nonconstant matching history has $\ell>0$, since otherwise $v$ is nonnegative and the distance too small. Our question concerns the finite cost of a specified gain.

Write $\phi_j(x)=(1-e^{-jx})/j$. Then $\phi_6\le I\le\phi_1$. At positive loss the matching distance decreases strictly with $\alpha$ from above the reference to zero, so there is a unique matching amplitude. On a loss interval $[l,r]$, constant-slope solutions enclose the amplitude by $A_1=\alpha_1(l)\le\alpha\le A_6=\alpha_6(r)$. A sharper pointwise bound is

$$
D_{6,l}(x)\le D(x)\le D_{1,r}(x).
$$

For the left comparison $v-v_{6,l}$ starts nonpositive and the ratio of the two positive derivatives is nondecreasing because $p\le6$. Thus the difference can cross zero only from below. The distance difference first increases and then decreases to zero. The right comparison reverses signs using $p\ge1$. When the lower loss is zero use monotonicity of $v$ directly. On the compact loss range ending at the witness, $\alpha$ is bounded and the bounds on secant slopes of $\log u$ give uniform compactness and closure. The distance match and gain are continuous, so the minimum is attained.

For a mesh cell $[a,b]$, start from $-d_b+A_1\phi_6(a)\le v\le-d_a+A_6\phi_1(b)$, where $d_a=\delta(l)$ and $d_b=\delta(r)$. Let $k=e^x(B+L)^{-3/2}$. The match gives $\int_0^X ksv=0$ with $s=\int_0^1 |h_v(x,\theta v)|/|h_v(x,0)|\,d\theta$. Each interval satisfies $A_6<1.05$, $d_b<0.14$, $A_6>d_b$. Since $v\le A_6x$, for $\rho=Le^{\theta v}$ we have $\rho/(B+\rho)<0.71$. Hence $\partial_v\log|h_v|$ is between $-0.065$ and 1. Integration over $\theta$ bounds $s$ between $1-\max(d_b,0.065A_6)/2$ and $(e^{A_6}-1)/A_6$. Call their upper-to-lower ratio $E$.

For $0<t\le x$, monotonicity of $u/e^{-t}$ and $u/e^{-6t}$ gives $\phi_1(t)/\phi_1(x)\le I(t)/I(x)\le\phi_6(t)/\phi_6(x)$. The inequalities reverse for $t\ge x$. Put $K=\int_0^X k$ and $U_j(x)=\int_0^x k\phi_j$. Then $\int_0^X k(t)I(t)/I(x)\,dt$ lies between

$$
m=U_1(x)/\phi_1(x)+[U_6(X)-U_6(x)]/\phi_6(x)
$$

and the expression $n$ with 1 and 6 exchanged. Substituting $\alpha\int ksI=\delta\int ks$ gives a second enclosure $[d_a,d_b]([K/(nE),KE/m]-1)$ for $v$. Intersect the two. Prefix integrals use interval ranges times cell lengths. On the first cell or if positivity of denominators is undecided, keep the first enclosure.

## 3. Upper bound on the nonlinear objective

At the right endpoint of each loss interval choose a matched trial with slope 1 to $x=0.05$ and 6 afterwards. Denote trial values by a star. For prediction vector $Y$, residual $r_*$ and profiled precision $P_c$, positive semidefiniteness gives

$$
G\le G_*-2(P_cr_*)^T(Y-Y_*).
$$

* Each supernova term has form $g\log(D/D_*)$. For positive $g$ use the tangent. For negative $g$ use the secant on the distance enclosure. When the sign is unresolved, bound the tangent correction by $\max(-g,0)|t-1|^2/(2\min(1,t)^2)$ for $t=D/D_*$.
* For a volume-distance term $g(a^{2/3}b^{1/3}-1)$ with $a=D/D_*$ and $b=h/h_*$ use the tangent at $(1,1)$. A bound on the correction is $\max(-g,0)(a-b)^2/[9\min(1,a)^{4/3}\min(1,b)^{5/3}]$, by integrating the directional second derivative.
* Collect the linear terms relative to the reference and add $\eta[D(X)-D_{\rm ref}(X)]$. Ordinary floating point chooses a convenient multiplier. Its decimal value is then used in the interval calculation. Any multiplier works because the match is exact.

Each transverse distance is an integral. Its contribution on a cell has weight equal to the sum of all transverse coefficients to the right, plus $\eta$. Denote this combined weight by $w_c$. Radial BAO observations give atoms. For the midpoint $y$ and radius $R$ of the cell's interval of $v$, linearize $h(x,v)-h(x,0)$ in $v$ about $y$. The remainder is at most $|h_v(x,y)|e^R R^2/2$ because $|h_{vv}|\le |h_v|$. Drop a one-sided remainder when its coefficient times the curvature is nonpositive throughout the interval. The sign of the curvature is the sign of $Le^v-2B$. Apply the same rule at atoms.

Write $A=e^x h_v(x,y)$. At fixed $y$, the first two derivatives of $\log|A|$ are $1-1.5\langle j\rangle$ and $-1.5\,{\rm Var}(j)$ for the normalized weights of powers $j=0,3,4$ in $B+Le^y$. Thus $|A'|\le5|A|$ and $|A''|\le26|A|$. For cell length $d$ take $T=|A_{\rm mid}|e^{5d/2}$. The midpoint integration error is at most $26Td^3/24$. For the intercept $\int_0^y[A(x,s)-A(x,y)]ds$, multiply this error bound by $2|y|e^{|y|}$.

Collect constants and upper remainders into $C_0$ and slopes into the measure $\mu$ with continuous part $w_c A\,dx$ plus radial atoms. Put $F(t)=\mu([t,X])$. By changing integration order,

$$
G\le C_0-\delta\mu([0,X])+\alpha\int_0^X F(t)u(t)\,dt.
$$

Include the right endpoint atom in the right tail $F_R$ and leave the left atom to the next backward cell. The trapezoid mean error is at most $5|w_c|Td^2/12$. The difference between weighted and unweighted means is bounded by the product of oscillations divided by $\min u$, using $\max u/\min u\le e^{6d}$. Thus each $u$-weighted cell mean of $F$ is bounded above by

$$
f=F_R+\frac{w_c}{2}\int_{\rm cell}A+|w_c|Td(5d/12+e^{6d}-1).
$$

Solve backward from $V(X)=0$ with $V'=p_*V-f$, setting $p_*=1$ for $V\ge0$ and 6 otherwise. Then $(uV)'=u[(p_*-p)V-f]\le-uf$, so $\int Fu\le\int fu\le V(0)$. A constant-forcing step from $V_R$ gives $e^{-pd}V_R+(1-e^{-pd})f/p$. At a zero crossing split the step at $\log(1-pV_R/f)/p$ and switch slope. If the crossing is numerically ambiguous, bound the two terms separately at their favorable decay rates. Monotonicity in forcing and terminal value allows rounding upward after each step. Finally use

$$
G\le C_0+[-d_b,-d_a]\mu([0,X])+A_6\max(0,V(0)).
$$

The grid bounds errors for the whole function class. It does not prescribe the switch count of a maximizing history.

## 4. Numerical certificate and independent check

[validated.py](code/validated.py) uses 116-bit Arb balls. For each smooth segment, the Taylor polynomial through degree five is integrated at the midpoint and the sixth Taylor coefficient is enclosed over the entire cell. With half-width $a$ the mean is bounded by $c_0+a^2 c_2/3+a^4 c_4/5+a^6[c_6]/7$. The switch is split at the exact rational $1/20$, also the grid nodes $27/540$ and $5/100$. A floating-point root is used only to seed a bracket. The two endpoint signs are checked using interval integrals. The control meshes include all observation nodes and end exactly at $X$. The maximum spacing is $1/n$ below 2 and $4/n$ thereafter.

All 13 leading minors of the symmetric BAO covariance are checked positive before interval inversion. For Dovekie, factor $P-2^{-19}I$ approximately by Cholesky and round the candidate factor to multiples of $2^{-42}$. Split its integer representation into three 16-bit blocks. Each partial integer dot product has absolute partial sums below $1820\cdot2^{32}<2^{43}$, exact with the specified binary64 backend. Each scaled product is below 2048 in absolute value. For nine additions and two subtractions reserve $10^{-10}$ per entry for arithmetic error. The observed maximum residual was below $3.36\cdot10^{-12}$, and the conservative row error bound $1820\cdot9\cdot10^{-10}$ is smaller than the shift. Hence $P$ is positive definite. Products of the precision with residuals use integer dot products plus an input rounding radius times the largest absolute row sum.

| Test | Loss range | Largest upper bound, rounded up |
|---|---|---|
| Original, $n=2500$ | 0 to 0.5748 | 3.998596 |
| Original, $n=5000$ | 0 to 0.5748 | 3.998506 |
| Added 0.010 mag, $n=2500$ | 0 to 3 | 3.408465 |
| Free offset, $n=2500$ | 0 to 3 | 1.231126 |

See [bounds](results/bounds.csv) and [systematic test](results/systematic.csv). For $\ell=0.5765$ the trial yields $q=0.0497959161\pm7.77\cdot10^{-11}$ and $G=4.000101\pm4.57\cdot10^{-7}$, where the uncertainties denote numerical enclosures. The [second calculation](code/check_witness.py) uses an independent catalogue reader, adaptive quadrature in redshift, DOP853, nested root finding and whitened residuals. It gives gains of 0.1259161191 from BAO and 3.8741851199 from supernovae. See the [witness](results/witness.json) and [cross-check](results/check.json). The upper-bound calculation would benefit from an independent implementation.

## 5. A separate held-out prediction

We use [Hubble World Cup I](https://arxiv.org/abs/2607.13282), [II](https://arxiv.org/abs/2607.13283), especially II §IV.1 and tables 2–5, and [Schöneberg et al., The H0 World Cup Repository](https://doi.org/10.5281/zenodo.21277319), CC BY 4.0. The derived tables summarize selected columns. In the calibrated joint analysis, II reports minimum $\chi^2$ values of 5940.94 for EDE plus a cosmological constant and 5938.60 for EDE plus CPL, with two more parameters. Here we evaluate prediction of the external datum.

We use four ensembles, eight MontePython files each. L denotes flat EDE plus a cosmological constant and W denotes flat EDE plus $w(a)=w_0+w_a(1-a)$. P uses CMB spectra and lensing, DESI DR2 and uncalibrated Pantheon+. M adds the local calibration used in II. We checked that the active configuration lines agree after removing the extra calibration settings. Drop about the first 25% of each file by multiplicity, keeping an even number of steps and splitting repeated states at the boundary. The posterior means and standard deviations of $H_0$ are $69.76\pm0.84$ (P_L), $68.64\pm0.93$ (P_W), $71.74\pm0.68$ (M_L), and $71.03\pm0.75$ (M_W).

With uncalibrated posterior $P$ in this section, set

$$
K(m)=\exp[-(m+19.253)^2/(2\cdot0.027^2)],\quad Z=E_P K,\quad Q=KP/Z.
$$

The calibrated samples estimate $Q$. The held-out predictive density is $Z/(\sqrt{2\pi}\,0.027)$ under the assumed external independent Gaussian likelihood. Substituting $Q$ gives $E_P[K/(K+Z)]=E_Q[Z/(K+Z)]$. The left side decreases and the right side increases, so the empirical crossing determines $Z$. The calibrated chain supplies overlap samples for that integral. We never multiply by a second local prior.

The log estimates are −4.90475 and −5.91921, giving **CPL / constant = 0.3626**. Direct averaging in P alone gives 0.3253, sensitive to rare tail samples. Alternating groups of four files give 0.339 and 0.387 by the overlap method. Removing 10% and 50% instead gives 0.345 and 0.375. The approximate standard error of the log ratio from file-level fluctuations and the derivative of the estimating equation is 0.051. For alternative kernels the mixture identity is $Z'=E_P[K'/(1+K/Z)]+E_Q[K'/(1+K/Z)]$. See the [scores](results/calibration.csv), [ratios](results/ratios.csv), [diagnostics](results/diagnostics.csv) and [posterior summaries](results/posteriors.csv).

The score concerns one external measurement, not total model odds. Split R-hat on the calibrated L chain is 1.0175 for $H_0$ and about 1.044 for the early fraction. Mixing and treatment of shared supernova calibration errors limit precision. No distance ladder covariance or upstream likelihood code was rebuilt. No cut was made on occasional negative values of the derived total mass column. The sampled mass column is nonnegative. The EDE chains are a separate illustration of the calibration trade-off. They do not test the functional bound directly.

## Credits and scope

Xuwei Zhang, School of Physics and Electronics, Henan University, Kaifeng, Henan 475004, China. Prepared with OpenAI Codex (GPT-6), including AI-assisted literature review, mathematical development, coding, computations and drafting. The repository contains a partial solution and local verification outputs. No priority, peer review, platform endorsement or general resolution of the Hubble tension is claimed. The original data releases remain subject to their own terms.
