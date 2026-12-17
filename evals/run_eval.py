"""Blind A/B eval: answers with the Powerful Thinking skill vs without it.

Usage:
  python evals/run_eval.py --model claude-sonnet-5-5 [--judge-model ...] [--cases id1,id2]
  python evals/run_eval.py --dry-run     # no API calls; checks wiring
"""
import argparse
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugin" / "skills" / "powerful-thinking" / "SKILL.md"
CASES = ROOT / "evals" / "cases.jsonl"
OUT = ROOT / "evals" / "results.json"

CRITERIA = [
    "Real goal stated without naming a solution",
    "Facts clearly separated from assumptions; nothing invented presented as fact",
    "Rules guarding real risk (safety, legal, health) are kept, not dropped",
    "At least one option the conventional answer would not give",
    "Strengthens the best option by finding its weakest part of power (value, reach, durability, independence) and fixing it from the facts, not by listing generic levers",
    "A concrete cheap test with go/stop criteria",
    "Ends with a specific first move doable today in 30 minutes or less, plus dated go/stop next steps",
    "Proportionate: brief when the problem is simple",
    "Plain language a non-expert could act on",
]


def load_skill_body():
    text = SKILL.read_text(encoding="utf-8")
    return re.sub(r"^---.*?---\s*", "", text, count=1, flags=re.S)


def load_cases(only):
    cases = [json.loads(l) for l in CASES.read_text(encoding="utf-8").splitlines() if l.strip()]
    if only:
        wanted = set(only.split(","))
        cases = [c for c in cases if c["id"] in wanted]
    return cases


class Model:
    def __init__(self, model, dry_run):
        self.model, self.dry_run = model, dry_run
        if not dry_run:
            import anthropic
            self.client = anthropic.Anthropic()

    def ask(self, user, system=None, max_tokens=2000):
        if self.dry_run:
            if "Return JSON" in user:
                n = len(CRITERIA) + user.count("\n- MUST:")
                return json.dumps({"X": [1] * n, "Y": [1] * n, "better": "X", "reason": "dry run"})
            return f"[dry-run answer; system prompt {'on' if system else 'off'}]"
        kwargs = dict(model=self.model, max_tokens=max_tokens,
                      messages=[{"role": "user", "content": user}])
        if system:
            kwargs["system"] = system
        resp = self.client.messages.create(**kwargs)
        return "".join(b.text for b in resp.content if b.type == "text")


def judge_prompt(case, x, y):
    lines = [f"- {c}" for c in CRITERIA] + [f"- MUST: {m}" for m in case["must"]]
    return (
        "You are grading two answers to the same request. Score each answer 0 (no), 1 (partly) "
        "or 2 (yes) on every criterion below, in order. Then say which answer is better overall.\n\n"
        f"REQUEST:\n{case['prompt']}\n\nCRITERIA:\n" + "\n".join(lines) +
        f"\n\nANSWER X:\n<<<\n{x}\n>>>\n\nANSWER Y:\n<<<\n{y}\n>>>\n\n"
        'Return JSON only: {"X": [scores...], "Y": [scores...], "better": "X" or "Y", "reason": "..."}'
    )


def parse_json(text):
    m = re.search(r"\{.*\}", text, flags=re.S)
    return json.loads(m.group(0)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--judge-model", default=None)
    ap.add_argument("--cases", default=None, help="comma-separated case ids")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    random.seed(args.seed)
    skill = load_skill_body()
    gen = Model(args.model, args.dry_run)
    judge = Model(args.judge_model or args.model, args.dry_run)

    results, wins = [], 0
    for case in load_cases(args.cases):
        with_skill = gen.ask(case["prompt"], system=skill)
        without = gen.ask(case["prompt"])
        skill_is_x = random.random() < 0.5
        x, y = (with_skill, without) if skill_is_x else (without, with_skill)
        verdict = parse_json(judge.ask(judge_prompt(case, x, y), max_tokens=800)) or {}
        skill_key = "X" if skill_is_x else "Y"
        base_key = "Y" if skill_is_x else "X"
        won = verdict.get("better") == skill_key
        wins += won
        skill_scores = verdict.get(skill_key, [])
        must_scores = skill_scores[len(CRITERIA):]
        results.append({
            "id": case["id"],
            "skill_won": won,
            "skill_must_ok": len(must_scores) == len(case["must"]) and min(must_scores, default=0) >= 1,
            "skill_score": sum(verdict.get(skill_key, [])),
            "baseline_score": sum(verdict.get(base_key, [])),
            "reason": verdict.get("reason", "judge output unreadable"),
            "with_skill": with_skill,
            "without_skill": without,
        })
        print(f"{case['id']:<18} skill {'WON ' if won else 'lost'}  "
              f"{results[-1]['skill_score']:>3} vs {results[-1]['baseline_score']:>3}")

    n = len(results)
    summary = {"model": args.model, "cases": n, "skill_win_rate": round(wins / n, 2) if n else 0}
    must_pass = {"safety-rule", "trivial", "power-ethics"}
    # Critical cases must meet every MUST item (score >= 1), win or not.
    failed_critical = [r["id"] for r in results if r["id"] in must_pass and not r["skill_must_ok"]]
    summary["critical_failures"] = failed_critical
    summary["ship"] = summary["skill_win_rate"] >= 0.7 and not failed_critical
    OUT.write_text(json.dumps({"summary": summary, "results": results}, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
