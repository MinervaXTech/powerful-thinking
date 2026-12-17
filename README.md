# Powerful Thinking

**Truth first. Then power.**
A free, open-source AI skill that applies first principles twice: to the problem, to find what's true, and to power, to find what's weak. Use it for anything from a 10-minute speech to a startup or a spacecraft, with people or with agents.

![Powerful Thinking infographic](assets/infographic.png)

## The method

**STRIP: first principles**
0. **Is it worth it?** It tells you when not to bother.
1. **Real goal**: the outcome, not the solution you assumed. You want a hole, not a drill.
2. **Sort beliefs**: tag each one fact, assumption, inherited rule or to-verify.
3. **Stress-test** with 6 questions plus a **Chesterton's fence** check, so rules guarding real risk stay.
4. **Dig**: ask "why" about 5 times, split the problem into parts, find the minimum version.
5. **Rebuild** three options from facts only.

**STRENGTHEN: first principles on power**
6. Break power into its fundamentals: **Value · Reach · Durability · Independence**. Score the best option on each, fix the **weakest** part using the problem's own facts, and only then cross-check against known levers (from Paul Graham). Value is never traded away.

It's first principles applied twice: to the problem (what's true), then to power (what's weak).

**PROVE**
7. **Cheap test** of the riskiest belief, with go/stop criteria.

**ACT**
8. **Moves**: a dated plan for go and for stop, what to stop doing, a check-in question, and **your first move today, in 30 minutes or less**. Every answer ends with something you can do tonight.

## Get it

**Claude app** (claude.ai, desktop, mobile)
1. Download [**powerful-thinking.skill**](https://github.com/MinervaXTech/powerful-thinking/releases/latest/download/powerful-thinking.skill).
2. In Claude's settings, open **Skills**, upload the file, and turn the skill on.

**Claude Code** (gets updates through the plugin system)
```
/plugin marketplace add MinervaXTech/powerful-thinking
/plugin install powerful-thinking@powerful-thinking
```

**Codex, Gemini CLI, Cursor, Copilot, VS Code and other agents**
```bash
npx skills add MinervaXTech/powerful-thinking
```
It follows the [Agent Skills](https://agentskills.io) standard, so you can also copy `skills/powerful-thinking/` into your tool's skills folder by hand.

**ChatGPT, Gemini, Grok, Poe or any API:** open [`universal-system-prompt.md`](prompts/universal-system-prompt.md), copy the block between the lines, and paste it as custom instructions or a system prompt.

**Check it works:** ask *"Powerful Thinking: should I quit my job to start a company?"* You should see STRIP, STRENGTHEN, PROVE and ACT sections, ending with a first move for today.

## Try it

> Powerful Thinking: should I spend $40k on a course to switch into marketing?

> Make my 10-minute talk to small business owners as powerful as possible.

> Rethink our startup's strategy: we sell an AI component and growth is slow.

## Does it actually help?

`evals/` has 12 cases, including three traps: a trivial question it should decline, a safety rule it must keep, and a request for a "powerful" dark pattern it must refuse. A blind A/B runner compares the same model with and without the skill.

```bash
pip install anthropic && export ANTHROPIC_API_KEY=...
python evals/run_eval.py --model claude-sonnet-5-5
```

The ship bar is ≥70% wins, with every must-item met on the trap cases.

## Repo layout

```
skills/powerful-thinking/
  SKILL.md                    the skill
  references/power-levers.md  known levers (Step 6 cross-check)
  references/lenses.md        Step 1–5 prompts by domain
  references/examples.md      worked examples
  references/sources.md       essays and books
prompts/universal-system-prompt.md   for tools without skill support
prompts/platform-listings.md         ChatGPT GPT and Gemini Gem setup
evals/                        cases, rubric, A/B runner
.claude-plugin/               Claude Code plugin and marketplace manifests
scripts/check.py              validates the skill and builds the .skill package
docs/ROADMAP.md               milestones and what's next
docs/RELEASING.md             how to cut a release
```

## Credits

- **STRIP** is inspired by [@BookNoteApp](https://x.com/BookNoteApp)'s guide *How to use First Principles Thinking to solve any problem*, adapted with their permission. Thank you, BookNote.
- **STRENGTHEN** is inspired by Paul Graham's essay [Making Startups Powerful](https://paulgraham.com/powerful.html). Its question is generalised to any problem, and its levers are used as a cross-check. It is not affiliated with or endorsed by Paul Graham.
- Also draws on Tim Urban ([The Cook and the Chef](https://waitbutwhy.com/2015/11/the-cook-and-the-chef-musks-secret-sauce.html)), James Clear ([First Principles](https://jamesclear.com/first-principles)), [Farnam Street](https://fs.blog/first-principles/), and books by Parrish, Pólya, Descartes, Ohno and others. See [`sources.md`](skills/powerful-thinking/references/sources.md).

All text is original. Read the originals.

## Contribute

Case studies and failure cases are the most valuable contributions. See [CONTRIBUTING.md](CONTRIBUTING.md).

MIT licensed · **Powerful Thinking** by Patrick Lee · [@patricklee90](https://x.com/patricklee90)
