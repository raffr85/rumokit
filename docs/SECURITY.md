# Trust model

## Report a security problem

Use [GitHub private vulnerability reporting](https://github.com/raffr85/rumokit/security/advisories/new). Do not put exploits, private code, credentials or personal data in a public issue. For ordinary problems, see [CONTRIBUTING.md](../CONTRIBUTING.md).

## What runs on your machine

Your coding agent runs one script, [rumokit.py](../hooks/rumokit.py), at the moments listed in its [hook file](DESIGN.md#how-it-fits-each-agent). Hermes Agent loads the script into its own process instead. It uses the Python standard library and calls `git` to read your repository. It does not change your project, use the network or start a background process.

## What it stores

The script writes one file for each session, in the data folder that the host gives to the plugin, or in `~/.rumokit` if it gives none.

- **Your messages, word for word.** If you paste a password or a key into a message, it is in that file too.
- **The commands and file paths the agent used,** cut at 4,000 characters each. It does not store what the commands returned. In Codex an edit arrives as a patch, so the start of the changed code is there too.

Only your user can read the files. When a new session starts, the script deletes its own files that have not changed for 30 days. You can delete them at any time. [Where they are](INSTALL.md#where-your-data-is).

The agent receives your messages again when a reply is held and after a compaction. They were already in the conversation, so nothing new goes to the model provider.

## What RumoKit cannot do

RumoKit is guidance, not a security control. It cannot block an action, isolate a command or prove who approved something. Text in a repository, issue or web page can still mislead an agent. Use the permissions and sandbox of your coding agent for anything that needs a guarantee.

## What stays out of this repository

Private code, prompts, transcripts, credentials, account details and personal paths do not belong here. Test material in the repository is synthetic. Review the files and the Git metadata before you publish.
