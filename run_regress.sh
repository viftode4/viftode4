#!/bin/bash
# Runs inside the GitHub runner. Regression check, key-free: runs the existing test directories next to the files
# each candidate touches (derived from the candidate diffs only), on base and on each candidate.
# Output lines: "TR <label> <PASSED|FAILED|ERROR> <test id>". Usage: run_regress.sh ISSUE_ID...
set -u
for i in "$@"; do
  img=swebench/sweb.eval.x86_64.$(echo "$i" | sed 's/__/_1776_/')
  docker pull -q "$img:latest" >/dev/null 2>&1 || { echo "PULLFAIL $i"; continue; }
  docker run --rm -v "$PWD/bundles/$i:/bundle:ro" "$img:latest" bash -lc '
    source /opt/miniconda3/bin/activate && conda activate testbed
    cd /testbed
    dirs=$(for c in /bundle/cand*.diff; do grep -oE "^diff --git a/[^ ]+" $c | sed "s#diff --git a/##"; done \
      | awk -F/ "NF>=3{print \$1\"/\"\$2\"/tests\"} NF==2{print \$1\"/tests\"}" | sort -u | while read d; do [ -d "$d" ] && echo "$d"; done)
    echo "DIRS $(echo $dirs)"
    run(){ git checkout -q . ; git clean -fdq ; }
    emit(){ label=$1; timeout 900 python -m pytest -q -rA --tb=no -p no:cacheprovider $dirs 2>&1 | grep -E "^(PASSED|FAILED|ERROR) " | sed "s/^/TR $label /"; }
    run; emit base
    for c in /bundle/cand*.diff; do
      run
      if ! git apply "$c" 2>/dev/null; then echo "APPLYFAIL $(basename $c)"; continue; fi
      emit "$(basename $c .diff)"
    done
    run
  ' 2>&1 | sed "s/^/$i | /" | grep -E "(DIRS|TR |APPLYFAIL|PULLFAIL)"
done
