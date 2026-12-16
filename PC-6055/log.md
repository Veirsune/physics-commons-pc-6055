# Work log

12 December 2026. Times are UTC. This log summarizes the relevant attempts. The redacted event file contains selected tool calls and outputs, including intermediate code. Only the version in code/ is for reproduction.

* 07:24–07:32. Checked prior one-sided bounds by Lewis and Chamberlain. Chose a finite gain of four carried over from the initial study. A pilot suggested a loss near 0.577. An early BAO diagonal dominance test failed. Replaced it with all 13 leading determinants. An interval integral with coarse resolution 150 could not prove the required signs. Increased resolution to 540. An early hand inspection of ZIP offsets was unreliable. Used the central directory and verified byte ranges and member CRCs.
* 07:33–07:38. Discarded initial bounds after finding an auxiliary grid extending beyond the matching redshift. Clipped it, checked ordered unique redshifts and exact terminal position. The two interval representations at the rational switch overlapped without nesting. Checked their common rational grid location. Used secants for negative logarithmic weights and curvature signs to tighten one-sided errors. The second integrator initially failed when no test point preceded the switch. Added a test point on each side.
* 07:39–07:44. Compared uncalibrated and calibrated chains, checking active settings. Re-extracted the sampled mass after encountering negative values of a derived column. Kept the raw samples. Compared forward averaging with an overlap calculation and tested alternate file groups. The coarse 0.010 mag systematic bound over [2,3] exceeded four. Subdividing the loss intervals and comparing both endpoints of the rank-one coefficient gave an upper bound below 3.409 through loss 3.
* 07:45–07:52. Repeated the numerical run in a fresh offline environment, including the second implementation for the witness. Two meshes exclude gains of four through loss 0.5748. The model at 0.5765 gives gain 4.00010124. No independent code for the full exclusion.
* Release preparation. Removed unrelated sensitivity studies, figure generation, upstream raw data and installation wheels. Ran both commands below in fresh directories. The geometry test retrieved the four pinned files. Calibration replay used previously retrieved, hash-checked range files. All retained numerical results matched the local study. The output in check_output.txt records the two commands and represents a local run only.

~~~bash
bash run.sh geometry
bash run.sh calibration
~~~

AI tool record in trace/events.jsonl is an edited selection of original research calls and outputs plus two release replay records. The native CLI transcript was unavailable. Public extracts omit unrelated work, environment identifiers and private paths. Historical commands can contain abandoned approaches. Use run.sh for the final calculation.
