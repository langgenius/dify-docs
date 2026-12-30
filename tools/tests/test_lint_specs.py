import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ExamplePathTest(unittest.TestCase):
    def test_errors_in_sibling_arrays_keep_distinct_paths(self):
        script = Path(__file__).resolve().parents[1] / "api-pipeline" / "lint_specs.py"
        array = {"items": {
            "properties": {"mode": {"enum": ["auto"]}, "name": {"type": "string"}},
            "required": ["name"],
        }}
        media = {
            "schema": {"properties": {"inputs": array, "outputs": array}},
            "example": {"inputs": [{"typo": 1, "mode": "invalid"}], "outputs": [{"typo": 2}]},
        }
        operation = {"requestBody": {"content": {"application/json": media}}}
        with tempfile.TemporaryDirectory() as root:
            for lang in ("en", "zh", "ja"):
                path = Path(root) / lang / "api-reference" / "openapi_service.json"
                path.parent.mkdir(parents=True)
                paths = {"/test": {"post": operation}} if lang == "en" else {}
                path.write_text(json.dumps({"paths": paths}), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(script)], env={**os.environ, "DOCS": root},
                capture_output=True, text=True,
            )
        self.assertIn("inputs[0].typo", result.stdout)
        self.assertIn("outputs[0].typo", result.stdout)
        self.assertIn("missing from example at outputs[0]", result.stdout)
        self.assertIn("at inputs[0].mode not in enum", result.stdout)
