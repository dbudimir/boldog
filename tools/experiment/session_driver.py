#!/usr/bin/env python3
"""Experiment 2 control arm: an API-driven in-session agent.

Simulates the control condition — ONE model (default Sonnet 5.5)
in ONE accumulating session — over the OpenRouter API. The full
message history is resent every step, exactly like a real coding
session, and every step's usage/cost is logged. The agent gets a
small Claude-Code-like toolset confined to a working directory.

Usage:
  session_driver.py --workdir DIR --script BRIEF.md \
      [--model anthropic/claude-sonnet-5.5] \
      [--max-steps-per-turn 80] [--max-total-steps 250] \
      [--spend-cap 10.0] [--log RUN.jsonl]

The brief is a markdown file with '## Turn N' sections; each
section's body is fed as one user turn, in order.

Credentials: OPENROUTER_API_KEY from the environment (the caller
resolves it through the connector, as with tools/boldog).
"""
import argparse, json, os, re, subprocess, sys, time
import urllib.request, urllib.error

API = "https://openrouter.ai/api/v1/chat/completions"

SYSTEM = (
    "You are a coding agent working in a project directory. Use the "
    "tools to complete the user's requests: read and write files, "
    "run commands in the project directory. Work until the request "
    "is done, then reply with a brief summary. Do not ask the user "
    "questions; make reasonable choices and note them."
)

