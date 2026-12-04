# Plugin runtime setup

Codex and Claude Code load the skill files. They do not install Python
dependencies or provide credentials for optimizer model calls. No tracking
service is required.

Use the same checkout for the marketplace and the Python runtime.
Follow the [install instructions](https://github.com/Qredence/gepa-omni#install-the-plugin)
to clone it and set `GEPA_OMNI_CHECKOUT`. If you already installed the plugin
from a remote marketplace, check out the matching tag or commit, or reinstall
from the local checkout so the two versions match.

Set up a dedicated runtime once. This installs the Python package, not the
development tools:

```bash
uv venv --python 3.11 "$HOME/.local/share/gepa-omni/venv"
export GEPA_OMNI_PYTHON="$HOME/.local/share/gepa-omni/venv/bin/python"
uv pip install --python "$GEPA_OMNI_PYTHON" "$GEPA_OMNI_CHECKOUT/packages/gepa-omni"
```

Set `OPENAI_BASE_URL`, `OPENAI_MODEL`, and the approved provider key according
to [provider setup](providers.md).

Set `PLUGIN_ROOT` to the installed `fleet-optimize` directory. In Claude Code,
use the host's `${CLAUDE_PLUGIN_ROOT}` when available. Run this from the
project you want to optimize, not from the source checkout:

```bash
"$GEPA_OMNI_PYTHON" "$PLUGIN_ROOT/skills/gepa-omni-skill/scripts/preflight.py" --engine gepa
```

Preflight checks configuration and imports without making a model request
unless you opt in to `--test-lm`. Use the same
interpreter for the evaluator and optimization run. Install any dependencies
specific to the evaluator explicitly.

The starter GEPA workflow uses the wheel directly. For the plugin-native
portfolio with `strategy="omni"`, add
`$PLUGIN_ROOT/skills/gepa-omni-skill/scripts` to `PYTHONPATH` for that run
and run preflight again with `--engine omni`.
