# RumoKit

[![Release](https://img.shields.io/github/v/release/raffr85/rumokit)](https://github.com/raffr85/rumokit/releases/latest)
[![Package checks](https://github.com/raffr85/rumokit/actions/workflows/package-checks.yml/badge.svg)](https://github.com/raffr85/rumokit/actions/workflows/package-checks.yml)
[![License](https://img.shields.io/github/license/raffr85/rumokit)](LICENSE)

RumoKit helps coding agents spot decisions that change what they should build and check the result against what you asked for.

Suppose you ask for the top two entries in a leaderboard. The scores are **90, 80, 80, 70**. Should both people tied for second qualify? If you already set a rule, the agent can use it. If you left that decision open, the tie gives you a concrete question to answer. The agent can then check the actual list of recipients, including their order.

## Install

Choose your coding agent. The standard installation includes the [Direct.1 core](skills/use-rumokit/SKILL.md), [33 optional specialists](docs/DESIGN.md#catalog) and one startup hook.

### Codex

```sh
codex plugin marketplace add raffr85/rumokit
codex plugin add rumokit@rumokit
```

Review the RumoKit hook in `/hooks`, then start a new session. If you already have RumoKit, follow the [upgrade instructions](docs/INSTALL.md#update). Disable any separate beta copy to avoid duplicate skills.

### Devin CLI

```sh
devin plugins install --local raffr85/rumokit
```

Review the trust request and start a new session. This installation applies to the current user on this machine.

### Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add raffr85/rumokit
/plugin install rumokit@rumokit
```

Follow the trust prompts and start a new session.

[Other clients, downloads and troubleshooting](docs/INSTALL.md) · [Latest release](https://github.com/raffr85/rumokit/releases/latest)

## How it works

Direct starts with the intended outcome, who can decide it and a case that distinguishes plausible interpretations. It asks the agent to verify what it actually delivers. It can proceed when you already decided the outcome or delegated the choice.

The startup hook loads only Direct. A specialist can help with a specific difficulty, such as isolating a bug, reviewing a set of pull requests or coordinating a migration. You can also ask for a specialist by name. Each host decides how much of the catalog to show.

You can [download Core alone](https://github.com/raffr85/rumokit/releases/download/v2.3.0/rumokit-2.3.0-core.zip) if you want just the startup guidance. Both packages use the same plugin identity. Choose one per profile.

## What we measured

Across four controlled maintenance comparisons, **Core alone** met the functional and authorization criteria on 48 of 70 assignments versus 36 of 70 for v2.2.1. Gross token use, including cache hits, fell by 28–39% per set. Strict success fell in two sets.

Those figures do not measure the standard Full installation. In a separate comparison with 12 runs per configuration, Core and v2.2.1 each met the functional criterion on eight attempts. Direct with the catalog exposed did so on five. Core also asked about settled work seven times versus once for v2.2.1.

These small studies used scripted owner answers. [See the scoring rules, regressions and limitations](docs/VALIDATION.md#direct1-evidence). RumoKit provides guidance. It cannot authenticate a decision, block a write or guarantee model compliance. Runtime enforcement and Direct.2 through Direct.4 remain experimental and are excluded.

[Design](docs/DESIGN.md) · [Trust model](docs/SECURITY.md) · [Changes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
