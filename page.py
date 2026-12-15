"""Local teacher page over saved results: python page.py [--run final]"""
import argparse, copy, json, webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import logic

ROOT = Path(__file__).parent


def load(folder):
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(folder.glob("*.json"))}


def events(folder):
    path = folder / "decisions.jsonl"
    return [json.loads(s) for s in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []


def record(folder, by, event, item=None, system_text="", teacher_text=""):
    folder.mkdir(parents=True, exist_ok=True)
    row = {"when": datetime.now().isoformat(timespec="seconds"), "by": by, "event": event, "item": item,
           "system_text": system_text, "teacher_text": teacher_text}
    with open(folder / "decisions.jsonl", "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def hand_over(result, folder, chosen, by):
    """Write one comment for Chiron from the chosen items; `chosen` maps item number to the teacher's text."""
    log = events(folder)
    agreed = {e["item"] for e in log if e["event"] == "agreed"}
    passed = {e["item"] for e in log if e["event"] == "passed"}
    items, edits = [], []
    for n, original in enumerate(result["answer"]["items"]):
        it = copy.deepcopy(original)
        ready = it["share"] and (it["action"] == "change" or it["action"] == "refuse" and n in agreed)
        if n in chosen:
            if not ready or n in passed:
                raise ValueError("цей пункт не можна передати")
            it["action"], text = "change", chosen[n].strip()
            if not text:
                raise ValueError("порожній текст правки")
            if text != it["brief"]["change"].strip():
                edits.append((n, it["brief"]["change"], text))
                it["brief"].update(change=text + " (текст змінив викладач, система його не перевіряла)", insert_en="")
            items.append(it)
        elif not ready:
            items.append(it)  # still disputed: listed as "do not change yet"
    comment = logic.chiron_comment(result["id"], items)
    if not comment:
        raise ValueError("не вибрано жодної правки")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"comment-{len(list(folder.glob('comment-*.md'))) + 1}.md"
    path.write_text(comment + "\n", encoding="utf-8", newline="\n")
    for n, before, after in edits:
        record(folder, by, "edited", n, before, after)
    for n in chosen:
        record(folder, by, "passed", n)
    return {"comment": comment, "file": path.relative_to(ROOT).as_posix()}


def make_handler(results, out, by, port):
    class Handler(BaseHTTPRequestHandler):
        def reply(self, code, body, kind="application/json"):
            data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", f"{kind}; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def local(self):
            return self.headers.get("Host") in (f"127.0.0.1:{port}", f"localhost:{port}")

        def do_GET(self):
            if not self.local():
                self.reply(403, {"error": "лише локально"})
            elif self.path == "/":
                self.reply(200, (ROOT / "page.html").read_bytes(), "text/html")
            elif self.path == "/api/cases":
                self.reply(200, [r | {"events": events(out / i)} for i, r in results.items()])
            else:
                self.reply(404, {"error": "немає такої сторінки"})

        def do_POST(self):
            if not self.local() or self.headers.get("Content-Type") != "application/json":
                return self.reply(403, {"error": "лише JSON з цієї сторінки"})
            try:
                data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                result = results[data["id"]]
                folder, answer = out / data["id"], {}
                if result["decision"] == "closed_declined":
                    raise ValueError("завдання закрито")
                if self.path == "/api/pass":
                    answer = hand_over(result, folder, {int(n): t for n, t in data["items"].items()}, by)
                elif self.path == "/api/agree":
                    it = result["answer"]["items"][int(data["item"])]
                    if it["action"] != "refuse" or not it["share"] or not it["offer"].strip():
                        raise ValueError("тут немає варіанта для згоди")
                    record(folder, by, "agreed", int(data["item"]), it["offer"])
                elif self.path == "/api/reply":
                    if not data["text"].strip():
                        raise ValueError("порожня відповідь")
                    record(folder, by, "replied", data["item"], "", data["text"].strip())
                else:
                    return self.reply(404, {"error": "немає такої дії"})
                self.reply(200, answer | {"events": events(folder)})
            except (KeyError, IndexError, TypeError, AttributeError, ValueError) as e:
                self.reply(400, {"error": str(e)})

        def log_message(self, *_):
            pass
    return Handler


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", default="final" if (ROOT / "results" / "final").exists() else "v0")
    p.add_argument("--by", default="demo", help="who presses the buttons, for the log")
    p.add_argument("--port", type=int, default=8321)
    p.add_argument("--no-browser", action="store_true")
    a = p.parse_args()
    results = load(ROOT / "results" / a.run)
    if not results:
        p.error(f"у results/{a.run} немає результатів")
    server = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(results, ROOT / "handoff" / a.run, a.by, a.port))
    url = f"http://127.0.0.1:{a.port}/"
    print(url, flush=True)
    if not a.no_browser:
        webbrowser.open(url)
    server.serve_forever()


if __name__ == "__main__":
    main()
