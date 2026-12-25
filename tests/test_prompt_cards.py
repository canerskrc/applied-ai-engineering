import unittest
from pathlib import Path
from aae.prompting import load_prompt, render, VARIABLE

ROOT = Path(__file__).resolve().parents[1]


class PromptCardTests(unittest.TestCase):
    def test_all_cards_render(self):
        cards = [path for path in (ROOT / "prompts").glob("*.md")
                 if path.name != "README.md"]
        self.assertEqual(len(cards), 20)
        for card in cards:
            with self.subTest(card=card.name):
                template = load_prompt(card.read_text())
                required = set(VARIABLE.findall(template))
                self.assertTrue(required)
                values = {key: "synthetic input" for key in required}
                self.assertFalse(VARIABLE.search(render(template, values)))

    def test_no_recursive_expansion(self):
        self.assertEqual(render("{{a}} {{b}}", {"a":"{{b}}","b":"x"}), "{{b}} x")

    def test_missing_variables(self):
        with self.assertRaises(ValueError):
            render("{{question}}", {})

    def test_extra_variables(self):
        with self.assertRaises(ValueError):
            render("{{question}}", {"question":"x","unused":"y"})


if __name__ == "__main__":
    unittest.main()
