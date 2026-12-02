---
name: review-change
description: Use when reviewing code, a diff, PR, design, or plan for defects and material risks.
---

# Review a Change

Find material defects and risks. When supporting authorized implementation, return findings to that owner, which retains its existing authority to fix them. When review itself is the requested result, do not modify the artifact unless fixes are also authorized. Neither mode requires another agent.

## Establish review scope

Identify the intended behavior and accepted examples from the user's request and decisions, comparison base, current artifact, relevant specification, and deployment or compatibility context. Separate agreed requirements from still-unconfirmed product assumptions. Inspect the actual diff and enough surrounding code to understand ownership and callers.

Follow the affected person's operation across the relevant revisions. If literal compliance could leave their problem unsolved, or a written criterion conflicts with operational guidance, load [trace-product-intent](../trace-product-intent/SKILL.md) before prescribing a fix or acceptance test. Carry its grounded outcome or actual open question into the verdict. Distinguish a defect in this PR from a decision required before downstream rollout.

Keep two questions distinct: does the change meet the accepted outcome, and is its implementation technically sound in this repository? Apply [check-agreement](../check-agreement/SKILL.md) to the first. A clean result on either question cannot conceal a failure on the other. Both can be reviewed inline; separate workers are useful only when they add independent evidence.

On a re-review, locate the previous reviewed revision and discussion. Check the new diff and any affected callers against the current base. Say which earlier findings survive and which are fixed. Label newly noticed older issues accurately. For a working-tree review, include the requested uncommitted and new files in the comparison.

Use `assess-blast-radius` when a changed boundary may affect consumers not visible in the diff. Use `coordinate-change` for cross-repository contracts or release ordering.

## Hunt for consequential failures

Prioritize:

1. incorrect behavior, data loss, security or privacy failure;
2. broken state, concurrency, recovery, compatibility, or integration behavior;
3. missing or misleading validation on a material path;
4. unnecessary complexity and maintainability problems supported by the actual diff and callers.

Trace each finding to a concrete failure or violated contract. For a PR finding, compare the same input or caller on base and head. What fails now that previously worked or could not occur? An unchanged helper can become reachable through a new caller. A touched line can preserve an old defect or project convention. Attribute the regression to the change that exposes it. Keep independent baseline issues out of blocking PR comments; include them when the requested review covers existing defects. If the base is unavailable, qualify attribution.

Before asking an author to hold a PR, identify the affected caller or accepted use case. Trace the operation that actually fails. A possible integration nobody uses, or a safeguard the product never promised, needs a reason to hold this change. If the reviewer challenges the premise, retest it and revise or withdraw the finding before drafting the message.

For a specification or plan being handed to another implementer, use the [handoff check](references/handoff.md) when a missing decision could change the result.

For changed handlers and coordinating code, follow failure and cleanup paths as well as success. Check what happens to dependent or waiting work when an earlier operation fails: can it complete, fail, or be cancelled according to the contract? When context can change while work is pending, check that late errors remain attributable to the operation that produced them. Separate a broken guarantee from optional resilience that would require a new policy.

For changed collection-processing or resource-sensitive paths, trace the data through its actual readers and writers. Identify who owns each mutable value and where isolation is required. Check repeated copies, scans, sorts, queries, and serialization for work that can be removed without weakening that isolation or changing semantics. Prefer a direct data path over duplicating defensive work in every helper. Support a material cost claim with a representative measurement when available; a passing budget alone does not establish an efficient implementation.

Distinguish a capability that the artifact implements or deliberately preserves from one it merely mentions, considers, or postpones. Treat a material scope reduction without an accepted user decision as an outcome finding, even when the narrower artifact is internally coherent.

Do not rely only on tests, explanations, or expected values authored with the change; seek an independent requirement, caller, or observable when the finding depends on behavior.

For a changed contract, identify the previous behavior from the starting revision, an existing caller, or an accepted decision; then compare the final behavior and its authorization. Check changes to defaults, omissions, permissions, and errors where consumers depend on them. A consistent new code/test/spec trio can still contain an unapproved behavior change.

Apply `reduce-complexity` to the changed artifact within this review, reusing an equivalent check already completed. A supported simpler equivalent can justify a finding without inventing a future bug. Identify the unnecessary construct, its replacement or removal, and the behavior that must survive. Keep these findings below correctness and safety issues; a read-only review does not authorize cleanup edits.

## Write the verdict

For each proposed blocker ask: if the product owner chose a different plausible outcome, would this still violate a confirmed requirement or harm a caller? Put defects that survive that check in the findings. Give severity, location, trigger, consequence and evidence. An independently confirmed defect can justify holding the change.

When a colleague will receive the review, write the actual comment. Anchor it at the relevant current line or existing thread, explain what happens to a caller or user, and give the smallest sufficient correction if known. Separate required changes from suggestions and unresolved product decisions. Keep an already-reported issue in its thread. A clean PR can end with a concise disposition. Draft, posting a comment and submitting a formal review are distinct actions; follow the user's authorization for each.

If the answer could remove the alleged defect, report the written discrepancy separately as an **open product decision**, without a severity or prescribed fix. Ask the owner directly what the affected people should experience in the concrete situation. If approval depends on the answer, say it is awaiting that decision. Use the same distinction in your opening recommendation. If no actionable finding remains, say so and name any residual coverage gap.

Use [write-clearly](../write-clearly/SKILL.md) for the explanation. Keep the triggering behavior, consequence, and evidence understandable without opening a separate report.
