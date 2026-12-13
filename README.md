# RumoKit

[![Public beta](https://img.shields.io/badge/public_beta-v2.3.0--beta.1-7950f2)](https://github.com/raffr85/rumokit/releases/tag/v2.3.0-beta.1)
[![Stable](https://img.shields.io/badge/stable-v2.2.1-18794e)](https://github.com/raffr85/rumokit/releases/tag/v2.2.1)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

RumoKit helps a coding agent spot the decision that changes what it should build and check the result against what you asked for.

Suppose you ask for the top two entries in a leaderboard. The scores are **90, 80, 80, 70**. Should both people tied for second qualify? If you already set a rule, the agent can use it. If you left that decision open, this example gives you a concrete question to answer. The agent can then check the actual list of recipients, including their order.

## Try the public beta

[Install v2.3.0-beta.1](docs/INSTALL.md) in a separate profile. Normal installs from the default branch stay on [stable v2.2.1](https://github.com/raffr85/rumokit/blob/v2.2.1/docs/INSTALL.md).

| Package | What you get |
| --- | --- |
| [Core](https://github.com/raffr85/rumokit/releases/download/v2.3.0-beta.1/rumokit-2.3.0-beta.1-core.zip) · recommended | The [Direct.1 instructions](skills/use-rumokit/SKILL.md) and a startup hook. One skill. |
| [Full](https://github.com/raffr85/rumokit/releases/download/v2.3.0-beta.1/rumokit-2.3.0-beta.1-full.zip) | The same startup text plus [33 optional specialists](docs/DESIGN.md#catalog) for debugging, review, migrations, coordination and other engineering work. |

Choose one package. Both use the same plugin name. Full makes specialist descriptions available to the host. The startup hook loads only Direct. The host may include descriptions in context even when no one opens a specialist.

## What changed

The default startup instructions fit in 814 bytes. Direct checks who made a decision, looks for an input that distinguishes plausible interpretations and asks the agent to inspect the actual output. You can still go straight to a specialist in Full.

In four controlled maintenance comparisons, Direct.1 Core delivered more functionally correct, authorized patches than v2.2.1 in each set and used 28–39% fewer gross tokens. Strict success fell in two sets. In a separate comparison with 12 runs per configuration, Core matched stable on functionality but made seven calls about settled work versus one. With the catalog exposed, Direct achieved 5/12 functional successes against 8/12 for Core.

[See the results and limitations](docs/VALIDATION.md#direct1-public-beta). These small studies used scripted owner answers. Gross tokens include cache hits. Your costs and results may differ.

RumoKit provides guidance. It cannot authenticate a decision, block a write or guarantee that an agent followed the instructions. Direct.2, Direct.3, Direct.4 and runtime enforcement remain experimental and are excluded from this release.

[Installation](docs/INSTALL.md) · [Design and catalog](docs/DESIGN.md) · [Trust model](docs/SECURITY.md) · [Changes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
