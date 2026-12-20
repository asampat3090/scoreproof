"""Fail unless every place that names the Claude plugin's scoreproof
version agrees: plugin.json, the uvx command in .mcp.json, and
plugin/pyproject.toml (its own version and its dependency pin).
`uv lock --check` then confirms uv.lock matches that pin."""

import json
import re
import sys
import tomllib
from pathlib import Path

plugin = Path(__file__).resolve().parents[2] / "plugin"
manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_text())
servers = json.loads((plugin / ".mcp.json").read_text())["mcpServers"]
project = tomllib.loads((plugin / "pyproject.toml").read_text())["project"]


def pin(text: str) -> str:
    found = re.search(r"scoreproof==([\w.]+)", text)
    return found.group(1) if found else "(no scoreproof== pin)"


versions = {
    "plugin.json version": manifest["version"],
    ".mcp.json uvx pin": pin(" ".join(a for s in servers.values() for a in s["args"])),
    "pyproject.toml version": project["version"],
    "pyproject.toml dependency pin": pin(" ".join(project["dependencies"])),
}
for where, version in versions.items():
    print(f"{where}: {version}")
if len(set(versions.values())) != 1:
    sys.exit("The plugin's scoreproof versions disagree; bump them together.")
