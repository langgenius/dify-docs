import importlib.util
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "check_parity", Path(__file__).resolve().parent.parent / "check-parity.py"
)
check_parity = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(check_parity)


class FenceTest(unittest.TestCase):
    def test_only_matching_fence_closes_code_block(self):
        for inner in ("```", "~~~~", "````md"):
            with self.subTest(inner=inner):
                text = f"````md\n{inner}\n## Example\n`````\n## Real\n"
                sections = check_parity.sections_of(text)
                self.assertEqual([s.title for s in sections], ["", "Real"])
                self.assertEqual(sections[0].counts["code blocks"], 1)
