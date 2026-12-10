# Editorial patterns

These are illustrative examples, not claims about a real product. Adapt them to evidence and project conventions.

## Orient, operate, understand

Weak: “The application provides a comprehensive monitoring solution with multiple supported deployment modalities.”

Better: “Run the monitor as a desktop app or as a headless service. Both modes collect the same metrics. The headless service also serves a read-only browser dashboard.”

Give a short command for each mode, explain what appears when it starts, then link to platform-specific installation and architecture. The reader learns the relationship between the modes before choosing one.

## Explain observable behaviour

Weak: “Improved reliability and enhanced recovery mechanisms.”

Better: “When a remote query times out, the monitor retains the last successful sample. A successful empty response clears it. This prevents a temporary network failure from being mistaken for a completed workload.”

This pattern names the trigger, mechanism and consequence. A separate sentence can cite the relevant implementation or test. Do not claim a motivation unless supported; otherwise describe the observable effect.

## Separate evidence from inference

Weak: “The driver now supports all three platforms.”

Better: “The Linux x86-64 build and live sampler test passed. The Windows binary cross-built; live counter collection remains untested. The macOS job was cancelled before running any steps.”

If a diagnosis remains open, state the earliest measured divergence and the competing explanations. Suggest the next observation that would distinguish them; do not present a hypothesis as a fix.

## Use an engineering audit structure

For each correction or gap, a useful paragraph sequence is:

1. Describe the observed behaviour and reference baseline.
2. Explain the changed or existing mechanism precisely.
3. Identify the test and actual result, including scope and limitations.
4. Link to implementation and evidence. Where necessary, state the unresolved condition or next discriminating test.

Group by subsystem or behaviour rather than by the chronology of the agent's work, unless chronology is essential to understanding causality.

## Teach a command without making it a lecture

Before the block, name the working directory, prerequisites, and purpose. Show the exact command. After the block, explain what success looks like and the next step. For several equivalent operating modes, a small table can outperform multiple nearly identical sections. When commands are long or multi-line, use individual fenced blocks.

## Preserve technical material during a rewrite

Review the original and rewritten versions side by side. Pay particular attention to negations, exception paths, qualifiers, version and platform boundaries, example values, protocol semantics, and linked test evidence. Prefer relocating a detailed section behind a descriptive link to compressing away an essential fact.

## PR and issue explanations

Open with the observed problem or the contribution, not a ceremonial preamble. Explain why it matters and give precise evidence. Link the relevant code, tests or commits. Distinguish required changes from optional suggestions. Acknowledge a specific useful design decision if warranted; avoid manufactured praise, numeric review scores and repetitive headings. Match the project's conventions and the size of the discussion.

## Review exercises

Use these checks to evaluate the skill against real repository documentation:

- Rewrite a dense README without losing defaults, requirements, or security warnings. Have a reader find the first runnable command and expected outcome.
- Rewrite a port audit with a passing cross-build and no live platform test. Verify that the result never overstates platform support.
- Rewrite an architecture explanation. Verify that the diagram, if added, agrees with code and that the narrative still explains component responsibilities.
- Review a guide with a broken source link and an unverified command. The output should disclose both rather than inventing substitutes.
- Rewrite a precise expert reference. The output should retain technical density and avoid an unnecessary beginner tutorial.

Compare before and after for factual fidelity, task completion, retrieval, natural prose and evidence traceability. No model benchmark or human reader trial is implied by these exercises.
