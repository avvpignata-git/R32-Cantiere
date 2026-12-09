"""Condense the namespace-aware oracle and Cargo test logs."""
import json,re,statistics,sys
from collections import Counter
from pathlib import Path
out=Path(sys.argv[1])
r=json.loads((out/"oracle.json").read_text())
for variant, cases in r["variants"].items():
    print("\n"+variant)
    for name,pairs in cases.items():
        for i,p in enumerate(pairs,1):
            ids={k:[[(ident,value) for ident,value in st.get(k,[])] for st in p["xml"]]
                 for k in ("moveFromRangeStart","moveToRangeStart")}
            names=[Counter(nm for st in p["xml"] for _,nm in st.get(k,[])) for k in ids]
            print(name,i,p["counts"],
                  "text+meta="+str(p["text_and_metadata_preserved"]),
                  "final="+str(p["final_text_by_story_preserved"]),
                  "closed="+str(p["range_ids_close_in_each_story"]),
                  "alt="+str(p["choice_and_fallback_same_text_revisions"]),
                  "paired_per_story="+str(p["range_names_pair_in_each_story"]),
                  "paired_whole="+str(names[0]==names[1]),
                  {k:v for k,v in ids.items() if any(v)})
    if (out/variant/"test.log").exists():
        values=[int(ns)/int(n)/1_000 for n,ns in re.findall(
            r"roundtrip_n=(\d+) wall_ns=(\d+)",(out/variant/"test.log").read_text())]
        print("us/roundtrip median/min/max:",*[round(x,2) for x in
              (statistics.median(values),min(values),max(values))])
