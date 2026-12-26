# Contribute to RumoKit

Contributions are welcome. RumoKit is maintained by Rafael Affonso.
Submit changes under the project's [MIT license](LICENSE), and preserve any
required copyright and license notices for material you contribute.

## Report a problem

Open an [issue](https://github.com/raffr85/rumokit/issues) on the official repository. Include:

- RumoKit version, coding agent and its version, model, and reasoning setting when known.
- The outcome you requested and the behavior you observed.
- A small, sanitized example that reproduces the problem.
- Which other workflow plugins were active.
- Whether the reply was held, and what the agent did after that.

Remove private code, credentials, internal URLs, account details, and personal
data. Do not upload a complete agent transcript without reviewing it first.
For a security-sensitive report, see [reporting security concerns](docs/SECURITY.md#report-a-security-problem).

## Propose a change

Explain the concrete failure the change addresses and why the current check
misses it. Before you propose new text, read
[what it needs](docs/METHOD.md#before-you-change-the-check).

Keep instructions independent of vendor tool names, model identifiers and
subscription plans.
Do not widen what the user authorized.

Prefer a focused change over a broad rewrite. Do not weaken the requested
outcome to make a test pass. Include the observed benefit, regressions checked,
and remaining uncertainty. See [the maintenance method](docs/METHOD.md).

## Check your change

From the repository root, run this command with Python 3.9 or later.

```sh
python3 -B -m unittest discover -s tests -v
```

These tests run the hooks the way a host does and check the package. They do not
prove that an agent follows the text. If you changed what the agent should do, try a real task
in that coding agent and compare the result with the request. If you changed a
hook, start a real session and check that the reply is held.

To add or fix an agent, first record the events that the real program sends. Put
their shape in `tests/test_hosts.py`, and keep every difference inside `shared()`
and `reply()` in `hooks/rumokit.py`. In the documents, say what you ran and what
you did not.

When you compare versions, report quality, time, and input and output tokens
separately. Keep the failures and say what differed between the runs. Do not
claim a general improvement from one successful run.
