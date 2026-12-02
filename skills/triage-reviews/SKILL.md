---
name: triage-reviews
description: Use when a reviewer asks what is waiting on them, which PR to review first, or what needs another look across a review queue.
---

# Triage a reviewer's queue

Give the reviewer the next decision they can usefully make. Start with the requested repositories, team or supplied PRs and the reviewer's identity. Use the forge's current review requests (including team requests where relevant), checks, threads and dependencies. Older participation alone does not establish whose turn it is. Follow pagination within scope. If access or identity is incomplete, triage what is visible and name the missing scope.

For each relevant PR, determine **who can move it forward now**. A reviewer decision may unblock several PRs. Another change may be waiting for its author, a dependency or CI. Failing checks alone do not preclude a useful human decision. Order actionable work by concrete impact, people waiting, and time sensitivity or age, using the developer's stated priorities. Avoid arbitrary scores. Give each PR a link or identifier, why it is in that position, and the next person and action. Group waiting items briefly.

For a return visit, compare the revision this person actually reviewed with the current head. Inspect previous threads and the affected diff, including callers and dependencies that could invalidate the earlier finding. Distinguish fixed, still open, and newly introduced issues. If the base moved or history was rewritten, verify the comparison or fall back to the relevant full diff. With no reliable review point, say which comparison you used. Reuse current findings and skip unchanged discussion.

Stop at prioritization when that is the request. When asked to review the queue, carry the selected PRs through [review-change](../review-change/SKILL.md). Keep each PR's decision and authorization separate: a user can approve one, hold another, and ask for wording on a third. For a teammate-facing message use [write-clearly](../write-clearly/SKILL.md). With a supplied snapshot or local Git only, return the review and drafts it supports and identify live state you could not check. Refresh the target PR, revision and thread before an authorized submission.
