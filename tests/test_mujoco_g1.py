import json

import pytest

mujoco = pytest.importorskip("mujoco")
from hbench.adapters.mujoco_g1 import DEFAULT_XML  # noqa: E402
from hbench.cli import main  # noqa: E402

pytestmark = pytest.mark.skipif(not DEFAULT_XML.exists(), reason="run scripts/fetch_g1.sh")


def test_g1_run_and_verify(tmp_path):
    out = tmp_path / "r"
    assert main(["run", "--suite", "suites/mujoco_g1.yaml", "--adapter", "mujoco_g1", "--trials", "3",
                 "--out", str(out), "-q", "--no-report"]) == 0
    run = next(out.iterdir())
    m = json.loads((run / "manifest.json").read_text())
    assert m["adapter"]["sim"] == "mujoco" and m["adapter"]["model_sha256"]
    assert main(["verify", str(run), "--sample", "0"]) == 0
    assert json.loads((run / "verify.json").read_text())["reproduced"] == 12
