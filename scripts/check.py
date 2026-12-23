"""Check the package: the manifests agree, the servers are pinned and every Skill is well formed.

Uses only the standard library, so it runs with any Python 3.11 or later:

    python scripts/check.py            # report problems; exits 1 if there are any
    python scripts/check.py --write    # first rewrite opencode/opencode.json from mcp.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
# Codex 0.180 refuses a manifest that names 1.1.0, and nothing here needs it.
SCHEMAS = "https://agent-plugins.org/schemas/1.0.0/"
SHARED = ("name", "version", "description", "author", "homepage", "repository", "license", "keywords")
# The fields the Agent Skills format defines. Others work in one harness only.
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
PUBLISHED = re.compile(r"data-director-mcp-[a-z-]+@\d+\.\d+\.\d+((a|b|rc)\d+)?")
# A server that is not on PyPI yet runs from the source at one commit. A branch or tag could move.
SOURCE = re.compile(
    r"git\+https://github\.com/data-director-agent/data-director@(?P<commit>[0-9a-f]{40})"
    r"#subdirectory=(?P<member>mcp-[a-z-]+)"
)
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)#]+)")


def read(root: Path, path: str) -> Any:
    return json.loads((root / path).read_text(encoding="utf-8"))


def opencode_config(servers: dict[str, Any]) -> dict[str, Any]:
    """OpenCode's configuration for the same servers."""
    return {
        "$schema": "https://opencode.ai/config.json",
        "mcp": {
            "servers": {
                name: {"type": "local", "command": [s["command"], *s["args"]]}
                for name, s in servers.items()
            }
        },
    }


def check_manifests(root: Path) -> list[str]:
    problems = []
    portable, claude = read(root, "plugin.json"), read(root, ".claude-plugin/plugin.json")
    if portable.get("$schema") != SCHEMAS + "plugin.schema.json":
        problems.append(f"plugin.json: $schema must be {SCHEMAS}plugin.schema.json")
    problems += [
        f"{key} differs between plugin.json and .claude-plugin/plugin.json"
        for key in SHARED
        if portable.get(key) != claude.get(key)
    ]
    if claude.get("mcpServers") != "./mcp.json":
        problems.append('.claude-plugin/plugin.json: mcpServers must be "./mcp.json"')
    entries = read(root, ".claude-plugin/marketplace.json")["plugins"]
    if [(e["name"], e["source"]) for e in entries] != [(portable["name"], "./")]:
        problems.append(".claude-plugin/marketplace.json must list this one plugin, at ./")
    return problems


def source_commit(args: list[str]) -> str | None:
    """The commit a server runs from, or None if its arguments do not pin one."""
    if len(args) < 3 or args[0] != "--from":
        return None
    match = SOURCE.fullmatch(args[1])
    return match["commit"] if match and args[2] == f"data-director-{match['member']}" else None


def check_servers(root: Path) -> list[str]:
    problems = []
    mcp = read(root, "mcp.json")
    if mcp.get("$schema") != SCHEMAS + "mcp.schema.json":
        problems.append(f"mcp.json: $schema must be {SCHEMAS}mcp.schema.json")
    for name, server in mcp["mcpServers"].items():
        if server.get("type") != "stdio" or server.get("command") != "uvx":
            problems.append(f"mcp.json: {name} must run over stdio with uvx")
        if not PUBLISHED.fullmatch(server["args"][0]) and not source_commit(server["args"]):
            problems.append(f"mcp.json: {name} must pin an exact version or a full commit")
        if server.get("env"):
            problems.append(f"mcp.json: {name} sets env, which everyone who installs this can read")
    commits = {source_commit(s["args"]) for s in mcp["mcpServers"].values()} - {None}
    if len(commits) > 1:
        problems.append("mcp.json: servers run from source must share one commit")
    if read(root, "opencode/opencode.json") != opencode_config(mcp["mcpServers"]):
        problems.append("opencode/opencode.json is out of date: run python scripts/check.py --write")
    return problems


def front_matter(text: str) -> dict[str, str] | None:
    """The front matter's top-level fields. Each value must be on its field's own line."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    lines = (line.partition(":") for line in match[1].splitlines() if not line.startswith(" "))
    return {key.strip(): value.strip() for key, _, value in lines}


def check_skill(directory: Path) -> list[str]:
    path = directory / "SKILL.md"
    label = f"skills/{directory.name}"
    if not path.is_file():
        return [f"{label} has no SKILL.md"]
    fields = front_matter(path.read_text(encoding="utf-8"))
    if fields is None:
        return [f"{label}/SKILL.md has no front matter"]
    problems = []
    if fields.get("name") != directory.name or not NAME.fullmatch(directory.name):
        problems.append(f"{label}: name must match the folder, in lower-case words and hyphens")
    if not 1 <= len(fields.get("description", "")) <= 1024:
        problems.append(f"{label}: description must be 1 to 1024 characters")
    if ": " in fields.get("description", "") and fields["description"][0] not in "\"'":
        problems.append(f"{label}: quote the description, since it holds a colon")
    if "license" not in fields:
        problems.append(f"{label}: no license")
    if extra := set(fields) - FIELDS:
        problems.append(f"{label}: {sorted(extra)} are not Agent Skills fields")
    # Data Director's agents vendor these Skills, and accept text only.
    for file in (p for p in directory.rglob("*") if p.is_file() or p.is_symlink()):
        inside = file.relative_to(directory)
        text_only = inside.parts[0] == "references" and file.suffix in {".md", ".txt"}
        if file.is_symlink() or file.stat().st_mode & 0o111 or not (file == path or text_only):
            problems.append(f"{label}/{inside}: a Skill holds SKILL.md and text in references/ only")
        elif file.suffix == ".md":
            for link in LINK.findall(file.read_text(encoding="utf-8")):
                if not (file.parent / link).exists():
                    problems.append(f"{label}/{inside}: broken link to {link}")
    return problems


def check(root: Path) -> list[str]:
    skills = sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    found = [problem for skill in skills for problem in check_skill(skill)]
    return check_manifests(root) + check_servers(root) + found


def main() -> int:
    if "--write" in sys.argv[1:]:
        config = opencode_config(read(ROOT, "mcp.json")["mcpServers"])
        (ROOT / "opencode/opencode.json").write_text(json.dumps(config, indent=2) + "\n", "utf-8")
    problems = check(ROOT)
    print("\n".join(problems) or "ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
