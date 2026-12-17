# Same as official.py, plus -rA on the pytest test command so every test gets a PASSED/FAILED line in the log.
import sys, runpy
from swebench.harness import constants as C
spec = C.MAP_REPO_VERSION_TO_SPECS["sphinx-doc/sphinx"]["4.3"]
pins = ["sphinxcontrib-applehelp<1.0.5", "sphinxcontrib-devhelp<1.0.6", "sphinxcontrib-htmlhelp<2.0.5",
        "sphinxcontrib-qthelp<1.0.7", "sphinxcontrib-serializinghtml<1.1.10", "sphinxcontrib-jsmath<1.0.2", "setuptools<70"]
spec["pip_packages"] = list(spec.get("pip_packages", [])) + pins
tc = spec["test_cmd"]
print("TEST_CMD_BEFORE", repr(tc), flush=True)
spec["test_cmd"] = tc.replace("pytest ", "pytest -rA ", 1) if isinstance(tc, str) else [c.replace("pytest ", "pytest -rA ", 1) for c in tc]
print("TEST_CMD_AFTER", repr(spec["test_cmd"]), flush=True)
preds, run_id = sys.argv[1], sys.argv[2]
sys.argv = ["run_evaluation", "--dataset_name", "princeton-nlp/SWE-bench_Verified", "--predictions_path", preds,
            "--instance_ids", "sphinx-doc__sphinx-9711", "--run_id", run_id, "--max_workers", "1",
            "--cache_level", "env", "--timeout", "1800", "--report_dir", "."]
runpy.run_module("swebench.harness.run_evaluation", run_name="__main__")
