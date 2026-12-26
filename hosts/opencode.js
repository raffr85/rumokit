// OpenCode loads this file. It passes OpenCode events to the same program that the other hosts run.
import { spawn } from "node:child_process"
import { homedir } from "node:os"
import { join } from "node:path"
import { fileURLToPath } from "node:url"

const PROGRAM = fileURLToPath(new URL("../hooks/rumokit.py", import.meta.url))
const PYTHON = process.platform === "win32" ? "python" : "python3"
// OpenCode gives no data folder. A variable in its environment belongs to another agent.
const env = { ...process.env, PLUGIN_DATA: join(homedir(), ".rumokit") }

function send(event) {
  return new Promise((resolve) => {
    const child = spawn(PYTHON, ["-I", "-S", PROGRAM], { env, stdio: ["pipe", "pipe", "ignore"], timeout: 20000 })
    let out = ""
    child.stdout.on("data", (part) => (out += part))
    child.stdin.on("error", () => {})
    child.on("error", () => resolve(null))
    child.on("close", () => {
      try {
        resolve(JSON.parse(out))
      } catch {
        resolve(null)
      }
    })
    child.stdin.end(JSON.stringify(event))
  })
}

export const RumoKit = async ({ client, directory }) => {
  const parents = new Map()
  // How the person asked, until the turn fails or they interrupt it. The check must stay in the same mode and model.
  const asked = new Map()
  // A subagent has its own session. The check is for the person's session only.
  const isPersons = async (id) => {
    if (!parents.has(id)) {
      const found = await client.session.get({ path: { id } }).catch(() => null)
      if (!found?.data) return true
      parents.set(id, found.data.parentID)
    }
    return !parents.get(id)
  }
  const tell = (name, id, fields) => send({ hook_event_name: name, session_id: id, cwd: directory, ...fields })

  return {
    "chat.message": async ({ sessionID, variant }, { message, parts }) => {
      asked.set(sessionID, { agent: message.agent, model: message.model, variant })
      const prompt = parts.filter((part) => part.type === "text" && !part.synthetic).map((part) => part.text).join("\n")
      if (prompt && (await isPersons(sessionID))) await tell("UserPromptSubmit", sessionID, { prompt })
    },
    "tool.execute.after": async ({ sessionID, args }, output) => {
      const answer = await tell("PostToolUse", sessionID, { tool_input: args })
      const words = answer?.hookSpecificOutput?.additionalContext
      if (words && typeof output?.output === "string") output.output += `\n\n${words}`
    },
    event: async ({ event }) => {
      const id = event.properties?.sessionID
      if (event.type === "session.compacted") await tell("PostCompact", id)
      if (event.type === "session.error") asked.delete(id)
      if (event.type !== "session.idle" || !asked.has(id) || !(await isPersons(id))) return
      const answer = await tell("Stop", id)
      if (!answer?.reason) return
      const parts = [{ type: "text", text: answer.reason, synthetic: true }]
      await client.session.promptAsync({ path: { id }, body: { ...asked.get(id), parts } })
    },
  }
}