TOOLS = [
    {"type": "function", "function": {"name": "read_file",
        "description": "Read a file in the project directory.",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string"}}, "required": ["path"]}}},
    {"type": "function", "function": {"name": "write_file",
        "description": "Write a file (full contents), creating directories as needed.",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string"}, "content": {"type": "string"}},
            "required": ["path", "content"]}}},
    {"type": "function", "function": {"name": "edit_file",
        "description": "Replace an exact text fragment in a file.",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string"}, "old": {"type": "string"},
            "new": {"type": "string"}}, "required": ["path", "old", "new"]}}},
    {"type": "function", "function": {"name": "list_dir",
        "description": "List a directory in the project (default: root).",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string"}}}}},
    {"type": "function", "function": {"name": "grep",
        "description": "Search file contents for a regex pattern.",
        "parameters": {"type": "object", "properties": {
            "pattern": {"type": "string"}, "path": {"type": "string"}},
            "required": ["pattern"]}}},
    {"type": "function", "function": {"name": "run_command",
        "description": "Run a shell command in the project directory (120s timeout). Returns exit code and output tail.",
        "parameters": {"type": "object", "properties": {
            "command": {"type": "string"}}, "required": ["command"]}}},
]


def confine(workdir, path):
    p = os.path.normpath(os.path.join(workdir, path or "."))
    if not (p == workdir or p.startswith(workdir + os.sep)):
        raise ValueError(f"path escapes workdir: {path}")
    return p


def run_tool(workdir, name, args):
    try:
        if name == "read_file":
            with open(confine(workdir, args["path"]), encoding="utf-8", errors="replace") as f:
                return f.read()[:60000]
        if name == "write_file":
            p = confine(workdir, args["path"])
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f:
                f.write(args["content"])
            return f"wrote {args['path']} ({len(args['content'])} chars)"
        if name == "edit_file":
            p = confine(workdir, args["path"])
            text = open(p, encoding="utf-8").read()
            if args["old"] not in text:
                return "ERROR: old text not found in file"
            open(p, "w", encoding="utf-8").write(text.replace(args["old"], args["new"], 1))
            return f"edited {args['path']}"
        if name == "list_dir":
            p = confine(workdir, args.get("path", "."))
            out = []
            for root, dirs, files in os.walk(p):
                depth = root[len(workdir):].count(os.sep)
                if depth > 3:
                    dirs[:] = []
                    continue
                for fn in files:
                    out.append(os.path.relpath(os.path.join(root, fn), workdir))
            return "\n".join(sorted(out)[:400]) or "(empty)"
        if name == "grep":
            r = subprocess.run(["grep", "-rn", "--", args["pattern"],
                                confine(workdir, args.get("path", "."))],
                               capture_output=True, text=True, timeout=30)
            return (r.stdout or "(no matches)")[:20000]
        if name == "run_command":
            r = subprocess.run(["bash", "-lc", args["command"]], cwd=workdir,
                               capture_output=True, text=True, timeout=120)
            return f"exit {r.returncode}\n{(r.stdout + r.stderr)[-8000:]}"
        return f"ERROR: unknown tool {name}"
    except Exception as e:
        return f"ERROR: {type(e).__name__}: {e}"


def call_api(key, model, messages):
    body = json.dumps({"model": model, "messages": messages,
                       "tools": TOOLS, "usage": {"include": True}}).encode()
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(API, data=body, headers={
                "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=300) as resp:
                return json.load(resp)
        except Exception as e:  # the proxy drops chunked responses; retry the call
            last = e
            time.sleep(3 * (attempt + 1) ** 2)
    raise last


def parse_script(path):
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"^## Turn \d+\s*$", text, flags=re.M)
    return [p.strip() for p in parts[1:] if p.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--script", required=True)
    ap.add_argument("--model", default="anthropic/claude-sonnet-5.5")
    ap.add_argument("--max-steps-per-turn", type=int, default=80)
    ap.add_argument("--max-total-steps", type=int, default=250)
    ap.add_argument("--spend-cap", type=float, default=10.0)
    ap.add_argument("--log", required=True)
    a = ap.parse_args()

    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        print("OPENROUTER_API_KEY not set", file=sys.stderr)
        return 2
    workdir = os.path.abspath(a.workdir)
    os.makedirs(workdir, exist_ok=True)
    turns = parse_script(a.script)
    messages = [{"role": "system", "content": SYSTEM}]
    log = open(a.log, "a", encoding="utf-8")
    total_cost, total_steps, t0 = 0.0, 0, time.time()

    def emit(rec):
        log.write(json.dumps(rec) + "\n")
        log.flush()

    def save_history():
        with open(a.log + ".history.json", "w", encoding="utf-8") as f:
            json.dump(messages, f)

    emit({"event": "start", "model": a.model, "turns": len(turns), "workdir": workdir})
    for ti, turn_text in enumerate(turns, 1):
        messages.append({"role": "user", "content": turn_text})
        emit({"event": "user_turn", "turn": ti, "chars": len(turn_text)})
        for step in range(a.max_steps_per_turn):
            if total_steps >= a.max_total_steps or total_cost >= a.spend_cap:
                emit({"event": "cap_hit", "total_cost": total_cost, "total_steps": total_steps})
                emit({"event": "end", "total_cost": total_cost, "total_steps": total_steps,
                      "wall_s": round(time.time() - t0)})
                print(f"CAP HIT cost=${total_cost:.4f} steps={total_steps}")
                return 0
            resp = call_api(key, a.model, messages)
            usage = resp.get("usage") or {}
            cost = usage.get("cost") or 0.0
            total_cost += cost
            total_steps += 1
            msg = resp["choices"][0]["message"]
            messages.append(msg)
            tool_calls = msg.get("tool_calls") or []
            emit({"event": "step", "turn": ti, "step": total_steps,
                  "in": usage.get("prompt_tokens"), "out": usage.get("completion_tokens"),
                  "cost": cost, "tools": [tc["function"]["name"] for tc in tool_calls]})
            if not tool_calls:
                break
            for tc in tool_calls:
                fn = tc["function"]
                try:
                    args = json.loads(fn.get("arguments") or "{}")
                except Exception:
                    args = {}
                result = run_tool(workdir, fn["name"], args)
                messages.append({"role": "tool", "tool_call_id": tc["id"],
                                 "content": result[:60000]})
        else:
            emit({"event": "turn_step_cap", "turn": ti})
        save_history()
    emit({"event": "end", "total_cost": total_cost, "total_steps": total_steps,
          "wall_s": round(time.time() - t0)})
    save_history()
    print(f"DONE cost=${total_cost:.4f} steps={total_steps} wall={round(time.time()-t0)}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
