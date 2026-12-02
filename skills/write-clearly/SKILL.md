---
name: write-clearly
description: Use when drafting technical explanations, PR comments, or team messages in the user's voice for a specific audience.
---

# Write Clearly

Give the reader enough understanding to act without reconstructing the conversation or opening a report. Own a requested writing result, or support the current owner's communication. Preserve the author's language, intended tone, facts, and uncertainty.

## Draft for the reader's decision

Start with the answer or observable result the user asked for. Explain the concrete behavior, mechanism, and consequence before internal process. For a change, identify what the user can now do, what changed and why, what remained intact, and what is still missing. Include only the parts relevant to this request; a short answer does not need a fixed set of headings.

Use the project's established terms and actual names. Explain a necessary unfamiliar term once. Do not replace a concrete operation with an abstract metaphor, invent synonyms for one concept, or assume a glossary makes an answer understandable to a new reader.

When someone asks again what a change means, switch to one concrete before-and-after example in their terms. Show who does what differently and which part already exists. Put the mechanism and any uncertainty after that answer. Preserve the technical detail the reader needs to decide.

## Write something the person can send

Use the language, directness, terminology and level of detail the user uses with **this audience**. Apply matching saved defaults. Start from their own wording or corrections when available. A conversation with an assistant, a quoted teammate and a bot review are poor substitutes for how they talk to a colleague. If examples are scarce, make a plain, editable draft. When the developer corrects how you wrote it, use [adapt-workstyle](../adapt-workstyle/SKILL.md) while revising.

In an inline review, put the trigger, visible consequence and requested change together where the author can act. In a team chat, lead with who needs to do what and why it matters now. Link to the PR or thread for technical detail when available. Keep the same facts across channels, share only what belongs with that audience, and use the actual destination's conventions. Give the finished text when asked for a message. Keep private reviewer notes outside it.

Use first person for the user's stated requests or decisions. Attribute tests, observations and approvals to whoever performed them. Respect human-authored fields and disclosure rules at the destination. A draft stays in the conversation unless sending to that destination is authorized. When sending is requested and possible, report the observed result for each destination.

## Make the status intelligible

Tie each material claim to its evidence and limit. When relevant, distinguish implementation, local verification, commit, publication, deployment, and observed operation. Say which requested behavior remains untested, not only that a command is green. Numbers need a named workload or target; a test count is not a quality verdict.

When closing an intent receipt, include one “Checked” sentence in the user's language, even on a successful delivery. Bring the agreed example back into the reply with the expected result, the result actually observed, and where it was checked. A named test that ran and asserted that exact result is sufficient. If the example was never exercised, say what remains unverified. This sentence can replace a generic verification summary.

For schema, configuration, and operational changes, name what is proposed or prepared, what was applied or activated, and what is currently observed. A ready migration file does not establish an applied schema; an absent table does not establish that no migration file exists. Keep a worker's report distinct from your own inspection.

Read the answer as the recipient: can they explain the result, its boundaries, and the next action without following a file link? Supply the missing explanation inline and link the detailed artifact as support. Remove repetition, not capabilities or meaning.

For complexity in the underlying artifact, load and follow [reduce-complexity](../reduce-complexity/SKILL.md). For disputed delivery fit, load and follow [check-agreement](../check-agreement/SKILL.md) and [verify-change](../verify-change/SKILL.md). Reuse full bodies and valid comparisons already in context; supporting guidance does not restart the owner or create another report. Clear writing must not disguise an unsupported result.
