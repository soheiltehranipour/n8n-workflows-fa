#!/usr/bin/env python3
"""Clean an exported n8n workflow before sharing it.

Usage:
    python scripts/clean_workflow.py exported.json workflows/01-basics/my-flow/workflow.json

Keeps only name, nodes, connections and settings. Removes credential references,
pinned data and instance ids. Always read the result yourself before you commit it.
"""
import json
import re
import sys
import uuid
from pathlib import Path

NAMESPACE = uuid.UUID("6f1c1f0e-3b5e-4c0e-9a55-0d6f1a2b3c4d")
KEEP_SETTINGS = {"executionOrder", "timezone", "saveDataSuccessExecution", "saveManualExecutions"}
WEBHOOK_TYPES = ("webhook", "telegramTrigger", "chatTrigger", "formTrigger", "form", "telegram", "gmail", "mcpTrigger")
GOOGLE_PLACEHOLDER = {"documentId": "YOUR_SPREADSHEET_ID", "calendar": "YOUR_EMAIL@gmail.com"}


def clean_value(value, key=""):
    if isinstance(value, dict):
        if value.get("__rl") and key in GOOGLE_PLACEHOLDER:
            return {"__rl": True, "mode": "id", "value": GOOGLE_PLACEHOLDER[key]}
        return {k: clean_value(v, k) for k, v in value.items() if k != "cachedResultUrl"}
    if isinstance(value, list):
        return [clean_value(v) for v in value]
    if isinstance(value, str):
        if key == "chatId" and re.fullmatch(r"-?\d{5,}", value):
            return "YOUR_TELEGRAM_CHAT_ID"
        value = re.sub(r"[\w.+-]+@gmail\.com", "YOUR_EMAIL@gmail.com", value)
        value = re.sub(r"(?i)((?:token|api_?key)=)[A-Za-z0-9_-]{16,}", r"\1YOUR_API_TOKEN", value)
    return value


def clean(workflow, slug):
    nodes = []
    for node in workflow["nodes"]:
        kind = node["type"].split(".")[-1]
        new = {
            "parameters": clean_value(node.get("parameters", {})),
            "id": str(uuid.uuid5(NAMESPACE, f"{slug}/{node['name']}")),
            "name": node["name"],
            "type": node["type"],
            "typeVersion": node.get("typeVersion", 1),
            "position": node.get("position", [0, 0]),
        }
        if kind in WEBHOOK_TYPES:
            new["webhookId"] = str(uuid.uuid5(NAMESPACE, f"{slug}/{node['name']}/webhook"))
        for key in ("disabled", "notes", "onError", "retryOnFail", "maxTries",
                    "waitBetweenTries", "alwaysOutputData", "executeOnce"):
            if node.get(key):
                new[key] = node[key]
        nodes.append(new)
    settings = {k: v for k, v in (workflow.get("settings") or {}).items() if k in KEEP_SETTINGS}
    settings.setdefault("executionOrder", "v1")
    return {
        "name": workflow.get("name") or slug,
        "nodes": nodes,
        "connections": workflow["connections"],
        "settings": settings,
        "pinData": {},
    }


def save(workflow, target):
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(workflow, ensure_ascii=False, indent=2) + "\n"
    target.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    data = data[0] if isinstance(data, list) else data
    save(clean(data, Path(sys.argv[2]).parent.name), sys.argv[2])
    print("Saved:", sys.argv[2])
