#!/bin/bash
# Official SWE-bench harness (pinned 4.0.4) on one pilot issue. Usage: run_official.sh ISSUE_ID
# The harness keys predictions by instance_id, so one file with several candidates evaluates only the last one.
# Each candidate is therefore split out and evaluated in its own run (run_id off-<cand>).
set -u
i=$1
pip install -q "swebench==4.0.4" 2>&1 | tail -2
mkdir -p harness/split
python3 - "$i" <<'PY'
import json, sys
i = sys.argv[1]
for l in open(f'harness/preds/preds-{i}.jsonl'):
    if not l.strip():
        continue
    c = json.loads(l)['model_name_or_path']
    open(f'harness/split/{i}__{c}.jsonl', 'w').write(l)
PY
for p in harness/split/${i}__*.jsonl; do
  c=$(basename "$p" .jsonl); c=${c#${i}__}
  python3 -m swebench.harness.run_evaluation --dataset_name princeton-nlp/SWE-bench_Verified --predictions_path "$p" --instance_ids "$i" --run_id "off-$c" --max_workers 2 --cache_level env --timeout 300 --report_dir . 2>&1 | tail -3
done
python3 - "$i" <<'PY'
import json, glob, sys
iid = sys.argv[1]
reps = glob.glob(f'logs/run_evaluation/off-*/*/{iid}/report.json')
top = glob.glob('cand*.off-*.json')  # harness also writes <model>.<run_id>.json in the cwd (--report_dir .)
if not reps and not top:
    print(f"OFF {iid} NO_REPORTS")
for rp in sorted(reps) + sorted(top):
    if rp.endswith('report.json'):
        model = rp.split('/')[-3]
        r = json.load(open(rp))[iid]
    else:
        model = rp.split('.')[0]
        r = json.load(open(rp))[iid]
    ts = r.get('tests_status', {})
    f2p = ts.get('FAIL_TO_PASS', {}).get('failure', [])
    p2p = ts.get('PASS_TO_PASS', {}).get('failure', [])
    print(f"OFF {iid} {model} resolved={r.get('resolved')} applied={r.get('patch_successfully_applied')} f2p_fail={len(f2p)} p2p_fail={len(p2p)} p2p_fail_names={'|'.join(p2p[:5])} f2p_fail_names={'|'.join(f2p[:5])}")
PY
