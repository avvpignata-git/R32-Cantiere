"""Generate deterministic synthetic OOXML, then inspect output without using Craft."""
from collections import Counter
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = "{" + NS + "}"
NAMES = ["body", "textbox", "parallel", "cross_unmarked", "cross_named"]
TYPES = """<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>"""
RELS = """<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>"""
BY = 'w:author="Synthetic" w:date="2026-01-02T03:04:05Z"'

def p(s):
    return '<w:p>' + s + '</w:p>'

def r(s):
    return '<w:r><w:t>' + s + '</w:t></w:r>'

def m(k, idx, s, named=False):
    tag = 'move' + k
    content = f'<w:{tag} w:id="{idx}" {BY}>{r(s)}</w:{tag}>'
    if named:
        content = f'<w:{tag}RangeStart w:id="{idx+100}" w:name="CrossExplicit" {BY}/>' + content + f'<w:{tag}RangeEnd w:id="{idx+100}"/>'
    return p(content)

def box(s):
    return p('<w:r><w:pict><v:shape id="synthetic" style="width:100pt;height:40pt"><v:textbox><w:txbxContent>'+s+'</w:txbxContent></v:textbox></v:shape></w:pict></w:r>')

def pair(s, idx=1):
    return m("From",idx,s) + p(r("Separator")) + m("To",idx+1,s)

def generate(out):
    out.mkdir(parents=True,exist_ok=True)
    cases = {
        "body": pair("Body moved"),
        "textbox": p(r("Body anchor")) + box(pair("Box moved")),
        "parallel": m("From",1,"Identical text") + box(pair("Identical text",3)) + m("To",2,"Identical text"),
        "cross_unmarked": m("From",1,"Same cross text") + box(m("To",2,"Same cross text")),
        "cross_named": m("From",1,"Explicit cross text",True) + box(m("To",2,"Explicit cross text",True)),
    }
    for name in NAMES:
        body = cases[name]
        data = f'<w:document xmlns:w="{NS}" xmlns:v="urn:schemas-microsoft-com:vml"><w:body>{body}<w:sectPr/></w:body></w:document>'
        with zipfile.ZipFile(out/f"{name}.docx","w") as z:
            for n,t in [("[Content_Types].xml",TYPES),("_rels/.rels",RELS),("word/document.xml", data)]:
                z.writestr(zipfile.ZipInfo(n),t)

def inspect(path, alternate="Choice"):
    with zipfile.ZipFile(path) as z:
        root=ET.fromstring(z.read("word/document.xml"))
    boxes=[]
    mc="{http://schemas.openxmlformats.org/markup-compatibility/2006}"
    def visit(node, story, rev=None, author=None, date=None):
        if node.tag==mc+"AlternateContent":
            branch=node.find(mc+alternate)
            if branch is None: branch=node.find(mc+"Choice")
            if branch is not None: visit(branch,story,rev,author,date)
            return
        tag=node.tag.removeprefix(W)
        if node.tag==W+"txbxContent":
            story={}
            boxes.append(story)
        if tag in {"moveFrom","moveTo","ins","del"}:
            rev=tag
            author=node.attrib.get(W+"author")
            date=node.attrib.get(W+"date")
        if tag in {"t","delText"} and node.text:
            story.setdefault("text",[]).append([rev,node.text,author,date])
        if tag in {"moveFromRangeStart","moveFromRangeEnd","moveToRangeStart","moveToRangeEnd"}:
            story.setdefault(tag,[]).append([node.attrib.get(W+"id"), node.attrib.get(W+"name")])
        for child in node:
            visit(child,story,rev,author,date)
    body={}
    visit(root,body)
    return [body]+boxes

def count(s):
    return dict(Counter(x[0] or "plain" for x in s.get("text", [])))

def check(out):
    originals={n:inspect(out/"fixtures"/f"{n}.docx") for n in NAMES}
    report={"input":originals,"variants":{}}
    for V in ("baseline","parent","fork"):
        tests={}
        for n in NAMES:
            source=originals[n]
            paths=[out/"evidence"/V/f"{n}-{i}.docx" for i in [1,2]]
            v=[inspect(path) for path in paths]
            facts=[]
            for output, path in zip(v,paths):
                def normalize(s):
                    return [(t, a, d) for _, t, a, d in s.get("text", [])]
                def visible(s):
                    return [t for k,t,*_ in s.get("text",[]) if k not in {"del","moveFrom"}]
                by_story=[count(s) for s in output]
                def ranges_closed(s,k):
                    starts=s.get("move"+k+"RangeStart",[])
                    ends=s.get("move"+k+"RangeEnd",[])
                    ids=[x[0] for x in starts]
                    return len(ids)==len(set(ids)) and Counter(ids)==Counter(x[0] for x in ends)
                def range_names(s,k):
                    return Counter(x[1] for x in s.get("move"+k+"RangeStart",[]))
                facts.append({
                    "xml":output, "counts":by_story,
                    "choice_and_fallback_same_text_revisions": [s.get("text",[]) for s in output]==[s.get("text",[]) for s in inspect(path,"Fallback")],
                    "text_and_metadata_preserved":list(map(normalize,source))==list(map(normalize,output)),
                    "final_text_by_story_preserved":list(map(visible,source))==list(map(visible,output)),
                    "range_ids_close_in_each_story":all(ranges_closed(s,k) for s in output for k in ("From","To")),
                    "range_names_pair_in_each_story":all(range_names(s,"From")==range_names(s,"To") for s in output),
                    "revision_kinds_preserved":list(map(count,source))==by_story,
                })
            tests[n]=facts
        report["variants"][V]=tests
    print(json.dumps(report,indent=2,ensure_ascii=False))
if __name__=="__main__":
    {"generate":generate,"check":check}[sys.argv[1]](Path(sys.argv[2]))
