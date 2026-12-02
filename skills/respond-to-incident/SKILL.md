---
name: respond-to-incident
description: Use when a service alert, outage, or suspected live degradation needs impact assessment, mitigation, or recovery verification.
---

# Respond to an incident

Start with the operation a person or system needs to complete. Check a recent affected example against a healthy one. Establish the environment, time window and time zone. If the alert is your only signal, identify the smallest independent observation that would establish impact. When the evidence supports an isolated code defect, hand the diagnosis to [debug-change](../debug-change/SKILL.md).

## Establish impact

Follow the operation from entry through its promised outcome. An accepted request can still be waiting for delivery. Count affected operations against the relevant total where possible. Name the groups, intervals or stages you could not observe. Check what happens to requests that were already in flight when the alert started.

Use the existing incident thread or record if there is one. Keep a short timeline of observations, interventions and their effects. Match logs, metrics, traces, change history and operator reports to the same environment, revision and period. A recent deploy gives you a hypothesis. Look for an observation that would distinguish it from another explanation. Preserve evidence that could disappear during mitigation.

## Limit ongoing harm

If impact is ongoing, identify the smallest action likely to restore service while the cause is investigated. Use the team's existing runbook and authority. Before an intervention, state its intended effect, who can carry it out, how to observe the result, and when to stop or undo it. Carry out authorized actions within scope. When authority is missing, give the operator the proposed action and continue relevant read-only checks. Treat backlog replay, data repair and external communications as distinct actions with their own effects and authorization.

## Verify recovery and hand off

Check fresh operations through the affected user path over an interval appropriate to the service. Then reconcile the affected window. For accepted work, check for delayed, missing or duplicate effects. For rejected attempts, look for a later successful attempt by the same user or operation when the evidence permits. Report the unresolved users and who can follow up. Preserve uncertainty about the cause even after a mitigation succeeds.

Give the current impact, evidence and its time, actions actually taken, and what would change the assessment. If work remains, identify the next check, who can do it and when it is due. Use [debug-change](../debug-change/SKILL.md) for a lasting repair once the failure is localized. An update for an incident channel should be short enough for the next responder to act on.
