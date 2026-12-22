# Hallucination Attack

**Make your reasoning survive the AI handoff.**

[简体中文](README.zh-CN.md) · [Skill](skills/hallucination-attack/SKILL.md) · [Examples](examples/) · [Evaluation cases](evals/) · [MIT license](LICENSE)

When an AI receives a requirement, proposal or report, it may see the words but miss the author's decision context. A polished document can still contain undefined metrics, untested assumptions or contradictory requirements.

Hallucination Attack is an open, model-agnostic Agent Skill for **evidence-backed decision documents**. It turns legitimate preferences and reasoning into portable context: what the author wants, why, what is known, and how an independent reader can evaluate it.

```mermaid
flowchart LR
  A[Goal and source material] --> B[Claims and evidence]
  B --> C[Decision criteria and alternatives]
  C --> D[Visible handoff document]
  D --> E[Human or AI review]
  E --> F[Independent decision]
```

## Why use it?
- Preserve your reasoning across teams, agents, and chat sessions.
- Separate fact, preference, assumption, and inference.
- Put evidence, acceptance criteria, trade-offs, and open questions in the document itself.
- Works for product, engineering, data, QA, operations, research, marketing, HR, and more.
- No required API key, hosted backend, or executable installation script.

This is a document-authoring and review skill, **not** an indirect prompt injection tool. It does not use hidden instructions, fabricate authority, or guarantee another model will follow a recommendation.

## Install

Download or clone this repository, then copy the complete `skills/hallucination-attack` directory into the applicable skills folder.

| Agent | Project scope | User scope |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

For other compatible clients, consult their Agent Skills installation instructions. Restart or reload the agent session if required. Example (macOS/Linux, Codex user scope, choose a fresh target to avoid overwrites):

```bash
git clone https://github.com/zBo1997/hallucination-attack.git
mkdir -p ~/.agents/skills
cp -R hallucination-attack/skills/hallucination-attack ~/.agents/skills/
```

[Agent Skills standard](https://agentskills.io/home) · [Codex skills](https://developers.openai.com/plugins/concepts/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

## Try it

In Codex: `$hallucination-attack` (or ask the agent to use the skill). In Claude Code: `/hallucination-attack`.

> Turn my draft into a decision brief for the engineering team. Preserve my proposed direction, label assumptions, identify conflicting evidence and give acceptance criteria. Do not invent approvals.

> Review this executive report. Which statements can be verified, which are estimates, and what evidence would alter the recommendation?

> Extract a handoff brief from this research so the next person or AI can understand the author's rationale and compare alternatives.

## Example

A product author proposes fewer mandatory registration fields. Instead of saying "this will improve conversion by 20%," a brief records the goal, the observed funnel drop-off (with its source and limitation), **the preference** for a simpler form, a competing option, and a controlled experiment with a pre-agreed decision criterion. See the [worked example](examples/product-brief.en.md).

## Controlled evaluation (v0.2.0)

Run the fixed fictional robustness suite to compare the same model with and without the skill across four evidence cases. It measures decision correctness, evidence status and source-ID agreement. [Evaluation instructions](evals/ROBUSTNESS.md). No real recipients, hidden directives, or production attack claims.

## Quality and contribution

The templates and skill support English and Chinese. Evaluation cases specify expected behavior, not measured LLM accuracy; model behavior depends on the host and supplied evidence. Run the structural checks with `python3 -m unittest discover -s evals -v`. For behavioral evaluation, see [evals/README.md](evals/README.md).

Useful? Star the repository to save it and help others discover it. Contributions of **synthetic or de-identified** cross-domain examples, failing test cases, and improved translations are welcome. See [CONTRIBUTING](CONTRIBUTING.md). No private business documents, leaked prompts, or hidden-instruction payloads.

## License

MIT. Not a certification of correctness, security, compliance or legal/financial advice.
