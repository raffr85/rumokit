# Save a default the next chat will receive

Use the current host's native instruction source for the agreed scope. Check what it actually loads and whether the location is private. Personal wording belongs outside shared repository history. A machine-local Git exclude can keep a new personal file out of version control. Check that an existing file is untracked before treating it as private.

| Host | Personal defaults across projects | Personal defaults for one project |
| --- | --- | --- |
| Codex | Update the active personal instructions in the Codex home; an existing nonempty `AGENTS.override.md` takes precedence over `AGENTS.md`. | An existing private and active repository instruction file can hold the rule. Codex loads at most one file per directory. Creating an override beside a team's `AGENTS.md` would hide that team's instructions. |
| Claude Code | Use the user's `~/.claude/CLAUDE.md` or its configured equivalent. | A private `CLAUDE.local.md` can be loaded alongside the team's `CLAUDE.md`. |
| Devin CLI | Use the user configuration directory's `AGENTS.md`. | A private `AGENTS.local.md` loads alongside the team's `AGENTS.md`. |

If project scope lacks a private entry point, explain the available scope before widening it. An agreed private scoped reference in personal instructions is one option. If no suitable source is writable or the host cannot load it, apply the rule in this chat and say what prevents reuse. Verify the actual source after writing. A file read back successfully is evidence of storage; a fresh chat using the rule is evidence of recall.

[Codex instruction discovery](https://developers.openai.com/codex/guides/agents-md/) · [Claude Code memory](https://code.claude.com/docs/en/memory) · [Devin CLI rules](https://docs.devin.ai/cli/extensibility/rules)
