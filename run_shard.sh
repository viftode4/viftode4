#!/bin/bash
# Runs inside the GitHub runner. Usage: run_shard.sh ISSUE_ID...   (bundles under ./bundles/<id>/)
set -u
for i in "$@"; do
  img=swebench/sweb.eval.x86_64.$(echo "$i" | sed 's/__/_1776_/')
  docker pull -q "$img:latest" >/dev/null 2>&1 || { echo "$i PULLFAIL"; continue; }
  docker run --rm -v "$PWD/bundles/$i:/bundle:ro" "$img:latest" bash -lc '
    source /opt/miniconda3/bin/activate && conda activate testbed
    cd /testbed
    run(){ git checkout -q . ; git clean -fdq ; }
    run; timeout 120 python /bundle/repro_test.py >/tmp/base.log 2>&1; echo "BASE $? '"$i"'"
    for c in /bundle/cand*.diff; do
      run
      if ! git apply /bundle/$(basename $c) 2>/dev/null; then echo "APPLYFAIL $(basename $c) '"$i"'"; continue; fi
      PYTHONPATH=/testbed timeout 120 python /bundle/repro_test.py >/tmp/c.log 2>&1; echo "RESULT $(basename $c) $? '"$i"'"
    done
    run
  ' 2>&1 | grep -E "^(BASE|RESULT|APPLYFAIL)"
done
