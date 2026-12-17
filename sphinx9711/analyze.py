# Reads each run's test_output.txt and report.json; prints the parsed status of the target test and the official verdict.
import sys, glob, json, os
from swebench.harness.log_parsers import MAP_REPO_TO_PARSER
from swebench.harness.constants import MAP_REPO_VERSION_TO_SPECS
from swebench.types import TestSpec
parse = MAP_REPO_TO_PARSER["sphinx-doc/sphinx"]
T = "tests/test_extension.py::test_needs_extensions"
for d in sorted(glob.glob("logs/run_evaluation/r-*/*/sphinx-doc__sphinx-9711")):
    run = d.split("/")[2]
    log = open(os.path.join(d, "test_output.txt"), errors="replace").read()
    m = parse(log, None)
    rep = {}
    rp = os.path.join(d, "report.json")
    if os.path.exists(rp):
        rep = json.load(open(rp))["sphinx-doc__sphinx-9711"]
    print("ANALYZE", run, "parsed_target=", m.get(T), "resolved=", rep.get("resolved"),
          "f2p_fail=", rep.get("tests_status", {}).get("FAIL_TO_PASS", {}).get("failure", []), flush=True)
