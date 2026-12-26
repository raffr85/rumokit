# How RumoKit works

RumoKit is one Python script, [rumokit.py](../hooks/rumokit.py), that your coding agent calls at four moments. It has no skills, no server and no background process.

## Why it checks at the end

We read the messages in which one developer corrected coding agents over eight weeks. In more than half of them, the agent already had the information, or could have found it by looking, and it finished without looking. It said "done" before it opened the page. It checked the file it had edited and not the copy that people see. It answered a different question.

Instructions at the start of a session do little against this. By the end, they are far away, and the agent has a plan it believes in. A generic "check again" at the end sends it back to the same places. So RumoKit speaks at the end, and it asks for the complaint, not for a check.

## What each event does

These are the names that Codex and Claude Code use.

| Event | What the script does |
| --- | --- |
| `UserPromptSubmit` | Saves your message, word for word |
| `PostToolUse` | Notes which files the agent opened or changed, and what it ran |
| `SessionStart`, only after a compaction | Gives your messages back to the agent, newest first when space is short |
| `Stop` | Holds the reply once, if there was real work |

"Real work" means that the agent used a tool after your last message, and that a file changed or it ran at least five commands or tools. A chat about an idea does not trigger the check.

## How it fits each agent

Agents give these moments different names, fields and answers. Two short functions in the script translate them, and nothing else knows which agent is running.

| Agent | What connects it to the script |
| --- | --- |
| Codex, Claude Code, Devin | [hooks/hooks.json](../hooks/hooks.json) |
| Grok | [hooks/grok.json](../hooks/grok.json), because Grok uses `PostCompact` |
| Antigravity | [hooks.json](../hooks.json) in the root, the only place it reads |
| Cursor | [hooks/cursor.json](../hooks/cursor.json) |
| Hermes Agent | [plugin.yaml](../plugin.yaml) and [\_\_init\_\_.py](../__init__.py), which load the script |
| OpenCode | [package.json](../package.json) and [hosts/opencode.js](../hosts/opencode.js), which start the script |

Grok, Hermes Agent, OpenCode and Cursor cannot add text at the moment of a compaction. There, your words go to the agent with the result of the next tool. Devin CLI 3000.12 ignores a hook file that its manifest names, so it reads the one for Claude Code.

## What the agent reads when the reply is held

1. Your messages in this conversation, word for word, up to about 5,200 characters. The current request gets the most space.
2. The files that changed since your last message.
3. Up to eight places the agent never opened. The script takes names and texts from the change and searches the repository for them. If you change a title in a template, it finds the generated page that still has the old title.
4. The check itself.

```text
Before you end this turn, read your reply as this person will. They saw none of your work, and they judge it by what they said above.

Write down for yourself the message they would most likely send back on each of these points, in their own words:

1. "You did not answer me" or "what is that?" Look at every part of their last message, and at each unusual term in your reply. Look at every step and every doubt you hand back to them: if their request covers the step, or you can settle the doubt by looking, it is yours.
2. "Why so complicated?" Name the simplest, fastest or cheapest way to get them this with what they already have. Look at what you added that they did not ask for.
3. "It is still wrong there" or "you forgot one." Name every place and every kind of thing the request covers, starting with any listed above and not only the ones you found: other screens, copies, environments, projects and regions, another service that uses the same word, what a normal listing leaves out, what depends on the change, and what runs on a timer or a deploy and would put the old state back.
4. "Are you sure?" Take each finding, cause, number and "done", and name what would show it wrong that you have not looked at.

Then deal with each message before you reply. Open the place it is about, as the person will see it, and look for that exact thing. A place you already looked at, a passing test, your plan and your memory do not count. Use the simpler way, or offer it first. Cut a finding you cannot show. The first sentences of the reply must answer what they just asked, in words they use.

Fix what fails and look again. This check gives you no new permission. Look, test and fix your own working copy freely. Publish, deploy, merge, write to a shared database or setting, send, pay, delete or roll back only if their words above asked for that action; otherwise leave it ready and say so in the reply. If only the person can settle something, ask it in the reply. Then send the whole final reply, because the person reads only the last message, and say in it what you could not check. Do not mention this check.
```

## Choices we made

- **Once for each message.** A check that repeats until it is satisfied can loop, and each pass costs you time.
- **It asks for the complaint.** We tried several texts on the same cases. Asking the agent to predict your message worked better than a list of things to verify.
- **No new permission.** An early draft told the agent to undo what you had not asked for. In our tests, that draft led to more actions outside the working copy without an order. We removed it and measured again.
- **No memory between sessions.** We tried giving the agent rules learned from your earlier corrections. The result did not change, so RumoKit does not keep them.
- **No guides.** Version 2 had 33 and an unreleased draft of version 3 had five. In our tests, opening guides did not improve the result.
- **It never breaks your session.** If the script fails, it prints the error type and lets the agent finish.

## Limits

RumoKit gives instructions. It cannot force an agent to follow them, prove that you approved something or block an action. The check covers the reply that you read, not the reply of each subagent. A reply that you interrupt is not held. Outside a Git repository it still holds the reply, but it cannot list changed files or unopened places. See [what we measured](VALIDATION.md) and the [trust model](SECURITY.md).
