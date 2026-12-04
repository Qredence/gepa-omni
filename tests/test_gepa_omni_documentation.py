from __future__ import annotations

import re
from pathlib import Path
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1] / "plugins/fleet-optimize/skills/gepa-omni-skill/SKILL.md"


def test_skill_quickstart_keeps_a_budget_and_heldout_data(tmp_path):
    blocks = re.findall(r"```python\s*\n(.*?)```", SKILL.read_text(encoding="utf-8"), flags=re.DOTALL)
    assert blocks
    namespace = {
        "seed": "seed",
        "evaluate": lambda *_args: (1.0, {}),
        "goal": "Improve the score",
        "train": ["train"],
        "validation": ["validation"],
        "test": ["test"],
        "run_dir": str(tmp_path / "run"),
        "output_dir": str(tmp_path / "output"),
    }
    with patch("gepa_omni.optimize", autospec=True) as optimize:
        for index, source in enumerate(blocks, start=1):
            exec(compile(source, f"SKILL.md:block-{index}", "exec"), namespace)  # noqa: S102
    optimize.assert_called_once()
    request = optimize.call_args.kwargs
    assert request["objective"] == namespace["goal"]
    assert request["dataset"] == ["train"]
    assert request["valset"] == ["validation"]
    assert request["test_set"] == ["test"]
    assert request["config"].max_evals == 40
    assert request["config"].strategy == "gepa"
