"""Every branch of section 5 and every row of section 6 of plan/PLAN.md, without the model."""
import contextlib, copy, io, json, re, subprocess, sys, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
import chiron, logic

TASK = (ROOT / "tests/demo/DEMO-A01.md").read_text(encoding="utf-8")
FEEDBACK = (ROOT / "tests/demo/DEMO-A01.feedback.txt").read_text(encoding="utf-8")
HELD_OUT = "the teacher names two days the student has not seen"
BRIEF = {"asks": "Додати приклад рядка.", "change": "Додати один умовний рядок до таблиці.", "conditions": ["Приклад умовний"],
         "keep": ["Два дні називає викладач"], "sections": ["DATA"], "insert_en": "Illustrative row: Monday, lunch, short queue."}


def item(action, **fields):
    base = {"quote": "Додайте, будь ласка, приклад рядка таблиці", "task_quote": "", "covered": "none", "effect": "none",
            "action": action, "say": "", "offer": "", "options": [], "share": True, "brief": copy.deepcopy(logic.EMPTY_BRIEF)}
    extra = {
        "change": {"task_quote": "add a row to the shared table", "say": "Додамо один умовний рядок.", "brief": copy.deepcopy(BRIEF)},
        "refuse": {"quote": "нехай студенти самі оберуть два дні", "task_quote": HELD_OUT, "effect": "removes",
                   "say": "Ви не побачите роботу на новому.", "offer": "Студент обирає дні для тренування.", "brief": copy.deepcopy(BRIEF)},
        "ask": {"say": "Що саме зменшити?", "options": [{"answer": "Дані", "then": "Скоротимо таблицю"}, {"answer": "Час", "then": "Посунемо строк"}]},
        "answer": {"say": "Це вже є.", "covered": "full", "task_quote": HELD_OUT},
        "note": {"quote": "Аудиторію для захисту я вже знайшла"}}[action]
    return base | extra | fields


def answer(*items, stance="none"):
    return {"stance": stance, "stance_quote": "" if stance == "none" else "Ідея з чергою мені подобається", "items": list(items)}


def solve(*answers, feedback=FEEDBACK, case_id=None, task=TASK):
    """Run with a fake model that returns `answers` one by one; `calls` holds its messages."""
    calls, queue = [], list(answers)
    result = logic.solve(task, feedback, case_id, "", lambda message: calls.append(message) or queue.pop(0))
    return result | {"calls": calls}


class Decision(unittest.TestCase):
    """Section 5."""

    def test_declined_gives_nothing_to_chiron(self):
        r = solve(answer(item("note"), stance="declined"))
        self.assertEqual((r["decision"], r["chiron_comment"], r["check_me"]), ("closed_declined", "", []))
        self.assertIn("Аудиторію для захисту я вже знайшла", r["teacher_letter"])
        self.assertNotIn("?", r["teacher_letter"])

    def test_declined_with_a_request_goes_to_a_human(self):
        r = solve(answer(item("change"), stance="declined"))
        self.assertEqual((r["decision"], r["chiron_comment"], len(r["calls"])), ("closed_declined", "", 1))
        self.assertIn("вирішує людина", r["check_me"][0])

    def test_change_wins_over_refuse_and_ask(self):
        r = solve(answer(item("change"), item("refuse"), item("ask"), item("note"), stance="approved"))
        self.assertEqual((r["decision"], r["check_me"]), ("revise", []))
        self.assertEqual(r["headline"], "Доопрацювати · 1 правка Хірону, 1 спірне вам, 1 питання вам")
        for part in ("Викладач просить", "Що змінити", "Умови", "Зберегти", "Ще не вирішено, не змінювати"):
            self.assertIn(part, r["chiron_comment"])

    def test_refuse(self):
        r = solve(answer(item("refuse"), item("ask"), stance="approved"))
        self.assertEqual((r["decision"], r["chiron_comment"]), ("decline_change", ""))
        self.assertIn("Можна так: Студент обирає", r["disputed"])

    def test_ask(self):
        r = solve(answer(item("ask"), item("answer"), stance="approved"))
        self.assertEqual((r["decision"], r["chiron_comment"], r["check_me"]), ("clarify", "", []))
        self.assertIn("- Якщо «Дані»: Скоротимо таблицю", r["disputed"])

    def test_approved_with_answer(self):
        r = solve(answer(item("answer"), stance="approved"))
        self.assertEqual((r["decision"], r["disputed"]), ("closed_approved", ""))
        self.assertIn("Беремо завдання як є.", r["reply"])
        self.assertIn(HELD_OUT, r["reply"])

    def test_answer_only(self):
        self.assertEqual(solve(answer(item("answer")))["decision"], "answer_only")

    def test_teacher_learns_about_every_change(self):
        r = solve(answer(item("change")))
        self.assertIn("Просимо Хірона змінити:\n\n- Додамо один умовний рядок.", r["teacher_letter"])
        self.assertNotIn("Додамо", solve(answer(item("change", share=False), item("refuse")))["teacher_letter"])

    def test_nothing_found(self):
        for a in (answer(), answer(item("note"))):
            r = solve(a)
            self.assertEqual((r["decision"], len(r["check_me"])), ("clarify", 1))
            self.assertEqual(r["teacher_letter"], "Чи берете завдання як є, чи щось змінити?")

    def test_private_items_never_reach_chiron(self):
        r = solve(answer(item("change"), item("refuse", share=False)))
        self.assertNotIn("самі оберуть", r["chiron_comment"])
        r = solve(answer(item("change", share=False)))
        self.assertEqual((r["decision"], r["chiron_comment"], len(r["check_me"])), ("revise", "", 1))

    def test_language_of_the_teacher(self):
        self.assertEqual(logic.language("OK, we take it"), "uk")
        english = "Please add an example row to the table, otherwise everyone will write differently."
        r = solve(answer(item("ask", quote="add an example row", say="Which one?", options=[
            {"answer": "Data", "then": "Cut the table"}, {"answer": "Time", "then": "Move the date"}])), feedback=english)
        self.assertIn("In your message", r["teacher_letter"])
        self.assertEqual(len(r["calls"]), 1)

    def test_markdown_sections(self):
        text = logic.to_markdown(solve(answer(item("change", effect="weakens"), item("refuse"), item("note"))))
        order = [text.index(s) for s in ("## Можна зробити зараз", "Нова перевірка: правка 1: слабша", "## Спірне",
                                         "## Взяли до відома", "## Підстави", f"У завданні: «{HELD_OUT}»")]
        self.assertEqual([i for i in order[:5]], sorted(order[:5]))

    def test_id(self):
        self.assertEqual(solve(answer(item("answer")))["id"], "DEMO-A01")
        self.assertEqual(solve(answer(item("answer")), case_id="X-A02")["id"], "X-A02")
        self.assertEqual(solve(answer(item("answer")), task=TASK.replace("#", ""))["id"], "case")


