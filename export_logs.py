"""Cleaned dialogue from a Claude Code session file: python export_logs.py SESSION.jsonl ai-logs/main.md

Keeps the person's words, the assistant's text and tool names. Drops tool results, system text and memory.
"""
import json, re, sys
from pathlib import Path

CUT = [(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "[пошта]"), (r"\b(?!127\.0\.0\.1)\d{1,3}(?:\.\d{1,3}){3}\b", "[ip]"),
       (r"(?i)[a-z]:[\\/]+users[\\/]+[^\\/\s]+", "~"), (r"https?://(?:www\.)?(?:tldv|docs\.google|drive\.google|t\.me)\S*", "[посилання]"),
       (r"\b(?:sk|ghp|gho)[-_][\w-]{12,}", "[токен]")]
NOT_PERSON = re.compile(r"^\s*(?:<task-notification|\[SYSTEM NOTIFICATION|Another Claude session|This session is being continued|<command-|<local-command|Caveat:)")


def clean(text):
    text = re.sub(r"<(system-reminder|ide_\w+|task-notification)>.*?</\1>", "", text, flags=re.S)
    text = re.sub(r"<pasted_content[^>]*>.*?</pasted_content[^>]*>", "[вставлений лист, не публікуємо]", text, flags=re.S)
    for pattern, new in CUT:
        text = re.sub(pattern, new, text)
    return text.strip()


def dialogue(path):
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if row.get("type") not in ("user", "assistant") or row.get("isMeta") or row.get("isCompactSummary") or row.get("isSidechain"):
            continue
        content = row["message"]["content"]
        for part in [{"type": "text", "text": content}] if isinstance(content, str) else content:
            who = "Захарій" if row["type"] == "user" else "Claude"
            if part["type"] == "text":
                text = clean(part["text"])
                if re.search(r"\[\d\d:\d\d", text):
                    text = "[підсумок закритої зустрічі, не публікуємо]"
                if text and not (who == "Захарій" and NOT_PERSON.match(text)):
                    out.append((who, text))
            elif part["type"] == "tool_use":
                note = clean(str(part["input"].get("description") or ""))
                out.append(("інструмент", part["name"] + (f": {note}" if note else "")))
    return out


if __name__ == "__main__":
    lines = ["# Очищений діалог із Claude Code\n"]
    for who, text in dialogue(sys.argv[1]):
        lines.append(f"- `{text}`" if who == "інструмент" else f"\n## {who}\n\n{text}\n")
    Path(sys.argv[2]).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
