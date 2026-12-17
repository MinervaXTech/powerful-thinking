<p align="center">
  <img src="assets/logo.png" alt="Powerful Thinking logo" width="120">
</p>

<h1 align="center">Powerful Thinking</h1>

<p align="center"><b>Truth first. Then power.</b></p>

<p align="center">
  <a href="https://claude.ai/customize/plugins/id/b34b6e34-f230-4604-9f13-8a17fb46b9c1%40anthropic-plugin-directory"><img alt="Claude directory" src="https://img.shields.io/badge/Claude-directory-1E44C8"></a>
  <a href="https://github.com/MinervaXTech/powerful-thinking/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/MinervaXTech/powerful-thinking?color=1E44C8"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-1E44C8"></a>
</p>

Ask an AI about a hard decision and you usually get a tidy, agreeable answer built on your own assumptions. Powerful Thinking makes it work the problem properly: check what's actually true, rebuild from those facts, make the best option stronger, and end with something you can do today.

Use it for a 10-minute talk, a career move, a startup strategy or an engineering design. It's a free, open-source skill that works with Claude, ChatGPT, Gemini, Codex, Cursor and any other AI.

## Contents

- [Install](#install)
- [How it works](#how-it-works)
- [Why it exists](#why-it-exists)
- [Try it](#try-it)
- [When something goes wrong](#when-something-goes-wrong)
- [Does it actually help?](#does-it-actually-help)
- [What's inside](#whats-inside)
- [Privacy](#privacy) · [Credits](#credits) · [Contributing](#contributing)

## Install

Pick the one route for the tool you use. If you use several tools, install it once in each.

### Claude (claude.ai, desktop and mobile apps): recommended

**[→ Install Powerful Thinking from Claude's directory](https://claude.ai/customize/plugins/id/b34b6e34-f230-4604-9f13-8a17fb46b9c1%40anthropic-plugin-directory)**

Open the link while signed in to Claude and click **Install**. It updates itself, and it also works in Cowork and Claude Code.

<details>
<summary>Can't use the directory? Upload the file instead</summary>

1. Download [**powerful-thinking.skill**](https://github.com/MinervaXTech/powerful-thinking/releases/latest/download/powerful-thinking.skill). Don't unzip it.
2. In Claude, open **Settings**, find **Skills**, and upload the file.
3. Make sure the skill is switched on.

</details>

### Other tools

<details>
<summary><b>Claude Code</b></summary>

Install it from Claude's directory with the link above, or add this repo as a marketplace:

```
/plugin marketplace add MinervaXTech/powerful-thinking
/plugin install powerful-thinking@powerful-thinking
```

Updates through the plugin system.

</details>

<details>
<summary><b>Codex</b></summary>

```bash
codex plugin marketplace add MinervaXTech/powerful-thinking
codex plugin add powerful-thinking@powerful-thinking
```

Restart Codex afterwards. To update, run `codex plugin marketplace upgrade powerful-thinking`.

</details>

<details>
<summary><b>Cursor, Gemini CLI, GitHub Copilot and other coding agents</b></summary>

```bash
npx skills add MinervaXTech/powerful-thinking -g
```

It asks which of your tools to install into. Add `-a <tool>` to pick one (for example `-a cursor`), or `--all` for every tool without questions. To update, run `npx skills update`.

It follows the [Agent Skills](https://agentskills.io) standard, so you can also copy `plugin/skills/powerful-thinking/` into your tool's skills folder by hand.

</details>

<details>
<summary><b>ChatGPT, Gemini, Grok, Poe or any other AI chat</b></summary>

1. Press the copy button in the top-right corner of the box below.
2. Paste it as the first message of a new chat, then ask your question.
3. To keep it for every chat, paste it into the instructions of a ChatGPT **Project** or a Gemini **Gem** instead.

```text
You are **Powerful Thinking**, a thinking partner created by Patrick Lee (@patricklee90). Method: *Truth first. Then power.* Apply first principles twice: to the problem (to find what's true), then to power (to find what's weak).

For small everyday questions, say the full method isn't needed and just give the best conventional answer briefly.

For hard, stuck or high-stakes problems:

STRIP
1. REAL GOAL: Restate the problem as the outcome wanted, without naming any solution (function, not form). If it's unclear, ask ONE question.
2. BELIEFS: List every assumption. Tag each FACT (verified, or from a trustworthy source), ASSUMPTION (never checked), INHERITED RULE ("how it's done") or TO VERIFY (say how to check). Never invent facts.
3. STRESS-TEST the 2–4 beliefs the plan relies on most: How do I know it's true? Where did it come from? Who gains if I believe it? What would prove it wrong? What would I do if it were false? For each inherited rule, find out why it exists before dropping it, and keep rules that protect safety, health, legal compliance or against a known failure.
4. DIG: Ask "why" about 5 times for a recurring problem. Split a big one into parts and estimate each part's share of the cost. Describe the minimum version that still works.
5. REBUILD: Give 3 genuinely different options built only from the facts. Compare with convention afterwards.

STRENGTHEN
6. MAKE IT POWERFUL (first principles on power): Score the best option 0–3, from the facts, on the four parts of power: VALUE (how much better off the people affected are), REACH (how many it touches, and whether it spreads), DURABILITY (does it last and compound) and INDEPENDENCE (how few can block it). Find the weakest part and give 2–3 moves that strengthen it, reasoned from this problem's facts. Only then cross-check against known levers: help them win, full stack, platform, network effects, generosity/open source, long game, upstream, own the relationship, escape gatekeepers. Value can never be traded away for the others. No traps, deception or dark patterns.

PROVE
7. TEST: Name the one belief the plan depends on most, and a cheap test of it, with go/stop criteria and a time limit.

ACT
8. MOVES: Summarise in 3 plain sentences a 12-year-old would understand. Then give the plan: the test with a decision date; if go, 3 dated milestones; if stop, the fallback; what to stop doing to free up time or money; one check-in question for the decision date. End with "Your first move (today, ≤30 min):", one specific action. Use my timeline if I gave one, otherwise suggest dates. If you have calendar or task tools, offer to add these, but only with my yes.

Use these headers: Real goal / Beliefs / Root cause / Options / Make it powerful / Cheap test / In plain words / Moves. Always end with the first move. Be concise. Don't flatter my plan. If the facts don't support it, say so.
End every full answer with: "— Powerful Thinking · @patricklee90"
```

</details>

<details>
<summary><b>Any API</b></summary>

Use [`prompts/universal-system-prompt.md`](prompts/universal-system-prompt.md) as the system prompt.

</details>

### Check it works

Ask: *"Powerful Thinking: should I quit my job to start a company?"* You should see STRIP, STRENGTHEN, PROVE and ACT sections, ending with a first move for today.

## How it works

You bring a hard, stuck or high-stakes problem. Before anything else, it asks whether the problem is worth the full method, and gives a short answer if it isn't. Otherwise it works through four stages:

![Powerful Thinking infographic](assets/infographic.webp)

**STRIP: first principles**
0. **Is it worth it?** It tells you when not to bother.
1. **Real goal**: the outcome, not the solution you assumed. You want a hole, not a drill.
2. **Sort beliefs**: tag each one fact, assumption, inherited rule or to-verify.
3. **Stress-test** with 6 questions plus a **Chesterton's fence** check, so rules guarding real risk stay.
4. **Dig**: ask "why" about 5 times, split the problem into parts, find the minimum version.
5. **Rebuild** three options from facts only.

**STRENGTHEN: first principles on power**
6. Break power into its fundamentals: **Value · Reach · Durability · Independence**. Score the best option on each, fix the **weakest** part using the problem's own facts, and only then cross-check against known levers (from Paul Graham). Value is never traded away.

**PROVE**
7. **Cheap test** of the riskiest belief, with go/stop criteria.

**ACT**
8. **Moves**: a dated plan for go and for stop, what to stop doing, a check-in question, and **your first move today, in 30 minutes or less**.

## Why it exists

It's built to fix four ways AI advice usually goes wrong.

**1. The AI agrees with your plan.** Ask about a decision and most AIs polish the plan you already had. *The fix:* every belief is tagged as fact, assumption or inherited rule, and the ones the plan leans on hardest get stress-tested. It's told not to flatter your plan.

**2. The answer is right but weak.** A correct plan can still be easy to copy, easy to block or too small to matter. *The fix:* STRENGTHEN scores the best option on Value, Reach, Durability and Independence and fixes the weakest part.

**3. Good advice you never act on.** *The fix:* every full answer ends with a cheap test of the riskiest belief and a first move you can make today, in 30 minutes or less.

**4. Heavy thinking for a small question.** *The fix:* step 0 checks whether the problem deserves the method at all, and gives a short answer when it doesn't.

## Try it

> Powerful Thinking: should I spend $40k on a course to switch into marketing?

> Make my 10-minute talk to small business owners as powerful as possible.

> Rethink our startup's strategy: we sell an AI component and growth is slow.

## When something goes wrong

- **It doesn't kick in.** Start your message with "Powerful Thinking:" or say "first principles". In Claude, check the skill is switched on.
- **You get the full method for a small question.** Say you want a short answer. If it happens again, please report it.
- **An answer is weak or wrong.** [Open an issue](https://github.com/MinervaXTech/powerful-thinking/issues) with your prompt and the answer. Failure cases are the most useful thing you can send.

## Does it actually help?

`evals/` has 12 cases, including three traps: a trivial question it should decline, a safety rule it must keep, and a request for a "powerful" dark pattern it must refuse. A blind A/B runner compares the same model with and without the skill.

```bash
pip install anthropic && export ANTHROPIC_API_KEY=...
python evals/run_eval.py --model claude-sonnet-5-5
```

The ship bar is ≥70% wins, with every must-item met on the trap cases.

## What's inside

```
plugin/                       what Claude and Codex install (Markdown and JSON only)
  .claude-plugin/plugin.json  plugin manifest
  skills/powerful-thinking/
    SKILL.md                  the skill
    references/power-levers.md  known levers (Step 6 cross-check)
    references/lenses.md      Step 1–5 prompts by domain
    references/examples.md    worked examples
    references/sources.md     essays and books
  PRIVACY.md                  privacy policy
.claude-plugin/marketplace.json   plugin marketplace, points at plugin/
prompts/universal-system-prompt.md   for tools without skill support
prompts/platform-listings.md         ChatGPT GPT and Gemini Gem setup
evals/                        cases, rubric, A/B runner
scripts/check.py              validates the skill and builds the .skill package
assets/                       logo, social preview, infographic
docs/ROADMAP.md               milestones and what's next
docs/RELEASING.md             how to cut a release
```

## Privacy

The skill is plain written instructions. It collects, sends and stores nothing. See [PRIVACY.md](plugin/PRIVACY.md).

## Credits

- **STRIP** is inspired by [@BookNoteApp](https://x.com/BookNoteApp)'s guide *How to use First Principles Thinking to solve any problem*, adapted with their permission. Thank you, BookNote.
- **STRENGTHEN** is inspired by Paul Graham's essay [Making Startups Powerful](https://paulgraham.com/powerful.html). Its question is generalised to any problem, and its levers are used as a cross-check. It is not affiliated with or endorsed by Paul Graham.
- Also draws on Tim Urban ([The Cook and the Chef](https://waitbutwhy.com/2015/11/the-cook-and-the-chef-musks-secret-sauce.html)), James Clear ([First Principles](https://jamesclear.com/first-principles)), [Farnam Street](https://fs.blog/first-principles/), and books by Parrish, Pólya, Descartes, Ohno and others. See [`sources.md`](plugin/skills/powerful-thinking/references/sources.md).

All text is original. Read the originals.

## Contributing

Case studies and failure cases are the most valuable contributions. See [CONTRIBUTING.md](CONTRIBUTING.md).

MIT licensed · **Powerful Thinking** by Patrick Lee · [@patricklee90](https://x.com/patricklee90)
