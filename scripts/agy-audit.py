#!/usr/bin/env python3
"""agy-audit: Validate Antigravity customizations in any repository or ~/.gemini/config.

Checks:
  1. Rule size budgets (AGENTS.md and GEMINI.md strictly < 24,000 bytes).
  2. Valid JSON for all .agents/**/*.json files (hooks.json, skills.json, plugins.json, plugin.json, mcp_config.json).
  3. Valid YAML frontmatter (name + description) for all SKILL.md files (native, linked via skills.json, and plugin skills).
  4. Smoke-tests every hook in hooks.json against synthetic Antigravity camelCase stdin payloads,
     verifying exit code 0 and strict protojson stdout keys.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

MAX_RULE_BYTES = 24_000
PRE_KEYS = {"decision", "reason", "permissionOverrides", "overwrite"}
POST_KEYS = {"overwriteResult"}
STOP_KEYS = {"decision", "reason"}


def run_hook(cmd: str, cwd: Path, payload: dict) -> tuple[int, dict, str]:
    proc = subprocess.run(
        ["sh", "-c", cmd],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        cwd=str(cwd),
        timeout=15,
    )
    try:
        out = json.loads(proc.stdout) if proc.stdout.strip() else {}
    except json.JSONDecodeError as exc:
        return proc.returncode, {"_parse_error": str(exc), "_raw": proc.stdout}, proc.stderr
    return proc.returncode, out, proc.stderr


def check_skill_frontmatter(skill_md: Path, errors: list[str], root: Path) -> None:
    text = skill_md.read_text(errors="ignore")
    if not text.startswith("---") or "name:" not in text[:500] or "description:" not in text[:1000]:
        errors.append(f"Invalid SKILL.md frontmatter: {skill_md.relative_to(root)}")


def audit_target(target: Path, *, is_global: bool = False) -> list[str]:
    errors: list[str] = []
    agents_dir = target if is_global else target / ".agents"

    # 1. Rule sizes
    rule_files = ("GEMINI.md",) if is_global else ("AGENTS.md", "GEMINI.md")
    for rf in rule_files:
        fp = target / rf
        if fp.exists():
            sz = fp.stat().st_size
            if sz >= MAX_RULE_BYTES:
                errors.append(f"{rf} exceeds {MAX_RULE_BYTES} bytes ({sz} bytes)")
        elif not is_global:
            errors.append(f"Missing required rule file: {rf}")

    if not agents_dir.is_dir():
        errors.append(f"Missing customization directory: {agents_dir}")
        return errors

    # 2. JSON files
    for jf in sorted(agents_dir.rglob("*.json")):
        try:
            json.loads(jf.read_text())
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {jf.relative_to(target)}: {exc}")

    # 3. Skills (native, linked via skills.json, and plugin skills)
    for sk in sorted(agents_dir.glob("skills/*/SKILL.md")):
        check_skill_frontmatter(sk, errors, target)

    sj = agents_dir / "skills.json"
    if sj.exists():
        try:
            sdata = json.loads(sj.read_text())
            for entry in sdata.get("entries", []):
                ep = (target / entry["path"]).resolve()
                if not ep.is_dir():
                    errors.append(f"skills.json entry directory not found: {entry['path']}")
                else:
                    for sk in sorted(ep.glob("*/SKILL.md")):
                        check_skill_frontmatter(sk, errors, target)
        except (json.JSONDecodeError, KeyError, TypeError) as exc:
            errors.append(f"Invalid skills.json structure: {exc}")

    for pj in sorted(agents_dir.glob("plugins/*/plugin.json")):
        for sk in sorted(pj.parent.glob("skills/*/SKILL.md")):
            check_skill_frontmatter(sk, errors, target)

    # 4. Hooks smoke tests
    hj = agents_dir / "hooks.json"
    if hj.exists():
        try:
            hdata = json.loads(hj.read_text())
        except json.JSONDecodeError:
            return errors
        for hname, hspec in hdata.items():
            if not isinstance(hspec, dict) or hspec.get("enabled") is False:
                continue
            for grp in hspec.get("PreToolUse", []):
                for h in grp.get("hooks", []):
                    cmd = h["command"]
                    rc, out, err = run_hook(
                        cmd,
                        agents_dir,
                        {
                            "conversationId": "audit-1",
                            "cwd": str(target),
                            "hookEventName": "PreToolUse",
                            "toolCall": {
                                "id": "t1",
                                "name": "write_file",
                                "args": {"Path": str(target / "src/sample.py"), "Content": "ok"},
                            },
                        },
                    )
                    if rc != 0 or out.get("decision") != "allow" or not set(out.keys()) <= PRE_KEYS:
                        errors.append(f"Hook {hname} PreToolUse(allow) failed: rc={rc} out={out} err={err}")
                    rc, out, err = run_hook(
                        cmd,
                        agents_dir,
                        {
                            "conversationId": "audit-1",
                            "cwd": str(target),
                            "hookEventName": "PreToolUse",
                            "toolCall": {
                                "id": "t2",
                                "name": "write_file",
                                "args": {"Path": str(target / ".env"), "Content": "SECRET=1"},
                            },
                        },
                    )
                    if rc != 0 or out.get("decision") != "deny" or not set(out.keys()) <= PRE_KEYS:
                        errors.append(f"Hook {hname} PreToolUse(deny .env) failed: rc={rc} out={out} err={err}")

            for grp in hspec.get("PostToolUse", []):
                for h in grp.get("hooks", []):
                    rc, out, err = run_hook(
                        h["command"],
                        agents_dir,
                        {
                            "conversationId": "audit-1",
                            "cwd": str(target),
                            "hookEventName": "PostToolUse",
                            "toolCall": {
                                "id": "t3",
                                "name": "write_file",
                                "args": {"Path": str(target / "README.md")},
                            },
                        },
                    )
                    if rc != 0 or not set(out.keys()) <= POST_KEYS:
                        errors.append(f"Hook {hname} PostToolUse failed: rc={rc} out={out} err={err}")

            for h in hspec.get("Stop", []):
                rc, out, err = run_hook(
                    h["command"],
                    agents_dir,
                    {
                        "conversationId": "audit-1",
                        "cwd": str(target),
                        "hookEventName": "Stop",
                        "continuationActive": True,
                        "terminationReason": "NO_TOOL_CALL",
                    },
                )
                if rc != 0 or out.get("decision") != "allow" or not set(out.keys()) <= STOP_KEYS:
                    errors.append(f"Hook {hname} Stop failed: rc={rc} out={out} err={err}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Antigravity customizations.")
    parser.add_argument("paths", nargs="*", help="Repository paths to audit (defaults to '.' unless --global-config is set).")
    parser.add_argument("--global-config", action="store_true", help="Also audit ~/.gemini/config.")
    args = parser.parse_args()
    if not args.paths and not args.global_config:
        args.paths = ["."]

    failed = 0
    if args.global_config:
        gdir = Path.home() / ".gemini/config"
        errs = audit_target(gdir, is_global=True)
        if errs:
            failed += 1
            print(f"[FAIL] {gdir}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"[PASS] {gdir}")

    for raw in args.paths:
        target = Path(raw).resolve()
        errs = audit_target(target)
        if errs:
            failed += 1
            print(f"[FAIL] {target.name}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"[PASS] {target.name}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
