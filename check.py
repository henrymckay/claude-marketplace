"""Check the list: valid, under its own name, every plugin a merged commit with a new version that installs."""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

NAME = "henrymckay"
LIST = ".claude-plugin/marketplace.json"
ROOT = Path(__file__).resolve().parent
CLAUDE = os.environ.get("CLAUDE", "claude").split()
BASE = os.environ.get("BASE", "origin/main")
FULL_SHA = re.compile(r"[0-9a-f]{40}")


def claude(*args: str, config: str | None = None) -> str:
    env = {**os.environ, "CLAUDE_CONFIG_DIR": config} if config else None
    done = subprocess.run([*CLAUDE, *args], env=env, capture_output=True, text=True, check=False)
    if done.returncode:
        sys.exit(f"failed: claude {' '.join(args)}\n{done.stdout}{done.stderr}")
    return done.stdout


def git(*args: str, cwd: str | Path = ROOT) -> str | None:
    done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=False)
    return None if done.returncode else done.stdout


def is_pinned(source: object) -> bool:
    return isinstance(source, dict) and bool(FULL_SHA.fullmatch(source.get("sha", "")))


def commits(listed: dict) -> dict[str, str]:
    return {plugin["name"]: plugin["source"]["sha"] for plugin in listed["plugins"] if is_pinned(plugin["source"])}


def commit_fault(plugin: dict, before: str | None) -> str | None:
    """Say what is wrong with the commit an entry names, given the one the list named before."""
    source, name = plugin["source"], plugin["name"]
    url = source.get("url") or f"https://github.com/{source['repo']}.git"
    manifest = f"{source.get('path', '')}/.claude-plugin/plugin.json".lstrip("/")
    with tempfile.TemporaryDirectory() as clone:
        if git("clone", "--quiet", "--bare", "--filter=blob:none", url, clone) is None:
            return f"{name}: {url} cannot be cloned"
        if git("merge-base", "--is-ancestor", source["sha"], "HEAD", cwd=clone) is None:
            return f"{name}: {source['sha'][:12]} is not a commit of its repository's default branch"
        if before in (None, source["sha"]):
            return None
        old, new = (git("show", f"{sha}:{manifest}", cwd=clone) for sha in (before, source["sha"]))
        if old and new and json.loads(old).get("version") == json.loads(new).get("version"):
            return f"{name}: the commit changed and its `version` did not, so no install would update"
    return None


def main() -> None:
    claude("plugin", "validate", "--strict", str(ROOT))
    listed = json.loads((ROOT / LIST).read_text())
    if listed["name"] != NAME:
        sys.exit(f"the marketplace is named {listed['name']}, not {NAME}: every install would lose its plugins")
    unpinned = sorted(plugin["name"] for plugin in listed["plugins"] if not is_pinned(plugin["source"]))
    if unpinned:
        sys.exit(f"not pinned to a full commit: {', '.join(unpinned)}")
    base = git("show", f"{BASE}:{LIST}")
    before = commits(json.loads(base)) if base else {}
    faults = [fault for plugin in listed["plugins"] if (fault := commit_fault(plugin, before.get(plugin["name"])))]
    if faults:
        sys.exit("\n".join(faults))
    wanted = {f"{plugin['name']}@{NAME}" for plugin in listed["plugins"]}
    with tempfile.TemporaryDirectory() as config:
        claude("plugin", "marketplace", "add", str(ROOT), config=config)
        for plugin in sorted(wanted):
            claude("plugin", "install", plugin, config=config)
        installed = {plugin["id"] for plugin in json.loads(claude("plugin", "list", "--json", config=config))}
    if missing := sorted(wanted - installed):
        sys.exit(f"listed but not installed: {', '.join(missing)}")
    print(f"{len(wanted)} plugins install from {NAME}: {', '.join(sorted(wanted))}")


if __name__ == "__main__":
    main()
