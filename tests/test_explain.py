import io
import json

from hbench import explain
from hbench.cli import main

SUITE = """
suite: t
trials_per_task: 3
base_seed: 0
tasks:
  - {id: stairs, category: mobility, scene: Stairs, timeout_s: 60, success: reached_goal_without_fall, source: x}
"""


def test_explain_uses_only_summary_and_labels_mock(tmp_path, monkeypatch):
    (tmp_path / "s.yaml").write_text(SUITE)
    main(["run", "--suite", str(tmp_path / "s.yaml"), "--out", str(tmp_path / "r"), "-q", "--no-report"])
    run = next((tmp_path / "r").iterdir())
    sent = {}

    def fake_urlopen(req, timeout):
        sent["body"] = json.loads(req.data)
        sent["auth"] = req.headers["Authorization"]
        return io.BytesIO(json.dumps({"choices": [{"message": {"content": "## Summary\nok"}}]}).encode())

    monkeypatch.setattr(explain.urllib.request, "urlopen", fake_urlopen)
    path = explain.explain_run(run, api_key="k")
    text = path.read_text()
    assert "Synthetic data" in text and "## Summary" in text
    assert sent["auth"] == "Bearer k" and sent["body"]["temperature"] == 0
    facts = json.loads(sent["body"]["messages"][1]["content"].split("\n", 1)[1])
    assert facts["tasks"][0]["n"] == 3 and facts["adapter"] == "mock"
