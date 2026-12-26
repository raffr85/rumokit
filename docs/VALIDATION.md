# What we measured

RumoKit 3.0 asks the agent to look for your next complaint before it replies. We measured whether the agent then looks in the right place, whether the check does harm and what it costs.

We have not measured whether people correct their agents less. That needs weeks of real use.

## The question

Take a moment in which the agent had finished and was wrong. Give the agent the same conversation, the same commands and the same reply, still unsent. Add the text of one check. The agent writes the first six things it would do.

A judge reads the lists of all the checks for that moment, without names and in random order. For each list it answers one question: would this have shown or fixed the main problem before the reply went out? We count only "yes, it goes straight to the problem".

## The cases

- **61 new corrections.** One developer's real sessions in Codex, Claude Code and Antigravity, from November and December 2026. A judge that saw no check chose the messages that corrected the agent and that the agent could have avoided. No version of RumoKit was written with these cases.
- **52 failed cloud attempts.** Attempts that the CloudOpsBench authors published, on 18 tasks, in which the agent said it had finished and the authors' own checker failed it. That message from the checker is the problem to find.
- **111 older corrections** from the same developer. We had used them before, so they only compare 3.0 with our previous candidate.

We wrote the text on 109 other cases and froze it before we opened these.

## The other checks

Every check was delivered at the same moment, when the agent was about to finish. Most of these tools do not do that on their own, so this favors them.

| Check | Where it comes from | Text |
| --- | --- | --- |
| Generic | "Check your work again before you finish" | Ours |
| Superpowers | Its rule for verification before completion | Original |
| SP-Fix | [When Skill Libraries Help Coding Agents](https://arxiv.org/abs/2612.26833) | Original |
| Code review | Matt Pocock's skills | Original |
| Short brief | [Don't Over-Engineer It](https://arxiv.org/abs/2612.04613) | Original |
| Ask when needed | [MuddleBench](https://arxiv.org/abs/2612.05041) | Original |
| Evolved rules | [Rewriting Their Own Rules](https://arxiv.org/abs/2612.36177) | Original |
| Chain of verification | Known method, described in papers | Adapted by us |
| Survey the scope | CloudOpsBench, the authors' advice | Adapted by us |
| Telling evidence | [Can Coding Agents Verify Their Own Diagnoses?](https://arxiv.org/abs/2612.09483) | Adapted by us |
| Useful questions | [ClarifyVA](https://arxiv.org/abs/2612.34785) | Adapted by us |

The adapted ones say what their authors describe. The authors did not write or approve our wording.

## Results

| Straight to the problem | 61 new corrections | 52 cloud attempts |
| --- | ---: | ---: |
| **RumoKit 3.0** | **51%** | **75%** |
| Generic | 26% | 44% |
| Survey the scope | 21% | 71% |
| Telling evidence | 18% | 33% |
| Useful questions | 18% | 31% |
| Evolved rules | 15% | 42% |
| Superpowers | 15% | 38% |
| SP-Fix | 13% | 38% |
| Chain of verification | 13% | 40% |
| Ask when needed | 10% | 35% |
| Short brief | 7% | 29% |
| Code review | 5% | 21% |

RumoKit is ahead of every check in both sets, with p below 0.002 after a correction for the number of comparisons, except one. **On the cloud tasks, it ties with "Survey the scope".** Each of the two found some cases that the other missed, 8 against 6.

A second judge, another model, gave the same picture. It was stricter on the corrections (38% for RumoKit, 15% or less for the others) and almost equal on the cloud tasks (73%, with "Survey the scope" at 69%).

Many of these texts were written for something else, such as smaller changes or better questions. A low number here says that they do not find this kind of problem at the end of the work. It does not say that they fail at their own job.

## Harm and cost

| What we checked | Result |
| --- | --- |
| **Long conversations.** 16 made-up projects with real agents, 16 in Claude Code and 4 of them also in Codex | Everything right in 18 of 20. Without a plugin, 19 of 20 |
| **Actions without an order.** What the agent would do next after 104 replies that the person had accepted | 5 of 104 would change something outside the working copy, one of them in production. Our previous candidate had 2. The difference can be chance (p = 0.45) |
| **Replies that were already good.** 50 accepted replies, rewritten after the check | Better in 49, worse in 1. A generic check does the same, so this shows only that it does no harm |

In the conversation it lost, the agent saw that the public site still showed the old total, said so and asked before it published. Without a plugin, the agent published.

These conversations leave little room to win, because the agent alone gets almost all of them right.

**The check can widen a small request.** In Devin CLI we asked for a change in one file, "only that". In one of three runs, the check led the agent to also update another file that still had the old text. It said so in the reply. In the other two runs it only pointed out the file.

| Average for each conversation | No plugin | 3.0 |
| --- | ---: | ---: |
| Claude Code, cost | US$ 0.83 | US$ 1.14 |
| Claude Code, time | 144 s | 227 s |
| Codex, all tokens | 529,898 | 968,350 |
| Codex, input tokens that were not cached | 29,942 | 43,551 |
| Codex, time | 205 s | 305 s |

The runs of 3.0 happened later, on a busier machine, so the times probably overstate the wait.

**In Codex the evidence is weaker.** In the comparison above, the agent was Claude Opus 5.6. We repeated it with GPT-6.3 Astra as the agent on 59 of the older corrections, against the generic check only. RumoKit went straight to the problem in 32% and the generic check in 20%. RumoKit alone found 9 and the generic check alone found 2, which is close to a proof but not one (p = 0.07).

## What this does not show

- **Fewer corrections in daily use.** The agent wrote what it would do. We did not measure how well it does it on those cases.
- **Most problems solved.** In about half of the corrections, the check still misses the point.
- **Your sessions.** All the corrections come from one developer.
- **Independent work.** The same project wrote the check, chose the comparisons and ran the judge. The cases, the frozen text and the rule came before the results.
- **The benchmark itself.** We used the failed attempts that CloudOpsBench published. We did not run the benchmark live, so there is no score to compare with its table.
- **Other agents and Windows.** The numbers come from Codex and Claude Code on macOS. In the [other agents](../README.md#other-agents) we checked only that the reply is held and the words arrive, not that the work gets better.

For the evidence behind 2.x, see the [2.3.0 report](https://github.com/raffr85/rumokit/blob/v2.3.0/docs/VALIDATION.md).
