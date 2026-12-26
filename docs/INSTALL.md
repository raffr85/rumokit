# Install RumoKit v3.0.0

RumoKit 3 is one Python script that your agent calls at four moments. It needs Python 3.9 or later on your `PATH`, as `python3` on macOS and Linux and as `python` on Windows. We tested it on macOS only. The Windows commands are there for Codex, Claude Code and OpenCode, but we have not tried them in a real session.

Install it in each agent you use: [Codex](#codex), [Claude Code](#claude-code), [Devin CLI](#devin-cli), [Antigravity CLI](#antigravity-cli), [Grok](#grok), [Hermes Agent](#hermes-agent), [OpenCode](#opencode), [Cursor](#cursor) or [Orca](#orca).

Upgrading from 2.x? Read [what changed](#upgrade-from-2x) first. Keep only one copy of RumoKit active.

## Codex

```sh
codex plugin marketplace add raffr85/rumokit
codex plugin add rumokit@rumokit
```

Open `/hooks` in Codex and approve **all four** RumoKit hooks. Then start a new session. Codex runs none of them until you approve them, and it asks again after every plugin update. Any new file in the installed folder, even the `.DS_Store` that Finder creates, also makes it ask again.

## Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add raffr85/rumokit
/plugin install rumokit@rumokit
```

Follow the trust prompts and start a new session.

## Devin CLI

```sh
devin plugins install raffr85/rumokit
```

Devin shows the hooks and asks you to confirm. By default it also adds the plugin to your Devin Cloud plugins. Add `--local` to keep it on this machine. We have not tried it in cloud sessions.

Tested with Devin CLI 3000.12. Devin does not tell the script about a compaction, so your words come back only when the reply is held.

## Antigravity CLI

```sh
agy plugin install https://github.com/raffr85/rumokit
```

Tested with `agy` 1.6. Antigravity has no compaction event, so your words come back only when the reply is held. We have not tried the desktop app.

## Grok

```sh
grok plugin marketplace add raffr85/rumokit
grok plugin install rumokit --trust
```

Without `--trust`, Grok keeps the hooks off. Tested with Grok 1.0 and a scripted model.

## Hermes Agent

```sh
hermes plugins install raffr85/rumokit --enable
```

We tested the plugin from a local folder with a scripted model, and it passes `hermes plugins validate`. We have not run this install command. Hermes asks for a last check only after the agent edits a file with its own tools, so an investigation without edits is not held.

## OpenCode

Add RumoKit to `~/.config/opencode/opencode.json` and restart OpenCode.

```json
{
  "plugin": ["rumokit@git+https://github.com/raffr85/rumokit.git"]
}
```

Tested with OpenCode 1.18 and a scripted model, from a local folder. The check arrives as a new message after the reply, so you see two replies. The one-shot command `opencode run` ends before the check, so there it does nothing.

## Cursor

We wrote this one from the documentation and have not run it. Clone the repository into the folder for local plugins, then restart Cursor.

```sh
git clone https://github.com/raffr85/rumokit.git ~/.cursor/plugins/local/rumokit
```

If you try it, [tell us what happened](https://github.com/raffr85/rumokit/issues).

## Orca

Orca runs other agents with their own settings. Install RumoKit in each agent, and it works there. If Orca manages your Codex account, it gives Codex a separate folder. In that case, run the two [Codex](#codex) commands in a terminal inside Orca. We have not tried that case.

## Check that it works

Start a new session in a Git repository and ask for a small edit to a file. The agent finishes, does one more pass and replies. Most agents show that a hook held the reply, with a text that starts with `<RUMOKIT_CHECK>`. The newest file in the [data folder](#where-your-data-is) then has a line with `"check"`.

If nothing happens, run `python3 --version`. In Codex, also open `/hooks` and approve the hooks. If the check appears twice, you have two copies active. For any other problem, [open an issue](https://github.com/raffr85/rumokit/issues).

## Where your data is

| Host | Folder |
| --- | --- |
| Claude Code | `~/.claude/plugins/data/rumokit-rumokit/sessions` |
| Codex | `~/.codex/plugins/data/rumokit-rumokit/sessions` |
| Devin CLI | `~/.local/share/devin/cli/plugins/data/`, in the RumoKit folder |
| Antigravity CLI | `~/.gemini/antigravity-cli/plugin_data/rumokit/sessions` |
| Grok | `~/.grok/plugin-data/`, in the RumoKit folder |
| Hermes Agent, OpenCode, Cursor | `~/.rumokit/sessions` |

The folder name can change if you install from a local folder. Each file is one session. Delete any of them when you want. The [trust model](SECURITY.md#what-it-stores) says what is inside.

## Upgrade from 2.x

Version 3 is a different tool. Version 2 gave the agent text at the start of the session and 33 guides to open. Version 3 has no guides. It checks the delivery at the end.

**Codex**

```sh
codex plugin remove rumokit-codex@rumokit
codex plugin marketplace upgrade rumokit
codex plugin add rumokit@rumokit
```

The first command removes the old `rumokit-codex` adapter. It is safe to run if you never had it. Then approve the four hooks in `/hooks`.

**Claude Code**

```sh
claude plugin marketplace update rumokit
claude plugin update rumokit@rumokit
```

Start a new session after the upgrade. An open session keeps the old version.

**Devin CLI**

```sh
devin plugins update rumokit
```

If you pinned RumoKit to a tag or installed it from a local folder, these commands do not move it to 3.0. [Uninstall it](#uninstall), then install again.

### Guides that are gone

All 33 guides of 2.x are gone. If a prompt, script or project instruction calls one by name, ask for the task in your own words. If you relied on a specific rule, copy it from the [2.3.0 guides](https://github.com/raffr85/rumokit/tree/v2.3.0/skills) into your project instructions.

### Go back to 2.3.0

**Codex**

```sh
codex plugin remove rumokit@rumokit
codex plugin marketplace remove rumokit
codex plugin marketplace add raffr85/rumokit --ref v2.3.0
codex plugin add rumokit@rumokit
```

Approve the hook in `/hooks` again.

**Claude Code**

```text
/plugin uninstall rumokit@rumokit
/plugin marketplace remove rumokit
/plugin marketplace add raffr85/rumokit@v2.3.0
/plugin install rumokit@rumokit
```

**Devin CLI**

`devin plugins` cannot select a tag, so install 2.3.0 from a local copy and keep that folder in place.

```sh
devin plugins remove rumokit
git clone --depth 1 --branch v2.3.0 https://github.com/raffr85/rumokit.git "$HOME/rumokit-2.3.0"
devin plugins install --local "$HOME/rumokit-2.3.0"
```

Whichever agent you use, start a new session afterwards.

## Downloads

[ZIP](https://github.com/raffr85/rumokit/releases/download/v3.0.0/rumokit-3.0.0.zip) · [SHA-256 checksums](https://github.com/raffr85/rumokit/releases/download/v3.0.0/SHA256SUMS)

Check the download with `shasum -a 256 -c SHA256SUMS --ignore-missing`, unzip it into a new folder and keep that folder in place.

- **Codex:** `codex plugin marketplace add /absolute/path/to/folder`, then `codex plugin add rumokit@rumokit`.
- **Claude Code, one session:** `claude --plugin-dir /absolute/path/to/folder`.
- **Devin CLI:** `devin plugins install --local /absolute/path/to/folder`.
- **Antigravity CLI:** `agy plugin install /absolute/path/to/folder`.
- **Grok:** `grok plugin marketplace add /absolute/path/to/folder`, then `grok plugin install rumokit --trust`.
- **OpenCode:** use `"file:///absolute/path/to/folder"` in the `plugin` list.

From a checkout, `python3 tools/build.py ../rumokit-package` builds the same folder.

## Uninstall

- **Codex:** `codex plugin remove rumokit@rumokit`, then `codex plugin marketplace remove rumokit`.
- **Claude Code:** `claude plugin uninstall rumokit@rumokit`, then `claude plugin marketplace remove rumokit`.
- **Devin CLI:** `devin plugins remove rumokit`. Add `--local` if you installed it with `--local`.
- **Antigravity CLI:** `agy plugin uninstall rumokit`.
- **Grok:** `grok plugin uninstall rumokit`.
- **Hermes Agent:** `hermes plugins remove rumokit`.
- **OpenCode:** remove the line from `opencode.json`.
- **Cursor:** delete the folder you cloned.

Then delete the [data folder](#where-your-data-is) if the host kept it.
