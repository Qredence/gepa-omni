# Plugin runtime setup

Codex and Claude Code load the skill files. They do not install Python
dependencies or provide credentials for optimizer model calls. No tracking
service is required.

From a checkout matching the installed plugin revision, set up a dedicated
runtime once. This installs the Python package, not the development tools:

```bash
uv venv --python 3.11 "$HOME/.local/share/gepa-omni/venv"
export GEPA_OMNI_PYTHON="$HOME/.local/share/gepa-omni/venv/bin/python"
uv pip install --python "$GEPA_OMNI_PYTHON" ./packages/gepa-omni
```

Set `PLUGIN_ROOT` to the installed `fleet-optimize` directory. In Claude Code,
use the host's `${CLAUDE_PLUGIN_ROOT}` when available. Run this from the
project you want to optimize, not from the source checkout:

```bash
"$GEPA_OMNI_PYTHON" "$PLUGIN_ROOT/skills/gepa-omni-skill/scripts/preflight.py" --engine gepa
```

Set `OPENAI_BASE_URL`, `OPENAI_MODEL`, and the approved provider key according
to [provider setup](providers.md). Preflight checks configuration and imports.
It sends no model request unless you opt in to `--test-lm`. Use the same
interpreter for the evaluator and optimization run. Install any dependencies
specific to the evaluator explicitly.

The starter GEPA workflow uses the wheel directly. For the plugin-native
portfolio with `strategy="omni"`, add
`$PLUGIN_ROOT/skills/gepa-omni-skill/scripts` to `PYTHONPATH` for that run
and run preflight again with `--engine omni`.
