"""Test local-adapter wiring without a running local model."""
import json
import unittest
from unittest.mock import patch, MagicMock
from aae.local_model import generate
from examples.position_experiment import build_prompt


class LocalAdapterTests(unittest.TestCase):
    @patch("aae.local_model.urlopen")
    def test_request_and_response(self, open_url):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = '{"response":"hello"}'
        open_url.return_value = response
        self.assertEqual(generate("local-test", "a question", timeout=5), "hello")
        request = open_url.call_args.args[0]
        self.assertEqual(request.full_url, "http://127.0.0.1:11434/api/generate")
        self.assertEqual(json.loads(request.data),
                         {"model":"local-test","prompt":"a question","stream":False})
        self.assertEqual(open_url.call_args.kwargs["timeout"], 5)

    def test_position_probe(self):
        for pos in (0, 30, 59):
            lines = build_prompt(pos).splitlines()[1:]
            self.assertEqual(len(lines), 60)
            self.assertEqual(lines[pos], "target=blue-slate")


if __name__ == "__main__":
    unittest.main()
