# DESIGN: Brainstorm, Prototype, References, and Grill

## Goal

Expand the solution space, expose tacit judgment criteria, and resolve consequential design branches before implementation.

## Part A: Define the design question

Restate:

- desired outcome;
- non-goals;
- top unknowns affecting design;
- current decision criteria;
- constraints that truly bind;
- assumptions still being accepted.

Do not let the user's initial implementation idea silently become the problem definition.

## Part B: Brainstorm materially different directions

When alternatives genuinely exist, propose two to four directions that differ in architecture, workflow, scope, operating model, autonomy, risk, or sequencing—not cosmetic details.

For each direction include:

- core idea and intended end state;
- what it optimizes for;
- preconditions and assumptions;
- advantages;
- costs and trade-offs;
- likely failure modes;
- reversibility and migration path;
- cheapest experiment, prototype, or evidence needed;
- situations where this direction is the wrong choice.

Lead with a provisional recommendation and confidence, but preserve the user's ability to react and choose. Do not use “industry best practice” as a substitute for actual constraints.

## Part C: Reveal unknown knowns

Use recognition-based artifacts when the user may know what they want only after seeing it:

- contrasting drafts;
- wireframes or HTML prototypes;
- architecture diagrams;
- example outputs;
- small code or process spikes;
- fake-data workflows;
- side-by-side decision tables;
- source-code or product references demonstrating desired semantics.

When using a reference, identify which properties should transfer and which should not. Do not merely imitate surface appearance.

Ask the user to react specifically:

- What feels right or wrong?
- What seems too heavy, too weak, or hard to adopt?
- What property matters more than expected?
- Which compromise is unacceptable?
- Which reference behavior captures the intended quality bar?

Convert reactions into a ranked **Decision Criteria** list. Record criteria that emerge only after the user sees an artifact.

## Part D: Build the decision backlog

Create `D-###` candidates and rank them by:

`architecture impact × cost to change later × uncertainty × blast radius`

Remove questions whose answers can be retrieved from evidence. Combine duplicate or dependent questions.

For a multi-session project, give each precise decision a short name, blocking edges, owner, and claim state. Frontier contains only sufficiently specified, unblocked, and unclaimed decisions. A placeholder name without the original meaning, required inputs, completion evidence, or known dependencies remains outside frontier. Keep uncertainty that cannot yet be phrased precisely in fog; promote it only after another decision makes the question clear.

## Part E: Grill one decision at a time

For each question use:

- **Decision** — the branch being resolved
- **Why it matters now** — what becomes expensive or impossible later
- **Evidence so far** — relevant facts, references, and assumptions
- **Options** — materially distinct choices
- **Recommendation** — preferred option, rationale, and confidence
- **Impact** — what changes under each answer

Guided control waits for the user's answer. Delegated control applies the recommendation to non-reserved decisions and records it.

After every three to five decisions, summarize:

- decisions resolved;
- criteria learned;
- remaining high-impact branches;
- whether the leading direction changed.

Stop grilling when remaining answers would not materially change architecture, scope, workflow, acceptance, or risk. Do not interrogate for completeness alone.

## Part F: Design pre-mortem

Before selecting the direction, ask:

- How could this direction fail despite being implemented correctly?
- Which assumption has the weakest evidence?
- What is the hardest part to reverse?
- What operational or adoption burden appears only after launch?
- What cheaper solution might achieve most of the outcome?

Use the answers to refine or reject the direction.

## Exit artifact and gate

Outside Advisory mode, create `design.md` from `assets/DESIGN.template.md` and update `unknowns.md`. In Advisory mode, return the same material inline unless the user specified an output path.

Capture:

- ranked decision criteria;
- alternatives and comparative evidence;
- prototypes, drafts, experiments, or references;
- chosen direction and confidence;
- `D-###` decisions and ownership;
- rejected alternatives and reasons;
- assumptions still accepted;
- open low-impact questions;
- remaining fog, decision blockers, and the next frontier;
- conditions that trigger redesign.

The final design must be scoped and testable, not merely persuasive.
