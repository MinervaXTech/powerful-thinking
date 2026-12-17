# Contributing

Thanks for helping. Most valuable first:

1. **Failure cases:** a prompt where the skill gave a weak or wrong answer. Open an issue with the "Case study" template, or add a line to `evals/cases.jsonl` with 2–3 `must` checks.
2. **Case studies:** a real problem you solved with it, with before and after.
3. **Lenses:** a new domain section for `references/lenses.md`. Keep it under 10 lines, and include a guardrail if the domain has safety, legal or health constraints.
4. **Install notes:** confirmed steps for a tool not yet listed in the README.

## Rules
- Write in your own words. Don't paste copyrighted text. Link to sources instead.
- Keep `SKILL.md` short. Detail goes in `references/`.
- Run `python scripts/check.py` before any PR (if you edit `prompts/universal-system-prompt.md`, copy the change into the README block too), and `python evals/run_eval.py --dry-run` before a PR that touches `evals/`.
- Never add guidance that tells the model to drop safety, legal or medical constraints.
