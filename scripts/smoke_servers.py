"""Start every server in mcp.json as a harness would and check that each lists its tools."""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
servers = json.loads((HERE.parent / "mcp.json").read_text(encoding="utf-8"))["mcpServers"]
smoke = [sys.executable, str(HERE / "smoke_mcp_stdio.py"), "--"]
runs = [subprocess.run([*smoke, s["command"], *s["args"]], check=False) for s in servers.values()]
sys.exit(any(run.returncode for run in runs))
