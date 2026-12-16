#!/bin/bash
# Official SWE-bench harness on one pilot issue. Usage: run_official.sh ISSUE_ID
# Runs the candidates in preds/<ISSUE>.jsonl against the SWE-bench Verified test patch (the key) and prints one line per candidate.
set -u
i=$1
pip install -q "swebench==4.0.4" 2>&1 | tail -2
python3 -m swebench.harness.run_evaluation --dataset_name princeton-nlp/SWE-bench_Verified --predictions_path harness/preds/preds-$i.jsonl --instance_ids $i --run_id off --max_workers 4 --timeout 1800 --report_dir . --cache_level env 2>&1 | tail -20
python3 - "$i" <<'PY'
import json, glob, sys, os
iid = sys.argv[1]
for rp in glob.glob(f'logs/run_evaluation/off/*/{iid}/report.json'):
    model = rp.split('/')[3]
    r = json.load(open(rp))[iid]
    ts = r.get('tests_status', {})
    f2p_f = ts.get('FAIL_TO_PASS', {}).get('failure', [])
    p2p_f = ts.get('PASS_TO_PASS', {}).get('failure', [])
    print(f"OFF {iid} {model} resolved={r.get('resolved')} applied={r.get('patch_successfully_applied')} f2p_fail={len(f2p_f)} p2p_fail={len(p2p_f)} p2p_fail_names={'|'.join(p2p_f[:5])} f2p_fail_names={'|'.join(f2p_f[:5])}")
if not glob.glob(f'logs/run_evaluation/off/*/{iid}/report.json'):
    print(f"OFF {iid} NO_REPORTS")
PY
