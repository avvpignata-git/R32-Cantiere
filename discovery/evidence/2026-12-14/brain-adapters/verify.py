from pathlib import Path
import json
import shutil
import sys
import tempfile
import unittest

from project import project, verify, TARGETS

root = Path(sys.argv.pop(1))


def stage(result, target):
    for name, value in result.items():
        p=target/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(value)


class Projections(unittest.TestCase):
    def test_rebuild_keeps_both_targets_literal_and_separate(self):
        for target in TARGETS:
            result = project(root,2,target)
            self.assertEqual(result,project(root,2,target))
            text = next(v for k,v in result.items() if k.endswith(".md")).decode()
            self.assertIn("Synthetic Source Validator", text)
            self.assertIn("Do not present an unverified delivery as established.", text)
            self.assertIn("Read the named register", text)
            receipt=json.loads(result["r33-portability-receipt.json"])
            self.assertEqual(receipt["dependency"]["id"],"synthetic-register")
            self.assertEqual(receipt["model"],"unbound")
            if target == "studio":
                self.assertIs(receipt["ready_to_run"],False)
                self.assertEqual(receipt["binding"],"unbound-drive-reference")

    def test_missing_or_changed_reference_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            lab=Path(tmp)/"source"
            shutil.copytree(root,lab)
            dep=lab/"references/synthetic-register.txt"
            dep.write_text("changed",encoding="utf-8")
            for target in TARGETS:
                with self.assertRaises(ValueError):
                    project(lab,2,target)
            dep.unlink()
            with self.assertRaises(FileNotFoundError):
                project(lab,2,"studio")

    def test_stale_resource_fails_for_each_target(self):
        for target in TARGETS:
            with self.assertRaisesRegex(ValueError,"not current"):
                project(root,1,target)

    def test_r1_projection_rejected_after_r2(self):
        for target in TARGETS:
            with tempfile.TemporaryDirectory() as tmp:
                lab=Path(tmp)/"source"
                output=Path(tmp)/"projection"
                shutil.copytree(root,lab)
                data=json.loads((lab/"resource.json").read_text())
                data["revision"]=1
                data["prescription"]="Flag an unverified delivery."
                (lab/"resource.json").write_text(json.dumps(data))
                stage(project(lab,1,target),output)
                with self.assertRaises(ValueError):
                    verify(root,2,target,output)

    def test_loss_of_instruction_or_receipt_is_detected(self):
        for target in TARGETS:
            given=project(root,2,target)
            for name in [next(n for n in given if n.endswith(".md")), "r33-portability-receipt.json"]:
                with tempfile.TemporaryDirectory() as tmp:
                    output=Path(tmp)
                    stage(given,output)
                    verify(root,2,target,output)
                    p=output/name
                    if name.endswith(".md"):
                        p.write_bytes(p.read_bytes().replace(b"Do not present", b"Present"))
                    else:
                        p.unlink()
                    with self.assertRaises(ValueError):
                        verify(root,2,target,output)


if __name__ == "__main__":
    unittest.main()
