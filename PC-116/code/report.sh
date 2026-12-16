#!/usr/bin/env bash
set -euo pipefail
export SOURCE_DATE_EPOCH=1797379200
cd "$(dirname "$0")/.."
mkdir -p build
sed -e 's/<!-- next-page -->/\\newpage/' -e 's|\.png)|.pdf){width=99%}|' REPORT.md | pandoc -f markdown-implicit_figures -t latex --wrap=none | sed 's@,height=\\textheight@@g' > build/body.tex
for pass in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build code/report.tex > build/tex.log
done
cp build/report.pdf PC-116.pdf
sed -E 's/\[([^]]+)\]\((NUMERICS.md|LITERATURE.md|results\/checks.json)\)/\1 (\2)/g' PROOF.md | pandoc --standalone --include-in-header code/english.tex -V geometry:margin=21mm -V papersize=a4 -V fontsize=11pt -V colorlinks=true -V urlcolor=blue -o build/proof.tex
for pass in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build build/proof.tex > build/eng.log
done
cp build/proof.pdf Theory.pdf
