#!/usr/bin/env python3
"""Appelle un outil du serveur MCP Bitcube Widget Studio sans passer par le client MCP.

  studio.py check  design.widget.json
  studio.py render design.widget.json [--args '{"dock":"light","seconds":15}'] [--png out.png]
  studio.py export design.widget.json [--dir dossier]   # télécharge aussi le .bcw
  studio.py reference <design_file|language|drawing|abi|examples>
  studio.py example <id>
"""
import argparse, base64, json, pathlib, re, sys, urllib.request

URL = "https://studio.powermining.io/mcp"

def call(tool, arguments):
    req = urllib.request.Request(URL, method="POST", headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "User-Agent": "curl/8"}, data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
        "params": {"name": tool, "arguments": arguments}}).encode())
    res = json.load(urllib.request.urlopen(req, timeout=60))
    if "error" in res:
        sys.exit(f"Erreur MCP : {res['error']}")
    return res["result"]["content"]

p = argparse.ArgumentParser()
p.add_argument("tool", choices=["check", "render", "export", "reference", "example"])
p.add_argument("target", help="fichier .widget.json, ou sujet de reference, ou id d'exemple")
p.add_argument("--args", default="{}", help="arguments JSON supplémentaires (render)")
p.add_argument("--png", default="render.png")
p.add_argument("--dir", default=".")
a = p.parse_args()

if a.tool == "reference":
    arguments = {"topic": a.target}
elif a.tool == "example":
    arguments = {"id": a.target}
else:
    arguments = {"design": json.load(open(a.target)), **json.loads(a.args)}

for c in call(a.tool, arguments):
    if c.get("type") == "image":
        pathlib.Path(a.png).write_bytes(base64.b64decode(c["data"]))
        print("image ->", a.png)
        continue
    text = c.get("text", "")
    print(text)
    if a.tool == "export":  # les liens expirent en 24 h : on rapatrie le paquet tout de suite
        for link in re.findall(r"https://\S+\.bcw", text):
            out = pathlib.Path(a.dir) / link.rsplit("/", 1)[1]
            out.write_bytes(urllib.request.urlopen(urllib.request.Request(link, headers={"User-Agent": "curl/8"}), timeout=60).read())
            print("paquet ->", out)
