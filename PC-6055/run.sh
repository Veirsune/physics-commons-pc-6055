#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
mkdir -p results
python -c 'import sys,flint,numpy,scipy;print(sys.version.split()[0],flint.__version__,flint.__FLINT_VERSION__,numpy.__version__,scipy.__version__);sys.exit(1 if sys.flags.optimize else 0)'
case "${1:-all}" in
   all|geometry|calibration) ;;
   *) echo 'Use geometry, calibration, or all' >&2; exit 2;;
esac
if [[ "${1:-all}" != calibration ]]; then
    python code/fetch.py
    python -u code/certify.py
    python code/check_witness.py
fi
if [[ "${1:-all}" != geometry ]]; then
    python code/download.py "${WC_CACHE:-cache}"
    python code/slim.py "${WC_CACHE:-cache}"
    python code/chains.py
    python code/sensitivity.py
fi
