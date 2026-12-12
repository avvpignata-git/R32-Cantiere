import sys,pathlib
sys.path.insert(0,sys.argv[1])
import tiktoken
e=tiktoken.get_encoding('o200k_base')
rows=[]
for line in pathlib.Path('message.jsonl').read_bytes().splitlines():
    ids=e.encode_ordinary(line.decode())
    assert e.decode_bytes(ids)==line
    rows.append((len(line),len(ids)))
assert [t for _,t in rows]==[284,402,375],rows
assert rows[0][0]==994 and rows[1][0]==rows[2][0],rows
for name,(b,t) in zip(('obbligatorio','opzionale-x1','opzionale-x2'),rows):
    print(f'{name}\t{b}\t{t}')
