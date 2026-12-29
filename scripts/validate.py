#!/usr/bin/env python3
"""Check every workflow in this repository. Exits with 1 if anything is wrong.

Usage: python scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_KEYS = {"name", "nodes", "connections", "settings", "pinData"}
SECRETS = {
    "OpenAI / OpenRouter key": r"\bsk-[A-Za-z0-9_-]{16,}",
    "Google key": r"AIza[\w-]{30,}",
    "GitHub token": r"\bgh[pousr]_\w{30,}",
    "Apify token": r"apify_api_\w{10,}",
    "Tavily key": r"\btvly-[\w-]{10,}",
    "Slack token": r"\bxox[abp]-[\w-]{10,}",
    "Telegram / Bale bot token": r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b",
    "JWT": r"\beyJ[\w-]{15,}\.[\w-]{15,}",
    "32+ character hex key": r"\b[0-9a-f]{32,}\b",
    "token in a URL": r"(?i)(?:token|api_?key)=(?!YOUR_)[A-Za-z0-9_-]{16,}",
    "Bearer value": r"Bearer\s+(?!YOUR_)[A-Za-z0-9._-]{16,}",
    "Google file link": r"docs\.google\.com/\w+/d/[\w-]{20,}",
    "numeric chat id": r'"chatId":\s*"-?\d{5,}"',
    "Iranian mobile number": r"(?<!\d)(?:\+98|0)9\d{9}(?!\d)",
}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.I)
SAFE_EMAIL = re.compile(r"(YOUR_EMAIL@gmail\.com|@example\.(com|org))$")
TEXT = {".json", ".md", ".csv", ".yml", ".py", ""}


def check_text(path):
    text = path.read_text(encoding="utf-8")
    problems = [name for name, pattern in SECRETS.items() if re.search(pattern, text)]
    problems += [f"email {e}" for e in set(EMAIL.findall(text)) if not SAFE_EMAIL.search(e)]
    return problems


def check_workflow(path):
    try:
        wf = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        return [f"invalid JSON: {err}"]
    problems = []
    if set(wf) - ALLOWED_KEYS:
        problems.append(f"extra keys: {sorted(set(wf) - ALLOWED_KEYS)}")
    if wf.get("pinData"):
        problems.append("pinData is not empty")
    names = [n["name"] for n in wf["nodes"]]
    if len(names) != len(set(names)):
        problems.append("duplicate node names")
    problems += [f"credentials left in node: {n['name']}" for n in wf["nodes"] if "credentials" in n]
    linked = set()
    for source, groups in wf["connections"].items():
        for outputs in groups.values():
            for output in outputs or []:
                for link in output or []:
                    linked |= {source, link["node"]}
    problems += [f"connection to a missing node: {n}" for n in linked - set(names)]
    problems += [f"node is not connected: {n['name']}" for n in wf["nodes"]
                 if n["name"] not in linked and not n["type"].endswith("stickyNote")]
    if not (path.parent / "README.md").exists():
        problems.append("README.md is missing")
    return problems


def main():
    failed = 0
    workflows = sorted(ROOT.glob("*/**/workflow.json"))
    for path in sorted(p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts and p.suffix in TEXT):
        problems = check_text(path)
        if path in workflows:
            problems += check_workflow(path)
        for problem in problems:
            failed += 1
            print(f"FAIL {path.relative_to(ROOT).as_posix()}: {problem}")
    print(f"{len(workflows)} workflows checked, {failed} problems")
    return 1 if failed or not workflows else 0


if __name__ == "__main__":
    sys.exit(main())
