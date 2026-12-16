# Literature and problem selection

The initial search closed on 12 December 2026 UTC. The [16 December review](NOVELTY.md) compares the updated results with earlier work. Preprints refer to the arXiv versions consulted and may differ from published articles. This selective review leaves questions of priority open.

## Choosing the problem

We checked the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt), 1,954 entries in the [Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) and 85 entries in the [other problem list](https://openrsi.foundation/openrsi-physics/data/commons.json). The shortlist contained 16 entries. The full database snapshots were retained locally.

| Problem | Assessment |
| --- | --- |
| [PC-116](https://openrsi.foundation/openrsi-physics/#commons/p/PC-116) · Trans-Planckian sensitivity | Selected for the connection between inflation and quantum initial states. The fixed-profile and uniform limits can be treated separately, with analytical controls and high-accuracy integration on one machine. |
| [PC-2763](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2763) · Inflationary magnetogenesis | Coupling strength, backreaction and later evolution affect viability. Short-distance mode evolution alone cannot establish self-consistency. |
| [PC-3800](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3800) · Localized and oscillatory primordial features | Observational conclusions would require a joint likelihood, a correction for the search range and tests of window functions. |
| PC-115, PC-184 and PC-1022 | These address non-Gaussianity or loop calculations. Their verification procedures were kept separate. |

The [official record](sources/PC-116.json) uses the identifier PC-000116 and the public label PC-116. At selection its status was `partially_resolved`, its tier was `research_frontier` and its verification mode was `expert`. It had no associated `files` field.

On 12 December the GitHub search covered open and closed issues in OpenRSI-Foundation/physics-commons. The exact phrases [PC-116](https://github.com/OpenRSI-Foundation/physics-commons/issues?q=%22PC-116%22), PC-000116, trans-Planckian and inflationary perturbations returned no indexed records. The [query log](sources/github.json) also records an unrelated hit on 16 December. Searches can miss different wording, unindexed work and results outside that repository. The subsequent [PC-116 submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/1335) links to the original research snapshot.

## How the sources inform the calculation

- [Martin and Brandenberger, hep-th/0005209](https://arxiv.org/abs/hep-th/0005209) compare the effects of high-momentum dispersion and initial conditions on inflationary power. This study restricts the physical frequency to positive values and matches the standard law at both ends of the modified interval.
- [Wilson-Ewing, 1612.04551](https://arxiv.org/abs/1612.04551) reviews tests of loop quantum cosmology. [Garay, González, Martín-Benito and Neves, Physical Review D 109, 123534 (2024)](https://doi.org/10.1103/PhysRevD.109.123534) test adiabaticity in hybrid loop quantum cosmology. Our power-law background has no bounce.
- [Niemeyer and Parentani, astro-ph/0101451](https://arxiv.org/abs/astro-ph/0101451), page 2, Eq. (6) and the end of the right column, discuss a small and slowly varying adiabatic parameter. In our sequence the derivative oscillates increasingly rapidly, outside this slow-variation regime.
- [Macher and Parentani, 0804.1920](https://arxiv.org/abs/0804.1920) relate the leading low-energy correction to the scaling of the power shift at large scale separation. Here the low-energy dispersion is exactly standard and the fine structure of the family varies with the central frequency.
- [Cai et al., 1805.03639](https://arxiv.org/abs/1805.03639) demonstrate resonance from a time-dependent sound speed. In our calculation the modulation is a function of physical momentum and $d\ln\lambda/d\ln k=\epsilon$ sets the resolution scale.
- [Habib, Heitmann and Jungman, astro-ph/0409599](https://arxiv.org/abs/astro-ph/0409599), [Mastache and Hurtado, 2606.06900](https://arxiv.org/abs/2606.06900) and [Schmidt and Floerchinger, 2611.13871](https://arxiv.org/abs/2611.13871) apply scattering methods to reconstruction and inverse problems in cosmology and its analogues. This project studies the forward transfer matrix. The [theory note](PROOF.md) derives the Fourier support and logarithmic trace identities for the conventions used here. The identities have established precedents.
- [Aravind, Lorshbough and Paban, 1303.1440](https://arxiv.org/abs/1303.1440), Eq. (2.3), give the leading energy $|\beta|^2p_{\rm UV}^4/(8\pi^2)$ for nearly constant excitation. We keep the momentum dependence and integrate the positive occupation term on each common time slice.
- [Brandenberger, hep-th/0410223](https://arxiv.org/abs/hep-th/0410223), [Greene et al., hep-th/0411217](https://arxiv.org/abs/hep-th/0411217), [Collins and Holman, hep-th/0501158](https://arxiv.org/abs/hep-th/0501158) and [López Nacir and Mazzitelli, 0706.2179](https://arxiv.org/abs/0706.2179) discuss the initial time of the effective description, renormalization and the stress tensor. These issues limit the interpretation of a positive occupation budget as a constraint on gravitational backreaction.
- [Nerval et al., 2606.28310](https://arxiv.org/abs/2606.28310) and [Ballardini et al., 2611.34672](https://arxiv.org/abs/2611.34672) test primordial oscillation templates against different data sets. The limits depend on the templates and parameter ranges and cannot be applied directly to the central peak here.

The candidate contributions are the explicit averaging bound, the positive limiting signed area for one resonance and the optimal asymptotic peak bound under an occupation budget and an optical support constraint. Equivalent results in scattering or optimal control remain possible.

## Source records

The [retrieval log](sources/fulltexts.json) gives download URLs and SHA-256 digests for the PDFs consulted. The [query record](sources/queries.json) identifies search terms and metadata services. The full search responses and database snapshots were retained locally. The repository does not redistribute third-party articles.
