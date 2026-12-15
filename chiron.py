"""Split a teacher's feedback on a Chiron assignment into what can be done now and what is disputed."""
import argparse, hashlib, json, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import logic

ROOT = Path(__file__).parent
MODEL = "claude-opus-5-5"
TOKENS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def version():
    """Hash of prompt, schema, logic, CHIRON.md and model; one run folder holds one version."""
    parts = [read(ROOT / name) for name in ("prompt.md", "schema.json", "logic.py", "CHIRON.md")] + [MODEL]
    return hashlib.sha256("\0".join(parts).encode("utf-8")).hexdigest()[:12]


def call_claude(message):
    """One isolated Claude Code CLI call; returns its JSON report."""
    cmd = ["claude", "-p", "--safe-mode", "--restricted", "--strict-mcp-config", "--tools", "", "--no-session-persistence",
           "--model", MODEL, "--effort", "high", "--system-prompt", read(ROOT / "prompt.md"),
           "--json-schema", json.dumps(logic.SCHEMA), "--output-format", "json"]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as cwd:
        try:
            run = subprocess.run(cmd, input=message, capture_output=True, encoding="utf-8", errors="replace", cwd=cwd, timeout=180)
        except subprocess.TimeoutExpired:
            raise RuntimeError("Claude не відповів за 180 с") from None
        except FileNotFoundError:
            raise RuntimeError("не знайдено команду claude; встановіть Claude Code і увійдіть") from None
    try:
        report = json.loads(run.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"збій claude: {(run.stderr or run.stdout).strip()[:300]}") from None
    if report.get("is_error") or not report.get("structured_output"):
        raise RuntimeError(f"збій claude: {str(report.get('result') or report.get('subtype'))[:300]}")
    return report


def process(assignment, feedback, case_id=None):
    stats = {"version": version(), "model": MODEL, "calls": 0, "seconds": 0, "cost_usd": 0, "tokens": dict.fromkeys(TOKENS, 0)}

    def ask(message):
        start = time.time()
        report = call_claude(message)
        stats["calls"] += 1
        stats["seconds"] = round(stats["seconds"] + time.time() - start, 1)
        stats["cost_usd"] = round(stats["cost_usd"] + report.get("total_cost_usd", 0), 4)
        for k in TOKENS:
            stats["tokens"][k] += report.get("usage", {}).get(k, 0)
        return report["structured_output"]

    return logic.solve(assignment, feedback, case_id, read(ROOT / "CHIRON.md"), ask) | {"stats": stats}


def save(result, out):
    """JSON goes last: its presence means the case is done."""
    out.mkdir(parents=True, exist_ok=True)
    name = re.sub(r"[^\w.-]+", "-", result["id"]).strip("-.")[:80] or "case"
    write(out / f"{name}.md", logic.to_markdown(result))
    write(out / f"{name}.json", json.dumps(result, ensure_ascii=False, indent=2) + "\n")


def run_one(a):
    try:
        result = process(read(a.assignment), read(a.feedback), a.id)
    except (RuntimeError, OSError) as e:
        sys.exit(f"Помилка: {e}")
    if a.out:
        save(result, a.out)
    print(json.dumps(result, ensure_ascii=False, indent=2) if a.json else logic.to_markdown(result))


def run_all(a):
    cases = json.loads(read(ROOT / "cases" / "index.json"))
    unknown = set(a.only or []) - {c["id"] for c in cases}
    if unknown:
        sys.exit(f"Немає таких ID: {', '.join(sorted(unknown))}")
    out = ROOT / "results" / a.run
    mark = out / "version.txt"
    if mark.exists() and read(mark).strip() != version():
        sys.exit(f"У {out} лежить інша версія (промпт, схема, логіка або модель). Дайте новій назву через --run.")
    out.mkdir(parents=True, exist_ok=True)
    write(mark, version() + "\n")
    todo = [c for c in cases if (not a.only or c["id"] in a.only) and not (out / f"{c['id']}.json").exists()]

    def one(c):
        try:
            result = process(read(ROOT / c["assignment"]), read(ROOT / c["feedback"]), c["id"])
        except Exception as e:  # one failed case must not stop the others
            print(f"{c['id']}: ЗБІЙ {e}", flush=True)
            return False
        save(result, out)
        print(f"{c['id']}: {result['headline']}{' · CHECK_ME' if result['check_me'] else ''} ({result['stats']['seconds']} с)", flush=True)
        return True

    with ThreadPoolExecutor(a.workers) as pool:
        done = list(pool.map(one, todo))
    print(f"Зроблено {sum(done)} з {len(todo)}, раніше готових: {len(a.only or cases) - len(todo)}.")
    if not all(done):
        sys.exit("Щоб продовжити після збою, повторіть команду.")


def show_errors(_):
    path = ROOT / "errors.jsonl"
    rows = [json.loads(line) for line in read(path).splitlines() if line.strip()] if path.exists() else []
    print(f"Помилок у журналі: {len(rows)}")
    for row in rows[-10:]:
        print("\n" + "\n".join(f"{k}: {v}" for k, v in row.items()))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(required=True)
    one = sub.add_parser("run", help="one assignment and one feedback")
    one.add_argument("assignment", type=Path)
    one.add_argument("feedback", type=Path)
    one.add_argument("--id", help="by default from the first heading of the assignment")
    one.add_argument("--out", type=Path, help="also save ID.json and ID.md here")
    one.add_argument("--json", action="store_true")
    one.set_defaults(do=run_one)
    every = sub.add_parser("all", help="every case from cases/index.json")
    every.add_argument("--run", required=True, help="folder name inside results/")
    every.add_argument("--only", nargs="+", metavar="ID")
    every.add_argument("--workers", type=int, default=4)
    every.set_defaults(do=run_all)
    sub.add_parser("errors", help="count and last 10 from errors.jsonl").set_defaults(do=show_errors)
    a = p.parse_args()
    a.do(a)


if __name__ == "__main__":
    main()
