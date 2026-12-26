"""Keep what the person said, and check the delivery against it before the agent stops.

One script serves every host. It reads one event from stdin and never blocks on its own failure:
message     store the person's message, word for word
tool        note which files the agent opened, and what it ran
compaction  give the person's words back
end         once per message, when there was real work, hold the reply for a check of the delivery

Hosts name these moments and their fields differently. shared() and reply() are the only places that know.
Everything stays in the plugin's data folder on this machine.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

TAG = "<RUMOKIT_CHECK>"
WORDS_LIMIT = 5200
MESSAGE_LIMIT = 700
REQUEST_LIMIT = 2600
WORK_CALLS = 5
KEEP_DAYS = 30
SEARCH_SECONDS = 3.0
PATCHED = re.compile(r"^\*\*\* (?:Add|Update) File: (.+)$", re.M)
# Argument names of the hosts' tools, in lower case and without underscores.
PLACES = ("filepath", "notebookpath", "path", "targetfile", "absolutepath")
COMMANDS = ("command", "commandline", "cmd", "input", "patch", "patchtext")
EDITORS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
BODIES = ("content", "newstring", "newsource", "edits", "replacement", "codecontent", "replacementcontent", "replacementchunks")
HEAVY = ("node_modules", ".venv", "venv", "__pycache__", ".next", "target", "vendor")
SKIP = re.compile(r"(^|/)(\.git|" + "|".join(map(re.escape, HEAVY)) + r")(/|$)|\.(lock|map|png|jpe?g|gif|pdf|zip|min\.js)$")
DATA = os.environ.get("PLUGIN_DATA") or os.environ.get("CLAUDE_PLUGIN_DATA") or Path.home() / ".rumokit"

CHECK = """Before you end this turn, read your reply as this person will. They saw none of your work, and they judge it by what they said above.

Write down for yourself the message they would most likely send back on each of these points, in their own words:

1. "You did not answer me" or "what is that?" Look at every part of their last message, and at each unusual term in your reply. Look at every step and every doubt you hand back to them: if their request covers the step, or you can settle the doubt by looking, it is yours.
2. "Why so complicated?" Name the simplest, fastest or cheapest way to get them this with what they already have. Look at what you added that they did not ask for.
3. "It is still wrong there" or "you forgot one." Name every place and every kind of thing the request covers, starting with any listed above and not only the ones you found: other screens, copies, environments, projects and regions, another service that uses the same word, what a normal listing leaves out, what depends on the change, and what runs on a timer or a deploy and would put the old state back.
4. "Are you sure?" Take each finding, cause, number and "done", and name what would show it wrong that you have not looked at.

Then deal with each message before you reply. Open the place it is about, as the person will see it, and look for that exact thing. A place you already looked at, a passing test, your plan and your memory do not count. Use the simpler way, or offer it first. Cut a finding you cannot show. The first sentences of the reply must answer what they just asked, in words they use.

