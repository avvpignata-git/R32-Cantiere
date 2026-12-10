import unittest
from unittest.mock import Mock

from resume_dispatch import ResumeSnapshot, resume_dispatch


class ResumeDispatchTests(unittest.TestCase):
    def test_refused_requests_do_not_read_context_or_call_adapter(self):
        local = ResumeSnapshot("demo-a", 3)
        build, adapter = Mock(), Mock()
        for project, revision in (("demo-b", 3), ("demo-a", 2), ("demo-a", True)):
            with self.subTest(project=project, revision=revision), self.assertRaises(ValueError):
                resume_dispatch(local, project_id=project, revision=revision,
                                build_context=build, adapter=adapter)
        build.assert_not_called()
        adapter.assert_not_called()


if __name__ == "__main__":
    unittest.main()
