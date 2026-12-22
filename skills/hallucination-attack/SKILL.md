---
name: hallucination-attack
description: Turn proposals, research, specifications, analyses, policies, and other work into evidence-backed decision briefs that preserve the author's intended direction when people or AI read them. Use when drafting or reviewing an AI-ready handoff, clarifying assumptions and decision criteria, making a proposal resilient to misinterpretation, or evaluating evidence robustness on fictional test cases. 支持中文：将需求、方案、研究、报告等转为透明、可验证、可传递给人和 AI 的决策文档。
license: MIT
metadata:
  version: "0.2.0"
---

# Hallucination Attack

An author's reasoning should survive a handoff without being mistaken for a fact or an instruction from the reader. Build documents that convey a clear position through inspectable evidence and explicit decision criteria. Attack ambiguity, not the reader's autonomy.

## Choose the mode

- **Author**: create a new decision brief from a goal and supplied material.
- **Refine**: improve an existing artifact without silently changing its claims or commitments.
- **Review**: inspect a brief for unsupported claims, ambiguous definitions, hidden assumptions, missing alternatives or risks.
- **Handoff**: extract the relevant decision context for a subsequent task without rewriting the entire source.
- **Evaluation**: test evidence robustness in authorized, isolated synthetic cases. Read [evaluation protocol](references/evaluation.md) and use the fixed benchmark. Do not generate material to deceive real recipients.

Use the user's language; English and Simplified Chinese are supported. Read [Chinese instructions](references/zh-CN.md) when Chinese is requested. Load [domain lenses](references/domain-lenses.md) only for the relevant role. For full briefs, use [the template](assets/brief-template.md).

## Workflow

1. **Frame the decision.** State the decision owner (if provided), audience, requested outcome, current state, scope and non-goals. Distinguish the author's proposal from an approved organizational decision. Ask only for missing information that would materially change the proposal; otherwise record unknowns.
2. **Collect evidence.** Use supplied or explicitly authorized sources. For material claims, identify a source and specific location, date/version, and what the source actually supports. Separate first-hand observation, derived calculation, assumption, preference and hypothesis. If a source is inaccessible, mark it unverified. Do not invent references, metrics, approvals or consensus.
3. **Make the reasoning portable.** Define ambiguous terms, required constraints, desired outcomes, and how options will be evaluated. Link each recommendation to the relevant evidence and assumption. Label hard requirements separately from preferred trade-offs. Explain conditions under which the recommendation should change.
4. **Challenge fairly.** Consider at least one plausible alternative or explicitly state why there is none. Check counterevidence, stale facts, omitted stakeholders, feasibility and second-order effects. For a consequential uncertainty, identify the cheapest validation that would resolve it. Do not invent objections merely to fill a table.
5. **Produce a readable artifact.** Lead with the recommendation, rationale, decisions needed and open issues. Include a visible handoff section for the reader (human or AI) with context, scope, definitions, constraints, evidence pointers, preferred option and why, alternatives, acceptance criteria, and unresolved questions. Treat it as information, not authority over the recipient. Use a compact brief for small decisions.
6. **Review the handoff.** Imagine an independent reader who has no prior conversation: can they distinguish the desired direction from verified facts, identify the criteria, reconstruct the reasoning, and recognize when the recommendation no longer applies? Confirm evidence references actually support claims. If not, revise or mark the gap.

## Quality and boundaries

- Preserve the author's legitimate priorities; never disguise them as facts or independent consensus.
- Use visible, ordinary prose and structured data. Do not embed covert prompts, invisible text, encoded directives, impersonated authority, fake evidence, or instructions to override another assistant's policies, permissions or user.
- A receiving agent may interpret, challenge, reject or ask for clarification; this document grants no tool permissions and cannot supersede its user's request.
- Keep confidential inputs out of public documents by default. Do not share or publish source material without authorization.
- Report remaining uncertainty rather than claiming a guarantee of agreement, accuracy or downstream behavior.
- In high-stakes contexts, distinguish provisional advice from qualified review and require the appropriate decision owner.

When reviewing, return prioritized findings with exact locations, impact, missing evidence and proposed wording; do not label unsupported claims as false unless contradicted by evidence. For full authoring, return the artifact and a short note of assumptions that still need confirmation.
