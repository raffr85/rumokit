# RumoKit

[![Release](https://img.shields.io/github/v/release/raffr85/rumokit)](https://github.com/raffr85/rumokit/releases/latest)
[![Package checks](https://github.com/raffr85/rumokit/actions/workflows/package-checks.yml/badge.svg)](https://github.com/raffr85/rumokit/actions/workflows/package-checks.yml)
[![License](https://img.shields.io/github/license/raffr85/rumokit)](LICENSE)

Help your coding agent build what you actually meant.

RumoKit guides coding agents to clarify the intended outcome, carry out the work,
and verify the finished result against what you agreed. Its skills cover
product decisions, code exploration, implementation, debugging, incident response, review,
cross-repository changes, and pull-request delivery.

Specs, plans, TDD, and subagents are tools to use when the task needs them.
There is no required sequence of stages or fixed model choice. RumoKit uses
your agent's existing tools and permissions, with no extra runtime or telemetry.

## Install

Choose your coding agent. You do not need a RumoKit account or API key.

### Codex

```sh
codex plugin marketplace add raffr85/rumokit
codex plugin add rumokit@rumokit
```

The single plugin includes the skills and startup hook. Open `/hooks` in the
Codex CLI to review and trust the hook, then start a new task. No separate
adapter is needed.

### Devin CLI

```sh
devin plugins install --local raffr85/rumokit
```

Review the trust request, then start a new session. This installs for the current
user on this machine, without syncing the plugin to Devin Cloud.

### Claude Code

Run these commands inside Claude Code:

```text
/plugin marketplace add raffr85/rumokit
/plugin install rumokit@rumokit
```

Follow Claude Code's trust prompts, then start a new session. A full behavioral
acceptance run on Claude Code has not been completed.

See the [installation guide](docs/INSTALL.md) for activation checks, updates,
removal, and other Agent Skills clients.

## Use it on your next task

With the startup hook active, describe the result you want:

> Add a waitlist to this workshop panel. Preserve existing registrations.

The agent can inspect how registrations work today and ask what should happen
to the next person when a seat opens. Suppose you say they should get an offer
and remain on the waitlist until they accept.

That answer becomes a short **intent receipt** in the conversation. Before
editing, the agent records the expected result. At delivery it checks the
actual change and reports whether a cancellation produced an offer, whether
the person stayed on the waitlist, and what it could verify about existing
registrations. A later change of mind updates the affected expectation.
For a handoff, the same receipt can live in the task or spec you already use.

You can also request a focused skill without starting the whole workflow:

| Task | Skill |
| --- | --- |
| Explain existing behavior without editing files | `understand-code` |
| Find where a change belongs | `locate-change` |
| Diagnose and fix a defect | `debug-change` |
| Investigate a service alert and check who still needs recovery | `respond-to-incident` |
| Choose regression coverage or verify a delivered change | `verify-change` |
| Coordinate a change across repositories | `coordinate-change` |
| Decide which PR needs your review next | `triage-reviews` |
| Review a diff for supported findings | `review-change` |
| Check whether a teammate can implement a spec using only the handoff | `review-change` |
| Prepare or open a reviewable pull request | `prepare-pr` |
| Assess or resolve existing review feedback | `address-review` |
| Diagnose or repair failed CI checks | `fix-ci` |
| Monitor or follow through on a pull request | `watch-pr` |
| Remove unnecessary code or prose | `reduce-complexity` |
| Work through consequential product decisions | `resolve-product-decisions` |
| Check whether a ticket or proposed fix solves the user's problem | `trace-product-intent` |
| Clarify domain terms, states, and authority | `model-domain` |
| Compare a proposal or delivery with the agreement | `check-agreement` |
| Explain a result or draft a PR comment and a team message in your voice | `write-clearly` |

Use your agent's skill picker or request the skill by name. Select `use-rumokit`
to start the router explicitly. The [full catalog](docs/DESIGN.md#catalog)
describes every skill. These are independent capabilities, not required stages.

Try “Which PR is waiting on me? Review it and draft a note for the team.”
RumoKit can use your review inbox or a list of PRs you provide. It checks who
can act, what changed since your last review and which findings still apply.
Adjust the draft in your own words. “From now on in this project, start my PR
comments with what breaks for the operator” sets a default. Once saved in the
host's private instructions, a new chat can just ask “Draft my review.” “For
this PR only, use English” applies to that draft. Team messages keep their
own style. You can also ask once to learn from recurring corrections in this
project, or later ask to see, change or forget a preference. RumoKit handles
these requests during the work; you do not have to invoke a skill by name.

## What RumoKit changes

- Clarification focuses on unresolved decisions that affect the result. Existing
  answers and authorization carry forward.
- The agent keeps the agreed outcome and constraints visible. A conversation can
  be enough; durable specs and plans are used when the work calls for them.
- Tasks use the host's available task tools, without a parallel `todo.md`.
  Without those tools, tracking stays in the conversation. Task files follow
  an explicit user request or an established project convention.
- Delegation follows the task and your preferences. Work can stay inline or use
  bounded subagents, including implementation across repositories.
- Verification checks the delivered behavior, not just whether tests pass.
  The handoff distinguishes completed work from missing evidence.
- Material scope changes are compared with the accepted agreement before the
  dependent commitment, including changes returned by workers.
- Clear writing explains what you can do, what changed, and what remains
  unverified. It is distinct from removing unnecessary code or design complexity.

Keep the domain skills and tools you need. Choose one default workflow router
per task to avoid competing rules about approvals, planning, or delegation.
RumoKit supplies instructions, not enforcement or additional permissions.
New skills and activation conditions are welcome when they fill a distinct
reusable need. There is no target or maximum skill count.

## Evidence

The v1 skills passed a controlled workshop-waitlist acceptance case on Codex
with Astra and on Devin with Opus. Checks covered the product decision, existing
data, concurrency, interrupted requests, and the delivered browser interaction.

The [validation report](docs/VALIDATION.md) includes technical results, token
consumption, comparator details, and limitations. These are maintainer-reported
results from one known case, not a public reproducible benchmark or a guarantee
of savings on your tasks. RumoKit is actively evolving and still needs human
oversight. Later workflow changes have focused checks documented separately;
the original acceptance results do not validate those changes.

## Contribute

Rafael Affonso maintains RumoKit. Bug reports, documentation fixes, and
contributions are welcome. Read the [contribution guide](CONTRIBUTING.md),
[design](docs/DESIGN.md), [credits](CREDITS.md), and [security guidance](docs/SECURITY.md).

## License

[MIT](LICENSE). Copyright (c) 2026 Rafael Affonso.
Free to use, modify, and redistribute, including commercially, under the license terms.
