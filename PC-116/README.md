# PC-116 · How large can a short-distance imprint on inflation be?

[Physics Commons question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-116) · [Illustrated report](PC-116.pdf) · [Theory and proofs](Theory.pdf) · [Prior work and novelty](NOVELTY.md) · [Research index](../README.md)

**Partial result, 16 December 2026.** In a power-law background, a fixed positive dispersion profile with compact support for its modification decouples at high scale separation. A tuned sequence can keep a finite peak even when the first local adiabatic diagnostic vanishes. Finite resolution and a bound on excitation energy constrain that peak in different ways.

| Question | Result within the stated model | Derivation |
| --- | --- | --- |
| Can rapidly varying profiles defeat pointwise decoupling? | At the tuned center the power ratio tends to $e^{\pm 0.1}$ in two examples. | [Sections 1–3](PROOF.md) |
| What survives averaging? | The signed mean shift at fixed log width is uniformly $O(N^{-1})$. A single resonance attains that order. | [Sections 2 and 4](PROOF.md) |
| What if the energy limit applies at every time? | The maximal center shift is $O(N^{-1/2})$ under the stated positive occupation budget. The leading coefficient is sharp on the specified unit optical interval. | [Sections 5 and 8](PROOF.md) |

Here $N$ is the central scale ratio $\ell\Lambda/H_\Lambda$. The examples share one dispersion law across all wavenumbers within each model. The tuning changes **between** models.

![Occupation cost for two amplitude choices](results/slices.png)

**A timing check.** The left panel scans time at $N=326\pi$. The right panel shows the largest value found in each scan. At $N=652\pi$, a model that costs 0.0851 of the kinetic scale at one slice costs 0.3252 at an earlier slice even at the same logarithmic bandwidth. The target of 0.10 is illustrative. See [the data](results/slices.csv).

**Scope.** The calculation treats a standard scalar pump and an incoming vacuum. Section 6 bounds input squeezing separately. The energy test counts completed subhorizon excitations. A renormalized stress tensor, a causal ultraviolet completion and a likelihood for observed spectra remain open. In particular the compact-return profiles would be trivial if one imposed a group speed at most one everywhere.

## Reproduction

From this directory on Linux x86-64 with CPython 3.12, venv, Bash and g++ with OpenMP, run

```bash
bash reproduce.sh
```

The script installs the [pinned packages](env/lock.txt) in a fresh local environment on first use, compiles the transfer solver, and regenerates the tables, figures and local tests. Allow network access to obtain Python packages. To check the published files before regeneration, run `sha256sum -c MANIFEST.sha256` from this directory.

The [22 original checks](results/checks.json) and [8 moving-slice checks](results/slice_checks.json) passed in the [recorded run](check_output.txt). The original equation was integrated independently at nine test points. The largest power-ratio discrepancy was below $4.55\times10^{-12}$. PC-116 has no official checking program. These tests do not establish novelty or physical validity.

## Reading guide

- [Report source](REPORT.md), [full derivation](PROOF.md) and [OpenRSI submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/1335)
- [Numerical protocol](NUMERICS.md), [research plan](PLAN.md), [work log](log.md) and [redacted tool record](trace/)
- [Literature notes](LITERATURE.md) including [Martin & Brandenberger](https://arxiv.org/abs/hep-th/0005209), [Niemeyer & Parentani](https://arxiv.org/abs/astro-ph/0101451), [Adshead & Hu](https://arxiv.org/abs/1402.1677) and [Garay et al.](https://doi.org/10.1103/PhysRevD.109.123534)
- Optional typesetting with `bash code/report.sh` needs Pandoc, XeLaTeX, Latin Modern fonts and the TeX packages listed in [report.tex](code/report.tex) and [english.tex](code/english.tex). Both PDFs are included.

OpenAI Codex (GPT-6) assisted with derivation, literature review, implementation, validation and writing. The tool record contains selected calls and outputs.
