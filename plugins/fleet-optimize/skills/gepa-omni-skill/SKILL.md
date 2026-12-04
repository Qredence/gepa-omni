---
name: gepa-omni-skill
description: >-
  Improve a prompt, program, config, or other text artifact against an evaluator.
  Use when the user can define a score or pass criterion and wants a measured
  improvement over an existing baseline.
---

# GEPA Omni

Start with the candidate, the behavior to improve, and the budget. If the goal
cannot be measured, help define an evaluator before spending model calls.
Use `fleet-optimize-skill` instead when the user specifically wants parallel
proposal sampling or grouped evaluation.

1. Score the unchanged candidate first. Make failure feedback actionable:
   return a higher-is-better score and details such as expected versus actual.
2. Keep representative validation examples for selection and a separate
   held-out set for final reporting. Do not tune against the held-out set.
3. Start with `strategy="gepa"` and a small explicit `max_evals` search budget.
   Budget held-out scoring and any separately measured baseline on top. Use
   `auto` when comparing engines is worth the pilot cost; use `omni` only for
   an intentional portfolio experiment. See [engine choices](references/engines.md).
4. Report the seed and best validation scores, held-out results, evaluation
   counts by phase, and candidate diff. Show regressions. Keep the original unchanged
   unless the user approves applying the candidate.

Use the [lean runtime setup](references/setup.md) from an installed Codex or
Claude Code plugin. Host authentication does not configure the optimizer's
Chat Completions endpoint. Set `OPENAI_BASE_URL` and `OPENAI_MODEL` for the
current process. Never ask the user to paste `OPENAI_API_KEY` into chat; use
the environment or a secret manager. Ask only for missing non-secret settings.
Do not write prompted values to `.env`. For another provider, follow the
[provider guide](references/providers.md) and never forward `OPENAI_API_KEY`.
Preflight remains non-interactive and makes no model call unless explicitly
asked with `--test-lm`. Before running, confirm the approved endpoint and
budget, since candidate and evaluator data may be sent to that provider.

Use [the public API](references/api.md) with absolute run and output directories
outside the checkout. The default output is local; raw model responses are not
retained unless explicitly enabled. See [artifact and endpoint rules](references/security.md).

```python
from gepa_omni import OmniConfig, optimize

result = optimize(
    seed_candidate=seed,
    evaluator=evaluate,
    objective=goal,
    dataset=train,
    valset=validation,
    test_set=test,
    config=OmniConfig(strategy="gepa", max_evals=40, run_dir=run_dir, output_dir=output_dir),
)
```

Use [evaluator patterns](references/writing_evaluators.md) for the score contract.
Standalone reflection uses the latest upstream GEPA API pinned to
`ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309`; portfolio engines use the
plugin-native runtime. See `THIRD_PARTY_NOTICES.md`.
