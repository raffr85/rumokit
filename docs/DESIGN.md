# How RumoKit Direct works

The [Direct.1 core](../skills/use-rumokit/SKILL.md) asks the agent to find a choice that changes the result, identify who can settle it and check the submitted work against that source. A decision can be explicit, delegated within limits, corrected or withdrawn. Generated tests and handoffs can suggest what to check. They cannot establish that the user agreed.

If a nullable field is missing, an importer might supply a default. If the field is present with an explicit null, should it still supply that default? An ordinary record can pass either implementation. An explicit null distinguishes them. Where the contract answers the question, the agent can test that case directly. Otherwise the product owner may need to decide.

## Startup and specialists

The [startup hook](../hooks/session-start) supplies only Direct.1. Core contains this single skill. Full and the tagged source include all 33 specialists and 11 supporting files unchanged from v2.2.1. Full lets you select a specialist directly or let the agent choose one for a specific difficulty. For example, use `debug-change` to isolate a cause, `review-change` for a proposed patch or `coordinate-change` for release order across repositories.

Core alone does not include the previous router or automatically apply specialist workflows such as workstyle adaptation. In Full, you can ask “Use RumoKit’s review-change to check this patch against the original request.” The host can expose descriptions before a specialist is opened. A specialist may point to other files. Preserve their paths. Discovery, loading and following guidance are separate events. Existing host or project instructions can impose additional requirements.

## Limits

The hook supplies context on hosts that support and trust it. The agent can still ask unnecessary questions, miss a decision or accept tests that repeat its own mistake. RumoKit does not enforce decisions at a destination. Later Direct variants and experimental host checks are outside this release.

[Install the beta](INSTALL.md) · [Measured results](VALIDATION.md#direct1-public-beta) · [Trust model](SECURITY.md)

## Catalog

| Kind | Skill | Result |
| --- | --- | --- |
| Core | `use-rumokit` | Direct intent, authority and action check |
| Outcome/support | `adapt-workstyle` | Scoped working preferences derived from the developer's own choices and corrections |
| Outcome | `understand-code` | Evidence-backed explanation of the current system |
| Outcome | `locate-change` | Owning path, required companions, and verification entry point |
| Outcome | `research-decision` | Facts, options, contradictions, and evidence gaps |
| Outcome | `scope-product-increment` | MVP, V1, product boundary, and release-order decisions |
| Outcome | `clarify-intent` | Material human decisions needed for the requested result |
| Outcome/support | `trace-product-intent` | User outcome and its source, or the decision still needed when the request may solve the wrong problem |
| Outcome/support | `resolve-product-decisions` | Consequential product choices resolved through an example-driven interview |
| Outcome/support | `model-domain` | Precise terms, states, invariants, and authority relationships |
| Outcome | `prototype-decision` | A disposable artifact that answers one uncertain question |
| Outcome | `design-change` | A selected design with boundaries and tradeoffs |
| Outcome | `specify-change` | A behavioral specification and acceptance boundary |
| Outcome | `plan-change` | Ordered, verifiable implementation units |
| Outcome | `implement-change` | New or changed behavior on the real path |
| Outcome | `debug-change` | Root-cause fix with reproduction and regression evidence |
| Outcome | `respond-to-incident` | Current user impact, mitigation within the responder's authority, and recovery of new and previously affected operations |
| Outcome | `refactor-change` | Structural change with preservation evidence |
| Outcome/support | `reduce-complexity` | Changed-artifact necessity check or requested cleanup, preserving behavior and meaning |
| Outcome/support | `check-agreement` | Proposed or delivered effects reconciled with accepted outcomes and exclusions |
| Outcome/support | `write-clearly` | Understandable technical writing with concrete result, evidence, and limits |
| Outcome | `verify-change` | Regression coverage for independent failure modes and a verdict on the delivered behavior |
| Outcome | `review-change` | Prioritized, evidence-backed findings |
| Outcome | `triage-reviews` | Review requests ordered by who can act, with revision-aware follow-through when requested |
| Outcome | `finish-change` | Final-state readiness and handoff |
| Outcome | `prepare-pr` | Reviewable PR description and requested creation or update |
| Outcome | `address-review` | Evidence-backed feedback dispositions and authorized resolutions |
| Outcome | `fix-ci` | CI cause, authorized repair, and current-revision check status |
| Outcome | `watch-pr` | Monitoring or authorized follow-through until the agreed stop condition |
| Overlay | `assess-blast-radius` | Concrete downstream impact and tested safety facts |
| Overlay | `coordinate-change` | Dependency, revision, integration, and release topology |
| Overlay | `delegate-work` | Safe partitioning and adjudication of independent work |
| Utility | `resume-work` | Current state reconstructed from history and live evidence |
| Utility | `create-project-verification` | Created or repaired project-local instructions for driving the real surface |
