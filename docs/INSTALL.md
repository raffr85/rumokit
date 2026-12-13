# Install RumoKit v2.3.0

**Full** is the standard installation. It includes Direct.1, all [33 specialists](DESIGN.md#catalog) and one startup hook. **Core** is an optional download with the same hook and Direct.1 alone. Choose one per profile.

[Updating from v2.2.1 or the beta?](#update) Keep only one copy active. RumoKit uses the permissions of your coding agent. Review the [hook](../hooks/session-start) and [trust model](SECURITY.md) before enabling it. The hook requires Bash.

## Codex

For a new installation from GitHub, run

```sh
codex plugin marketplace add raffr85/rumokit
codex plugin add rumokit@rumokit
codex plugin list --marketplace rumokit
```

To pin the catalog, use `codex plugin marketplace add raffr85/rumokit --ref v2.3.0` for the first command. For an unpacked [download](#downloads), use `codex plugin marketplace add /absolute/path/to/plugin` instead. Keep the directory in place.

Open `/hooks` in Codex CLI to review and trust the RumoKit `SessionStart` hook. Start a fresh task. The legacy `rumokit-codex` adapter is only for 1.0.0. Do not install it alongside RumoKit.

## Devin CLI

```sh
devin plugins install --local raffr85/rumokit
devin plugins info rumokit
```

Review the trust request, then start a fresh session. The `--local` option applies to the current user across projects on this machine. For a local package, substitute its absolute directory for `raffr85/rumokit` and keep that directory in place.

## Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add raffr85/rumokit
/plugin install rumokit@rumokit
```

Follow the trust prompts, start a new session and check `/plugin`. To load an unpacked package for one session, use `claude --plugin-dir /absolute/path/to/plugin` in a profile without another active RumoKit copy.

## Update

If you tried the beta, check which profile and marketplace supplied it. A separate beta profile can stay separate. In your normal profile, disable any parallel `rumokit@rumokit-beta` entry. Both versions expose the same skill names. If you pinned a catalog to the beta tag or a local beta folder, switch that source to the stable release before reinstalling. Do not register a second copy under a different catalog name.

**Codex.** For the standard GitHub marketplace tracking the default branch, run

```sh
codex plugin marketplace upgrade rumokit
codex plugin add rumokit@rumokit
codex plugin list --marketplace rumokit
```

For a local catalog, update the source directory first and run the last two commands. For a pinned source you want to replace, remove the old plugin and its dedicated marketplace using the commands below, then install from the new source. Review the updated hook and start a fresh task. Previously loaded instructions can persist in an open chat.

**Devin CLI.** Use `devin plugins update rumokit` for a GitHub installation. For linked local folders, update the source files. Review changes and start a new session.

**Claude Code.** Run `claude plugin marketplace update rumokit` and `claude plugin update rumokit@rumokit` for a GitHub installation. Review changes and start a new session.

## Downloads

[Full ZIP](https://github.com/raffr85/rumokit/releases/download/v2.3.0/rumokit-2.3.0-full.zip) · [Core ZIP](https://github.com/raffr85/rumokit/releases/download/v2.3.0/rumokit-2.3.0-core.zip) · [SHA-256 checksums](https://github.com/raffr85/rumokit/releases/download/v2.3.0/SHA256SUMS)

Use a new directory. This example downloads Full. Set `variant=core` for a single skill.

```sh
variant=full
directory="$HOME/.local/share/rumokit/v2.3.0/$variant"
(
  set -e
  mkdir -p "$directory"
  cd "$directory"
  url=https://github.com/raffr85/rumokit/releases/download/v2.3.0
  file="rumokit-2.3.0-$variant.zip"
  curl -fLsS "$url/$file" -o "$file"
  curl -fLsS "$url/SHA256SUMS" -o SHA256SUMS
  grep -F "  $file" SHA256SUMS | shasum -a 256 -c -
  unzip -q "$file" -d plugin
)
```

After the checksum reads `OK` and extraction succeeds, use `"$directory/plugin"` as the local package directory. Preserve hidden directories and executable permissions.

From a clean checkout of `v2.3.0`, Python 3.10+ can also build a new plugin directory. Run `python3 tools/build.py ../rumokit-full --specialists` for Full or `python3 tools/build.py ../rumokit-core` for Core.

## Other clients

Use the client's Agent Skills loader for `skills/use-rumokit/`. Full includes the other skill directories. Keep their relative paths and supporting resources together. Skills-only clients may require explicit selection of `use-rumokit`.

## Check activation

Expect one RumoKit skill in Core or 34 in Full, with a single RumoKit startup hook in a compatible host. The hook supplies [Direct](../skills/use-rumokit/SKILL.md) inside `<RUMOKIT_BOOTSTRAP>`. Check the hook log or new session context when available. A catalog listing only confirms discovery. If you see duplicate skill names, check the installed sources and enable only one copy.

## Uninstall

For the dedicated Codex marketplace named `rumokit`, run

```sh
codex plugin remove rumokit@rumokit
codex plugin marketplace remove rumokit
```

For Devin's machine-local installation, run `devin plugins remove --local rumokit`. For Claude Code, use the Installed tab in `/plugin`. Start a new session after removal.

[Codex plugins](https://learn.chatgpt.com/docs/plugins) · [Codex hook review](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks) · [Devin CLI plugins](https://docs.devin.ai/cli/extensibility/plugins/overview) · [Claude Code plugins](https://code.claude.com/docs/en/plugins) · [Agent Skills specification](https://agentskills.io/specification)
