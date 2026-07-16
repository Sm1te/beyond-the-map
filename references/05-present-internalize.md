# PRESENT AND INTERNALIZE

## Goal

Turn the verified result and its reasoning into a reusable artifact that a fresh reader can understand, operate, challenge, and extend; then confirm the user's own understanding.

## Part A: Build the final explainer

Create `final-explainer.md` from `assets/FINAL_EXPLAINER.template.md`.

Write in layers:

1. **Executive result** — what changed, why it matters, strongest evidence, and limitations
2. **User or operator view** — how to use, observe, troubleshoot, recover, and own it
3. **Technical or decision view** — architecture/workflow, state/data flow, decisions, alternatives, deviations, and risks
4. **Reusable knowledge** — patterns, templates, tests, references, and future triggers

The document must answer:

- What problem existed and for whom?
- What outcome was intended?
- What was built or changed?
- How does the normal path work?
- How do failure, recovery, and rollback work?
- Why was this direction chosen?
- Which alternatives were rejected and under what future conditions should they be reconsidered?
- What changed from the original design or plan?
- Which `AC-###` evidence supports completion?
- What remains unverified or unresolved?
- How should a new owner operate, maintain, and extend it safely?

Lead with result and evidence. Do not write a chronological transcript.

## Part B: Fresh-reader and adversarial test

For Standard and Deep modes, test the artifact without relying on conversation history.

When isolated agents or contexts are available:

1. Give a fresh reviewer only the final explainer and necessary project artifacts.
2. Ask it realistic reader, operator, reviewer, and maintainer questions.
3. Ask it to identify ambiguity, hidden assumptions, contradictions, missing failure behavior, and unsupported claims.
4. Compare its answers with `design.md`, `plan.md`, implementation notes, and evidence.
5. Fix documentation or project gaps and rerun affected verification.

If isolation is unavailable, simulate a skeptical fresh reader and explicitly mark that this is weaker evidence.

## Part C: Interactive quiz

Deep mode runs the quiz by default. Standard mode uses it when the project includes meaningful architecture, risk, or delegated judgment.

Create questions from actual `D-###`, `A-###`, `AC-###`, and `R-###` items. Ask one question at a time across:

- problem and intended outcome;
- architecture or workflow;
- major decision and rejected alternative;
- normal path;
- failure, recovery, and rollback path;
- critical assumption;
- verification evidence and its limits;
- change under a new requirement;
- highest residual risk and mitigation.

For each answer:

- grade `correct`, `partial`, or `incorrect`;
- identify the specific gap;
- explain the correction with project evidence;
- ask a focused follow-up when the misunderstanding is critical.

Do not quiz on filenames or incidental trivia unless operationally important.

Passing requires all critical concepts to be correct after remediation. Update the final explainer when the quiz reveals a documentation gap.

## Gate

PRESENT is complete when a fresh reader can reconstruct the result, rationale, evidence, failure boundaries, and operating model. INTERNALIZE is complete when the user can independently explain the same critical elements.
