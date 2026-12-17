# Official swebench grade for sphinx-doc__sphinx-9711 with the sphinxcontrib pins added to the sphinx 4.3 env spec.
# Usage: python3 official.py PREDS.jsonl RUN_ID   (one predictions file per candidate; swebench keeps one per instance)
import sys, json, runpy
from swebench.harness import constants as C
spec = C.MAP_REPO_VERSION_TO_SPECS["sphinx-doc/sphinx"]["4.3"]
pins = ["sphinxcontrib-applehelp<1.0.5", "sphinxcontrib-devhelp<1.0.6", "sphinxcontrib-htmlhelp<2.0.5",
        "sphinxcontrib-qthelp<1.0.7", "sphinxcontrib-serializinghtml<1.1.10", "sphinxcontrib-jsmath<1.0.2", "setuptools<70"]
spec["pip_packages"] = list(spec.get("pip_packages", [])) + pins
print("PINNED spec keys:", sorted(spec.keys()), "pip_packages:", spec["pip_packages"], flush=True)
preds, run_id = sys.argv[1], sys.argv[2]
sys.argv = ["run_evaluation", "--dataset_name", "princeton-nlp/SWE-bench_Verified", "--predictions_path", preds,
            "--instance_ids", "sphinx-doc__sphinx-9711", "--run_id", run_id, "--max_workers", "1",
            "--cache_level", "env", "--timeout", "1800", "--report_dir", "."]
from swebench.harness import run_evaluation
run_evaluation.main() if hasattr(run_evaluation, "main") else runpy.run_module("swebench.harness.run_evaluation", run_name="__main__")
