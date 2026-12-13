# Install RumoKit v2.3.0-beta.1

This is an opt-in prerelease. [Stable v2.2.1](https://github.com/raffr85/rumokit/blob/v2.2.1/docs/INSTALL.md) remains on the default branch. Both versions use the `rumokit` identity. Use an isolated profile or OS account to keep your stable install intact. A different project directory alone does not isolate user-wide plugins.

## Download

Choose **Core** for Direct.1 alone or **Full** to add the [33 specialists](DESIGN.md#catalog). Both use one startup hook. Keep the unpacked directory in place. The following commands use a POSIX shell, `curl`, `shasum` and `unzip`.

```sh
variant=core  # change to full for optional specialists
beta="$HOME/.local/share/rumokit/v2.3.0-beta.1/$variant"
(
  set -e
  mkdir -p "$beta"
  cd "$beta"
  url=https://github.com/raffr85/rumokit/releases/download/v2.3.0-beta.1
  file="rumokit-2.3.0-beta.1-$variant.zip"
  curl -fLsS "$url/$file" -o "$file"
  curl -fLsS "$url/SHA256SUMS" -o SHA256SUMS
  grep -F "  $file" SHA256SUMS | shasum -a 256 -c -
  unzip -q "$file" -d plugin
)
```

Continue after the checksum reads `OK` and extraction succeeds. You can also [download the assets manually](https://github.com/raffr85/rumokit/releases/tag/v2.3.0-beta.1). GitHub's automatic source archives contain the full source tree. The two named ZIPs contain the plugin files. Inspect [the hook](../hooks/session-start) before trusting it. It needs Bash and executable permission.

## Codex CLI

In the same shell, run these commands from the project you want to work in. They use a new Codex home specific to this package. A fresh home may require sign-in.

```sh
(
  set -e
  export CODEX_HOME="$beta/codex-home"
  mkdir -p "$CODEX_HOME"
  codex --no-daemon plugin marketplace add "$beta/plugin"
  codex --no-daemon plugin add rumokit@rumokit
  codex --no-daemon plugin list --marketplace rumokit
  codex --no-daemon
)
```

Check that `rumokit` is enabled. The unpacked plugin manifest should report `2.3.0-beta.1`. Review the SessionStart hook in `/hooks`. Start a fresh session after trusting it. To return to this profile, set `beta` as above and run `CODEX_HOME="$beta/codex-home" codex --no-daemon`. Launch Codex normally to use your usual profile.

## Claude Code

Use a profile without another RumoKit installation. Load this directory for one session.

```sh
CLAUDE_CONFIG_DIR="$beta/claude-home" claude --plugin-dir "$beta/plugin"
```

Follow the host's sign-in and trust prompts. Check `/plugin` for RumoKit. Launch Claude Code normally to leave this trial.

## Devin CLI

Use a separate OS account or disposable environment for these commands if you already have RumoKit. `--local` still affects other projects under the same user on this machine. It avoids adding the plugin to synced personal plugins.

```sh
devin plugins install --local "$beta/plugin"
devin plugins info rumokit
```

Review the trust request and start a new session. To remove this machine-local trial, run `devin plugins remove --local rumokit` in the same isolated account.

## Other clients

Use your client's Agent Skills loader for `skills/use-rumokit/`. Full also includes specialist directories. Keep the supporting files and relative paths together. A skills-only client may require you to select `use-rumokit` explicitly.

## Check activation

Expect one RumoKit skill in Core or 34 in Full. A trusted startup hook supplies [Direct](../skills/use-rumokit/SKILL.md) inside `<RUMOKIT_BOOTSTRAP>`. Check the new session's startup context or hook log where available. A catalog listing confirms discovery only. If the hook is unavailable, select `use-rumokit` directly.

## Update

The commands above pin a specific beta asset. For a different package, use a fresh directory and profile. Do not add the legacy `rumokit-codex` adapter. Both ZIPs already include the hook. To stay on the stable channel, use the [stable instructions](https://github.com/raffr85/rumokit/blob/v2.2.1/docs/INSTALL.md).

## Build from the tagged source

From a clean checkout of `v2.3.0-beta.1`, choose one command. The builder requires Python 3.10+ and creates a new plugin directory. It does not install a plugin.

```sh
python3 tools/build.py ../rumokit-core
python3 tools/build.py ../rumokit-full --specialists
```

[Codex plugin packaging](https://developers.openai.com/plugins/build/plugins) · [Codex hook review](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks) · [Devin CLI plugins](https://docs.devin.ai/cli/extensibility/plugins/overview) · [Claude Code plugins](https://code.claude.com/docs/en/plugins) · [Agent Skills specification](https://agentskills.io/specification)
