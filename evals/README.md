# Beyond the Map evals

This folder contains two complementary test sets:

- `trigger_queries.json` checks whether the frontmatter description activates only for the intended project-lifecycle requests.
- `evals.json` checks behavior across the lifecycle, authority boundaries, untrusted content, language selection, and simple-task restraint. Each case includes verifiable expectations.

Recommended evaluation loop:

1. Run each behavioral prompt in a clean context with the skill.
2. Run the same prompt without the skill or with the previous version.
3. Grade each `expectations` entry against artifacts and tool effects, not only prose.
4. Pay special attention to over-processing simple tasks, asking already-answerable questions, premature implementation, missing evidence, and fake completion claims.
5. Add a regression case whenever a real project exposes a repeated failure.
