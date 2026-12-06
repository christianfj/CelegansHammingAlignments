#!/bin/sh
# Compiles both programs and checks their Hist.txt against the brute-force counts in tests/data/expected_Hist.txt.
# Needs g++ with OpenMP (Linux: yes; macOS: install gcc, or run it in a Linux container). Usage:  sh tests/run_test.sh
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
for p in read_mRNA_hamming_omp read_mRNA_hamming_omp_fm; do
  mkdir "$work/$p"
  g++ -fopenmp -O2 -o "$work/$p/prog" "$here/src/$p.cpp" 2> "$work/$p.log"
  cp "$here/tests/data/queries.txt" "$here/tests/data/dictionary.txt" "$work/$p/"
  (cd "$work/$p" && ./prog)
  # the programs write "query c0 c1 c2 c3 c4"; compare field by field so that spacing does not matter
  if [ "$(awk '{$1=$1; print}' "$work/$p/Hist.txt" | cksum)" = "$(awk '{$1=$1; print}' "$here/tests/data/expected_Hist.txt" | cksum)" ]; then
    echo "OK: $p gives the brute-force counts for all $(wc -l < "$here/tests/data/queries.txt" | tr -d ' ') queries"
  else
    echo "FAILED: $p"; exit 1
  fi
done
