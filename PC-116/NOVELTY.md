# PC-116 · Prior work and remaining questions

**Assessment on 16 December 2026.** This is a candidate partial result. The main claim worth reviewing is the conditional coefficient for the moving-slice budget in Section 8 of [the proof](PROOF.md). A second candidate is the individual signed-area limit in Section 4. The literature check is selective, so neither is asserted to be a first result.

## Where the argument overlaps earlier work

| Established work | What it covers | Distinction in this calculation |
| --- | --- | --- |
| [Niemeyer & Parentani](https://arxiv.org/abs/astro-ph/0101451), p. 2, [Macher & Parentani](https://arxiv.org/abs/0804.1920) | Adiabaticity, slow variation, scale separation and dispersion-dependent spectral corrections. | A sequence of increasingly structured profiles tests uniformity. It does not contradict a theorem that assumes slow variation or holds one profile fixed. |
| [Comparat](https://arxiv.org/abs/0906.4453), [Cai et al.](https://arxiv.org/abs/1805.03639), [Li et al.](https://arxiv.org/abs/2307.03747) | Resonant exceptions to local adiabatic criteria, oscillating sound speed and a model-specific calculation of backreaction in DBI inflation. | Here the oscillation is prescribed in physical momentum, shared across all modes of a given model. The center enhancement by itself is weak evidence of novelty. |
| [Korotyaev & Mokeev](https://arxiv.org/abs/2009.07031), Theorem 2.1, [Kovač et al.](https://arxiv.org/abs/1703.05557), introduction | The compact-support scattering transform for massless Dirac systems and the nonlinear Plancherel identity. | These supply precedents for the pump-free support and trace formulas. Our proof also controls the cosmological inverse-square term and the growing-mode interference. |
| [Adshead & Hu](https://arxiv.org/abs/1402.1677), Eqs. (60)–(63), (129)–(131), [Flauger et al.](https://arxiv.org/abs/1303.1430), Sec. 5.2, [Fumagalli et al.](https://arxiv.org/abs/2111.14664), Sec. 5.1 | Excitation energy, its relation to the kinetic scale, resonant production and perturbative constraints. Adshead & Hu already discuss the energy at a given time. | The candidate refinement is the **optimal asymptotic pointwise coefficient** at fixed optical support and fixed cutoff ratio, including a matching family for the supremum over observation times. Energy accounting itself is established. |
| [Ashoorioon & Shiu](https://arxiv.org/abs/1012.3392), [Aravind et al.](https://arxiv.org/abs/1303.1440) | Excited states, phase cancellation and occupation costs. | The input-squeezing relation and convex lower bound clarify scope. They are elementary consequences of Bogoliubov normalization. |

The latest [official record](sources/PC-116.json) also identifies [Garay et al.](https://doi.org/10.1103/PhysRevD.109.123534) on loop backgrounds, [Brandenberger & Kamali](https://arxiv.org/abs/2203.11548) on EFT unitarity, and [Ballardini et al.](https://arxiv.org/abs/2611.34672) on data templates. None is a direct test of the specific moving-slice inequality. The initial-state and ultraviolet questions in their full generality remain open.

## What to try to disprove

1. **Moving-slice coefficient.** Check the use of the pump-free reproducing kernel locally around $N$, the uniform tail estimate for $\lambda\ge\kappa\ell$ and the order of limits in the flat-top construction. Letting $\epsilon$ vanish with $N$ or fixing the scalar amplitude instead of $\Lambda/M_{\rm Pl}$ changes the limit. The numerical examples do not settle those cases.
2. **Area of one resonance.** The two Fourier supports touch at an endpoint for the chosen interval. Their intersection can have positive measure on a longer interval. The positive area formula is restricted to the stated geometry.
3. **Physical extension.** Exact matching at both momentum edges forces the trivial law if the group speed must stay at or below one. A serious next step is to specify a microscopic dispersion with different ultraviolet asymptotics, test propagation and perturbative validity and compute a renormalized stress tensor including the active window. A simple occupation budget cannot establish those properties.
4. **Data.** A likelihood study would require radiation transfer, survey windows, nuisance fits and a search-volume correction. A peak at a tuned wavenumber is insufficient to claim detectability.

Searches used INSPIRE, OpenAlex, Crossref and GitHub issues, with selected original articles checked directly. [Query record](sources/queries.json) · [PDF fingerprints](sources/fulltexts.json) · [Earlier notes](LITERATURE.md).