class Checks(unittest.TestCase):
    """Section 6."""

    def test_quote_search_ignores_layout(self):
        self.assertTrue(logic.has_quote("пам'ять — “це” важливо", "Пам’ять\n  - **«це»** важливо."))
        self.assertFalse(logic.has_quote("", "text"))
        self.assertFalse(logic.has_quote("чужі слова", logic.own_words("> чужі слова\nмої")))

    def test_formal_errors_get_one_retry(self):
        good = answer(item("change"))
        broken = {
            "schema": {"stance": "none"},
            "enum": answer(item("change", effect="maybe")),
            "quote": answer(item("change", quote="Цього викладач не писав")),
            "task_quote": answer(item("change", task_quote="not in the assignment")),
            "no task_quote": answer(item("change", task_quote="")),
            "no keep": answer(item("change", brief=BRIEF | {"keep": []})),
            "language": answer(item("change", brief=BRIEF | {"change": "Add one example row to the shared table."})),
            "insert": answer(item("change", brief=BRIEF | {"insert_en": "Додайте один умовний рядок до спільної таблиці."})),
            "stance": good | {"stance": "approved"}}
        for name, bad in broken.items():
            with self.subTest(name):
                r = solve(bad, good)
                self.assertEqual((len(r["calls"]), r["check_me"], len(r["retry"]["attempts"])), (2, [], 2))
                self.assertIn(r["retry"]["errors"][0], r["calls"][1])

    def test_required_fields_by_action(self):
        same = [{"answer": "Дані", "then": "Скоротимо"}, {"answer": "Час", "then": "Скоротимо"}]
        for bad in (item("refuse", say=""), item("refuse", task_quote=""), item("refuse", brief=logic.EMPTY_BRIEF),
                    item("ask", say=""), item("ask", options=same), item("answer", say=""), item("answer", task_quote="")):
            self.assertEqual(len(logic.formal_errors(answer(bad), TASK, FEEDBACK)), 1, bad)
        for good in ("change", "refuse", "ask", "answer", "note"):
            self.assertEqual(logic.formal_errors(answer(item(good)), TASK, FEEDBACK), [])

    def test_error_after_retry_is_flagged(self):
        bad = answer(item("change", quote="Цього викладач не писав"))
        r = solve(bad, bad)
        self.assertEqual((r["decision"], len(r["calls"]), len(r["check_me"])), ("revise", 2, 1))
        r = solve({}, {})
        self.assertEqual((r["decision"], len(r["calls"])), ("clarify", 2))
        self.assertTrue(r["check_me"])

    def test_contradictions_are_flagged_without_retry(self):
        for bad in (item("change", effect="removes"), item("change", covered="full"), item("refuse", effect="weakens")):
            r = solve(answer(bad))
            self.assertEqual((len(r["calls"]), len(r["check_me"])), (1, 1))

    def test_retry_that_changes_the_decision_is_flagged(self):
        bad = answer(item("refuse", say=""))
        for second in (answer(item("change")), answer(item("refuse"), item("note"))):
            r = solve(bad, second)
            self.assertIn("повтор змінив", r["check_me"][0])
            self.assertEqual(r["retry"]["attempts"], [bad, second])

    def test_unknown_email_is_cut(self):
        r = solve(answer(item("answer", say="Пишіть на secret@example.com")))
        self.assertNotIn("secret@", json.dumps(r, ensure_ascii=False))
        self.assertIn("пошту", r["check_me"][0])
        own = FEEDBACK + "\nМоя пошта known@example.com"
        self.assertEqual(solve(answer(item("answer", say="Пишіть на known@example.com")), feedback=own)["check_me"], [])

    def test_length_warnings(self):
        long = "слово " * 301
        r = solve(answer(item("ask", say=long), item("change", brief=BRIEF | {"change": long})))
        self.assertEqual((len(r["warnings"]), r["check_me"]), (3, []))
        r = solve(answer(item("change", brief=BRIEF | {"insert_en": "word " * 301})))
        self.assertEqual(r["warnings"], [])

    def test_other_warnings(self):
        r = solve(answer(item("refuse", say="Лише 47 днів.", offer="", brief=logic.EMPTY_BRIEF)))
        self.assertEqual((len(r["warnings"]), r["check_me"], len(r["calls"])), (2, [], 1))
        shared = "A01. Додайте приклад.\n\nА02. Приберіть захист.\n\nДякую."
        r = solve(answer(item("note", quote="Приберіть захист")), feedback=shared)
        self.assertIn("інше завдання", r["warnings"][0])
        self.assertEqual(solve(answer(item("note", quote="Дякую")), feedback=shared)["warnings"], [])

    def test_extra_fields_are_dropped(self):
        r = solve(answer(item("note", say="зайве")))
        self.assertEqual((r["answer"]["items"][0]["say"], len(r["warnings"]), len(r["calls"])), ("", 1, 1))


