"""Check the list: it is valid, every entry names one commit, and every plugin installs."""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLAUDE = os.environ.get("CLAUDE", "claude").split()
FULL_SHA = re.compile(r"[0-9a-f]{40}")


def claude(*args: str, config: str | None = None) -> str:
    env = {**os.environ, "CLAUDE_CONFIG_DIR": config} if config else None
    done = subprocess.run([*CLAUDE, *args], env=env, capture_output=True, text=True, check=False)
    if done.returncode:
        sys.exit(f"failed: claude {' '.join(args)}\n{done.stdout}{done.stderr}")
    return done.stdout


def is_pinned(source: object) -> bool:
    return isinstance(source, dict) and bool(FULL_SHA.fullmatch(source.get("sha", "")))


def main() -> None:
    claude("plugin", "validate", "--strict", str(ROOT))
    listed = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    wanted = {f"{plugin['name']}@{listed['name']}" for plugin in listed["plugins"]}
    unpinned = sorted(plugin["name"] for plugin in listed["plugins"] if not is_pinned(plugin["source"]))
    if unpinned:
        sys.exit(f"not pinned to a full commit: {', '.join(unpinned)}")
    with tempfile.TemporaryDirectory() as config:
        claude("plugin", "marketplace", "add", str(ROOT), config=config)
        for plugin in sorted(wanted):
            claude("plugin", "install", plugin, config=config)
        installed = {plugin["id"] for plugin in json.loads(claude("plugin", "list", "--json", config=config))}
    if missing := sorted(wanted - installed):
        sys.exit(f"listed but not installed: {', '.join(missing)}")
    print(f"{len(wanted)} plugins install from {listed['name']}: {', '.join(sorted(wanted))}")


if __name__ == "__main__":
    main()
