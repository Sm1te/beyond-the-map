# PLAN: Decision-Focused Implementation Plan

## Goal

Translate the accepted design into an executable, reviewable contract that makes scope, autonomy, sequencing, and completion observable.

A plan is not a todo list. It preserves decisions, boundaries, risks, and proof of success.

## Required structure

Use `assets/PLAN.template.md` for persistent plans. In Advisory mode, return the same structure inline unless the user specified an output path.

### 1. Outcome and baseline

- problem being solved;
- intended user, business, or system result;
- why now;
- current baseline or before-state;
- success signals and evidence required.

### 2. Scope

- in scope;
- explicit non-goals;
- affected components, workflows, data, and stakeholders;
- compatibility, migration, rollout, and organizational boundaries.

### 3. Inputs and constraints

- verified facts;
- accepted `A-###` assumptions;
- technical, organizational, security, cost, time, and policy constraints;
- required patterns and references;
- unavailable evidence or tools that limit confidence.

### 4. Chosen approach

- architecture or workflow;
- components and responsibilities;
- data, state, or information flow;
- interfaces and ownership;
- normal path;
- failure, recovery, and human-override behavior;
- why the approach fits the ranked decision criteria.

### 5. Decision rights

Classify execution-time choices:

- **Mechanical and reversible** — agent may decide and record
- **Locally consequential but reversible** — agent may choose the safest evidence-backed option and record, unless reserved
- **High-impact** — user-owned unless delegated: public interface, irreversible migration, scope expansion, security/privacy/permission boundary, material cost, stakeholder-visible behavior, or a change to acceptance

List explicitly reserved and delegated `D-###` decisions.

Delegation covers judgment inside the accepted project scope. It does not authorize external actions such as commit, push, merge, publish, deploy, messaging, purchasing, deletion, or access changes.

### 6. Work breakdown

For each milestone or task include:

- purpose;
- inputs and dependencies;
- concrete output;
- affected files, systems, workflows, or artifacts;
- verification method;
- rollback or containment when relevant;
- acceptance criteria covered.
- blocking edges;
- owner or active claim state;
- status sufficient to derive executable frontier.

A batch should contain one coherent objective with one verification method. Tasks should be small enough to localize failure but not fragmented into meaningless activity.

Create the dependency graph in two passes: define the work first, then wire blockers after every item has a stable ID and name. Work from executable frontier rather than treating document order as execution order. Independent ready items may proceed concurrently when their ownership and shared-state boundaries are clear.

### 7. Acceptance matrix

Create stable `AC-###` criteria across relevant categories:

- outcome or user value;
- functional behavior;
- failure and recovery behavior;
- regression and compatibility;
- performance, reliability, cost, security, privacy, or operations;
- documentation and handoff;
- stakeholder or user validation when required.

For each criterion include:

- evidence required;
- verification method;
- owner;
- status;
- limitation or confidence.

### 8. Risks, rollout, and rollback

Use `R-###` IDs and capture:

- failure mode;
- early warning signal;
- mitigation;
- containment or rollback;
- human override;
- residual risk and owner.

### 9. Remaining unknowns

For each unresolved `U-###` state:

- why it can safely remain unresolved;
- when it must be resolved;
- who owns it;
- what triggers replanning.

## Plan self-review

Before activating the plan:

- remove placeholders and generic filler;
- resolve contradictions with `design.md` and `unknowns.md`;
- confirm every task maps to at least one `AC-###` and every `AC-###` has work and evidence;
- identify requirements that could yield two materially different implementations;
- verify rollback and evidence are realistic, not ceremonial;
- check the plan against the pre-mortem;
- confirm no unauthorized scope expansion;
- confirm the plan fits the selected mode and control contract.

## Gate

- Guided: present the decision summary, main risks, and acceptance matrix for user acceptance.
- Delegated: record the recommended plan as active and proceed unless a reserved decision remains.
- Advisory: stop after delivering the plan.
