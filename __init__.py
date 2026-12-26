"""Hermes Agent loads this file. It passes Hermes events to the same program that the other hosts run."""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("rumokit_check", Path(__file__).resolve().parent / "hooks" / "rumokit.py")
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)
check.DATA = Path.home() / ".rumokit"  # Hermes gives no folder. A variable in its environment belongs to another agent.


def _folder() -> str:
    try:
        from agent.runtime_cwd import resolve_agent_cwd
        return str(resolve_agent_cwd())
    except Exception:
        return "."


def _send(name: str, session_id: str, **fields):
    return check.handle({"hook_event_name": name, "session_id": session_id, "cwd": _folder(), **fields})


def _message(session_id="", user_message="", platform="", **_):
    if platform == "subagent":
        return None
    _send("UserPromptSubmit", session_id, prompt=user_message if isinstance(user_message, str) else str(user_message))
    words = check.owed_words(check.session_file(session_id))
    return {"context": words} if words else None


def _tool(session_id="", args=None, result="", **_):
    answer = _send("PostToolUse", session_id, tool_input=args)
    return answer and f"{result}\n\n{answer['hookSpecificOutput']['additionalContext']}"


def _compaction(session_id="", old_session_id="", kind="", **_):
    if kind == "prune_tool_results":
        return
    before = check.session_file(old_session_id)
    if old_session_id and before.exists():  # Hermes may go on under a new session id.
        before.replace(check.session_file(session_id))
    _send("PostCompact", session_id)


def _end(session_id="", platform="", attempt=0, **_):
    return None if platform == "subagent" else _send("Stop", session_id, stop_hook_active=attempt > 0)


def register(ctx):
    for name, hook in (("pre_llm_call", _message), ("transform_tool_result", _tool), ("post_compaction", _compaction), ("pre_verify", _end)):
        ctx.register_hook(name, hook)
