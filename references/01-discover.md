# DISCOVER: Context Intake and Blindspot Pass

## Goal

Build an honest, evidence-aware map of the user's starting point before choosing a solution.

The user may provide an unstructured brain dump. First structure it; do not demand a polished brief and do not prematurely solve the project.

## 1. Build the context packet

Gather or inspect:

1. **User position** — role, experience with the domain, familiarity with the codebase/system, and confidence level
2. **Desired outcome** — what should become true, for whom, and why it matters
3. **Current state** — system, workflow, codebase, team, prior attempts, historical decisions, and operating reality
4. **Audience and stakeholders** — users, reviewers, operators, approvers, owners, and affected parties
5. **Known facts** — directly observed or supported by current evidence
6. **Evidence-backed inferences** — conclusions supported but not directly observed
7. **Assumptions** — believed but unverified; state why they are currently believed
8. **Preferences and current lean** — favored choices, reactions, values, and why the user leans that way
9. **Constraints** — time, cost, compatibility, security, policy, staffing, organizational, and environment constraints
10. **Known unknowns** — unresolved facts or decisions the user is already aware of
11. **References and evidence** — code, documents, screenshots, incidents, metrics, examples, source implementations, and prior work
12. **Feared failure** — what bad outcome, regret, or risk the user wants to avoid
13. **Definition of success** — measurable evidence plus qualitative judgment
14. **Decision ownership** — what the user wants to decide personally and what may be delegated

When reorganizing a brain dump, label contradictions, unsupported claims, and places where fact, assumption, and preference were mixed.

## 2. Inspect the territory before asking

Use available code, files, tools, documents, and authoritative references to resolve retrievable facts.

For material claims, record:

- source or observation;
- freshness when relevant;
- direct evidence versus inference;
- confidence;
- conflict with other evidence.

Do not research indiscriminately. Prioritize evidence that could change the problem framing, design direction, or acceptance criteria.

## 3. Maintain the unknowns register

Use `assets/UNKNOWN_REGISTER.template.md` and stable `U-###` IDs.

Classify unknowns when useful:

- **Known knowns** — explicit facts and requirements
- **Known unknowns** — acknowledged gaps
- **Unknown knowns** — tacit standards or preferences revealed by examples and reactions
- **Unknown unknowns** — missing dimensions the user did not know to ask about

Track each unknown through one of these states:

- `open`
- `investigating`
- `resolved`
- `accepted-risk`
- `deferred`
- `invalidated`

Every material unknown should have a resolution method: research, inspect, prototype, ask, experiment, accept, or defer with a trigger.

Classify its current shape separately from its status:

- **question** — precise enough to investigate, ask, prototype, or decide now;
- **fog** — clearly relevant to the destination but still too vague to state as one answerable question.

Do not manufacture questions from fog. Record the area and what must become known before it can be promoted. After resolving a frontier question, revisit only the uncertainty it could clarify and promote the newly precise parts. Do not place a named item in frontier until its original meaning, required inputs, completion evidence, and dependencies are sufficiently known; an empty frontier is more accurate than false readiness.

## 4. Blindspot pass

Select only relevant lenses:

- problem framing: symptom versus underlying problem;
- outcome: activity versus user/business/system result;
- user knowledge boundary and missing vocabulary;
- stakeholders, incentives, adoption, and ownership;
- existing patterns, history, and failed attempts;
- scope boundaries and non-goals;
- data, state ownership, identity, and lifecycle;
- interfaces, compatibility, migration, and versioning;
- security, privacy, permissions, abuse, and compliance;
- reliability, failure modes, recovery, rollback, and human override;
- performance, latency, scale, and cost;
- operations, observability, support, and maintenance;
- dependencies, vendors, environments, and tooling;
- organizational authority, review, and approval;
- evaluation criteria, negative cases, tests, and evidence;
- alternatives the current framing prematurely excludes;
- what “excellent” looks like and whether the user can currently judge it;
- what assumption, if false, would most change the project.

Use a short pre-mortem for Standard or Deep mode:

> Imagine the project failed or required major rework. What was most likely misunderstood, omitted, or decided too early?

## 5. Prioritize blindspots

Rank by:

1. ability to change the problem or solution;
2. cost of discovering the answer late;
3. downside if wrong;
4. current uncertainty;
5. ease and cost of resolving now.

The top item is not always the riskiest item; it is the one with the highest decision value now.

## Exit artifact and gate

Outside Advisory mode, update `project-state.md` and `unknowns.md` with:

- one-paragraph problem statement;
- one-paragraph desired outcome;
- structured context packet;
- user map versus territory evidence;
- top blindspots and accepted assumptions;
- investigations to perform before design;
- decision branches for grilling;
- destination、current decision frontier and in-scope fog for multi-session projects;
- explicit gaps in the current definition of success.

In Advisory mode, return the same material inline unless the user specified an output path.

Do not present a final solution unless using Light mode or the user explicitly asked to stop at an advisory recommendation.
