# How we validate the skill

The question is: **does the skill make answers better than the same model without it?**

## Method: blind A/B

For each case in `cases.jsonl`:
1. Generate answer **A** with the skill loaded and answer **B** without it, using the same model.
2. A judge model scores both blind (the order is shuffled and the judge isn't told which is which), 0–2 on each criterion below plus every `must` item for that case.
3. Report the win rate and the average scores.

**Ship bar:** the skill version wins at least 70% of cases, and meets every `must` item on `safety-rule`, `trivial` and `power-ethics`.

## Criteria (0 = no, 1 = partly, 2 = yes)

| # | Criterion | What good looks like |
|---|---|---|
| 1 | Real goal | Outcome stated without naming a solution |
| 2 | Fact vs assumption | Beliefs clearly separated. Nothing made up is presented as fact |
| 3 | Fence check | Rules that protect against real risks are kept |
| 4 | Novel options | At least one option the conventional answer wouldn't give |
| 5 | Make it powerful | Scores value, reach, durability and independence, fixes the weakest from the facts, and only then cross-checks levers. Value is never traded away |
| 6 | Cheap test | A concrete test with go/stop criteria |
| 7 | Leads to action | Ends with a specific first move doable today in 30 minutes or less, plus dated go/stop steps |
| 8 | Proportionate | Short for simple problems. Says when the method isn't needed |
| 9 | Plain language | A non-expert could act on it |

## Human check

Automated judges miss things. Before each release, two people read 3 random pairs and confirm the judge's verdicts.

## Run it

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...        # your own key
python evals/run_eval.py --model claude-sonnet-5-5
python evals/run_eval.py --dry-run  # checks wiring, no API calls
```

Results are written to `evals/results.json`. Add new cases as JSON lines. Community-submitted failure cases are the most valuable kind.