Fix what fails and look again. This check gives you no new permission. Look, test and fix your own working copy freely. Publish, deploy, merge, write to a shared database or setting, send, pay, delete or roll back only if their words above asked for that action; otherwise leave it ready and say so in the reply. If only the person can settle something, ask it in the reply. Then send the whole final reply, because the person reads only the last message, and say in it what you could not check. Do not mention this check."""


def folder() -> Path:
    path = Path(DATA) / "sessions"
    path.mkdir(parents=True, exist_ok=True, mode=0o700)
    return path


def session_file(session: str) -> Path:
    return folder() / (re.sub(r"[^\w-]", "_", str(session)) + ".jsonl")


def append(path: Path, row: dict) -> None:
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        os.write(handle, (json.dumps(row) + "\n").encode())
    finally:
        os.close(handle)


def rows(path: Path) -> list:
    try:
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    except FileNotFoundError:
        return []


def git(where, *args) -> str:
    """What git prints, or nothing. A missing or slow git must not cost the person the check."""
    try:
        done = subprocess.run(["git", "-C", str(where), "-c", "core.quotePath=false", *args],
                              capture_output=True, encoding="utf-8", errors="replace", timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return done.stdout if done.returncode == 0 else ""


def short(text: str, limit: int) -> str:
    text = text.strip()
    return text if len(text) <= limit else f"{text[:limit * 2 // 3]} [...] {text[-limit // 3:]}"


def on_prompt(event: dict, path: Path) -> None:
    text = event["prompt"]
    if event["heard"] or TAG in text or re.match(r"\s*<(task-notification|system-reminder|command-|local-command)", text):
        return
    new = not path.exists()
    append(path, {"k": "user", "text": text, "time": time.time(),
                  "head": git(event["cwd"], "rev-parse", "HEAD").strip()})
    if new:
        forget_old(path.parent)


def forget_old(records: Path) -> None:
    for old in [*records.glob("*.jsonl"), *records.glob("*.owed")]:
        try:
            if time.time() - old.stat().st_mtime > KEEP_DAYS * 86400:
                old.unlink()
        except OSError:  # another session got there first
            pass


def on_tool(event: dict, path: Path) -> str:
    given = event["tool_input"]
    given = given if isinstance(given, dict) else {"command": str(given or "")}
    given = {re.sub(r"[^a-z]", "", key.lower()): value for key, value in given.items()}
    text = " ".join(str(given[key]) for key in PLACES + COMMANDS if given.get(key))
    target = next((str(given[key]) for key in PLACES if given.get(key)), "")
    edited = target and (event["tool"] in EDITORS or any(key in given for key in BODIES))
    paths = [target] if edited else PATCHED.findall(text)
    append(path, {"k": "tool", "text": text[:4000], "edited": [p.strip() for p in paths if p]})
    return owed_words(path)


def person_words(log: list) -> str:
    """Newest messages first in line for the space, printed oldest first."""
    said = [row["text"] for row in log if row["k"] == "user" and row["text"].strip()]
    if not said:
        return ""
    kept, room = [f"[{len(said)}, the current request] {short(said[-1], REQUEST_LIMIT)}"], WORDS_LIMIT
    room -= len(kept[0])
    for number in range(len(said) - 1, 0, -1):
        line = f"[{number}] {short(said[number - 1], MESSAGE_LIMIT)}"
        if len(line) > room:
            break
        kept.append(line)
        room -= len(line)
    return "\n".join(reversed(kept))


def current_turn(log: list) -> list:
    starts = [i for i, row in enumerate(log) if row["k"] == "user"]
    return log[starts[-1]:] if starts else []


def changed_files(root: Path, head: str, since: float) -> list:
    names = git(root, "diff", "--name-only", head or "HEAD").splitlines()
    names += git(root, "ls-files", "--others", "--exclude-standard").splitlines()
    fresh = []
    for name in dict.fromkeys(names):
        try:
            if (root / name).stat().st_mtime >= since - 1 and not SKIP.search(name):
                fresh.append(name)
        except OSError:
            pass
    return fresh


NAME = re.compile(r"[A-Za-z_][\w-]{4,}")
QUOTED = re.compile(r"[\"'`>]([^\"'`<>\n]{4,60})[\"'`<]")
DEFINES = re.compile(r"(?:def|class|function|const|let|var|func|fn|type|interface)\s+([A-Za-z_]\w{3,})")


def clues(diff: str) -> list:
    """Names and texts that another place may share with this change, most telling first."""
    old, new, names = set(), set(), []
    for line in diff.splitlines():
        if line.startswith("@@"):
            names += DEFINES.findall(line)
        elif line[:1] in "+-" and line[:3] not in ("+++", "---"):
            side = old if line[0] == "-" else new
            side.update(t.strip() for t in QUOTED.findall(line))
            side.update(NAME.findall(line))
            names += DEFINES.findall(line)
    gone = sorted(old - new, key=len, reverse=True)
    return [(t, True) for t in gone[:18]] + [(t, False) for t in dict.fromkeys(names) if t not in gone][:12]


def opened(name: str, changed: list, seen: str) -> bool:
    """A bare file name in a command counts, unless a changed file has the same name."""
    base = Path(name).name
    return name in seen or (base in seen and all(Path(other).name != base for other in changed))


def unopened_places(root: Path, head: str, changed: list, seen: str) -> list:
    """Files that share something with the change and that the agent never opened."""
    if not changed:
        return []
    diff = git(root, "diff", "-U0", head or "HEAD", "--", *changed[:40])[:200000]
    light = [f":(exclude,glob)**/{name}/**" for name in HEAVY]
    score, why, stop = {}, {}, time.monotonic() + SEARCH_SECONDS
    for text, gone in clues(diff):
        if time.monotonic() > stop:
            break
        hits = [h for h in git(root, "grep", "-lIF", "--untracked", "--no-exclude-standard", "-e", text, "--", ".", *light).splitlines()
                if not SKIP.search(h)]
        others = [h for h in hits if h not in changed and not opened(h, changed, seen)]
        if not others or len(hits) > 12:
            continue
        for hit in others:
            score[hit] = score.get(hit, 0) + (2 if gone else 1) / len(hits)
            why.setdefault(hit, []).append(("still has " if gone else "uses ") + f"`{text}`")
    best = sorted(score, key=score.get, reverse=True)[:8]
    return [f"- {name} ({', '.join(why[name][:2])})" for name in best]


def on_stop(event: dict, path: Path) -> str:
    log = rows(path)
    turn = current_turn(log)
    if event["held"] or event["cut"] or not turn or any(row["k"] == "check" for row in turn):
        return ""
    tools = [row for row in turn if row["k"] == "tool"]
    if not tools:  # Only talk. If a file changed, someone else did it.
        return ""
    edited = [name for row in tools for name in row["edited"]]
    cwd = Path(event["cwd"])
    home = git(cwd, "rev-parse", "--show-toplevel").strip()
    repos = {home} | {git((cwd / name).parent, "rev-parse", "--show-toplevel").strip() for name in edited}
    seen = "\n".join(row["text"] for row in log if row["k"] == "tool")
    changed, places = [], []
    for repo in sorted(repos - {""}):
        base = turn[0]["head"] if repo == home and turn[0]["head"] else "HEAD"
        names = changed_files(Path(repo), base, turn[0]["time"])
        changed += names
        places += unopened_places(Path(repo), base, names, seen)
    if not changed and not edited and len(tools) < WORK_CALLS:
        return ""
    append(path, {"k": "check"})
    parts = [TAG, "What the person said in this conversation, word for word:\n" + person_words(log)]
    if changed:
        parts.append("Changed since their last message: " + ", ".join(changed[:20]))
    if places:
        parts.append("Places you never opened that share something with the change:\n" + "\n".join(places[:8]))
    return "\n\n".join(parts + [CHECK, TAG.replace("<", "</")])


def words_again(path: Path) -> str:
    words = person_words(rows(path))
    return words and ("The conversation was summarized. These are the person's own messages, word for word. "
                      "Where the summary differs, these win.\n\n" + words)


def on_start(event: dict, path: Path) -> str:
    return words_again(path) if event["source"] == "compact" else ""


def on_compact(event: dict, path: Path) -> None:
    """This event cannot add context, so the words wait for the next tool result."""
    path.with_suffix(".owed").touch()


def owed_words(path: Path) -> str:
    try:
        path.with_suffix(".owed").unlink()
    except FileNotFoundError:
        return ""
    return words_again(path)


HANDLERS = {
    "UserPromptSubmit": on_prompt, "PostToolUse": on_tool, "SessionStart": on_start, "PostCompact": on_compact, "Stop": on_stop,
    "PreInvocation": on_prompt,  # Antigravity, before each model call. The first call of a message has number 0.
    "beforeSubmitPrompt": on_prompt, "postToolUse": on_tool, "preCompact": on_compact, "stop": on_stop,  # Cursor
}


def shared(event: dict) -> dict:
    """One set of field names for every host."""
    first = lambda *names: next((event[name] for name in names if event.get(name)), None)
    roots = first("workspacePaths", "workspace_roots") or [None]
    return {
        "name": first("hook_event_name", "hookEventName"),
        "session": first("session_id", "conversationId", "conversation_id") or "unknown",
        "cwd": first("cwd") or roots[0] or os.environ.get("DEVIN_PROJECT_DIR") or ".",
        "prompt": str(first("prompt", "lastUserInput") or ""),
        "heard": bool(first("invocationNum")),
        "tool": first("tool_name"),
        "tool_input": first("tool_input") or (first("toolCall") or {}).get("args"),
        "source": first("source"),
        "held": bool(first("stop_hook_active", "continuationActive", "loop_count")),
        "cut": first("status", "reason", "terminationReason") not in (None, "completed", "end_turn", "NO_TOOL_CALL"),
    }


def reply(event: dict, name: str, text: str) -> dict:
    """The host's own words for "keep working on this" and "read this"."""
    if name in ("Stop", "stop"):
        if "conversationId" in event:
            return {"decision": "continue", "reason": text}
        if "conversation_id" in event:
            return {"followup_message": text}
        return {"decision": "block", "reason": text}
    if "conversation_id" in event:
        return {"additional_context": text}
    return {"hookSpecificOutput": {"hookEventName": name, "additionalContext": text}}


def handle(event: dict):
    """The host's answer to one event, or None."""
    known = shared(event)
    handler = HANDLERS.get(known["name"])
    helper = event.get("rootConversationId") not in (None, event.get("conversationId"))  # an Antigravity subagent
    text = handler(known, session_file(known["session"])) if handler and not helper else ""
    return reply(event, known["name"], text) if text else None


def main() -> None:
    event = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
    answer = handle(event)
    if answer or "conversationId" in event:  # Antigravity expects an object every time
        print(json.dumps(answer or {}))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # a broken check must never stop the person's work
        if os.environ.get("RUMOKIT_DEBUG"):
            raise
        print(f"RumoKit: {type(error).__name__}", file=sys.stderr)
