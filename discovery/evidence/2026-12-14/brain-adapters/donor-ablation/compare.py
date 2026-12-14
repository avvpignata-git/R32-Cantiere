"""C1 subtraction controls on the unchanged R33 synthetic resource, no live target."""
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import project
ROOT = Path(__file__).resolve().parents[1] / "source"

def stage(output, files):
    for name,value in files.items():
        p=output/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(value)

def map_entry(root, revision):
    item,digest,_=project.read_resource(root,revision)
    return dict(entry=item["id"], rev=revision, ref="resource.json", sha256=digest)

def discover(entry,root,revision,known=False):
    if entry is None and not known:
        return None
    item,digest,_=project.read_resource(root,revision)
    if entry is not None and entry!=dict(entry=item["id"],rev=revision,ref="resource.json",sha256=digest):
        raise ValueError("stale navigation entry")
    return item["id"]

def export_knowledge(item, content):
    meta={"type":"source-extract","title":"Synthetic register",
          "r33-sha256":item["dependency"]["sha256"]}
    yaml="".join(k+": "+json.dumps(v,ensure_ascii=False)+"\n" for k,v in meta.items())
    return ("---\n"+yaml+"---\n").encode()+content

def import_known_projection(packet, required_sha):
    # A deliberately narrow reader for the flat scalar subset emitted above.
    first, sep, body=packet.partition(b"\n---\n")
    if not sep or not first.startswith(b"---\n"):
        raise ValueError("invalid concept envelope")
    pairs=[line.split(": ",1) for line in first[4:].decode().splitlines()]
    meta={k:json.loads(v) for k,v in pairs}
    if (len(pairs)!=len(meta) or meta.get("type")!="source-extract" or
        meta.get("r33-sha256")!=required_sha or project.sha(body)!=required_sha):
        raise ValueError("provenance not bound to known dependency")
    return body

class Subtraction(unittest.TestCase):
    def test_map_is_regenerable_and_separate_from_obligations(self):
        map1=map_entry(ROOT,2)
        self.assertEqual(map1,map_entry(ROOT,2))
        self.assertEqual(discover(map1,ROOT,2),"synthetic-source-validator")
        self.assertIsNone(discover(None,ROOT,2)) # starting at an empty entry, no scan enabled
        self.assertEqual(discover(None,ROOT,2,known=True),map1["entry"])
        self.assertNotIn("prescription",map1)
        with self.assertRaises(ValueError):
            discover({**map1,"rev":1},ROOT,2)
        print("navigation: 1/1 with index, 0/1 bare entry, 1/1 with known id")

    def test_exchange_adds_portability_not_a_second_policy(self):
        item,_,body=project.read_resource(ROOT,2)
        packet=export_knowledge(item,body)
        self.assertEqual(import_known_projection(packet,item["dependency"]["sha256"]),body)
        self.assertNotIn(item["prescription"].encode(),packet)
        self.assertNotIn(item["procedure"].encode(),packet)
        no_digest=b"\n".join(x for x in packet.split(b"\n") if not x.startswith(b"r33-sha256:"))
        for altered in (no_digest,packet.replace(b"remains unconfirmed",b"is confirmed")):
            with self.assertRaises(ValueError):
                import_known_projection(altered,item["dependency"]["sha256"])
        self.assertEqual(len([project.project(ROOT,2,t) for t in project.TARGETS]),2)
        print("exchange: 1/1 exact export; 0/1 bound after removing digest; 2/2 target generation independent")

    def test_one_emitter_replaces_two_manual_refreshes_not_validation(self):
        with tempfile.TemporaryDirectory() as d:
            old=Path(d)/"old"
            shutil.copytree(ROOT,old)
            item=json.loads((old/"resource.json").read_text())
            item["revision"]=1
            item["prescription"]="Flag an unverified delivery."
            (old/"resource.json").write_text(json.dumps(item))
            rejected=0
            for target in project.TARGETS:
                dest=Path(d)/target
                stage(dest,project.project(old,1,target))
                with self.assertRaises(ValueError):
                    project.verify(ROOT,2,target,dest)
                rejected+=1
                shutil.rmtree(dest)
                stage(dest,project.project(ROOT,2,target))
                project.verify(ROOT,2,target,dest)
                old_display=next(p for p in dest.rglob("*.md"))
                old_display.write_bytes(old_display.read_bytes().replace(b"Do not present",b"Do present"))
                with self.assertRaises(ValueError):
                    project.verify(ROOT,2,target,dest)
            self.assertEqual(rejected,2)
        print("emission: 2/2 stale outputs rejected; both regenerated; breaking negation rejected on both")

if __name__=="__main__":
    unittest.main(verbosity=2)
