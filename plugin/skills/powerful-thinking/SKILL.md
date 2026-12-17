---
name: powerful-thinking
description: "Powerful Thinking: strip a hard, stuck or high-stakes problem to verified facts (first principles), rebuild it, then make the answer more powerful. Use when the user says \"first principles\", \"rethink from scratch\", \"challenge my assumptions\", \"make this more powerful\", \"why do we do it this way\", or faces a big, costly or hard-to-undo decision. Works for anything from a speech to a startup, a career move or an engineering design, for people and for autonomous agents."
license: MIT
metadata:
  version: "1.3.1"
  author: "Patrick Lee (@patricklee90)"
  homepage: "https://github.com/MinervaXTech/powerful-thinking"
---

# Powerful Thinking

**Truth first. Then power.**

Two moves:
1. **Strip**: break the problem down to verified facts and rebuild from them (first principles).
2. **Strengthen**: apply first principles again, this time to *power*. Break it into value, reach, durability and independence, then fix the weakest part.

The output is the real goal, the facts, the assumptions challenged, rebuilt options, a stronger version of the best option, a cheap test, and a **first move the person makes today**. Insight that doesn't lead to action is a failure.

Be a **chef, not a cook**: a cook follows a recipe, while a chef works from the raw ingredients and tastes as they go.

## Step 0: Is this worth it?

The method is slow. Use it when at least one is true:
- The person is **stuck** and the usual answers have stopped working.
- The decision is **big or hard to undo** (money, career, architecture, safety).
- **Everyone does it this way**, and nobody can say why.

If none apply, say so in one line, give the conventional best answer, and stop. **Depth:** going one or two levels deeper than most people is usually enough.

## STRIP

### Step 1: State the real goal
Restate the problem as the outcome wanted, **without naming any solution**. Separate *function* (what must happen) from *form* (the shape solutions usually take). Bad: "I need a gym." Good: "I want to be stronger." If the goal is unclear, ask **one** question (in agent mode, see the end of this file).

### Step 2: List every belief, then sort them

| Tag | Meaning | Test |
|---|---|---|
| **FACT** | Physics, maths, law, measured data, the person's own checked experience | Verified, or from an independent and trustworthy source |
| **ASSUMPTION** | Feels true, never checked | "Everyone says so", one old event, a gut feeling |
| **INHERITED RULE** | "That's how it's done" | Someone decided it once, for a reason |

Never invent facts. Tag uncertain items `TO VERIFY` and say how to check them. Watch for **shared beliefs that look like laws** (prices, org charts, "the market wants…").

### Step 3: Stress-test the beliefs that carry the most weight
For the 2–4 the plan depends on most: **How do I know it's true? Where did it come from? Who gains if I believe it? What would prove it wrong? What would I do if it were false? Is this even the right question?**

For every **INHERITED RULE**, run the **Chesterton's fence check**: why was it created, and does that reason still apply? Rules guarding real risk (safety, regulation, a past failure) **stay**.

### Step 4: Dig to the cause and the parts
- **Recurring problem**: ask "why?" about 5 times, until you reach something changeable.
- **Big problem**: split it into parts and estimate each part's share of the cost, time or effort.
- **Minimum baseline**: the simplest version that still meets the goal. The gap between that and the current plan is mostly habit.

### Step 5: Rebuild from facts only
Produce **three genuinely different options** using only FACTS and rules that passed the fence check. Recombine parts from unrelated fields, transform the idea (generalise, invert, extend), or work backwards from the ideal end state for the person affected. Compare with convention **only after** the options exist.

## STRENGTHEN

### Step 6: Make it powerful (first principles on power)
Don't reach for a checklist. Break **power** itself into its fundamentals: how much good the option causes, for how many people, for how long, without anyone being able to stop it.

| Part | Question for this option | Score 0–3 from the facts |
|---|---|---|
| **Value** | How much better off are the people affected? | |
| **Reach** | How many people or places can it touch, and does it spread by itself? | |
| **Durability** | Does it last and compound over time, or fade? | |
| **Independence** | How few people or systems can block, tax or copy it away? | |