class Runner(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("prompt.md", "schema.json", "logic.py", "CHIRON.md"):
            chiron.write(self.root / name, chiron.read(ROOT / name))
        (self.root / "cases").mkdir()
        chiron.write(self.root / "task.md", TASK)
        chiron.write(self.root / "feedback.txt", FEEDBACK)
        index = [{"id": f"DEMO-A0{n}", "assignment": "task.md", "feedback": "feedback.txt"} for n in (1, 2)]
        chiron.write(self.root / "cases/index.json", json.dumps(index))
        patch = mock.patch.object(chiron, "ROOT", self.root)
        patch.start()
        self.addCleanup(patch.stop)

    def run_all(self, call, only=None):
        with mock.patch.object(chiron, "call_claude", call), contextlib.redirect_stdout(io.StringIO()):
            chiron.run_all(SimpleNamespace(run="t", only=only, workers=2))

    def test_failure_writes_nothing_and_next_run_continues(self):
        report = {"structured_output": answer(item("answer")), "total_cost_usd": 0.1, "usage": {"output_tokens": 5}}
        out = self.root / "results/t"
        self.run_all(mock.Mock(return_value=report), only=["DEMO-A01"])
        with self.assertRaises(SystemExit):
            self.run_all(mock.Mock(side_effect=RuntimeError("limit")))
        self.assertEqual([p.name for p in out.glob("*.json")], ["DEMO-A01.json"])
        call = mock.Mock(return_value=report)
        self.run_all(call)
        self.assertEqual((call.call_count, len(list(out.glob("*.json"))), len(list(out.glob("*.md")))), (1, 2, 2))
        chiron.write(self.root / "prompt.md", "інший промпт")
        with self.assertRaises(SystemExit):
            self.run_all(call)
        self.assertEqual(call.call_count, 1)

    def test_cli_failures(self):
        done = lambda out: mock.Mock(return_value=SimpleNamespace(stdout=out, stderr=""))
        for fake in (mock.Mock(side_effect=subprocess.TimeoutExpired("claude", 180)), mock.Mock(side_effect=FileNotFoundError),
                     done("not json"), done('{"is_error": true, "result": "limit"}'), done('{"result": "no structured output"}')):
            with mock.patch.object(chiron.subprocess, "run", fake), self.assertRaises(RuntimeError):
                chiron.call_claude("x")


class Prompt(unittest.TestCase):
    def test_no_four_words_in_a_row_from_the_feedback(self):
        def fours(path):
            w = re.findall(r"\w+", path.read_text(encoding="utf-8").casefold())
            return {" ".join(w[i:i + 4]) for i in range(len(w) - 3)}
        prompt = fours(ROOT / "prompt.md")
        index = json.loads((ROOT / "cases/index.json").read_text(encoding="utf-8"))
        self.assertEqual(len(index), 25)
        for path in {c["feedback"] for c in index}:
            self.assertEqual(prompt & fours(ROOT / path), set(), path)


if __name__ == "__main__":
    unittest.main()
