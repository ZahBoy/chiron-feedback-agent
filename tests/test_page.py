import sys, tempfile, unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parents[1]))
import page


def item(action, **over):
    brief = {"asks": "прохання", "change": "Додати рядок", "conditions": ["умова"], "keep": ["нові дні"], "sections": [], "insert_en": "Row"}
    return {"quote": f"слова {action}", "action": action, "share": True, "offer": "варіант", "brief": brief} | over


class HandOver(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name) / "X"
        patch = mock.patch.object(page, "ROOT", Path(tmp.name))
        patch.start()
        self.addCleanup(patch.stop)
        self.result = {"id": "X", "answer": {"items": [item("change"), item("refuse"), item("change", share=False)]}}

    def go(self, chosen):
        return page.hand_over(self.result, self.dir, chosen, "demo")["comment"]

    def test_plain(self):
        text = self.go({0: "Додати рядок"})
        self.assertIn("> Row", text)
        self.assertIn("Ще не вирішено, не змінювати:**\n\n- «слова refuse»", text)

    def test_edited_text_drops_the_old_insert_and_keeps_the_conditions(self):
        text = self.go({0: "Інше"})
        self.assertIn("Інше (текст змінив викладач", text)
        self.assertNotIn("> Row", text)
        self.assertIn("нові дні", text)
        self.assertEqual([e["event"] for e in page.events(self.dir)], ["edited", "passed"])

    def test_disputed_only_after_agreement(self):
        with self.assertRaises(ValueError):
            self.go({1: "Додати рядок"})
        page.record(self.dir, "demo", "agreed", 1)
        self.assertNotIn("Ще не вирішено", self.go({1: "Додати рядок"}))

    def test_not_twice_not_private_not_empty(self):
        self.go({0: "Додати рядок"})
        for chosen in ({0: "Додати рядок"}, {2: "Додати рядок"}, {}):
            with self.assertRaises(ValueError):
                self.go(chosen)


if __name__ == "__main__":
    unittest.main()
