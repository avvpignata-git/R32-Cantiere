"""Verify the same synthetic context survives two independent CLI runs."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class ProjectResumeTest(unittest.TestCase):
    def test_adapter_change_preserves_project(self):
        demo = Path(__file__).with_name("demo_project_resume.py").resolve()
        project = {
            "id": "sample-project",
            "decision": "Keep the references",
            "procedure_version": "2",
            "next_step": "Review the draft",
        }
        original = json.dumps(project)
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "project.json"
            path.write_text(original, encoding="utf-8")
            for adapter in ("antigravity", "codex"):
                with self.subTest(adapter=adapter):
                    result = subprocess.run(
                        [sys.executable, str(demo), "--adapter", adapter, str(path)],
                        cwd=temporary, check=True, capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(json.loads(result.stdout), {
                        "adapter": adapter, "simulated": True, "context": project,
                    })
                    self.assertEqual(path.read_text(encoding="utf-8"), original)


if __name__ == "__main__":
    unittest.main()
