# PC-116 work log

This English translation preserves the sequence of the original AI-assisted study and the later extension. All times are UTC. The [redacted records](trace/) contain selected commands and outputs, including intermediate choices. The files under [results](results/) contain the final numerical settings and results.

## 12 December 2026 · Initial study

- **20:00–20:03.** Retrieved the participation instructions, both official problem lists, the original question and its references. Compared inflationary magnetogenesis, primordial features and trans-Planckian sensitivity. Searched GitHub and INSPIRE, read abstracts and relevant passages, and recorded the [research plan](PLAN.md) before running the calculation.
- **20:03–20:07.** Separated pointwise and finite-bin criteria. Changed the fixed physical interval to a fixed optical interval for exact endpoint matching. An integer number of carrier cycles makes the net change in log speed vanish. Recorded the predicted central limit and leading area before running the C++ transfer solver.
- **20:07–20:10.** Implemented the direct mode solver in the opposite direction, bin averages and broad-band scans. Checked flux and the local adiabatic parameter. Derived an energy condition using finite optical support. Extended the scan to $n=2608$ and added checks of the reduced equation, phase shifts and logarithmic trace identity. Repeated the backreaction literature and GitHub searches.
- **20:10–20:12.** Completed 22 local tests. Rendered and inspected two figures. Recalculated the energy scale for a fixed reference amplitude.
- **20:12–20:16.** Completed the derivation of upper and lower bounds and the treatment of the initial state. Reproduced the calculation offline in a clean virtual environment. The CSV, PNG, SVG and figure PDF files matched their previous SHA-256 digests. The solvers share theoretical inputs. The numerical checks were internal.
- **From 20:16.** Typeset and inspected the summary and theory note. Archived the problem lists, paper index, parameters, environment and selected redacted operations. The initial study remained local at that point.

### Failed attempts, counterexamples and corrections

1. Several exact-title searches on INSPIRE returned no results. Some trial paper identifiers were unrelated, unavailable or unreadable. For example, 1103.4688 concerned group theory, the download for astro-ph/0102904 failed and the text extracted from 1201.5129 was garbled. These attempts remain in the local retrieval record. A failed search cannot establish priority.
2. A bound based only on the largest local adiabatic parameter fails for a family whose carrier frequency grows with $N$. Conversely, increasing the tested frequency for a fixed law did not sustain a large peak. See [fixed.csv](results/fixed.csv).
3. A pointwise $O(1/N)$ bound on the pump error alone cannot control the net area over a band of width $O(N)$. Separating diagonal phases, integrating the off-diagonal terms by parts and bounding the tails gave the area limit for each sign separately.
4. The initial binning used 513 nodes over the full interval. Near the largest hierarchy, the narrow-bin refinement difference was about $1.13\times10^{-7}$. Increasing the grid to 2,049 nodes reduced the difference to below $4.41\times10^{-10}$. We also imposed a minimum of 321 nodes in the wide scans at small hierarchies. The truncated signed integral converged slowly, so we checked it against twice the integrated occupation.
5. A small phase-speed correction did not guarantee a group speed near one. For the largest positive-modulation center test, group speeds ranged from about 0.399 to 1.601 in units of the speed of light. These calculations do not demonstrate microscopic causality or the feasibility of a local effective field theory.
6. The large-peak example exceeded the selected occupation budget. The scaled example with limiting cost 0.08 also reached 0.10818 and 0.10151 at $n=160$ and $326$ respectively. We retained both exceptions. The diagnostic omits parts of the renormalized stress tensor.
7. Specifying both figure dimensions in the first PDF build produced extra pages. Preserving the aspect ratio gave a three-page summary and a six-page theory note for the initial release. The numerical data and curves were unchanged.

The initial study left the dynamics of other input states, a CMB likelihood, different slow-roll histories and constraints across time untested. The positive occupation budget and fixed optical support are key assumptions.

## 16 December 2026 · Moving time slices

- **06:01–06:03.** Checked the new `settled` and `still_open` fields in the problem record. Searched INSPIRE, OpenAlex, Crossref and GitHub. Some title searches were empty and one Crossref request was rate limited. Checked authors, DOIs and source texts. The [prior-work review](NOVELTY.md) identifies precedents for energy bounds, resonance, scattering support and the nonlinear Plancherel identity.
- **06:03–06:05.** Added [slices.py](code/slices.py). The final-time check missed the redshifting of earlier excitations. For the same model and log width at $n=652$, the energy ratio fell from 0.32518 at the earlier time to 0.08511 at the original time. That changed the outcome at the illustrative threshold of 0.10. Selected a new amplitude using the moving-slice asymptotic coefficient.
- **06:05–06:07.** Added a second integral in log momentum and recomputed the last 1.5 log units with finer propagation steps. Recorded the effect of truncation separately. Ran `bash reproduce.sh` in a clean directory. All 30 local checks passed. The CSV files inherited from the first study were byte-identical to the corresponding new outputs. See the [run output](check_output.txt).
- **06:07–06:10.** Expanded Section 8 with the moving-slice bound, the approximating family and the consequence of imposing subluminal group velocity everywhere. Ran `bash code/report.sh`, inspected the pages and figures, and excluded caches, software packages and third-party paper files from the public research package.

The [PC-116 issue](https://github.com/OpenRSI-Foundation/physics-commons/issues/1335) points to the [original public snapshot](https://github.com/Veirsune/Project-Suidomi/tree/5cf42a3fb58264ce6488ed7a9133510e4980b5e1/PC-116). The claim is a conditional partial result. Priority remains open.

## English-language edition

The research plan, report, literature notes and work log were translated into English. The report still uses the original three figures. The original tool excerpts retain the filenames used when each command ran. The mathematical derivation, research programs and numerical data are unchanged.