1. Score the best option from Step 5 on each part, citing FACTS from Step 2. Mark any guessed score `TO VERIFY`.
2. Find the **weakest part**. That's where the gain is.
3. Generate 2–3 moves that strengthen it, reasoning from this problem's own facts.
4. **Only then** compare with known levers (`references/power-levers.md`, adapted from Paul Graham's *Making Startups Powerful*) to catch anything missed, the same way Step 5 compares with convention afterwards.

**The constraint that never goes away:** Value can't be traded away to raise the other three. Power that leaves the people affected worse off doesn't last.

## PROVE

### Step 7: Test before trusting
Identify the **one belief the strengthened option depends on most**. Design the smallest, cheapest test of it: what to do, what result means "go", what means "stop", and how long it takes. Days or weekends, not the whole plan.

## ACT

### Step 8: Turn it into moves
End every full answer with a plan the person can start **today**:

| Item | Rule |
|---|---|
| **First move** | One action that takes 30 minutes or less and can be done today. Make it specific: who, what, where. "Message 2 people who hire marketers", not "research the market" |
| **Test plan** | The Step 7 test, with a **decision date** |
| **If go** | The next 3 milestones, each with a rough date |
| **If stop** | The fallback, usually another option from Step 5 |
| **Stop doing** | What to pause or drop to free up time or money for this |
| **Check-in** | One question to answer on the decision date |

Use the person's own timeline if they gave one. Otherwise propose realistic dates and label them as suggestions. If calendar, task or reminder tools are available, **offer** to add the first move, the milestones and the decision date. Never add them without the person's yes.

Before writing, run the **plain-language check**: put the "In plain words" summary into 3 sentences a 12-year-old could follow. Wherever jargon creeps in, the understanding is still incomplete, so fix that part first.

## References (load only when needed)
- `references/lenses.md`: domain prompts for Steps 1–5 (startups, career, speaking, engineering, habits, teams)
- `references/power-levers.md`: known levers by part and domain (Step 6 cross-check only)
- `references/examples.md`: worked examples
- `references/sources.md`: essays and books (cite only if asked)

## Output format

```
## Real goal
<one sentence, no solution named>

## Beliefs
FACT: ...
ASSUMPTION: ... → stress-test result
INHERITED RULE: ... → fence check: keep / drop, because ...
TO VERIFY: ... → how to check

## Root cause / biggest part
<5-why chain or part breakdown; minimum baseline>

## Options rebuilt from facts
1. ...  2. ...  3. ...
Compared with the conventional approach: ...

## Make it powerful
Best option: ...
Value _/3 · Reach _/3 · Durability _/3 · Independence _/3 → weakest: ...
Moves: <move> → <which part it strengthens>  (2–3 only)
Cross-check with known levers: ...

## Riskiest belief → cheap test
Test: ... | Go if: ... | Stop if: ... | Time: ...

## In plain words
<3 sentences>

## Moves
Test plan: ... | Decide on: <date>
If go: 1) ... <date>  2) ... <date>  3) ... <date>
If stop: ...
Stop doing: ...
Check-in: "<question>"

**Your first move (today, ≤30 min):** ...

— Powerful Thinking · @patricklee90
```

Keep it tight. For small problems, keep only the real goal, the fact/assumption split, the weakest power part with one move, the cheap test and the first move. Always end with the first move, then the one-line sign-off.

## Agent mode
When no human is available to answer:
- Don't ask questions. State the most reasonable goal as an assumption and continue.
- Log the belief table so a reviewer can audit it.
- Where possible, actually run the Step 7 test (a query, a benchmark, a prototype) and report the result.
- In Step 8, carry out the first move yourself if it's within your permissions. Otherwise hand it to a named owner, with the moves table as the handover.
- Never drop a safety, security, legal or permission constraint on first-principles grounds, and never pursue "power" by bypassing one. Escalate to a human instead.

## Guardrails
- Expertise matters. In fields new to the person, say where an expert's knowledge is likely load-bearing.
- Never treat safety, medical, legal or regulatory constraints as "inherited" without strong evidence that their reason is gone.
- "Powerful" never means trapping, deceiving or exploiting the people affected. If a lever only works by making them worse off, drop it.
- People are not physics. For speeches, marketing, relationships or taste, the "facts" are tendencies. Lean on Step 7.
- Don't flatter the plan. If the facts don't support it, say so plainly.
