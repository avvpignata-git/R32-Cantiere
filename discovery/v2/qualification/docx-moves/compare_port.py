"""Compare the five independent port observations to exact fork and baseline outputs."""
import json,sys
from pathlib import Path
from fixtures import inspect,NAMES
previous=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2])
comparison=[]
for name in NAMES:
    for cycle in (1,2):
        got=inspect(out/f"{name}-{cycle}.docx")
        want=previous["variants"]["fork"][name][cycle-1]["xml"]
        base=previous["variants"]["baseline"][name][cycle-1]["xml"]
        same=got==want
        row={"fixture":name,"cycle":cycle,"matches_fork_normalized_xml":same,
             "differs_from_baseline_normalized_xml":got!=base,"observed":got}
        comparison.append(row)
        assert same,(name,cycle,got,want)
        alt=inspect(out/f"{name}-{cycle}.docx","Fallback")
        assert [x.get("text",[]) for x in got]==[x.get("text",[]) for x in alt],(name,cycle,"alternate")
print(json.dumps(comparison,indent=2,ensure_ascii=False))
