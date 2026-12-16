#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg SOURCE_DATE_EPOCH=1797379200
mkdir -p build results
export MPLCONFIGDIR="$PWD/build/mpl"
if [[ ! -e build/venv/bin/python ]]; then
  "${PYTHON:-python3}" -m venv build/venv
fi
P=build/venv/bin/python
if [[ -d env/wheels ]]; then
  sha256sum --quiet -c env/wheels.sha256
  "$P" -m pip install --disable-pip-version-check --no-index --find-links=env/wheels -r env/lock.txt
else
  "$P" -m pip install --disable-pip-version-check -r env/lock.txt
fi
"$P" -m pip check
"${CXX:-g++}" -O3 -std=c++17 -fopenmp -fPIC -shared code/solver.cpp -o build/solver.so
"$P" code/run.py
"$P" code/limits.py
"$P" code/independent.py
"$P" code/normalize.py
"$P" code/check.py
"$P" code/slices.py
"$P" code/check_slices.py
"$P" code/plots.py
echo "Completed. See results/checks.json"
