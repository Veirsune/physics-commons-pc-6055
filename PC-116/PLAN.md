# PC-116 research plan

12 December 2026 · English translation of the original plan

## Questions recorded before numerical testing

1. Does a small first-order local adiabatic parameter guarantee a uniformly small effect on the scalar power of each individual mode across a class of dispersion laws?
2. How does the answer change if observations or data analysis resolve only intervals of fixed width in $\ln k$?

Assume a constant $\epsilon$, power-law expansion, the standard scalar pump and an initial adiabatic positive-frequency state. Allow positive modifications of the linear dispersion relation only within a finite interval of physical momentum.

Use the transfer matrix for the equation without the pump and Fourier estimates to control interval averages. Then bound the error from restoring the full pump. Construct a sequence of narrow resonances to test uniform convergence and its rate. Evaluate the effect of non-vacuum initial states and the excitation energy to determine which spectral signatures merit further physical study.

## Initial numerical design

Start with $\epsilon=0.01$, a window $x\in[1,2]$, a sine-squared envelope, modulation amplitude 0.2 and scale ratios from about 32 to 1024. Choose the phase from the analytical limit. Use exact Hankel solutions outside the window and two independent integration methods inside. Check the unmodified case, flux conservation, mesh convergence, central limiting values and fixed-width averages.

Treat the thresholds as numerical diagnostics. The problem calls for expert review and has no official checker. Preserve failed attempts, limitations and redacted excerpts of research tool activity. The original plan covered local research only.

## Refinement after the derivation and before the first numerical run

Define the envelope on the optical interval $t\in[1,2]$ and recover the physical coordinate $x$ by integration. This fixes the phase of $q$ and ensures exact matching at the boundaries. Use $N=n\pi$ with $n=10,20,40,80,160,326$, keeping $\epsilon=0.01$ and the amplitude magnitude at 0.2.

The predicted central power ratios tend to $\exp(\pm0.1)$. Test the broad-band signed area separately for each sign against the leading estimate $3\pi(0.2)^2/16$. Include a tail estimate away from resonance, fixed-width windows in $\ln k$ and a comparison with occupation energy. Each $N$ labels one model, with a common dispersion law for all of its wavenumbers.

The [work log](log.md) records subsequent changes, including the moving-slice extension.
