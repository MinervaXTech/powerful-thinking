# Roadmap

## Purpose
Let any human or agent tackle any problem with a Powerful Thinking mindset (first principles, then power), and be able to show that it works.

## Milestones

| # | Milestone | Done when |
|---|---|---|
| M1 | **Launch** (v1.0) | Repo public, `.skill` release, X thread with infographic |
| M2 | **Validated** | Eval run published in README (≥70% win rate, trap cases met), 3 human-checked pairs |
| M3 | **Everywhere** | Skill on Claude, Claude Code, Codex, Gemini CLI, Cursor; Custom GPT in GPT Store; shared Gem; listed on Agent Skills directories |
| M4 | **Community** | 20 community case studies, 10 new eval cases from failures |
| M5 | **Lenses v2** | Community-written lenses (medicine-safe, finance-safe, education, research, retail) |

## How we validate (M2)
1. **Automated:** `evals/run_eval.py` A/B test on 2+ models. Publish the numbers, wins and losses alike.
2. **Human:** two reviewers blind-check 3 random pairs per release.
3. **In the wild:** ask users to post before/after answers with `#PowerfulThinking`. Each failure becomes a new eval case.

## What's next (after launch)
- Week 1: run the evals, publish results, fix the weakest step.
- Week 2: Gemini CLI and Codex install tests, plus screenshots.
- Week 3: "First principles teardown" posts: run the skill on a public problem each week, from the issues.
- Later: companion skills (`inversion`, `second-order-thinking`, `pre-mortem`) under the Powerful Thinking pack.
