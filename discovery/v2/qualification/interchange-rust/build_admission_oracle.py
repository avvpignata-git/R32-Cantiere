"""Generate golden admission expectations; no REA, Craft or model execution."""
import json
from evidence_import import adapt

REA='{"evidence_id":"synthetic","analysis_profile":null,"normalized_result":{"a":1}}'
CRAFT='{"id":"synthetic","subject":{},"operation":"observe","result":{"a":1},"environment":{}}'
cases=[
    ("rea_raw","rea",REA), ("rea_wrapper","rea",'{"structuredContent":'+REA+'}'),
    ("craft_minimal","craft-anything",CRAFT),
    ("rea_declared_error","rea",'{"isError":true,"structuredContent":'+REA+'}'),
    ("rea_error_is_not_permission","rea",'{"isError":true}'),
    ("duplicate_escaped_key","rea",REA.replace('"a":1','"a":1,"\\u0061":2')),
    ("craft_missing_environment","craft-anything",CRAFT.replace(',"environment":{}','')),
    ("rea_schema_wrong","rea",REA.replace('"analysis_profile":null','"analysis_profile":[]')),
    ("rea_overflow","rea",REA.replace('"a":1','"a":1e9999')),
    ("rea_lone_surrogate","rea",REA.replace('"a":1','"a":"\\uD800"')),
    ("unsupported_source","other",REA),
]
out=[]
for case, source, raw in cases:
    try:
        row=adapt(raw.encode(),source)
        expectation={"admitted":True,"trust":row["trust"],"source_id_verified":row["source_id_verified"],
                     "input_sha256":row["input_sha256"]}
    except ValueError:
        expectation={"admitted":False}
    out.append(dict(case=case,source=source,input=raw,expected=expectation))
assert sum(o["expected"]["admitted"] for o in out)==3
print(json.dumps(out, indent=2))
