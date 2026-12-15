"""Compare one saved run with my-labels.md: python evaluate.py v0"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
WORDS = {"доопрацювати": "revise", "відмовити": "decline_change", "уточнити": "clarify",
         "вже є": "answer_only", "погоджено": "closed_approved", "закрито": "closed_declined"}
ACTIONS = {"change": "revise", "refuse": "decline_change", "ask": "clarify", "answer": "answer_only"}


def labels():
    text = (ROOT / "my-labels.md").read_text(encoding="utf-8")
    found = {}
    for block in re.split(r"^##+ (?=ChironTest)", text, flags=re.M)[1:]:
        case_id = re.match(r"[\w-]+", block)[0]
        for word in re.search(r"\*\*Рішення:\*\*(.*)", block)[1].split("+"):
            found.setdefault(case_id, []).append(WORDS[word.strip(" ?.").lower()])
    return found


def main(run):
    sys.stdout.reconfigure(encoding="utf-8")
    rows, full, part = [], 0, 0
    for case_id, want in labels().items():
        path = ROOT / "results" / run / f"{case_id}.json"
        if not path.exists():
            rows.append(f"| {case_id} | {' + '.join(want)} | немає результату | |")
            continue
        r = json.loads(path.read_text(encoding="utf-8"))
        got = {r["decision"]}
        if not r["decision"].startswith("closed_"):
            got |= {ACTIONS[it["action"]] for it in r["answer"]["items"] if it["action"] in ACTIONS}
        same, all_parts = r["decision"] == want[0], set(want) == got
        full, part = full + same, part + all_parts
        rows.append(f"| {case_id} | {' + '.join(want)} | {r['headline']} | {'так' if same else '**ні**'} | {'так' if all_parts else 'ні'} "
                    f"| {len(r['check_me'])} |")
    out = (f"# Прогін {run} проти розмітки\n\nЗагальне рішення збіглося: {full} із {len(rows)}. "
           f"Збігся весь набір дій: {part} із {len(rows)}.\n\nЦе збіг з розміткою, яку підготовлено з допомогою ШІ, "
           "а не офіційна оцінка. Зміст листів таблиця не перевіряє.\n\n"
           "| Кейс | Розмітка | Система | Рішення збіглося | Усі дії збіглися | Позначок check_me |\n|---|---|---|---|---|---|\n"
           + "\n".join(rows) + "\n")
    (ROOT / "results" / run / "SUMMARY.md").write_text(out, encoding="utf-8", newline="\n")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "v0")
