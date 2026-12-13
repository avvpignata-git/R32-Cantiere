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
        original = json.dumps({"schema_version": 1, **project})
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "project.json"
            path.write_text(original, encoding="utf-8")
            for adapter in ("antigravity", "codex"):
                with self.subTest(adapter=adapter):
                    result = subprocess.run(
                        [sys.executable, str(demo), "--adapter", adapter, "--project-id", project["id"], str(path)],
                        cwd=temporary, check=True, capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(json.loads(result.stdout), {
                        "adapter": adapter, "simulated": True, "context": project,
                    })
                    self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_refuses_wrong_project_and_unknown_version(self):
        from unittest.mock import Mock
        from demo_project_resume import resume_project

        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "project.json"
            adapter = Mock()
            for version, project_id, error in (
                (1, "other", "does not match"),
                (2, "expected", "Unsupported"),
            ):
                with self.subTest(version=version, project_id=project_id):
                    path.write_text(json.dumps({
                        "schema_version": version, "id": project_id,
                        "decision": "Keep", "procedure_version": "2", "next_step": "Review",
                    }), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, error):
                        resume_project(path, adapter, "expected")
            adapter.resume.assert_not_called()


if __name__ == "__main__":
    unittest.main()
