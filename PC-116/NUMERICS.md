# Numerical protocol

The scientific entry point is `bash reproduce.sh`. All quantities are dimensionless. Constants are kept in `code/model.py` and independently restated in `code/independent.py`. Background $\epsilon=0.01$, $\ell=1/0.99$, signed $A=\pm0.2$, $N=n\pi$, $n=10,20,40,80,160,326$. Both numerical methods use the full pump and the analytical Hankel exterior.

## Independent implementations

1. `code/model.py` evaluates $\ln c$ by the trigonometric primitive and $x(t)$ by cumulative Simpson integration on the half-step grid. `code/solver.cpp` integrates the two-component plane-wave system forward from $t=1$ to 2 by classical RK4. It starts with the left positive Hankel column. Projection at the right endpoint uses the shifted phase $\lambda(x_R-2)$. The second column follows by conjugation and exchange. For a forward column $(u,v)$ in the endpoint Hankel basis the inverse column is $(u^*,-v)$ for unit flux. We retain the raw flux defect and normalize the power and occupation by the measured flux. The largest pre-normalization defect in the wide scans is below $2.44\times10^{-11}$.
2. `code/independent.py` finds the endpoint with an adaptive geometry solve. Starting from the right positive Hankel mode it evolves $(t,\ln c,v,v_x/\lambda)$ **backwards in physical** $x$ using SciPy DOP853. It evaluates $h'$ with `h1vp` and solves a two-column linear system at the left. No tabulated profile, phase recursion, transfer inversion, C++ routine or flux normalization is shared. The raw power and occupation differences against the first method are below $4.55\times10^{-12}$ and $5.81\times10^{-14}$ at nine selected tests. This checks solvers under common mathematical assumptions. It cannot validate the cosmological assumptions themselves.
3. `code/limits.py` integrates the reduced two-component detuning problem from 2 down to 1 in NumPy. The trace identity and finite versus growing detuning windows check the infinite integral. `code/normalize.py` rescales the cost using the exact unfeatured reference amplitude at the center.

## Reading the outputs

| File in results/ | Content |
|---|---|
| centers.csv | Center transfer, occupation, flux, physical endpoint, extrema of speed, WKB and group speed. 128n propagation steps and a separate 1024n sampling mesh for extrema. Sampled extrema are numerical diagnostics. |
| direct.csv, fixed.csv | Nine independent tests and a seven-frequency fixed-profile control. |
| spectrum.csv, limit_profile.csv | Detuning profiles on 701 nodes, $-7\le s\le7$. |
| logbins.csv | Five nested centered top hats in log wavenumber on a 2,049-point mesh. Widths, mean ratios, occupation energy in units of $\Lambda^4$, Jensen lower bound, cost for $\xi=1$, and the value of $\xi$ giving cost 0.10 at the specified hierarchy. Each width uses its own common slice. |
| normalized.csv | Same bands with $\xi$ adjusted at each central $N$ for a reference power of $2.1\times10^{-9}$. This illustrative normalization is separate from the fixed-cutoff asymptotics. |
| wide.csv | Intervals $[0.75N,1.25N]$ on $2\max(160,4n)+1$ nodes. Signed area, mean, twice integrated occupation, nested-grid and 32n versus 64n propagation differences. These wide intervals are mathematical stress tests. |
| limit.csv | Detuning cutoffs 24, 48 and 96, spacing 1/16, with two step sizes at 48. Signed interference leaves more truncation error than integrating occupation alone. |
| scaled.csv | $U=\xi=1$, $A=0.06326115318/\sqrt N$ with the exact coefficient computed for limiting cost 0.08. Extends up to $n=2608$. The budget reference in the plot is 0.10. |
| checks.json | 22 local regression checks with actual thresholds and values, chosen for numerical diagnostics. No inferential p-values or official checker grades. |

`code/plots.py` integrates a cubic interpolant only for the continuous right-hand curve in Figure 1. Its symbols and the table are computed by separate quadrature in log wavenumber. The annotation “peak” denotes the tuned central value, without fitting a maximum over an interval. Figure 2 compares two choices of the modulation amplitude. The resonant frequency changes between models in both choices. PDF and SVG are vector originals, PNG at 450 dpi is for preview.

The computed area of the positive model at $326\pi$ differs from the reduced occupation-area estimate by about $7.54\times10^{-8}$. The $s$ cutoff change from 48 to 96 shifts twice integrated occupation by $3.93\times10^{-10}$, while integrating signed excess directly to 96 leaves $7.35\times10^{-7}$ residual interference. Grid differences estimate convergence empirically. They do not enclose the exact solution.

## Common-time extension, 16 December

`code/slices.py` computes $Y=\ell\Lambda/H$ on 513 points from $N-4$ to $N+12$ and refines the largest grid value by bounded scalar optimization between its neighbors. For each model it evaluates the full mode equation at spacing $1/8$ in $\lambda$ with $32n$ propagation steps. A cubic spline of $(\lambda/N)^{4/\epsilon-1}|\beta|^2$ is integrated between the two time-dependent physical edges. The coarse comparison doubles the spacing. The cost includes $10H\le p\le\Lambda$.

- [slices.csv](results/slices.csv) has two amplitude choices at each of six hierarchies. The row marked `fixed` repeats the large-peak example with $\xi=0.04439748$. `efolds` is $\ln(Y/N)/\epsilon$. `scan_max` is the largest cost located, not a proof of the global value. `rolling_unit` holds the width in log momentum at one at this same time. The one-slice comparison is in [scaled.csv](results/scaled.csv).
- `log_mesh` re-integrates the occupation by Simpson quadrature on a log-momentum grid. `last_1p5` uses fresh modes at $48n$ steps on the upper 1.5 log units alone. Thus its difference includes the discarded tail. The largest absolute coarse-grid and log-grid changes were $1.03\times 10^{-6}$ and $1.66\times10^{-7}$ or less.
- [timeline.csv](results/timeline.csv) supplies the two curves at $326\pi$. [slice_checks.json](results/slice_checks.json) records eight additional regression checks, including an explicit counterexample with the width held fixed. The thresholds are diagnostics chosen during development.
