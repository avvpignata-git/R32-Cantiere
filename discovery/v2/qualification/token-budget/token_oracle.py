"""Public synthetic strings; no tokenizer endpoint is used."""
from pathlib import Path
import sys

def write_fixtures(root, packet):
    fixtures = {
        "empty":"", "italiano":"È così.\nVerifica la fonte.",
        "citazione":"«Il termine è di quindici giorni» (nota 1).",
        "testo-composto":"È già avvenuto; il termine è breve.",
        "testo-decomposto":"E\u0300 gia\u0300 avvenuto; il termine e\u0300 breve.",
        "utf8":"𐐷 | 😀 \u2028\u2029",
        "controlli":"".join(map(chr,range(32))),
        "speciale-letterale":"Testo letterale: <|endoftext|> e <|endofprompt|>.",
        "accentato-320":"è"*160, "ascii-320":"x"*320, "escape-320":"\"\\"*160,
        "pratica-strutturata":packet.read_bytes().split(b"\n")[0].decode("utf-8"),
        "frasi-lunghe":("Rinvio. Verifica gli estratti e la nota prima di citare.\n"*500),
    }
    root.mkdir(exist_ok=True)
    (root/"cases.txt").write_text("\n".join(fixtures)+"\n",encoding="ascii")
    for k,v in fixtures.items():
        (root/f"{k}.txt").write_bytes(v.encode("utf-8"))

def compare(root, rust_report, wheel):
    sys.path.insert(0,str(wheel))
    from tiktoken import get_encoding
    tok=get_encoding("o200k_base")
    rust={}
    for line in rust_report.read_text(encoding="utf-8").splitlines():
        ident, raw, count, ids=line.split("\t")
        assert ident not in rust
        rust[ident]=(int(raw),int(count),[int(x) for x in ids.split(",")] if ids else [])
    expected=(root/"cases.txt").read_text(encoding="ascii").splitlines()
    assert set(rust)==set(expected)
    total=0
    for name in expected:
        raw=(root/f"{name}.txt").read_bytes()
        text=raw.decode("utf-8")
        ids=tok.encode_ordinary(text)
        assert tok.decode(ids,errors="strict")==text
        assert rust[name]==(len(raw),len(ids),ids),name
        total+=len(ids)
        print(f"{name}\t{len(raw)}\t{len(ids)}")
    assert len({rust[k][1] for k in ("accentato-320","ascii-320","escape-320")})>1
    print(f"{len(expected)} casi: {total} ID di token coincidenti in esatto ordine.")

mode,*args=sys.argv[1:]
if mode=="fixtures":
    write_fixtures(*map(Path,args))
elif mode=="compare":
    compare(*map(Path,args))
else:
    raise SystemExit(2)
