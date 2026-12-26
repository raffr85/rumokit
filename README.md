# RumoKit

[![Release](https://img.shields.io/github/v/release/raffr85/rumokit)](https://github.com/raffr85/rumokit/releases/latest)
[![Package checks](https://github.com/raffr85/rumokit/actions/workflows/package-checks.yml/badge.svg)](https://github.com/raffr85/rumokit/actions/workflows/package-checks.yml)
[![License](https://img.shields.io/github/license/raffr85/rumokit)](LICENSE)

Your coding agent says "done". You open the page and the old text is still there. Or the fix works, but it is three times more code than you wanted. Or the reply never answers your question. You write back, and the agent finds the problem in a minute.

RumoKit makes the agent look for that message before you have to write it.

## What it does

It adds two things to your coding agent. You don't call anything.

1. **It keeps your words.** Each message you send is saved on your machine, word for word. When the host shortens a long conversation, the agent gets your messages back, so a rule you gave an hour ago is not lost in a summary. The newest come first, up to about 5,200 characters. In a very long conversation, the oldest do not fit.
2. **It holds the reply once.** When the agent did real work and is about to finish, RumoKit shows it what you said and asks for the message you would most likely send back:
   - "You did not answer me."
   - "Why so complicated?"
   - "It is still wrong there."
   - "Are you sure?"

   It also lists files that share a name or a text with the change and that the agent never opened. The agent looks at each point, fixes what fails and then replies.

The check runs at most once for each message you send. It does not run when you only talk. It gives the agent no new permission. The agent still publishes, deploys, deletes or sends only if you asked for that.

## Install

You need Python 3.9 or later. RumoKit uses only the standard library.

### Codex

```sh
codex plugin marketplace add raffr85/rumokit
codex plugin add rumokit@rumokit
```

Open `/hooks`, approve the four RumoKit hooks and start a new session. Until you do, RumoKit does nothing.

### Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add raffr85/rumokit
/plugin install rumokit@rumokit
```

Follow the trust prompts, start a new session and [check that it works](docs/INSTALL.md#check-that-it-works).

### Other agents

One package serves them all. The [install guide](docs/INSTALL.md) has the commands for each one.

| Agent | Holds the reply | Gives your words back after a compaction | How we tested it |
| --- | --- | --- | --- |
| Codex, Claude Code | Yes | Yes | Real sessions, and the measurements below |
| [Devin CLI](docs/INSTALL.md#devin-cli), [Antigravity CLI](docs/INSTALL.md#antigravity-cli) | Yes | Only when it holds the reply | Real sessions with a small task |
| [Grok](docs/INSTALL.md#grok), [Hermes Agent](docs/INSTALL.md#hermes-agent), [OpenCode](docs/INSTALL.md#opencode) | Yes | Yes | The real program with a scripted model |
| [Cursor](docs/INSTALL.md#cursor) | Not tried | Not tried | Written from its documentation only |

[Orca](docs/INSTALL.md#orca) runs these agents, so it uses the RumoKit that you install in each one.

Coming from 2.x? The guides are gone. See the [upgrade notes](docs/INSTALL.md#upgrade-from-2x).

## What we measured

We measured the check in Codex and Claude Code only. We took real moments in which a developer corrected the agent and the agent could have avoided it. We gave the agent the conversation, the reply it was about to send and the text of one tool. A judge that did not know which tool was which said whether the check would go straight to what the person complained about.

| Straight to the problem | A generic "check again" | Best other tool | RumoKit 3.0 |
| --- | ---: | ---: | ---: |
| 61 corrections, never used before | 26% | 21% | **51%** |
| 52 failed attempts at CloudOpsBench tasks | 44% | 71% | **75%** |

We compared it with ten other checks, from published studies and popular plugins. It won every comparison except one. On the cloud tasks, a check built from the CloudOpsBench authors' own advice did as well.

This shows that the check looks in the right place. It does not show that you will correct your agent less. In about half of the corrections, the check still misses the point. It also costs more: in our long test conversations, about 38% more money in Claude Code and 83% more tokens in Codex, most of them cached. Read [the full results and their limits](docs/VALIDATION.md).

## Your data

Your messages and the agent's commands stay in a private folder on your machine for 30 days. RumoKit has no server and sends nothing. See the [trust model](docs/SECURITY.md).

[How it works](docs/DESIGN.md) · [Changes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
