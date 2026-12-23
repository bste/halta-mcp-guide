"""
Refreshes tools.json and the Tools section of README.md from the live public server.

    python scripts/update-tools.py

It asks https://mcp.halta.camp/public for its tool list (tools/list: no sign-in, and it does not count as a data
call), writes tools.json and rewrites the part of README.md between the tools markers. Run it when the server's tools
change, then bump "version" in the plugin files (see "Maintaining this repository" in README.md).
"""
import json
import os
import re
import urllib.request

URL = "https://mcp.halta.camp/public"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- tools:start -->", "<!-- tools:end -->"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "halta-mcp-guide/1.0 (update-tools.py)",
}


def rpc(method, params=None, id_=None, session=None):
    body = {"jsonrpc": "2.0", "method": method}
    if params is not None:
        body["params"] = params
    if id_ is not None:
        body["id"] = id_
    headers = dict(HEADERS)
    if session:
        headers["Mcp-Session-Id"] = session
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read().decode("utf-8")
        sid = resp.headers.get("Mcp-Session-Id")
    if id_ is None or not raw.strip():
        return None, sid
    # The answer is JSON, or one server-sent event ("data: {...}").
    for line in raw.splitlines():
        if line.startswith("data:"):
            raw = line[5:].strip()
            break
    msg = json.loads(raw)
    if "error" in msg:
        raise SystemExit(f"{method}: {msg['error']}")
    return msg["result"], sid


def main():
    init, sid = rpc("initialize", {
        "protocolVersion": "2025-03-26", "capabilities": {},
        "clientInfo": {"name": "halta-mcp-guide", "version": "1.0"}}, 1)
    rpc("notifications/initialized", session=sid)
    result, _ = rpc("tools/list", {}, 2, sid)
    tools = [{
        "name": t["name"],
        "description": t.get("description", ""),
        "inputSchema": t.get("inputSchema", {}),
        "annotations": t.get("annotations", {}),
    } for t in result["tools"]]
    data = {"server": init.get("serverInfo", {}), "url": URL, "tools": tools}
    with open(os.path.join(ROOT, "tools.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    out = [START, "", "| Tool | What it does | Inputs |", "| --- | --- | --- |"]
    for t in tools:
        props = t["inputSchema"].get("properties", {})
        required = set(t["inputSchema"].get("required", []))
        inputs = ", ".join(f"`{n}`" + ("" if n in required else "?") for n in props)
        first = re.split(r"(?<=[.!?])\s", re.sub(r"\s+", " ", t["description"]).strip(), maxsplit=1)[0]
        out.append(f"| `{t['name']}` | {first.replace('|', chr(92) + '|')} | {inputs} |")
    out += ["", "`?` marks an optional input. The full descriptions and input rules are in [tools.json](tools.json).", "", END]

    path = os.path.join(ROOT, "README.md")
    with open(path, encoding="utf-8") as f:
        readme = f.read()
    start, end = readme.index(START), readme.index(END) + len(END)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(readme[:start] + "\n".join(out) + readme[end:])
    print(f"{len(tools)} tools from {URL}: " + ", ".join(t["name"] for t in tools))


if __name__ == "__main__":
    main()
